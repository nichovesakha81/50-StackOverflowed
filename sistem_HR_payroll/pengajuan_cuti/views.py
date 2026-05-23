from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.html import escape
from datetime import date
from .models import LeaveRequest

# Fungsi membersihkan input reason (alasan cuti) dari karakter berbahaya
# Menghapus null bytes (\x00) yang bisa digunakan untuk bypass validasi
# Menghapus whitespace di awal dan akhir dengan strip()
def _sanitize_reason(reason: str) -> str:
	return reason.replace('\x00', '').strip()

# Fungsi mengubah string ISO format (YYYY-MM-DD) menjadi date object
# Menangkap exception jika format tidak valid (TypeError, ValueError)
def _parse_iso_date(value: str):
	# date object jika valid, None jika invalid
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        return None

# Fungsi mengecek apakah user memiliki role HR
def _is_hr(user):
	# Menggunakan getattr dengan default None untuk safety
	return getattr(user, 'role', None) == 'HR'

# Fungsi mengecek apakah user memiliki role Manager
def _is_manager(user):
	# Menggunakan getattr dengan default None untuk safety
	return getattr(user, 'role', None) == 'Manager'

# Fungsi membuat base QuerySet untuk LeaveRequest dengan optimization
# Menggunakan select_related() untuk optimize database queries
# Pre-fetch 'employee' (FK ke User) dan 'reviewed_by' (FK ke User reviewer)
def _base_leave_queryset():
	return LeaveRequest.objects.select_related('employee', 'reviewed_by')

# Fungsi utama untuk halaman pengajuan cuti
# Handles:
# - GET request: display halaman dengan leave requests sesuai role user
# - POST request: create new leave request dengan validasi input
@login_required(login_url='login')
def leave_request_page(request):
	# SECTION 1: HANDLE POST REQUEST (SUBMIT NEW LEAVE) 
	# Cek apakah method adalah POST dan action adalah 'submit_leave'
	if request.method == 'POST' and request.POST.get('action') == 'submit_leave':
		# Ambil dan bersihkan input tanggal awal akhir
		start_date_raw = request.POST.get('start_date', '').strip()
		end_date_raw = request.POST.get('end_date', '').strip()
		# Ambil reason dan jalankan sanitasi untuk hilangkan null bytes & whitespace
		reason = _sanitize_reason(request.POST.get('reason', ''))

		# Parse tanggal dari format string ISO (YYYY-MM-DD) menjadi date object
		start_date = _parse_iso_date(start_date_raw)
		# Parse tanggal akhir
		end_date = _parse_iso_date(end_date_raw)

		# Cek apakah semua field wajib terisi (start_date, end_date, reason)
		if not start_date or not end_date or not reason:
			# Tampilkan error message jika ada field yang kosong
			messages.error(request, 'Tanggal cuti dan alasan wajib diisi.')
		# Cek apakah tanggal awal lebih besar dari tanggal akhir (invalid range)
		elif start_date > end_date:
			# Tampilkan error message jika rentang tanggal tidak valid
			messages.error(request, 'Tanggal mulai tidak boleh lebih besar dari tanggal selesai.')
		# Jika semua validasi lolos, simpan leave request ke database
		else:
			LeaveRequest.objects.create(
				employee=request.user,  # Simpan user yang submit sebagai employee
				start_date=start_date,  # Simpan tanggal awal cuti
				end_date=end_date,      # Simpan tanggal akhir cuti
				reason=reason,          # Simpan reason yang sudah disanitasi
			)
			# Tampilkan success message
			messages.success(request, 'Pengajuan cuti berhasil dikirim.')
			# Redirect ke halaman yang sama untuk refresh data
			return redirect('pengajuan_cuti')

	# Ambil semua leave requests milik user yang sedang login 
	personal_requests = list(_base_leave_queryset().filter(employee=request.user))
	
	# Ambil leave requests dari employees yang managed oleh manager ini
	# Jika user BUKAN manager, empty list
	team_requests = list(_base_leave_queryset().filter(employee__manager=request.user)) if _is_manager(request.user) else []
	
	# Ambil SEMUA leave requests dari database
	# Hanya HR dan Admin yang bisa lihat semua requests, yang lain empty list
	all_requests = list(_base_leave_queryset().all()) if getattr(request.user, 'role', None) in ('HR', 'Admin') else []
	
	# Menentukan pending_requests yang bisa di-review
	if getattr(request.user, 'role', None) == 'HR':
		# HR bisa lihat semua pending requests
		pending_requests = list(_base_leave_queryset().filter(status='Pending'))
	elif _is_manager(request.user):
		# Manager hanya lihat pending requests dari team (employees yang mereka manage)
		pending_requests = list(_base_leave_queryset().filter(status='Pending', employee__manager=request.user))
	else:
		# Employee, Finance, Admin yang bukan HR tidak bisa review, empty list
		pending_requests = []

	# Fungsi untuk attach escaped reason ke setiap leave request
	# Untuk XSS prevention - jika user submit <script>alert('xss')</script>, maka di template akan ditampilkan as &lt;script&gt; (safe, tidak executed)
	def _attach_safe_reason(items):
		# Untuk setiap item dalam list leave requests
		for item in items:
			# Escape HTML tags dalam reason
			item.safe_reason = escape(item.reason)
		# Return list yang sudah safe
		return items

	# Escape reason untuk setiap queryset yang akan di-render di template
	personal_requests = _attach_safe_reason(personal_requests)
	team_requests = _attach_safe_reason(team_requests)
	all_requests = _attach_safe_reason(all_requests)
	pending_requests = _attach_safe_reason(pending_requests)

	# Siapkan context dictionary yang akan dikirim ke template
	context = {
		'personal_requests': personal_requests,  # Requests milik user
		'team_requests': team_requests,          # Requests dari team user
		'all_requests': all_requests,            # Semua requests (HR/Admin only)		
		'pending_requests': pending_requests,    # Pending requests yang bisa di-review
		'can_review': getattr(request.user, 'role', None) in ('HR', 'Manager'),  # Flag untuk show review button
		'is_manager': _is_manager(request.user),  # Flag untuk show manager-specific sections
		'is_hr': getattr(request.user, 'role', None) == 'HR',  # Flag untuk show HR-specific sections
		'is_admin': getattr(request.user, 'role', None) == 'Admin',  # Flag untuk show admin sections
		'is_finance': getattr(request.user, 'role', None) == 'Finance',  # Flag untuk show finance sections
	}
	# Render template dengan context yang sudah disiapkan
	return render(request, 'pengajuan_cuti.html', context)


# Fungsi untuk approve atau reject leave request oleh manager/HR
@login_required(login_url='login')
def update_leave_status(request, leave_id, action):
	# Cek apakah method adalah POST (hanya POST yang boleh ubah data)
	if request.method != 'POST':
		# Tampilkan error message jika bukan POST
		messages.error(request, 'Metode tidak diizinkan.')
		# Redirect kembali ke halaman pengajuan cuti
		return redirect('pengajuan_cuti')

	# Ambil LeaveRequest dari database berdasarkan ID
	# get_object_or_404 akan return 404 jika ID tidak ditemukan
	leave_request = get_object_or_404(LeaveRequest, id=leave_id)

	# Cek apakah user memiliki permission untuk review request ini
	# Permission diberikn jika User adalah HR (bisa review siapa saja) atau User adalah Manager dan employee tersebut di-manage oleh user ini
	if not (_is_hr(request.user) or (_is_manager(request.user) and leave_request.employee.manager == request.user)):
		# Jika tidak punya permission, tampilkan error
		messages.error(request, 'Anda tidak berhak mereview pengajuan ini.')
		# Redirect kembali
		return redirect('pengajuan_cuti')

	# Map action string ke status value yang akan disimpan di database
	action_map = {
		'approve': 'Approved',  # Action 'approve' menjadi status 'Approved'
		'reject': 'Rejected',   # Action 'reject' menjadi status 'Rejected'
	}
	# Ambil new status dari action_map, jika action tidak ada return None
	new_status = action_map.get(action)

	# Cek apakah action valid
	if not new_status:
		# Error jika action tidak dikenali
		messages.error(request, 'Aksi tidak valid.')
		# Redirect kembali
		return redirect('pengajuan_cuti')

	# Hanya Pending requests yang boleh di-review
	# Approved atau Rejected requests sudah final dan tidak boleh diubah
	if leave_request.status != 'Pending':
		# Error jika request sudah diproses sebelumnya
		messages.error(request, 'Pengajuan ini sudah diproses sebelumnya.')
		# Redirect kembali
		return redirect('pengajuan_cuti')

	# Set status baru
	leave_request.status = new_status
	# Set reviewer (user yang melakukan review)
	leave_request.reviewed_by = request.user
	# Set timestamp reviewed_at ke waktu sekarang
	leave_request.reviewed_at = timezone.now()
	# Simpan perubahan ke database
	# update_fields untuk specify hanya field-field yang berubah (database optimization)
	leave_request.save(update_fields=['status', 'reviewed_by', 'reviewed_at', 'updated_at'])

	# Tampilkan success message dengan status yang baru
	messages.success(request, f'Status cuti berhasil diubah menjadi {new_status}.')
	# Redirect ke halaman pengajuan cuti untuk refresh
	return redirect('pengajuan_cuti')

# Fungsi untuk menghapus leave request dari database
# Hanya owner (employee yang submit) atau HR yang bisa delete
# Hanya Pending requests yang bisa dihapus (Approved/Rejected adalah final)
@login_required(login_url='login')
def delete_leave_request(request, leave_id):
	# Cek apakah method adalah POST (hanya POST yang boleh hapus data)
	if request.method != 'POST':
		# Tampilkan error message
		messages.error(request, 'Metode tidak diizinkan.')
		# Redirect kembali
		return redirect('pengajuan_cuti')

	# Ambil LeaveRequest dari database berdasarkan ID
	# get_object_or_404 akan return 404 jika tidak ditemukan
	leave_request = get_object_or_404(LeaveRequest, id=leave_id)
	
	# Hanya Pending requests yang boleh dihapus
	# Approved dan Rejected adalah final, tidak boleh dihapus
	if leave_request.status != 'Pending':
		# Error jika buka	n Pending
		messages.error(request, 'Hanya pengajuan dengan status Pending yang bisa dihapus.')
		# Redirect kembali
		return redirect('pengajuan_cuti')

	# Hanya owner yang bisa delete
	# user dengan role HR yang bisa delete siapa saja
	allowed = (request.user == leave_request.employee) or _is_hr(request.user)
	# Jika user tidak punya permission
	if not allowed:
		# Error message
		messages.error(request, 'Anda tidak berhak menghapus pengajuan ini.')
		# Redirect kembali
		return redirect('pengajuan_cuti')

	# Hapus leave request dari database
	leave_request.delete()
	
	# Tampilkan success message
	messages.success(request, 'Pengajuan cuti berhasil dihapus.')
	# Redirect ke halaman pengajuan cuti untuk refresh
	return redirect('pengajuan_cuti')