from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.core.cache import cache
from .models import User, Payroll, AuditLog
from django.db.models import Q
from django.core.exceptions import PermissionDenied
from django.utils.html import escape
import hashlib

def login_user(request):
    # kalau user sudah login, lgsg ke profil
    if request.user.is_authenticated:
        return redirect('profil')
    # jika login form dikirim
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        # jika input kosong
        if not username or not password:
            messages.error(request, "Username dan password wajib diisi.")
            return render(request, 'login.html')
        # rate limit berdasarkan IP
        cache_key = f'login_attempts_{request.META.get("REMOTE_ADDR")}'
        attempts  = cache.get(cache_key, 0)
        # maksimal coba 5 kali, lalu kena timeout 5 menit
        if attempts >= 5:
            messages.error(request, "Terlalu banyak percobaan gagal. Silakan coba lagi dalam 5 menit.")
            return render(request, 'login.html')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            cache.delete(cache_key)
            return redirect('profil')
        else:
            attempts += 1
            cache.set(cache_key, attempts, timeout=300)
            messages.error(request, f"Username atau password salah. (Percobaan gagal: {attempts}/5)")
    return render(request, 'login.html')

# untuk membuka profil harus login
@login_required(login_url='login')
def profile_user(request):
    user = request.user
    # jika user submit form (ganti password)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'change_password':
            old_password = request.POST.get('old_password', '')
            new_password = request.POST.get('new_password', '')
            confirm_password = request.POST.get('confirm_password', '')
            if not user.check_password(old_password):
                messages.error(request, "Password lama salah.")
            elif new_password != confirm_password:
                messages.error(request, "Konfirmasi password baru tidak cocok.")
            elif len(new_password) < 8:
                messages.error(request, "Password baru minimal terdiri dari 8 karakter.")
            else:
                user.set_password(new_password) # biar di hash
                user.save()
                update_session_auth_hash(request, user) # biar sesi ga mati
                messages.success(request, "Password berhasil diubah.")
                return redirect('profil')
        else:
            messages.error(request, "Aksi tidak dikenali.")
    return render(request, 'profil.html', {'user': user})

def logout_user(request):
    logout(request)
    messages.success(request, "Anda telah berhasil logout.")
    return redirect('login')

# helper
def is_system_admin(user):
    return user.role == 'Admin'

@login_required(login_url='login')
@user_passes_test(is_system_admin)
def manage_account(request):
    # post (buat akun baru)
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        full_name = request.POST.get('full_name', '').strip()
        role = request.POST.get('role', '').strip()
        address = request.POST.get('address', '').strip()
        salary = request.POST.get('salary', '0').strip()
        manager_id = request.POST.get('manager', '').strip()
        manager = None
        if manager_id:
            try:
                manager = User.objects.get(userId=manager_id)
            except User.DoesNotExist:
                messages.error(request, "Manager tidak ditemukan.")
                return redirect('manage_account')
            
        VALID_ROLES = ['Employee', 'Manager', 'HR', 'Finance', 'Admin']
        if not all([username, email, full_name, role]):
            messages.error(request, "Semua field wajib diisi.")
        elif role not in VALID_ROLES:
            messages.error(request, "Role tidak valid.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username sudah digunakan!")
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email sudah digunakan!")
        else:
            try:
                salary = float(salary or 0)
            except ValueError:
                messages.error(request, "Salary harus berupa angka.")
                return redirect('manage_account')
            user = User.objects.create(username=username,
                                       email=email,
                                       full_name=full_name,
                                       role=role,
                                       address=address,
                                       salary=salary,
                                       manager=manager)
            user.set_password('password123')
            user.save()
            messages.success(request, "User berhasil dibuat.")
            return redirect('manage_account')
    
    # nampilin semua data user berdasarkan query search
    users = User.objects.all()
    managers = User.objects.filter(role='Manager')
    q = request.GET.get('q', '').strip()
    safe_q = escape(q)

    if q:
        users = users.filter(
            Q(full_name__icontains=q) |
            Q(username__icontains=q) |
            Q(email__icontains=q) |
            Q(employee_code__icontains=q) |
            Q(role__icontains=q)
        )

    context = {
        'users': users,
        'managers': managers,
        'q': safe_q,
    }
    return render(request, 'manage_account.html', context)

@login_required
@user_passes_test(is_system_admin)
def edit_user(request):
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        try:
            user = User.objects.get(userId=user_id)
            user.full_name = request.POST.get('full_name')
            user.email = request.POST.get('email')
            try:
                user.salary = float(request.POST.get('salary') or 0)
            except ValueError:
                messages.error(request, "Salary harus berupa angka.")
                return redirect('manage_account')
            user.address = request.POST.get('address')
            manager_id = request.POST.get('manager')
            
            old_role = user.role
            new_role = request.POST.get('role').strip()

            VALID_ROLES = ['Employee', 'Manager', 'HR', 'Finance', 'Admin']
            if new_role not in VALID_ROLES:
                messages.error(request, "Role tidak valid.")
                return redirect('manage_account')
            if old_role != new_role:
                user.employee_code = None
            user.role = new_role
            if User.objects.exclude(userId=user.userId).filter(email=user.email).exists():
                messages.error(request, "Email sudah digunakan!")
                return redirect('manage_account')
            if manager_id:
                user.manager = User.objects.get(userId=manager_id)
            else:
                user.manager = None
            
            user.save()
            messages.success(request, "User berhasil diupdate")
        except User.DoesNotExist:
            messages.error(request, "User tidak ditemukan")
    return redirect('manage_account')

@login_required
@user_passes_test(is_system_admin)
def delete_user(request):
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        try:
            user = User.objects.get(userId=user_id)
            user.delete()
            messages.success(request, "User berhasil dihapus")
        except User.DoesNotExist:
            messages.error(request, "User tidak ditemukan")
    return redirect('manage_account')

# Helper utk cek role (least privilege)
def is_hr(user):
    return user.role == 'HR'

def is_finance(user):
    return user.role == 'Finance'

# Fitur 1 (Generate Payroll), khusus HR
@login_required(login_url='login')
@user_passes_test(is_hr, login_url='/profil/') # if not HR, tidak bisa (403/Redirect)
def generate_payroll(request):
    if request.method == 'POST':
        employee_id = request.POST.get('employee_id')
        period = request.POST.get('period')
        allowance = float(request.POST.get('allowance', 0))
        deduction = float(request.POST.get('deduction', 0))

        # ORM get_object_or_404, agar aman dari SQLi
        karyawan = get_object_or_404(User, userId=employee_id)
        
        # Kalkulasi di backend (cegah client-side tampering)
        total_gaji = float(karyawan.salary) + allowance - deduction

        payroll = Payroll.objects.create(
            employee=karyawan,
            period=period,
            basicSalary=karyawan.salary,
            allowance=allowance,
            deduction=deduction,
            totalSalary=total_gaji,
            status='Draft',
            generatedBy=request.user
        )

        # Catat di Audit Log
        AuditLog.objects.create(
            user=request.user,
            action=f"Membuat draf gaji untuk {karyawan.full_name} periode {period}"
        )

        messages.success(request, "Draf gaji berhasil digenerate dan menunggu persetujuan Finance.")
        return redirect('generate_payroll') 

    # Tampilkan list karyawan ke HR pakai ORM filter
    karyawan_list = User.objects.filter(role='Employee')
    return render(request, 'generate_payroll.html', {'karyawan_list': karyawan_list})

# Fitur 2 Approve Payroll (Khusus Finance)
@login_required(login_url='login')
@user_passes_test(is_finance, login_url='/profil/')
def approve_payroll(request, payroll_id):
    if request.method == 'POST': 
        # ORM aman dr injection
        payroll = get_object_or_404(Payroll, payrollId=payroll_id)

        # Cek SoD di level controller
        if payroll.generatedBy == request.user:
            messages.error(request, "Pelanggaran SoD: Anda tidak bisa menyetujui draf buatan sendiri!")
            return redirect('list_draft_payroll')

        payroll.status = 'Approved'
        payroll.approvedBy = request.user
        
        # Bikin Digital Signature 
        signature_data = f"{payroll.payrollId}-{payroll.totalSalary}-Approved"
        payroll.signature = hashlib.sha256(signature_data.encode()).hexdigest()
        payroll.save()

        # Catat persetujuan di Log
        AuditLog.objects.create(
            user=request.user,
            action=f"Menyetujui pembayaran gaji untuk {payroll.employee.full_name}"
        )

        messages.success(request, "Gaji berhasil disetujui.")
        return redirect('list_draft_payroll')

# Fitur 3 (View Payslip) untuk cegah IDOR
@login_required(login_url='login')
def view_payslip(request, payroll_id):
    payroll = get_object_or_404(Payroll, payrollId=payroll_id)
    
    # Make sure user yg login adalah pemilik slip gaji (atau HR/Finance)
    if payroll.employee != request.user and request.user.role not in ['HR', 'Finance']:
        raise PermissionDenied("Anda tidak memiliki akses ke slip gaji karyawan lain.")
    
    return render(request, 'payslip.html', {'payroll': payroll})

# List Draft Payroll (utk finance dan HR)
@login_required(login_url='login')
def list_draft_payroll(request):
    # Hny HR dan Finance yang boleh lihat halaman daftar draf ini
    if request.user.role not in ['HR', 'Finance']:
        raise PermissionDenied("Anda tidak memiliki akses ke halaman ini.")
    
    # Ambil semua data payroll yang masih 'Draft'
    payrolls = Payroll.objects.filter(status='Draft').order_by('-period')
    return render(request, 'list_draft_payroll.html', {'payrolls': payrolls})

# Fitur My Payrolls (daftar gaji karyawan)
@login_required(login_url='login')
def my_payrolls(request):
    # Karyawan hny bisa lihat gaji mereka sendiri yang sudah di-approve/dibayar
    payrolls = Payroll.objects.filter(
        employee=request.user, 
        status__in=['Approved', 'Paid']
    ).order_by('-period')
    return render(request, 'my_payrolls.html', {'payrolls': payrolls})

# Fitur Update Payroll (TC-CSRF-04j)
@login_required(login_url='login')
@user_passes_test(is_hr, login_url='/profil/')
def update_payroll(request, payroll_id):
    payroll = get_object_or_404(Payroll, payrollId=payroll_id)

    # Validasi, hanya draf gaji yg blm diapprove yg boleh diedit
    if payroll.status != 'Draft':
        messages.error(request, "Hanya draf gaji yang bisa diubah.")
        return redirect('list_draft_payroll')

    if request.method == 'POST':
        allowance = float(request.POST.get('allowance', payroll.allowance))
        deduction = float(request.POST.get('deduction', payroll.deduction))

        # Update nilai
        payroll.allowance = allowance
        payroll.deduction = deduction
        payroll.totalSalary = float(payroll.basicSalary) + allowance - deduction
        payroll.save()

        # Catat di audit log
        AuditLog.objects.create(
            user=request.user,
            action=f"Mengubah draf gaji untuk {payroll.employee.full_name}"
        )

        messages.success(request, "Draf gaji berhasil diperbarui.")
        return redirect('list_draft_payroll')

    return render(request, 'update_payroll.html', {'payroll': payroll})