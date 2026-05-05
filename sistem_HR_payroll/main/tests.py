import os
import re
import uuid
from django.test import TestCase, Client
from django.urls import reverse
from .models import User
from django.core.cache import cache
from django.conf import settings

# helper function buat bikin user (default employee)
def create_user(username, role="Employee", password="TestPass123!", email=None, manager=None):
    u = User.objects.create(username=username,
                            email=email or f"{username}@test.com",
                            full_name=f"User {username}",
                            role=role,
                            manager=manager,)
    u.set_password(password)
    u.save()
    return u

class SQLInjectionTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = create_user("valid_user", password="ValidPass123!")

    def tearDown(self):
        cache.clear()

    # TC-SQLi-01
    def test_sqli_01_login_bypass(self):
        payloads = [("' OR '1'='1' --", "passwordngasal"),
                    ("' OR 1=1 --", "passwordngasal"),
                    ("admin'--", "passwordngasal"),
                    ("' OR 'x'='x", "passwordngasal"),]
        for uname, pwd in payloads:
            # tiap payload jadi subtest biar lebih jelas kalau fail
            with self.subTest(username=uname):
                # reset late limit login
                cache.clear()
                resp = self.client.post(reverse("login"), {
                    "username": uname,
                    "password": pwd,
                })
                # ga boleh redirect ke profil (ga boleh berhasil loginnya)
                self.assertNotEqual(resp.get("Location", ""), reverse("profil"), f"FAIL: payload '{uname}' berhasil login — SQL Injection bypass!")
                self.assertFalse(resp.wsgi_request.user.is_authenticated, f"FAIL: user ter-autentikasi dengan payload SQLi '{uname}'")

    # TC-SQLi-02
    def test_sqli_02_data_extraction_union(self):
        admin = create_user("admin_union", role="Admin")
        self.client.force_login(admin)
        # buat ambil data dari tabel lain
        payload = "' UNION SELECT username, password, null FROM users --"
        # pakai search bar di manage account
        url = reverse("manage_account") + f"?q={payload}"
        resp = self.client.get(url)
        content = resp.content.decode()
        # ga boleh bocor hash password
        self.assertNotIn("pbkdf2_sha256", content, "FAIL: Hash password bocor via UNION injection!")
        # ga boleh ada error SQL mentah
        self.assertNotIn("OperationalError", content, "FAIL: OperationalError bocor ke user!")
        self.assertNotIn("ProgrammingError", content, "FAIL: ProgrammingError bocor ke user!")
        # ga boleh ada traceback
        self.assertNotIn("Traceback", content, "FAIL: Stack trace bocor!")
        # response harus normal
        self.assertEqual(resp.status_code, 200)

    # TC-SQLi-03
    def test_sqli_03_orm_only_whitebox(self):
        views_path = os.path.join(os.path.dirname(__file__), "views.py")
        if not os.path.exists(views_path):
            self.skipTest("views.py tidak ditemukan")
        with open(views_path, "r") as f:
            source = f.read()
        pola_berbahaya = [r'cursor\.execute\([^,)]*\+',
                          r'cursor\.execute\(f["\']',
                          r'cursor\.execute\(f"SELECT',
                          r'cursor\.execute\(f\'SELECT',
                          r'execute\([^)]*format\(',
                          r'\.raw\(f"',
                          r'\.raw\(f["\']',
                          r'\.raw\([^)]*%[^)]*\)',
                          r'\.raw\(.*%.*%',]
        for pattern in pola_berbahaya:
            matches = re.findall(pattern, source)
            self.assertEqual(matches, [],
                f"FAIL: Ditemukan potensi raw SQL berbahaya!\nPattern: {pattern}\nMatches: {matches}")
            
    # TC-SQLi-04j
    def test_sqli_04j_hr_search_field(self):
        admin = create_user("admin_hr", role="Admin")
        self.client.force_login(admin)
        emp1 = create_user("emp1", role="Employee")
        emp2 = create_user("emp2", role="Employee")
        emp3 = create_user("emp3", role="Employee")
        payload = "EMP001' OR '1'='1' --"
        # kirim ke search
        url = reverse("manage_account") + f"?q={payload}"
        resp = self.client.get(url, {'q': payload})
        # cek status normal
        self.assertEqual(resp.status_code, 200)
        # cek kalau data yang lainnya ga muncul
        users_in_context = resp.context.get('users')
        self.assertIsNotNone(users_in_context)
        for u in users_in_context:
            self.assertNotEqual(u.employee_code, "EMP002", "FAIL: SQLi Search Bypass! Data EMP002 bocor.")
            self.assertNotEqual(u.employee_code, "EMP003", "FAIL: SQLi Search Bypass! Data EMP003 bocor.")
        content = resp.content.decode()
        self.assertNotIn("EMP002", content, "FAIL: Data EMP002 ter-render di template HTML!")
        self.assertNotIn("EMP003", content, "FAIL: Data EMP003 ter-render di template HTML!")

class CodeInjectionTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.admin = create_user("admin_ci", role="Admin")
        self.client.force_login(self.admin)
        self.target_url = reverse("manage_account")

    def tearDown(self):
        cache.clear()

    # TC-CI-01
    def test_ci_01_stored_xss_script_tag(self):
        payload = "<script>alert('XSS')</script>"
        resp_get = self.client.get(self.target_url, {'q': payload})
        content_get = resp_get.content.decode('utf-8')
        self.assertNotIn(payload, content_get, "FAIL: Raw script tag ter-render! Rentan reflected XSS.")
        self.assertIn("&lt;script&gt;alert(&#x27;XSS&#x27;)&lt;/script&gt;", content_get)

    # TC-CI-02
    def test_ci_02_html_injection(self):
        payload = "<h1>Hacked</h1><img src=x onerror=alert(1)>"
        # submit payload melalui form tambah akun baru
        # di inject ke full name dan address
        post_data = {"username": "hacker_html",
                     "email": "hacker@test.com",
                     "full_name": payload,
                     "role": "Employee",
                     "salary": 1000,
                     "address": payload,
                     "manager": ""}
        self.client.post(self.target_url, post_data)
        # lihat apakah data yang tersimpan di-render sebagai HTML
        resp = self.client.get(self.target_url)
        content = resp.content.decode('utf-8')
        # cek tag HTML tidak di-render langsung
        self.assertNotIn(payload, content, "FAIL: Raw HTML tag ter-render! Rentan Stored HTML Injection.")
        # cek Django melakukan auto-escaping pada tag bracket < dan >
        self.assertIn("&lt;h1&gt;Hacked&lt;/h1&gt;", content)
        self.assertIn("&lt;img src=x onerror=alert(1)&gt;", content)

    # TC-CI-03
    def test_ci_03_template_injection_ssti(self):
        # di Django, SSTI biasanya mengeksekusi ekspresi di dalam {}
        payloads = ["{{7*7}}", "{{config.SECRET_KEY}}", "{% debug %}"]
        for payload in payloads:
            with self.subTest(payload=payload):
                # masukkan payload dari search
                resp = self.client.get(self.target_url, {'q': payload})
                content = resp.content.decode('utf-8')
                if payload == "{{7*7}}":
                    # jika rentan SSTI, template engine akan mengeksekusi 7*7 menjadi 49
                    self.assertNotIn("49", content, "FAIL: SSTI tereksekusi! Hasil evaluasi matematika muncul.")
                    self.assertIn("{{7*7}}", content, "FAIL: Input literal tidak ditampilkan.")
                elif payload == "{{config.SECRET_KEY}}":
                    # cek isi SECRET_KEY nya beneran bocor atau ngga
                    self.assertNotIn(settings.SECRET_KEY, content, "FAIL: Konfigurasi sistem bocor akibat SSTI!")

    # TC-CI-04j
    def test_ci_04_iframe_injection_employee_data(self):
        payload = '<iframe src="javascript:alert(\'hr hacked\')"></iframe>'
        # buat user baru dari form dengan memasukkan payload di full_name dan address
        self.client.post(self.target_url, {"username": "hacker_iframe",
                                           "email": "hacker_iframe@test.com",
                                           "full_name": payload,
                                           "role": "Employee",
                                           "salary": 1500,
                                           "address": payload,
                                           "manager": ""})
        # akses kembali halaman yang menampilkan daftar akun
        resp = self.client.get(self.target_url)
        content = resp.content.decode('utf-8')
        # cek tag iframe tidak di-render langsung sebagai HTML
        self.assertNotIn(payload, content, "FAIL: Tag iframe tereksekusi! Rentan terhadap Code Injection.")
        # cek tag <iframe telah di-escape
        self.assertIn("&lt;iframe src=", content)

class BrokenAuthenticationTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = create_user("auth_user", password="ValidPass123!")

    def tearDown(self):
        cache.clear()

    # TC-BA-01
    def test_ba_01_password_hashing_verification(self):
        user_db = User.objects.get(username="auth_user")
        # cek password ga disimpan dalam format plaintext
        self.assertNotEqual(user_db.password, "ValidPass123!", "FAIL: Password disimpan dalam bentuk Plaintext!")
        # cek password menggunakan format hashing secure bawaan Django
        self.assertTrue(user_db.password.startswith("pbkdf2_sha256$") or user_db.password.startswith("argon2"), "FAIL: Format hashing tidak aman.")

    # TC-BA-02
    def test_ba_02_brute_force_rate_limiting(self):
        # lakukan percobaan gagal sebanyak batas maksimum (5 kali)
        for _ in range(5):
            self.client.post(reverse("login"), {"username": self.user.username, "password": "WrongPasswordX"})
        # percobaan ke-6 harusnya ditolak oleh sistem karena batas tercapai
        resp = self.client.post(reverse("login"), {"username": self.user.username, "password": "WrongPasswordX"})
        content = resp.content.decode('utf-8')
        self.assertIn("Terlalu banyak percobaan gagal", content, "FAIL: Tidak ada mekanisme rate limiting! Sistem rentan brute force.")

    # TC-BA-03
    def test_ba_03_session_invalidation_after_logout(self):
        self.client.login(username=self.user.username, password="ValidPass123!")
        # cek bisa akses halaman terproteksi setelah login
        resp_profil = self.client.get(reverse("profil"))
        self.assertEqual(resp_profil.status_code, 200)
        self.client.get(reverse("logout"))
        # cek akses profil di-redirect lagi ke login karena session token telah dihancurkan
        resp_profil_after = self.client.get(reverse("profil"))
        self.assertEqual(resp_profil_after.status_code, 302, "FAIL: Akses diizinkan! Session token tidak dimatikan setelah logout.")
        self.assertTrue(resp_profil_after.url.startswith("/login/"))

    # TC-BA-04
    def test_ba_04_access_protected_page_without_login(self):
        self.client.logout() 
        # percobaan akses ke berbagai rute terproteksi
        protected_urls = [reverse("profil"), reverse("manage_account")]
        for url in protected_urls:
            with self.subTest(url=url):
                resp = self.client.get(url)
                # aplikasi harus melakukan redirect ke halaman login
                self.assertEqual(resp.status_code, 302, f"FAIL: Bypassed! Dapat mengakses halaman terproteksi {url} tanpa login.")
                self.assertTrue(resp.url.startswith("/login/"))

    # TC-BA-05
    def test_ba_05_uninformative_error_messages(self):
        #  username benar password salah
        resp_wrong_pass = self.client.post(reverse("login"), {"username": self.user.username, "password": "PasswordSalah"})
        cache.clear() 
        # username salah
        resp_wrong_user = self.client.post(reverse("login"), {"username": "username_gajelas", "password": "Passwordgajelas!"})
        content_wrong_pass = resp_wrong_pass.content.decode('utf-8')
        content_wrong_user = resp_wrong_user.content.decode('utf-8')
        # kedua skenario nampilin pesan "Username atau password salah" yang sama
        self.assertIn("Username atau password salah", content_wrong_pass)
        self.assertIn("Username atau password salah", content_wrong_user)
        self.assertNotIn("tidak ditemukan", content_wrong_user.lower(), "FAIL: Aplikasi membocorkan informasi bahwa username tidak ada di sistem!")

class CSRFProtectionTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.csrf_client = Client(enforce_csrf_checks=True)
        self.admin = create_user("admin_csrf", role="Admin")

    def tearDown(self):
        cache.clear()

    # TC-CSRF-01
    def test_csrf_01_token_presence_on_forms(self):
        # cek halaman login
        resp_login = self.client.get(reverse("login"))
        self.assertIn('name="csrfmiddlewaretoken"', resp_login.content.decode(), "FAIL: Form Login tidak memiliki hidden input CSRF token!")
        # cek form di halaman manage account
        self.client.force_login(self.admin)
        resp_manage = self.client.get(reverse("manage_account"))
        self.assertIn('name="csrfmiddlewaretoken"', resp_manage.content.decode(), "FAIL: Form Manage Account tidak memiliki hidden input CSRF token!")
        # cek form di halaman profil
        self.client.force_login(self.admin)
        resp_profil = self.client.get(reverse("profil"))
        self.assertIn('name="csrfmiddlewaretoken"', resp_profil.content.decode(), "FAIL: Form Profil tidak memiliki hidden input CSRF token!")
        
    # TC-CSRF-02
    def test_csrf_02_invalid_token_rejected(self):
        self.csrf_client.force_login(self.admin)
        # coba buat akun baru dengan token yang salah atau dimanipulasi
        resp = self.csrf_client.post(reverse("manage_account"), {
            "username": "hacker_user",
            "email": "hacker@test.com",
            "full_name": "Hacker",
            "role": "Employee",
            "csrfmiddlewaretoken": "invalid_token_12345"
        })
        # middleware CSRF Django harusnya menolak dan merespon dengan status 403 Forbidden
        self.assertEqual(resp.status_code, 403, "FAIL: Server memproses request POST meskipun CSRF token invalid!")

    # TC-CSRF-03
    def test_csrf_03_cross_origin_simulation_no_token(self):
        self.csrf_client.force_login(self.admin)
        # mensimulasikan form external yang dikirim ke endpoint target tanpa menyertakan field token sama sekali
        resp = self.csrf_client.post(reverse("manage_account"), {
            "username": "hacker_cross_origin",
            "email": "hacker2@test.com",
            "full_name": "Hacker External",
            "role": "Employee",
        })
        # middleware CSRF Django harusnya menolak dan merespon dengan status 403 Forbidden
        self.assertEqual(resp.status_code, 403, "FAIL: Server memproses request POST meskipun tidak ada CSRF token!")

    # TC-CSRF-04j
    def test_csrf_04_hr_payroll_salary_update(self):
        # setup karyawan target yang datanya akan coba dimanipulasi
        emp = create_user("karyawan_target", role="Employee")
        emp.salary = 5000
        emp.save()
        self.csrf_client.force_login(self.admin)
        # attacker coba kirim request untuk menaikkan gaji secara ilegal tanpa ada token CSRF valid
        resp = self.csrf_client.post(reverse("edit_user"), {
            "user_id": emp.userId,
            "email": emp.email,
            "full_name": emp.full_name,
            "role": "Employee",
            "salary": 9999999,
        })
        # cek request ditolak (HTTP 403)
        self.assertEqual(resp.status_code, 403, "FAIL: Endpoint edit_user/payroll mengizinkan update data tanpa validasi CSRF!")
        # pastikan gajinya tidak berubah
        emp.refresh_from_db()
        self.assertEqual(emp.salary, 5000, "CRITICAL FAIL: Gaji karyawan berhasil diubah via request tanpa perlindungan CSRF!")

class GeneralLogicTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = create_user("normal_user", role="Employee", password="OldPassword123!")
        self.admin = create_user("admin_user", role="Admin", password="AdminPassword123!")

    def tearDown(self):
        cache.clear()

    def test_login_redirect_if_authenticated(self):
        self.client.force_login(self.user)
        resp = self.client.get(reverse("login"))
        self.assertRedirects(resp, reverse("profil"))

    def test_login_missing_credentials(self):
        resp = self.client.post(reverse("login"), {"username": "","password": ""})
        content = resp.content.decode('utf-8')
        # harus render ulang halaman login dengan pesan error wajib diisi
        self.assertIn("Username dan password wajib diisi", content)

    def test_profile_change_password_success(self):
        self.client.force_login(self.user)
        resp = self.client.post(reverse("profil"), {
            "action": "change_password",
            "old_password": "OldPassword123!",
            "new_password": "NewSecurePassword1!",
            "confirm_password": "NewSecurePassword1!"
        })
        # harus redirect ke profil setelah sukses
        self.assertRedirects(resp, reverse("profil"))
        # verifikasi password benar-benar berubah di database
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("NewSecurePassword1!"))

    def test_profile_change_password_validations(self):
        self.client.force_login(self.user)
        # password lama salah
        resp1 = self.client.post(reverse("profil"), {
            "action": "change_password",
            "old_password": "WrongPassword",
            "new_password": "NewPassword123!",
            "confirm_password": "NewPassword123!"
        })
        self.assertIn("Password lama salah", resp1.content.decode('utf-8'))
        
        # konfirmasi password tidak cocok
        resp2 = self.client.post(reverse("profil"), {
            "action": "change_password",
            "old_password": "OldPassword123!",
            "new_password": "NewPassword123!",
            "confirm_password": "DifferentPassword!"
        })
        self.assertIn("Konfirmasi password baru tidak cocok", resp2.content.decode('utf-8'))
        
        # password kurang dari 8 karakter
        resp3 = self.client.post(reverse("profil"), {
            "action": "change_password",
            "old_password": "OldPassword123!",
            "new_password": "short",
            "confirm_password": "short"
        })
        self.assertIn("minimal terdiri dari 8 karakter", resp3.content.decode('utf-8'))

    def test_manage_account_access_control(self):
        self.client.force_login(self.user)
        resp = self.client.get(reverse("manage_account"))
        # user_passes_test akan menolak akses dan me-redirect
        self.assertEqual(resp.status_code, 302)

    def test_create_user_success(self):
        self.client.force_login(self.admin)
        initial_count = User.objects.count()
        resp = self.client.post(reverse("manage_account"), {
            "username": "new_employee",
            "email": "new@test.com",
            "full_name": "New Employee",
            "role": "Employee",
            "salary": 3000,
            "address": "Jl. Baru",
            "manager": ""
        })
        # cek jumlahnya bertambah dan redirect ke manage account
        self.assertRedirects(resp, reverse("manage_account"))
        self.assertEqual(User.objects.count(), initial_count + 1)

    def test_create_user_duplicate_username(self):
        self.client.force_login(self.admin)
        create_user("duplicate_user", email="dup@test.com")
        initial_count = User.objects.count()
        resp = self.client.post(reverse("manage_account"), {
            "username": "duplicate_user",
            "email": "newemail@test.com",
            "full_name": "Duplicate User",
            "role": "Employee",
            "salary": 3000,
            "address": "Jl. Test",
            "manager": ""
        })
        content = resp.content.decode('utf-8')
        # cek kalau usernya ga ketambah dan muncul error
        self.assertEqual(User.objects.count(), initial_count)
        self.assertIn("Username sudah digunakan", content)

    def test_create_user_duplicate_email(self):
        self.client.force_login(self.admin)
        create_user("user1", email="dup@test.com")
        initial_count = User.objects.count()
        resp = self.client.post(reverse("manage_account"), {
            "username": "user_baru",
            "email": "dup@test.com",
            "full_name": "User Baru",
            "role": "Employee",
            "salary": 3000,
            "address": "Jl. Test",
            "manager": ""
        }, follow=True)
        content = resp.content.decode()
        # cek kalau user gajadi dibuat krn email udah dipakai
        self.assertEqual(User.objects.count(), initial_count)
        self.assertIn("Email sudah digunakan", content)

    def test_create_user_invalid_manager(self):
        self.client.force_login(self.admin)
        resp = self.client.post(reverse("manage_account"), {
            "username": "user_test",
            "email": "user@test.com",
            "full_name": "User Test",
            "role": "Employee",
            "salary": 3000,
            "address": "Jl. Test",
            "manager": str(uuid.uuid4())
        }, follow=True)
        content = resp.content.decode()
        self.assertIn("Manager tidak ditemukan", content)

    def test_create_user_invalid_salary(self):
        self.client.force_login(self.admin)
        resp = self.client.post(reverse("manage_account"), {
            "username": "user_salary",
            "email": "salary@test.com",
            "full_name": "User Salary",
            "role": "Employee",
            "salary": "abc",
            "address": "Jl. Test",
            "manager": ""
        }, follow=True)
        content = resp.content.decode()
        self.assertIn("Salary harus berupa angka", content)

    def test_create_user_invalid_role(self):
        self.client.force_login(self.admin)
        resp = self.client.post(reverse("manage_account"), {
            "username": "user_role",
            "email": "role@test.com",
            "full_name": "User Role",
            "role": "Hacker",
            "salary": 3000,
            "address": "Jl. Test",
            "manager": ""
        }, follow=True)
        content = resp.content.decode()
        self.assertIn("Role tidak valid", content)

    def test_edit_user_duplicate_email(self):
        self.client.force_login(self.admin)
        user1 = create_user("user1", email="user1@test.com")
        user2 = create_user("user2", email="user2@test.com")
        resp = self.client.post(reverse("edit_user"), {
            "user_id": user1.userId,
            "email": "user2@test.com",
            "full_name": "User 1 Edited",
            "role": "Employee",
            "salary": 4000,
            "address": "Jl. Edit",
            "manager": ""
        }, follow=True)
        content = resp.content.decode('utf-8')
        user1.refresh_from_db()
        # cek kalau email ga berubah dan harus muncul error
        self.assertEqual(user1.email, "user1@test.com")
        self.assertIn("Email sudah digunakan!", content)

    def test_edit_user(self):
        self.client.force_login(self.admin)
        target_user = create_user("target_edit", email="oldEmail@test.com", role="Employee")
        # ubah rolenya jadi HR
        self.client.post(reverse("edit_user"), {
            "user_id": target_user.userId,
            "email": "newEmail@test.com",
            "full_name": "Target Edit",
            "role": "HR", 
            "salary": 4000,
            "address": "Jl. Edit",
            "manager": ""
        })
        # cek role dan datanya sudah berubah
        target_user.refresh_from_db()
        self.assertEqual(target_user.role, "HR")
        self.assertEqual(target_user.email, "newEmail@test.com")
        self.assertTrue(target_user.employee_code.startswith("HR"))

    def test_delete_user(self):
        self.client.force_login(self.admin)
        target_delete = create_user("target_delete")
        user_id = target_delete.userId
        resp = self.client.post(reverse("delete_user"), {"user_id": user_id})
        # cek user udah ga ada dan redirect ke manage account
        self.assertRedirects(resp, reverse("manage_account"))
        with self.assertRaises(User.DoesNotExist):
            User.objects.get(userId=user_id)