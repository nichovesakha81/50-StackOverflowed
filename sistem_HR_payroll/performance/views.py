from django.shortcuts import render
from .models import PerformanceEvaluation, User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect

VALID_RATINGS = [1, 2, 3, 4, 5]
EVALUATOR_ROLES = ['Manager', 'HR', 'Admin']


@login_required(login_url='login')
def performance_list(request):
    user = request.user
    if user.role in EVALUATOR_ROLES:
        # filter by evaluator biar manager ga bisa lihat evaluasi dari manager lain
        evaluations = PerformanceEvaluation.objects.filter(
            evaluator=user
        ).select_related('employee', 'evaluator')
        subordinates = User.objects.filter(manager=user)
        context = {
            'evaluations': evaluations,
            'subordinates': subordinates,
            'is_evaluator': True,
        }
    else:
        # employee cuma boleh lihat data miliknya sendiri
        evaluations = PerformanceEvaluation.objects.filter(
            employee=user
        ).select_related('employee', 'evaluator')
        context = {
            'evaluations': evaluations,
            'is_evaluator': False,
        }
    return render(request, 'performance_list.html', context)


@login_required(login_url='login')
def performance_create(request):
    user = request.user

    # cuma manager, hr, atau admin yang boleh masuk sini
    if user.role not in EVALUATOR_ROLES:
        messages.error(request, "Akses ditolak. Hanya Manager/HR/Admin yang dapat membuat penilaian.")
        return redirect('performance_list')

    if request.method == 'POST':
        employee_id = request.POST.get('employee', '').strip()
        period      = request.POST.get('period',   '').strip()
        rating_raw  = request.POST.get('rating',   '').strip()
        feedback    = request.POST.get('feedback', '').strip()

        # tolak kalau ada field yang kosong
        if not all([employee_id, period, rating_raw, feedback]):
            messages.error(request, "Semua field wajib diisi.")
            subordinates = _get_subordinates(user)
            return render(request, 'performance_form.html', {'subordinates': subordinates})

        # cari employee di db pakai orm, bukan raw sql
        try:
            employee = User.objects.get(userId=employee_id)
        except User.DoesNotExist:
            messages.error(request, "Karyawan tidak ditemukan.")
            return redirect('performance_create')

        # manager cuma boleh nilai karyawan yang langsung di bawahnya
        if user.role == 'Manager' and employee.manager != user:
            messages.error(request, "Anda hanya dapat menilai karyawan yang berada di bawah Anda.")
            return redirect('performance_list')

        # rating harus angka 1-5, selain itu ditolak
        try:
            rating_int = int(rating_raw)
            if rating_int not in VALID_RATINGS:
                raise ValueError("Rating harus antara 1 sampai 5")
        except (ValueError, TypeError):
            messages.error(request, "Rating tidak valid. Pilih nilai antara 1 hingga 5.")
            return redirect('performance_create')

        # cek duplikasi, satu employee satu periode cukup satu penilaian
        if PerformanceEvaluation.objects.filter(employee=employee, period=period).exists():
            messages.error(request, f"Penilaian untuk karyawan ini pada periode '{period}' sudah ada.")
            return redirect('performance_create')

        # simpan ke db lewat orm, escaping feedback terjadi di sisi template
        PerformanceEvaluation.objects.create(
            employee=employee,
            evaluator=user,
            period=period,
            rating=rating_int,
            feedback=feedback,
        )
        messages.success(request, f"Penilaian untuk {employee.full_name or employee.username} berhasil disimpan.")
        return redirect('performance_list')

    subordinates = _get_subordinates(user)
    return render(request, 'performance_form.html', {'subordinates': subordinates})


@login_required(login_url='login')
def performance_detail(request, eval_id):
    user = request.user
    try:
        evaluation = PerformanceEvaluation.objects.select_related(
            'employee', 'evaluator'
        ).get(evaluationId=eval_id)
    except PerformanceEvaluation.DoesNotExist:
        messages.error(request, "Penilaian tidak ditemukan.")
        return redirect('performance_list')

    # hr/admin bebas lihat semua, evaluator boleh lihat yang dia buat, employee boleh lihat punyanya sendiri
    can_access = (
        user.role in ['HR', 'Admin']
        or user == evaluation.evaluator
        or user == evaluation.employee
    )
    if not can_access:
        messages.error(request, "Akses ditolak. Anda tidak memiliki izin untuk melihat penilaian ini.")
        return redirect('performance_list')

    return render(request, 'performance_detail.html', {'evaluation': evaluation})


# ambil daftar karyawan yang bisa dinilai sesuai role si penilai
def _get_subordinates(user):
    if user.role == 'Manager':
        return User.objects.filter(
            manager=user,
            role__in=['Employee', 'Finance']
        )

    elif user.role == 'HR':
        return User.objects.filter(
            role__in=['Employee', 'Finance', 'Manager']
        ).exclude(userId=user.userId)

    elif user.role == 'Admin':
        return User.objects.filter(
            role__in=['Employee', 'Finance', 'Manager', 'HR']
        ).exclude(userId=user.userId)

    return User.objects.none()

@login_required(login_url='login')
def performance_edit(request, eval_id):
    user = request.user

    try:
        evaluation = PerformanceEvaluation.objects.get(evaluationId=eval_id)
    except PerformanceEvaluation.DoesNotExist:
        messages.error(request, "Penilaian tidak ditemukan.")
        return redirect('performance_list')

    # hanya evaluator pembuat atau HR yang boleh edit
    if not (user == evaluation.evaluator or user.role == 'HR'):
        messages.error(request, "Anda tidak memiliki izin untuk mengedit penilaian ini.")
        return redirect('performance_list')

    if request.method == 'POST':
        rating_raw = request.POST.get('rating', '').strip()
        feedback = request.POST.get('feedback', '').strip()

        if not rating_raw or not feedback:
            messages.error(request, "Semua field wajib diisi.")
            return redirect('performance_list')

        try:
            rating_int = int(rating_raw)
            if rating_int not in VALID_RATINGS:
                raise ValueError
        except (ValueError, TypeError):
            messages.error(request, "Rating tidak valid.")
            return redirect('performance_list')

        evaluation.rating = rating_int
        evaluation.feedback = feedback
        evaluation.save()

        messages.success(request, "Penilaian berhasil diperbarui.")
        return redirect('performance_list')

    # kalau GET (misal user iseng ketik URL manual), tendang balik ke list
    return redirect('performance_list')


@login_required(login_url='login')
def performance_delete(request, eval_id):
    user = request.user

    try:
        evaluation = PerformanceEvaluation.objects.get(evaluationId=eval_id)
    except PerformanceEvaluation.DoesNotExist:
        messages.error(request, "Penilaian tidak ditemukan.")
        return redirect('performance_list')

    # hanya HR/Admin yang boleh delete
    if user.role not in ['HR', 'Admin']:
        messages.error(request, "Hanya HR/Admin yang dapat menghapus penilaian.")
        return redirect('performance_list')

    if request.method == 'POST':
        evaluation.delete()
        messages.success(request, "Penilaian berhasil dihapus.")
        return redirect('performance_list')

    # kalau GET, tendang balik ke list
    return redirect('performance_list')