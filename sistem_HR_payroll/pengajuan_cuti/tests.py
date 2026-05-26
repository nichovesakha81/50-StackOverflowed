from datetime import date

from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from .models import LeaveRequest

# Ambil model user custom dari project
User = get_user_model()


class LeaveRequestSecurityTests(TestCase):
    """Test Security Cases untuk Pengajuan Cuti"""

    # Siapkan data dasar yang dipakai berulang di semua test
    def setUp(self):
        # Buat user employee utama
        self.employee = User.objects.create_user(
            username='employee1',
            email='employee1@test.com',
            password='StrongPass123',
            role='Employee',
            full_name='Employee One',
        )
        # Buat employee lain untuk test akses lintas user
        self.other_employee = User.objects.create_user(
            username='employee2',
            email='employee2@test.com',
            password='StrongPass123',
            role='Employee',
            full_name='Employee Two',
        )
        # Buat manager sebagai atasan dari employee
        self.manager = User.objects.create_user(
            username='manager1',
            email='manager1@test.com',
            password='StrongPass123',
            role='Manager',
            full_name='Manager One',
        )
        # Buat user HR untuk test approval dan delete
        self.hr = User.objects.create_user(
            username='hr1',
            email='hr1@test.com',
            password='StrongPass123',
            role='HR',
            full_name='HR One',
        )
        # Hubungkan employee utama ke manager
        self.employee.manager = self.manager
        self.employee.save(update_fields=['manager'])
        # Hubungkan employee lain ke manager yang sama
        self.other_employee.manager = self.manager
        self.other_employee.save(update_fields=['manager'])

        # Buat request cuti pending sebagai data dasar test review/delete
        self.leave_pending = LeaveRequest.objects.create(
            employee=self.employee,
            start_date=date(2026, 5, 10),
            end_date=date(2026, 5, 12),
            reason='Sakit',
        )
        # Buat request cuti approved untuk memastikan status final tidak bisa diubah atau dihapus
        self.leave_approved = LeaveRequest.objects.create(
            employee=self.employee,
            start_date=date(2026, 5, 20),
            end_date=date(2026, 5, 22),
            reason='Approved leave',
            status='Approved',
            reviewed_by=self.hr,
            reviewed_at=timezone.now(),
        )

    # TC-BA-04: akses halaman cuti tanpa login harus diarahkan ke login
    def test_ba_04_protected_page_redirects_anonymous_user(self):
        # Coba buka halaman tanpa autentikasi
        response = self.client.get(reverse('pengajuan_cuti'))
        # Harus redirect
        self.assertEqual(response.status_code, 302)
        # Tujuan redirect harus ke halaman login
        self.assertIn(reverse('login'), response.url)

    # TC-CSRF-01: form harus memiliki token CSRF
    def test_csrf_01_page_contains_csrf_token(self):
        # Login dulu supaya bisa membuka halaman aplikasi
        self.client.force_login(self.employee)
        # Ambil halaman pengajuan cuti
        response = self.client.get(reverse('pengajuan_cuti'))
        # Pastikan token CSRF ada di halaman
        self.assertContains(response, 'csrfmiddlewaretoken')

    # TC-CI-01: script injection di reason harus di-escape
    def test_ci_01_xss_script_tag_injection_in_reason(self):
        # Login sebagai employee
        self.client.force_login(self.employee)
        # Kirim payload script tag
        response = self.client.post(
            reverse('pengajuan_cuti'),
            {
                'action': 'submit_leave',
                'start_date': '2026-05-25',
                'end_date': '2026-05-26',
                'reason': "<script>alert('XSS')</script>",
            },
            follow=True,
        )
        # Response harus sukses karena submit valid
        self.assertEqual(response.status_code, 200)
        # Data harus tetap tersimpan di database
        created = LeaveRequest.objects.get(employee=self.employee, start_date=date(2026, 5, 25))
        # Simpanan reason masih mentah di database
        self.assertEqual(created.reason, "<script>alert('XSS')</script>")
        # Tampilan harus meng-escape tag script
        self.assertContains(response, '&lt;script&gt;', html=False)
        # Tag asli tidak boleh muncul mentah di output
        self.assertNotContains(response, "<script>alert('XSS')</script>")

    # TC-CI-02: HTML injection di reason harus di-escape
    def test_ci_02_html_injection_in_reason(self):
        # Login sebagai employee
        self.client.force_login(self.employee)
        # Kirim payload HTML campuran
        response = self.client.post(
            reverse('pengajuan_cuti'),
            {
                'action': 'submit_leave',
                'start_date': '2026-05-25',
                'end_date': '2026-05-26',
                'reason': "<h1>Hacked</h1><img src=x onerror=alert(1)>",
            },
            follow=True,
        )
        # Response harus sukses
        self.assertEqual(response.status_code, 200)
        # Tag heading harus di-escape
        self.assertContains(response, '&lt;h1&gt;', html=False)
        # Tag img juga harus di-escape
        self.assertContains(response, '&lt;img', html=False)
        # HTML asli tidak boleh muncul mentah
        self.assertNotContains(response, "<h1>Hacked</h1>")

    # TC-BA-05: pesan error harus aman dan konsisten
    def test_ba_05_uninformative_error_messages_on_invalid_dates(self):
        # Login sebagai employee
        self.client.force_login(self.employee)
        # Kirim rentang tanggal yang salah
        response = self.client.post(
            reverse('pengajuan_cuti'),
            {
                'action': 'submit_leave',
                'start_date': '2026-05-30',
                'end_date': '2026-05-29',
                'reason': 'Family event',
            },
            follow=True,
        )
        # Pesan error harus sesuai aturan aplikasi
        self.assertContains(response, 'Tanggal mulai tidak boleh lebih besar dari tanggal selesai.')
        # Data invalid tidak boleh masuk database
        self.assertEqual(LeaveRequest.objects.filter(employee=self.employee, reason='Family event').count(), 0)

    # TC-CSRF-02: token CSRF invalid harus ditolak
    def test_csrf_02_request_with_invalid_csrf_token_rejected(self):
        # Gunakan client dengan validasi CSRF aktif
        client = Client(enforce_csrf_checks=True)
        # Login user employee
        client.force_login(self.employee)
        # Kirim token CSRF palsu
        response = client.post(
            reverse('pengajuan_cuti'),
            {
                'action': 'submit_leave',
                'start_date': '2026-05-25',
                'end_date': '2026-05-26',
                'reason': 'CSRF check',
                'csrfmiddlewaretoken': 'invalid_token',
            },
        )
        # Harus ditolak dengan 403
        self.assertEqual(response.status_code, 403)
        # Tidak boleh ada data yang tersimpan
        self.assertEqual(LeaveRequest.objects.filter(reason='CSRF check').count(), 0)

    # Test token CSRF valid harus diterima dan mengizinkan aksi delete
    def test_valid_token_allows_delete_leave_request(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.employee)
        csrf_response = client.get(reverse('pengajuan_cuti'))
        csrf_token = csrf_response.cookies['csrftoken'].value
        response = client.post(
            reverse('delete_leave', args=[self.leave_pending.id]),
            {
                'csrfmiddlewaretoken': csrf_token,
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(LeaveRequest.objects.filter(id=self.leave_pending.id).exists())

    # Test alur submit leave yang valid dan sanitasi input
    def test_submit_leave_creates_request_and_sanitizes_reason(self):
        # Login sebagai employee
        self.client.force_login(self.employee)
        # Kirim reason dengan null byte dan spasi berlebih
        response = self.client.post(
            reverse('pengajuan_cuti'),
            {
                'action': 'submit_leave',
                'start_date': '2026-05-25',
                'end_date': '2026-05-26',
                'reason': '  <img src=x onerror=alert(1)>\x00  ',
            },
            follow=True,
        )
        # Submit harus berhasil
        self.assertEqual(response.status_code, 200)
        # Request baru harus tercipta
        self.assertEqual(LeaveRequest.objects.filter(employee=self.employee, start_date=date(2026, 5, 25)).count(), 1)
        # Ambil data yang baru dibuat
        created = LeaveRequest.objects.get(employee=self.employee, start_date=date(2026, 5, 25))
        # Null byte dihapus dan whitespace dipangkas
        self.assertEqual(created.reason, '<img src=x onerror=alert(1)>')
        # Output tetap harus di-escape saat dirender
        self.assertContains(response, '&lt;img src=x onerror=alert(1)&gt;', html=False)
        # Tag asli tidak boleh muncul mentah
        self.assertNotContains(response, '<img src=x onerror=alert(1)>')

    # Test validasi field kosong saat submit
    def test_submit_leave_rejects_empty_fields(self):
        # Login sebagai employee
        self.client.force_login(self.employee)
        # Submit tanpa isi field wajib
        response = self.client.post(
            reverse('pengajuan_cuti'),
            {
                'action': 'submit_leave',
                'start_date': '',
                'end_date': '',
                'reason': '',
            },
            follow=True,
        )
        # Pesan error harus muncul
        self.assertContains(response, 'Tanggal cuti dan alasan wajib diisi.')
        # Tidak boleh ada data yang tersimpan
        self.assertEqual(LeaveRequest.objects.filter(employee=self.employee, reason='').count(), 0)

    # Test validasi tanggal mulai lebih besar dari tanggal selesai
    def test_submit_leave_rejects_invalid_date_range(self):
        # Login sebagai employee
        self.client.force_login(self.employee)
        # Kirim rentang tanggal yang tidak valid
        response = self.client.post(
            reverse('pengajuan_cuti'),
            {
                'action': 'submit_leave',
                'start_date': '2026-05-30',
                'end_date': '2026-05-29',
                'reason': 'Family event',
            },
            follow=True,
        )
        # Pesan error harus sesuai
        self.assertContains(response, 'Tanggal mulai tidak boleh lebih besar dari tanggal selesai.')
        # Data tidak boleh tersimpan
        self.assertEqual(LeaveRequest.objects.filter(employee=self.employee, reason='Family event').count(), 0)

    # Test manager dapat approve request bawahan
    def test_manager_can_approve_subordinate_request(self):
        # Login sebagai manager
        self.client.force_login(self.manager)
        # Kirim aksi approve
        response = self.client.post(
            reverse('review_leave', args=[self.leave_pending.id, 'approve']),
            follow=True,
        )
        # Request harus diproses dengan sukses
        self.assertEqual(response.status_code, 200)
        # Refresh data dari database
        self.leave_pending.refresh_from_db()
        # Status harus berubah menjadi Approved
        self.assertEqual(self.leave_pending.status, 'Approved')
        # Reviewer harus manager
        self.assertEqual(self.leave_pending.reviewed_by, self.manager)

    # Test manager dapat reject request bawahan
    def test_manager_can_reject_subordinate_request(self):
        # Login sebagai manager
        self.client.force_login(self.manager)
        # Kirim aksi reject
        response = self.client.post(
            reverse('review_leave', args=[self.leave_pending.id, 'reject']),
            follow=True,
        )
        # Request harus diproses dengan sukses
        self.assertEqual(response.status_code, 200)
        # Refresh data dari database
        self.leave_pending.refresh_from_db()
        # Status harus berubah menjadi Rejected
        self.assertEqual(self.leave_pending.status, 'Rejected')
        # Reviewer harus manager
        self.assertEqual(self.leave_pending.reviewed_by, self.manager)

    # Test HR dapat approve request siapa saja
    def test_hr_can_approve_any_request(self):
        # Buat request milik employee lain
        leave = LeaveRequest.objects.create(
            employee=self.other_employee,
            start_date=date(2026, 6, 1),
            end_date=date(2026, 6, 3),
            reason='Other employee leave',
        )
        # Login sebagai HR
        self.client.force_login(self.hr)
        # Kirim aksi approve
        response = self.client.post(
            reverse('review_leave', args=[leave.id, 'approve']),
            follow=True,
        )
        # Request harus diproses dengan sukses
        self.assertEqual(response.status_code, 200)
        # Refresh data dari database
        leave.refresh_from_db()
        # Status harus Approved
        self.assertEqual(leave.status, 'Approved')
        # Reviewer harus HR
        self.assertEqual(leave.reviewed_by, self.hr)

    # Test employee biasa tidak boleh melakukan review
    def test_employee_cannot_review_request(self):
        # Login sebagai employee lain
        self.client.force_login(self.other_employee)
        # Coba approve request
        response = self.client.post(
            reverse('review_leave', args=[self.leave_pending.id, 'approve']),
            follow=True,
        )
        # Harus ditolak
        self.assertContains(response, 'Anda tidak berhak')
        # Status tidak boleh berubah
        self.leave_pending.refresh_from_db()
        self.assertEqual(self.leave_pending.status, 'Pending')

    # Test manager tidak boleh review team lain
    def test_manager_cannot_review_other_team_request(self):
        # Buat manager lain
        other_manager = User.objects.create_user(
            username='manager2',
            email='manager2@test.com',
            password='StrongPass123',
            role='Manager',
            full_name='Manager Two',
        )
        # Login sebagai manager lain
        self.client.force_login(other_manager)
        # Coba approve request yang bukan timnya
        response = self.client.post(
            reverse('review_leave', args=[self.leave_pending.id, 'approve']),
            follow=True,
        )
        # Harus ditolak
        self.assertContains(response, 'Anda tidak berhak')
        # Status tetap pending
        self.leave_pending.refresh_from_db()
        self.assertEqual(self.leave_pending.status, 'Pending')

    # Test request yang sudah direview tidak bisa direview lagi
    def test_cannot_review_already_reviewed_request(self):
        # Set status request menjadi sudah diproses
        self.leave_pending.status = 'Approved'
        # Simpan reviewer
        self.leave_pending.reviewed_by = self.hr
        # Simpan waktu review
        self.leave_pending.reviewed_at = timezone.now()
        # Commit perubahan
        self.leave_pending.save()

        # Login sebagai HR
        self.client.force_login(self.hr)
        # Coba reject request yang sudah diproses
        response = self.client.post(
            reverse('review_leave', args=[self.leave_pending.id, 'reject']),
            follow=True,
        )
        # Harus muncul pesan bahwa request sudah diproses
        self.assertContains(response, 'Pengajuan ini sudah diproses sebelumnya.')
        # Status tidak boleh berubah
        self.leave_pending.refresh_from_db()
        self.assertEqual(self.leave_pending.status, 'Approved')

    # Test owner bisa hapus request pending
    def test_owner_can_delete_pending_request(self):
        # Login sebagai pemilik request
        self.client.force_login(self.employee)
        # Kirim request delete
        response = self.client.post(
            reverse('delete_leave', args=[self.leave_pending.id]),
            follow=True,
        )
        # Delete harus berhasil
        self.assertEqual(response.status_code, 200)
        # Pesan sukses harus muncul
        self.assertContains(response, 'Pengajuan cuti berhasil dihapus.')
        # Data harus hilang dari database
        self.assertEqual(LeaveRequest.objects.filter(id=self.leave_pending.id).count(), 0)

    # Test HR juga boleh hapus request pending
    def test_hr_can_delete_pending_request(self):
        # Login sebagai HR
        self.client.force_login(self.hr)
        # Kirim request delete
        response = self.client.post(
            reverse('delete_leave', args=[self.leave_pending.id]),
            follow=True,
        )
        # Delete harus berhasil
        self.assertEqual(response.status_code, 200)
        # Pesan sukses harus muncul
        self.assertContains(response, 'Pengajuan cuti berhasil dihapus.')
        # Data harus hilang dari database
        self.assertEqual(LeaveRequest.objects.filter(id=self.leave_pending.id).count(), 0)

    # Test employee lain tidak boleh hapus request orang lain
    def test_non_owner_employee_cannot_delete_request(self):
        # Login sebagai employee lain
        self.client.force_login(self.other_employee)
        # Coba hapus request yang bukan miliknya
        response = self.client.post(
            reverse('delete_leave', args=[self.leave_pending.id]),
            follow=True,
        )
        # Harus ditolak
        self.assertContains(response, 'Anda tidak berhak menghapus pengajuan ini.')
        # Data harus tetap ada
        self.assertEqual(LeaveRequest.objects.filter(id=self.leave_pending.id).count(), 1)

    # Test request Approved tidak bisa dihapus
    def test_cannot_delete_approved_request(self):
        # Login sebagai employee pemilik request
        self.client.force_login(self.employee)
        # Coba hapus request yang sudah Approved
        response = self.client.post(
            reverse('delete_leave', args=[self.leave_approved.id]),
            follow=True,
        )
        # Harus muncul pesan bahwa hanya Pending yang boleh dihapus
        self.assertContains(response, 'Hanya pengajuan dengan status Pending yang bisa dihapus.')
        # Data tetap ada
        self.assertEqual(LeaveRequest.objects.filter(id=self.leave_approved.id).count(), 1)

    # Test request Rejected tidak bisa dihapus
    def test_cannot_delete_rejected_request(self):
        # Buat request berstatus Rejected
        leave_rejected = LeaveRequest.objects.create(
            employee=self.employee,
            start_date=date(2026, 6, 5),
            end_date=date(2026, 6, 6),
            reason='Rejected leave',
            status='Rejected',
            reviewed_by=self.hr,
            reviewed_at=timezone.now(),
        )
        # Login sebagai employee pemilik
        self.client.force_login(self.employee)
        # Coba hapus request rejected
        response = self.client.post(
            reverse('delete_leave', args=[leave_rejected.id]),
            follow=True,
        )
        # Harus ditolak
        self.assertContains(response, 'Hanya pengajuan dengan status Pending yang bisa dihapus.')
        # Data tetap ada
        self.assertEqual(LeaveRequest.objects.filter(id=leave_rejected.id).count(), 1)

    # Test GET ke endpoint delete tidak mengubah data
    def test_delete_request_method_not_post_rejected(self):
        # Login sebagai employee
        self.client.force_login(self.employee)
        # Kirim GET ke endpoint delete
        response = self.client.get(
            reverse('delete_leave', args=[self.leave_pending.id]),
            follow=True,
        )
        # GET boleh menghasilkan response normal, tapi tidak boleh menghapus data
        self.assertIn(response.status_code, [200, 302, 404])
        # Pastikan data masih ada
        self.assertEqual(LeaveRequest.objects.filter(id=self.leave_pending.id).count(), 1)

    # Test GET ke endpoint review tidak mengubah status
    def test_review_request_method_not_post_rejected(self):
        # Login sebagai manager
        self.client.force_login(self.manager)
        # Kirim GET ke endpoint review
        response = self.client.get(
            reverse('review_leave', args=[self.leave_pending.id, 'approve']),
            follow=True,
        )
        # GET boleh menghasilkan response normal, tapi tidak boleh mengubah status
        self.assertIn(response.status_code, [200, 302, 404])
        # Status harus tetap pending
        self.leave_pending.refresh_from_db()
        self.assertEqual(self.leave_pending.status, 'Pending')

    # Test action review yang tidak valid harus ditolak
    def test_invalid_review_action_rejected(self):
        # Login sebagai HR
        self.client.force_login(self.hr)
        # Kirim action yang tidak dikenal
        response = self.client.post(
            reverse('review_leave', args=[self.leave_pending.id, 'invalid_action']),
            follow=True,
        )
        # Harus muncul pesan error
        self.assertContains(response, 'Aksi tidak valid.')
        # Status tidak boleh berubah
        self.leave_pending.refresh_from_db()
        self.assertEqual(self.leave_pending.status, 'Pending')

    # Test employee hanya melihat request miliknya
    def test_employee_can_see_own_requests(self):
        # Login sebagai employee
        self.client.force_login(self.employee)
        # Buka halaman pengajuan cuti
        response = self.client.get(reverse('pengajuan_cuti'))
        # Halaman harus sukses
        self.assertEqual(response.status_code, 200)
        # Data request milik sendiri harus terlihat
        self.assertContains(response, 'Sakit')

    # Test manager melihat section team
    def test_manager_can_see_team_requests(self):
        # Login sebagai manager
        self.client.force_login(self.manager)
        # Buka halaman pengajuan cuti
        response = self.client.get(reverse('pengajuan_cuti'))
        # Halaman harus sukses
        self.assertEqual(response.status_code, 200)
        # Section team harus ada
        self.assertContains(response, 'Riwayat Tim')

    # Test HR melihat semua request
    def test_hr_can_see_all_requests(self):
        # Login sebagai HR
        self.client.force_login(self.hr)
        # Buka halaman pengajuan cuti
        response = self.client.get(reverse('pengajuan_cuti'))
        # Halaman harus sukses
        self.assertEqual(response.status_code, 200)
        # Section semua request harus ada
        self.assertContains(response, 'Riwayat Semua')

    # Test sanitasi null bytes pada reason
    def test_reason_sanitization_with_null_bytes(self):
        # Login sebagai employee
        self.client.force_login(self.employee)
        # Kirim reason yang mengandung null byte
        response = self.client.post(
            reverse('pengajuan_cuti'),
            {
                'action': 'submit_leave',
                'start_date': '2026-05-27',
                'end_date': '2026-05-28',
                'reason': 'Test\x00Reason\x00',
            },
            follow=True,
        )
        # Ambil request yang baru dibuat
        created = LeaveRequest.objects.get(employee=self.employee, start_date=date(2026, 5, 27))
        # Null byte harus dibuang
        self.assertEqual(created.reason, 'TestReason')

    # Test whitespace pada reason harus dipangkas
    def test_whitespace_trimmed_from_reason(self):
        # Login sebagai employee
        self.client.force_login(self.employee)
        # Kirim reason dengan spasi di depan dan belakang
        response = self.client.post(
            reverse('pengajuan_cuti'),
            {
                'action': 'submit_leave',
                'start_date': '2026-05-27',
                'end_date': '2026-05-28',
                'reason': '   Test Reason   ',
            },
            follow=True,
        )
        # Ambil request yang baru dibuat
        created = LeaveRequest.objects.get(employee=self.employee, start_date=date(2026, 5, 27))
        # Spasi harus dipangkas
        self.assertEqual(created.reason, 'Test Reason')
