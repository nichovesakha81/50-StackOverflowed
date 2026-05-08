from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods
from django.http import HttpResponseForbidden

from .forms import ClockInForm, ClockOutForm, AttendanceFilterForm
from .models import Attendance


def get_client_ip(request):
    """Ambil IP address klien dari request (untuk audit trail)."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0].strip()
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


# ──────────────────────────────────────────────
# EMPLOYEE: Clock In
# ──────────────────────────────────────────────

@login_required
@csrf_protect          # Verifikasi CSRF token di sisi server
@require_http_methods(["GET", "POST"])
def clock_in(request):
    """
    View Clock In karyawan.

    Security:
    - [3a, 3b] @csrf_protect memastikan CSRF token diverifikasi server-side
    - [Input Validation] Timestamp clock_in di-set server menggunakan
      timezone.now(), TIDAK dari data form/klien
    - [1a, 1b] Notes disanitasi di form dan model
    - [4a] Semua DB operation menggunakan Django ORM
    - [Least Privilege] Hanya role Employee yang bisa clock in untuk diri sendiri
    """
    today = timezone.localdate()

    # Cek apakah sudah clock in hari ini
    # ORM query (tidak ada raw SQL)
    existing = Attendance.objects.filter(
        employee=request.user,
        date=today,
    ).first()

    if existing and existing.clock_in:
        messages.warning(request, "Anda sudah melakukan clock in hari ini.")
        return redirect('absensi:my_attendance')

    if request.method == 'POST':
        form = ClockInForm(request.POST)
        if form.is_valid():
            # Timestamp di-set OLEH SERVER — tidak percaya klien
            server_now = timezone.now()

            # Simpan via ORM
            attendance = Attendance(
                employee=request.user,
                date=today,
                clock_in=server_now,           # ← server-side timestamp
                notes=form.cleaned_data.get('notes', ''),
                ip_address=get_client_ip(request),
            )
            attendance.save()  # sanitasi notes terjadi di model.save()

            messages.success(
                request,
                f"Clock in berhasil pada {server_now.strftime('%H:%M:%S')}."
            )
            return redirect('absensi:my_attendance')
    else:
        form = ClockInForm()

    return render(request, 'absensi/clock_in.html', {
        'form': form,
        'today': today,
        'server_time': timezone.now(),
    })


# ──────────────────────────────────────────────
# EMPLOYEE: Clock Out
# ──────────────────────────────────────────────

@login_required
@csrf_protect          # [3b]
@require_http_methods(["GET", "POST"])
def clock_out(request):
    """
    View Clock Out karyawan.

    Security sama seperti clock_in.
    Tambahan: pastikan karyawan sudah clock in & belum clock out.
    """
    today = timezone.localdate()

    # ORM (cari record absensi hari ini milik user yg login)
    attendance = get_object_or_404(
        Attendance,
        employee=request.user,
        date=today,
    )

    if not attendance.clock_in:
        messages.error(request, "Anda belum melakukan clock in hari ini.")
        return redirect('absensi:clock_in')

    if attendance.clock_out:
        messages.warning(request, "Anda sudah melakukan clock out hari ini.")
        return redirect('absensi:my_attendance')

    if request.method == 'POST':
        form = ClockOutForm(request.POST)
        if form.is_valid():
            # [Input Validation] Timestamp clock_out di-set OLEH SERVER
            server_now = timezone.now()

            # Validasi logika: clock_out harus setelah clock_in
            if server_now <= attendance.clock_in:
                messages.error(
                    request,
                    "Terjadi kesalahan waktu. Silakan hubungi administrator."
                )
                return redirect('absensi:my_attendance')

            # Append notes jika ada
            extra_notes = form.cleaned_data.get('notes', '')
            if extra_notes:
                separator = ' | Keluar: ' if attendance.notes else 'Keluar: '
                attendance.notes += separator + extra_notes

            attendance.clock_out = server_now  # ← server-side timestamp
            attendance.save()

            duration = attendance.work_duration
            messages.success(
                request,
                f"Clock out berhasil. Durasi kerja: {duration} menit."
            )
            return redirect('absensi:my_attendance')
    else:
        form = ClockOutForm()

    return render(request, 'absensi/clock_out.html', {
        'form': form,
        'attendance': attendance,
        'server_time': timezone.now(),
    })


# ──────────────────────────────────────────────
# EMPLOYEE: Riwayat absensi pribadi
# ──────────────────────────────────────────────

@login_required
@require_http_methods(["GET"])
def my_attendance(request):
    """
    Tampilkan riwayat absensi karyawan yang sedang login.

    [Least Privilege] Filter ketat berdasarkan request.user —
    karyawan tidak bisa melihat data karyawan lain.
    """
    today = timezone.localdate()
    base_attendances = Attendance.objects.filter(employee=request.user)
    
    today_attendance = base_attendances.filter(date=today).first()
    
    attendances = base_attendances.order_by('-date')[:30] 

    return render(request, 'absensi/my_attendance.html', {
        'attendances': attendances,
        'today_attendance': today_attendance,
        'today': today,
    })


# ──────────────────────────────────────────────
# MANAGER / HR: List semua absensi tim
# ──────────────────────────────────────────────

@login_required
@require_http_methods(["GET"])
def attendance_list(request):
    """
    Tampilkan daftar absensi seluruh karyawan (untuk Manager & HR).

    [Least Privilege] Hanya Manager dan HR yang bisa mengakses.
    Manager hanya melihat bawahan langsung; HR melihat semua.
    """
    user = request.user
    allowed_roles = ('Manager', 'HR', 'Admin')

    if not hasattr(user, 'role') or user.role not in allowed_roles:
        raise PermissionDenied

    # ORM: tidak ada raw SQL
    if user.role == 'Manager':
    # Tarik semua data dulu, lalu saring aman di memori Python
        all_qs = Attendance.objects.select_related('employee').all()
        allowed_ids = [
            att.id for att in all_qs 
            if getattr(att.employee, 'manager', None) == user
        ]
        base_qs = Attendance.objects.filter(id__in=allowed_ids)
    else:
        # HR & Admin lihat semua
        base_qs = Attendance.objects.all()

    form = AttendanceFilterForm(request.GET or None)
    if form.is_valid():
        date_from = form.cleaned_data.get('date_from')
        date_to = form.cleaned_data.get('date_to')
        status = form.cleaned_data.get('status')

        if date_from:
            base_qs = base_qs.filter(date__gte=date_from)
        if date_to:
            base_qs = base_qs.filter(date__lte=date_to)
        if status:
            base_qs = base_qs.filter(status=status)

    attendances = base_qs.select_related('employee').order_by('-date')

    return render(request, 'absensi/attendance_list.html', {
        'attendances': attendances,
        'form': form,
    })


# ──────────────────────────────────────────────
# MANAGER / HR: Detail absensi satu karyawan
# ──────────────────────────────────────────────

@login_required
@require_http_methods(["GET"])
def attendance_detail(request, pk):
    """
    Detail absensi satu record (untuk Manager & HR).

    [Least Privilege] Manager hanya bisa lihat bawahan langsung.
    """
    user = request.user
    allowed_roles = ('Manager', 'HR', 'Admin')

    if not hasattr(user, 'role') or user.role not in allowed_roles:
        raise PermissionDenied

    # ORM
    attendance = get_object_or_404(Attendance, pk=pk)

    # Manager tidak boleh lihat karyawan di luar timnya
    if user.role == 'Manager' and getattr(attendance.employee, 'manager', None) != user:
        return HttpResponseForbidden(
            "Anda tidak memiliki izin untuk melihat data ini."
        )

    return render(request, 'absensi/attendance_detail.html', {
        'attendance': attendance,
    })