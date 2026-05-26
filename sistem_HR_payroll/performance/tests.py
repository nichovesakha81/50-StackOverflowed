import os
import re
from django.test import TestCase, Client
from django.urls import reverse
from main.tests import create_user
from .models import PerformanceEvaluation
from django.core.cache import cache

class PerformanceEvaluationTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.csrf_client = Client(enforce_csrf_checks=True)
        # setup users
        self.manager = create_user("perf_manager", role="Manager", password="ManagerPass123!")
        self.employee = create_user(
            "perf_employee", role="Employee",
            password="EmpPass123!", manager=self.manager
        )
        self.other_employee = create_user(
            "other_emp", role="Employee", password="OtherPass123!"
        )
        self.admin = create_user("perf_admin", role="Admin", password="AdminPass123!")

    def tearDown(self):
        cache.clear()

    # least privilege tests

    def test_lp_employee_cannot_GET_performance_create(self):
        # employee ga boleh buka halaman form buat penilaian, itu hak manager/hr/admin
        self.client.force_login(self.employee)
        resp = self.client.get(reverse("performance_create"))
        self.assertEqual(
            resp.status_code, 302,
            "FAIL: Employee bisa mengakses halaman buat penilaian! Least privilege dilanggar."
        )

    def test_lp_employee_cannot_POST_performance_create(self):
        # employee ga boleh submit form penilaian, dan ga boleh ada record yang nyangkut di db
        self.client.force_login(self.employee)
        self.client.post(reverse("performance_create"), {
            "employee": str(self.other_employee.userId),
            "period": "Q1 2026",
            "rating": "4",
            "feedback": "Feedback dari employee (seharusnya ditolak)",
        })
        self.assertFalse(
            PerformanceEvaluation.objects.exists(),
            "FAIL: Employee berhasil membuat penilaian! Least privilege dilanggar."
        )

    def test_lp_employee_sees_only_own_evaluations_in_list(self):
        # employee yang login cuma boleh lihat evaluasi miliknya sendiri, bukan punya orang lain
        # buat evaluasi untuk employee (milik dirinya)
        PerformanceEvaluation.objects.create(
            employee=self.employee,
            evaluator=self.manager,
            period="Q1 2026",
            rating=4,
            feedback="Bagus"
        )
        # buat evaluasi untuk other_employee (bukan miliknya)
        PerformanceEvaluation.objects.create(
            employee=self.other_employee,
            evaluator=self.admin,
            period="Q1 2026",
            rating=3,
            feedback="Cukup"
        )

        self.client.force_login(self.employee)
        resp = self.client.get(reverse("performance_list"))
        self.assertEqual(resp.status_code, 200)

        evaluations_in_context = list(resp.context['evaluations'])
        for e in evaluations_in_context:
            self.assertEqual(
                e.employee, self.employee,
                "FAIL: Employee dapat melihat evaluasi milik karyawan lain! Least privilege dilanggar."
            )

    def test_lp_manager_cannot_evaluate_non_subordinate(self):
        # manager cuma boleh nilai karyawan di bawahnya, bukan bawahan manager lain
        other_manager = create_user("other_mgr", role="Manager", password="OtherMgr123!")
        non_subordinate = create_user(
            "non_sub", role="Employee",
            password="NonSub123!", manager=other_manager
        )
        self.client.force_login(self.manager)
        self.client.post(reverse("performance_create"), {
            "employee": str(non_subordinate.userId),
            "period": "Q1 2026",
            "rating": "3",
            "feedback": "Coba menilai karyawan orang lain",
        }, follow=True)
        self.assertFalse(
            PerformanceEvaluation.objects.filter(employee=non_subordinate).exists(),
            "FAIL: Manager berhasil menilai karyawan yang bukan subordinatnya!"
        )

    def test_lp_employee_cannot_access_others_detail(self):
        # employee ga boleh buka detail penilaian milik karyawan lain
        eval_other = PerformanceEvaluation.objects.create(
            employee=self.other_employee,
            evaluator=self.admin,
            period="Q1 2026",
            rating=3,
            feedback="Penilaian rahasia untuk other_employee"
        )
        self.client.force_login(self.employee)
        resp = self.client.get(reverse("performance_detail", args=[eval_other.evaluationId]))
        self.assertEqual(
            resp.status_code, 302,
            "FAIL: Employee bisa mengakses detail penilaian karyawan lain!"
        )

    def test_lp_employee_can_access_own_detail(self):
        # tapi kalau punya sendiri, boleh dibuka
        eval_own = PerformanceEvaluation.objects.create(
            employee=self.employee,
            evaluator=self.manager,
            period="Q1 2026",
            rating=4,
            feedback="Penilaian milik employee ini"
        )
        self.client.force_login(self.employee)
        resp = self.client.get(reverse("performance_detail", args=[eval_own.evaluationId]))
        self.assertEqual(resp.status_code, 200,
            "FAIL: Employee tidak bisa akses detail penilaian miliknya sendiri!")

    # code injection / xss tests

    def test_ci_xss_script_tag_in_feedback_escaped(self):
        # tag <script> di field feedback harus di-escape, ga boleh kerender mentah (stored xss)
        # menutup: TC-CI-01, CWE-79
        payload = "<script>alert('XSS Performance')</script>"
        self.client.force_login(self.manager)
        self.client.post(reverse("performance_create"), {
            "employee": str(self.employee.userId),
            "period": "Q1 2026",
            "rating": "4",
            "feedback": payload,
        })
        # cek halaman list, manager lihat feedback yang dia tulis
        resp = self.client.get(reverse("performance_list"))
        content = resp.content.decode('utf-8')
        self.assertNotIn(
            "<script>alert('XSS Performance')</script>", content,
            "FAIL: Tag <script> ter-render langsung! Rentan Stored XSS."
        )
        # django harusnya ubah jadi &lt;script&gt;
        self.assertIn("&lt;script&gt;", content)

    def test_ci_html_injection_in_feedback_escaped(self):
        # tag html di feedback harus di-escape waktu ditampilin ke employee
        # menutup: TC-CI-02, CWE-79
        payload = "<h1>Hacked</h1><img src=x onerror=alert(1)>"
        self.client.force_login(self.manager)
        self.client.post(reverse("performance_create"), {
            "employee": str(self.employee.userId),
            "period": "Q2 2026",
            "rating": "3",
            "feedback": payload,
        })
        # cek dari sisi employee yang lihat evaluasinya
        self.client.force_login(self.employee)
        resp = self.client.get(reverse("performance_list"))
        content = resp.content.decode('utf-8')
        self.assertNotIn(payload, content,
            "FAIL: Raw HTML ter-render! Rentan HTML Injection.")
        self.assertIn("&lt;h1&gt;Hacked&lt;/h1&gt;", content)

    def test_ci_iframe_injection_in_feedback_escaped(self):
        # tag <iframe> di feedback juga harus di-escape
        # menutup: TC-CI-04j, CWE-79
        payload = "<iframe src=\"javascript:alert('hr hacked')\"></iframe>"
        self.client.force_login(self.manager)
        self.client.post(reverse("performance_create"), {
            "employee": str(self.employee.userId),
            "period": "Q3 2026",
            "rating": "4",
            "feedback": payload,
        })
        self.client.force_login(self.employee)
        resp = self.client.get(reverse("performance_list"))
        content = resp.content.decode('utf-8')
        self.assertNotIn(payload, content,
            "FAIL: Tag iframe ter-render! Rentan Code Injection.")
        self.assertIn("&lt;iframe", content)

    def test_ci_xss_escaped_in_detail_view(self):
        # di halaman detail juga harus di-escape, jangan sampai ada |safe di template
        payload = "<script>document.cookie='stolen'</script>"
        eval_obj = PerformanceEvaluation.objects.create(
            employee=self.employee,
            evaluator=self.manager,
            period="Q4 2026",
            rating=5,
            feedback=payload
        )
        self.client.force_login(self.employee)
        resp = self.client.get(reverse("performance_detail", args=[eval_obj.evaluationId]))
        content = resp.content.decode('utf-8')
        self.assertNotIn(
            "<script>document.cookie='stolen'</script>", content,
            "FAIL: XSS lolos di halaman detail! Template mungkin menggunakan |safe."
        )

    # csrf tests

    def test_csrf_token_present_on_performance_form(self):
        # form harus punya csrf token sebagai hidden input
        # menutup: TC-CSRF-01, CWE-352
        self.client.force_login(self.manager)
        resp = self.client.get(reverse("performance_create"))
        self.assertIn(
            'name="csrfmiddlewaretoken"',
            resp.content.decode(),
            "FAIL: Form penilaian tidak memiliki hidden input CSRF token!"
        )

    def test_csrf_invalid_token_rejected_on_performance_create(self):
        # post dengan csrf token palsu harus kena 403
        # menutup: TC-CSRF-02, CWE-352
        self.csrf_client.force_login(self.manager)
        resp = self.csrf_client.post(reverse("performance_create"), {
            "employee": str(self.employee.userId),
            "period": "Q1 2026",
            "rating": "4",
            "feedback": "Test feedback CSRF",
            "csrfmiddlewaretoken": "invalid_token_abcde12345",
        })
        self.assertEqual(
            resp.status_code, 403,
            "FAIL: Server memproses request dengan CSRF token invalid! Rentan CSRF."
        )
        self.assertFalse(PerformanceEvaluation.objects.exists())

    def test_csrf_valid_token_allows_performance_create(self):
        # token valid harus diterima dan penilaian harus tersimpan
        self.csrf_client.force_login(self.manager)
        form_response = self.csrf_client.get(reverse("performance_create"))
        csrf_token = form_response.cookies["csrftoken"].value
        initial_count = PerformanceEvaluation.objects.count()
        resp = self.csrf_client.post(reverse("performance_create"), {
            "employee": str(self.employee.userId),
            "period": "Q2 2026",
            "rating": "4",
            "feedback": "Feedback valid dengan CSRF valid",
            "csrfmiddlewaretoken": csrf_token,
        }, follow=True)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(PerformanceEvaluation.objects.count(), initial_count + 1)
        self.assertTrue(
            PerformanceEvaluation.objects.filter(employee=self.employee, period="Q2 2026").exists()
        )

    # sql injection (orm whitebox) tests

    def test_sqli_orm_whitebox_performance_views(self):
        # pastiin ga ada raw sql berbahaya di views.py, semua query harus lewat django orm
        # menutup: TC-SQLi-03, CWE-89
        views_path = os.path.join(os.path.dirname(__file__), "views.py")
        if not os.path.exists(views_path):
            self.skipTest("views.py tidak ditemukan")
        with open(views_path, "r") as f:
            source = f.read()
        pola_berbahaya = [
            r'cursor\.execute\([^,)]*\+',
            r'cursor\.execute\(f["\']',
            r'\.raw\(f"',
            r'\.raw\(f["\']',
            r'execute\([^)]*format\(',
        ]
        for pattern in pola_berbahaya:
            matches = re.findall(pattern, source)
            self.assertEqual(
                matches, [],
                f"FAIL: Raw SQL berbahaya ditemukan di views.py!\nPattern: {pattern}\nMatches: {matches}"
            )

    def test_sqli_performance_list_search_no_data_leak(self):
        # endpoint performance ga boleh bocorkan data sensitif walau dikasih input aneh
        # menutup: TC-SQLi-02, CWE-89
        self.client.force_login(self.manager)
        # buat satu evaluasi normal dulu
        PerformanceEvaluation.objects.create(
            employee=self.employee,
            evaluator=self.manager,
            period="Q1 2026",
            rating=4,
            feedback="Normal"
        )
        resp = self.client.get(reverse("performance_list"))
        content = resp.content.decode()
        self.assertNotIn("pbkdf2_sha256", content,
            "FAIL: Hash password bocor di halaman performance!")
        self.assertNotIn("OperationalError", content,
            "FAIL: SQL OperationalError bocor!")
        self.assertNotIn("Traceback", content,
            "FAIL: Stack trace bocor!")
        self.assertEqual(resp.status_code, 200)

    # functional tests

    def test_func_manager_create_evaluation_success(self):
        # manager berhasil buat penilaian kinerja untuk subordinatnya
        self.client.force_login(self.manager)
        resp = self.client.post(reverse("performance_create"), {
            "employee": str(self.employee.userId),
            "period": "Q1 2026",
            "rating": "5",
            "feedback": "Kinerja sangat memuaskan dan konsisten.",
        })
        self.assertRedirects(resp, reverse("performance_list"))
        self.assertTrue(
            PerformanceEvaluation.objects.filter(
                employee=self.employee, period="Q1 2026", rating=5
            ).exists()
        )

    def test_func_duplicate_evaluation_rejected(self):
        # ga boleh ada dua penilaian untuk employee dan periode yang sama
        self.client.force_login(self.manager)
        self.client.post(reverse("performance_create"), {
            "employee": str(self.employee.userId),
            "period": "Q1 2026",
            "rating": "4",
            "feedback": "Bagus",
        })
        # submit lagi dengan periode yang sama, harus ditolak
        resp = self.client.post(reverse("performance_create"), {
            "employee": str(self.employee.userId),
            "period": "Q1 2026",
            "rating": "3",
            "feedback": "Cukup",
        }, follow=True)
        self.assertEqual(
            PerformanceEvaluation.objects.filter(employee=self.employee).count(), 1,
            "FAIL: Duplikasi penilaian berhasil dibuat!"
        )
        self.assertIn("sudah ada", resp.content.decode('utf-8'))

    def test_func_invalid_rating_out_of_range_rejected(self):
        # rating di luar range 1-5 harus ditolak server
        self.client.force_login(self.manager)
        self.client.post(reverse("performance_create"), {
            "employee": str(self.employee.userId),
            "period": "Q2 2026",
            "rating": "99",
            "feedback": "Rating tidak valid",
        }, follow=True)
        self.assertFalse(
            PerformanceEvaluation.objects.exists(),
            "FAIL: Rating invalid (99) diterima oleh sistem!"
        )

    def test_func_empty_fields_rejected(self):
        # form dengan field kosong harus ditolak
        self.client.force_login(self.manager)
        resp = self.client.post(reverse("performance_create"), {
            "employee": str(self.employee.userId),
            "period": "",
            "rating": "4",
            "feedback": "",
        })
        self.assertFalse(PerformanceEvaluation.objects.exists())
        content = resp.content.decode('utf-8')
        self.assertIn("wajib diisi", content)

    def test_func_unauthenticated_access_redirected(self):
        # akses tanpa login harus di-redirect ke halaman login
        self.client.logout()
        for url in [reverse("performance_list"), reverse("performance_create")]:
            with self.subTest(url=url):
                resp = self.client.get(url)
                self.assertEqual(
                    resp.status_code, 302,
                    f"FAIL: Halaman {url} bisa diakses tanpa login!"
                )

    def test_func_admin_can_create_evaluation_for_any_user(self):
        # admin/hr bisa buat penilaian untuk karyawan siapapun
        self.client.force_login(self.admin)
        resp = self.client.post(reverse("performance_create"), {
            "employee": str(self.other_employee.userId),
            "period": "Q1 2026",
            "rating": "3",
            "feedback": "Admin menilai karyawan.",
        })
        self.assertRedirects(resp, reverse("performance_list"))
        self.assertTrue(
            PerformanceEvaluation.objects.filter(
                employee=self.other_employee, evaluator=self.admin
            ).exists()
        )

    def test_ci_ssti_in_feedback_escaped(self):
        # menutup: TC-CI-03, CWE-94 (Template Injection)
        payload = "{{ 7*7 }}"
        self.client.force_login(self.manager)
        self.client.post(reverse("performance_create"), {
            "employee": str(self.employee.userId),
            "period": "Q1 2026",
            "rating": "4",
            "feedback": payload,
        })
        self.client.force_login(self.employee)
        resp = self.client.get(reverse("performance_list"))
        content = resp.content.decode('utf-8')
        self.assertIn(
            "{{ 7*7 }}", content,
            "FAIL: Payload SSTI tidak ditemukan sebagai teks literal — kemungkinan template injection berhasil dieksekusi!"
        )