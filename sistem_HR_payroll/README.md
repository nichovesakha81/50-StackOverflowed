# Dokumen Pekerjaan

## Deskripsi Aplikasi

Aplikasi HR & Payroll adalah suatu aplikasi yang dibuat untuk membantu perusahaan dalam menjalankan berbagai fungsi pengelolaan sumber daya manusia yang biasa dilakukan oleh divisi human resource (HR) dan fungsi penggajian secara efisien, aman, dan akurat. Sistem ini bertujuan untuk membuat proses administrasi yang sebelumnya manual menjadi suatu proses yang terintegrasi, cepat, dan otomatis. Dengan adanya aplikasi ini, pihak manajemen dan tim HR dapat memantau data operasional karyawan secara real-time, mengurangi human error dalam perhitungan kompensasi, dan meningkatkan produktivitas perusahaan. Pengembangan aplikasi ini dibagi menjadi lima fitur utama, di mana masing-masing fitur dikembangkan oleh setiap anggota kelompok. Berikut adalah kelima fitur yang telah diimplementasikan : 

1. Fitur Manage User Account dan Profil

   Fitur inti untuk melakukan manajemen pengguna, yaitu membuat pengguna baru (create), membaca informasi tentang pengguna (read), mengubah informasi pengguna (update), dan menghapus pengguna (delete) melalui halaman manage-account. Pembuatan akun dan fungsionalitas fitur ini dibatasi secara ketat berdasarkan peran otorisasi (Role-Based Access Control) yang terdiri dari 5 role valid, yaitu Employee, Manager, HR, Finance, dan Admin. Admin adalah orang yang memiliki hak untuk melakukan CRUD dalam data pengguna, sedangkan role lainnya hanya memiliki hak untuk membaca (read) identitas masing-masing melalui fitur profil tanpa mengubah, menambahkan, atau menghapus data apapun. Login dan manage account hanya bisa diakses setelah pengguna melakukan login dengan kredensial masing-masing.

2. Fitur Absensi
    Fitur ini dirancang untuk memfasilitasi dan mengelola pencatatan waktu kehadiran karyawan secara akurat, aman, dan otomatis. Melalui halaman absensi, pengguna dapat melakukan Clock In saat memulai jam kerja dan Clock Out saat mengakhirinya dengan opsi untuk memberikan catatan kehadiran. Untuk menjaga integritas dan validitas data, sistem mengambil basis waktu secara mutlak dari server (server-side timestamp), sehingga menutup celah manipulasi waktu dari sisi perangkat pengguna. Setiap input teks dari karyawan juga diproses menggunakan sanitasi ketat untuk mencegah injeksi skrip berbahaya. Fungsionalitas fitur ini mengadopsi prinsip Role-Based Access Control (RBAC), di mana karyawan (Employee) hanya diizinkan untuk melakukan absensi dan melihat riwayat kehadiran pribadinya sendiri. Di sisi lain, peran Manager memiliki hak akses tambahan untuk meninjau riwayat absensi dari seluruh bawahan di dalam timnya. Seluruh aktivitas pencatatan waktu ini terekam secara permanen di dalam Audit Log dan akan menjadi data sumber yang terintegrasi langsung dengan modul Payroll untuk keperluan kalkulasi kompensasi atau potongan keterlambatan.
   
3. Fitur Payroll

    Fitur Payroll adalah salah satu fitur utama untuk mengelola seluruh siklus penggajian karyawan di dalam sistem. Fitur ini mencakup pembuatan draf gaji berdasarkan gaji pokok dan tunjangan/potongan (Generate), pembaruan data draf (Update), persetujuan pembayaran (Approve), hingga akses pembacaan slip gaji final (View Payslip).

    Pembuatan dan akses fitur ini dibatasi secara ketat berdasarkan Role-Based Access Control (RBAC), prinsip Segregation of Duties (SoD), serta Principle of Least Privilege, di mana:
        1. HR memiliki hak eksklusif untuk membuat (Generate) dan mengubah (Update) draf gaji karyawan. HR tidak dapat menyetujui draf gaji.
        2. Finance memiliki hak eksklusif untuk menyetujui (Approve) draf gaji yang berstatus 'Draft'. Berdasarkan prinsip Segregation of Duties (SoD), sistem mendeteksi rekam pembuat draf, sehingga pengguna yang bertindak sebagai pembuat draf (HR) akan diblokir untuk melakukan persetujuan (Approve) terhadap draf buatannya sendiri demi mencegah manipulasi pencairan dana diam-diam.
        3. Employee/Semua Karyawan hanya memiliki hak baca (Read) untuk melihat riwayat penggajian dan mencetak slip gaji mereka sendiri. Akses ke slip gaji karyawan lain diblokir (tidak akan bisa dilakukan).
        4. Admin memiliki otoritas penuh pada modul Manage Account untuk melakukan manajemen data pengguna (CRUD), menentukan role setiap akun, serta menetapkan nilai Gaji Pokok (Basic Salary) awal. Namun, sesuai dengan Principle of Least Privilege, Admin tidak memiliki akses ke fitur Payroll (Generate, Update, dan Approve). Hal ini dilakukan untuk mencegah Admin membuat akun fiktif sekaligus mencairkan dana secara sepihak, yang merupakan risiko besar pada integritas finansial sistem.
        5. Manager memiliki hak akses yang setara dengan Employee. Manager hanya diberikan akses untuk melihat riwayat penggajian dan mengunduh slip gaji miliknya sendiri melalui fitur My Payrolls. Manager tidak memiliki wewenang untuk mencampuri proses kalkulasi atau persetujuan gaji bawahannya pada modul ini, untuk menjaga validitas data yang dikelola oleh departemen HR dan Finance.

    Semua rute (endpoint) di dalam modul ini diwajibkan melewati tahap autentikasi (login) terlebih dahulu.

4. Fitur Performance Evaluation
   
5. Leave (Manajemen Cuti)

    Fitur inti untuk pengelolaan pengajuan cuti karyawan, yaitu membuat pengajuan cuti baru (create), melihat riwayat pengajuan cuti (read), melakukan approval atau rejection terhadap pengajuan yang masih berstatus pending (update), serta menghapus pengajuan yang belum diproses (delete). Fitur ini dibatasi berdasarkan peran pengguna agar hanya pihak yang berwenang yang dapat melakukan aksi tertentu. Employee hanya dapat mengajukan cuti dan melihat riwayat cuti miliknya sendiri, Manager dapat melihat serta memproses pengajuan cuti bawahan dalam timnya, sedangkan HR dapat melihat seluruh pengajuan cuti dan memiliki hak untuk melakukan review maupun penghapusan pengajuan yang masih pending. Setiap pengajuan cuti juga dilengkapi validasi tanggal, sanitasi input alasan cuti, dan proteksi CSRF agar proses pengajuan tetap aman, terstruktur, dan sesuai dengan alur kerja perusahaan.

Stack teknologi yang digunakan dalam aplikasi ini menggunakan backend berbasis Python dengan framework Django. Framework Django dipilih karena sifatnya yang robust, mudah digunakan, serta penggunaan arsitektur Model-View-Template yang dapat membuat pengembangan aplikasi menjadi lebih efisien. Dari sisi keamanan, sistem memanfaatkan berbagai fitur bawaan Django, seperti perlindungan otomatis terhadap SQL Injection melalui penggunaan Object-Relational Mapping (ORM), penerapan algoritma kriptografi seperti PBKDF2 untuk memastikan password pengguna tersimpan dalam bentuk hash dan bukan plaintext, serta mekanisme proteksi terhadap serangan Cross-Site Request Forgery (CSRF) melalui penggunaan token pada setiap form. Untuk frontend, digunakan HTML5 dan CSS3 dengan framework Tailwind CSS untuk menghasilkan tampilan antarmuka yang modern, responsif, dan rapi. Pada bagian frontend, juga digunakan integrasi JavaScript untuk fitur interaktif seperti modal agar sistem dapat berfungsi dengan optimal. Selain itu, sistem menggunakan database relasional (RDBMS) yang dikelola melalui Django ORM sehingga memudahkan proses pengelolaan data serta migrasi struktur tabel yang berkaitan.

## Implementasi Secure Coding
Kelima fitur dalam aplikasi telah menerapkan prinsip secure coding untuk memitigasi berbagai ancaman keamanan yang mungkin terjadi, khususnya Code Injection, Broken Authentication, CSRF, dan SQL Injection. Berikut akan dijelaskan mengenai keempat kerentanan yang diidentifikasi berdasarkan referensi Common Weakness Enumeration (CWE), kode sebelum dan sesudah sebagai perbandingan, dan teknik mitigasi yang dilakukan.

### Code Injection

1. Fitur Manage User Account dan Profil

Serangan ini terjadi ketika aplikasi mengambil input dari pengguna, seperti nama karyawan atau alamat, lalu menampilkannya kembali di halaman web tanpa proses validasi atau sanitasi yang benar. Karena itu, penyerang bisa menyisipkan kode berbahaya, misalnya `<script>alert('XSS')</script>` ke dalam input tersebut. Jika tidak ditangani dengan baik, kode ini akan dijalankan di browser pengguna lain yang membuka halaman tersebut. Hal ini dapat menimbulkan dampak yang cukup serius, seperti pencurian cookie, pengambilalihan sesi (session hijacking), hingga manipulasi tampilan halaman. Kerentanan ini dikenal sebagai Cross-Site Scripting (XSS) dan termasuk dalam CWE-79. Selain itu, kerentanan ini juga berkaitan dengan CWE-94 (Code Injection) yaitu kondisi di mana aplikasi tidak membatasi atau tidak memproses input pengguna dengan aman sehingga memungkinkan adanya penyisipan kode berbahaya. Dalam konteks aplikasi web, hal ini bisa berupa script atau elemen seperti `<iframe>` yang berpotensi dijalankan oleh browser korban. Kedua jenis kerentanan ini sama-sama muncul karena input pengguna tidak ditangani dengan baik sebelum ditampilkan kembali ke pengguna lain.

Contoh Implementasi pada Fitur 1:

Sebelum (Vulnerable)
```
<td class="p-3">
    <p class="font-bold text-slate-800">{{ u.full_name|safe }}</p>
    <p class="text-sm text-gray-600">{{ u.address|safe }}</p>
</td>
<td class="p-3 flex items-center gap-3">
    <!-- Jika input berisi ', fungsi JS akan rusak dan script tereksekusi -->
    <button onclick="openEdit('{{ u.userId }}', '{{ u.full_name }}', '{{ u.address }}')">
        Edit
    </button>
</td>
```

Sesudah (Secure)
```
<td class="p-3">
    <p class="font-bold text-slate-800">{{ u.full_name|default:u.username }}</p>
    <p class="text-xs text-gray-500">{{ u.email }}</p>
</td>
<td class="p-3">
    <p class="text-sm text-gray-600">{{ u.address|default:"-" }}</p>
</td>
<td class="p-3 flex items-center gap-3">
    <button onclick="openEdit(
        '{{ u.userId }}',
        '{{ u.full_name|escapejs }}',
        '{{ u.email|escapejs }}',
        '{{ u.role }}',
        '{{ u.salary }}',
        '{{ u.address|escapejs }}',
        '{{ u.manager.userId }}'
    )" class="text-primary hover:text-primary-hover transition">
        <!-- icon edit -->
    </button>
```

Teknik mitigasi yang digunakan untuk mencegah serangan Code Injection (CWE-94) adalah dengan memastikan bahwa seluruh input pengguna tidak langsung dirender sebagai HTML atau kode yang dapat dieksekusi oleh browser. Pada implementasi vulnerable (sebelum), input pengguna ditampilkan menggunakan `|safe` yang memaksa browser mengeksekusi tag berbahaya atau dimasukkan secara mentah ke dalam fungsi JavaScript yang memungkinkan penyerang menyisipkan skrip untuk dijalankan di sisi client. Untuk mengatasi celah yang memicu Cross-Site Scripting (CWE-79) ini, sistem menggunakan mekanisme auto-escaping bawaan Django, di mana semua variabel yang ditampilkan dengan {{ }} secara otomatis diubah menjadi bentuk teks biasa (misalnya < menjadi `&lt;`). Selain itu, ketika data dimasukkan ke dalam JavaScript, digunakan filter `|escapejs` agar karakter khusus tidak dapat memecah struktur script. Dengan pendekatan ini, meskipun pengguna memasukkan input berbahaya seperti `<script>` atau `<iframe>`, konten tersebut hanya akan ditampilkan sebagai teks dan tidak akan dieksekusi oleh browser sehingga risiko XSS(CWE-79) dan Code Injection (CWE-94) dapat diminimalkan.

2. Fitur Absensi

i. Penjelasan Vulnerability:
    Code Injection / Cross-Site Scripting (CWE-79/CWE-94) terjadi ketika aplikasi menerima data yang tidak terpercaya dari pengguna dan mengirimkannya ke klien (browser) web tanpa validasi atau sanitasi yang tepat. Pada kasus fitur Absensi, jika kolom input teks "Keterangan" saat clock in atau clock out menerima karakter mentah tanpa disaring, penyerang dapat menyisipkan script berbahaya. Ketika manajer atau pihak HR membuka halaman riwayat absensi, skrip tersebut akan tereksekusi secara otomatis di browser mereka, yang dapat berujung pada pencurian session cookie atau pengambilan alih akun (Account Takeover).

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
(Contoh implementasi pada fitur 2: form input keterangan absensi)

Sebelum (Vulnerable)
    Sistem langsung menyimpan input notes ke database dan menampilkannya di template tanpa sanitasi apapun. Karyawan bisa menyisipkan skrip yang akan dieksekusi di browser Manager.
```
# views.py (Vulnerable)
def clock_in(request):
    if request.method == 'POST':
        # Input langsung disimpan tanpa validasi atau sanitasi
        notes = request.POST.get('notes', '')
        Attendance.objects.create(
            employee=request.user,
            date=date.today(),
            clock_in=datetime.now(),
            notes=notes,  # ← XSS payload tersimpan mentah
        )
```

Sesudah (Secure)
    Sistem menerapkan tiga lapis pertahanan: validator di form, sanitasi di model, dan auto-escape di template.
```
# models.py (Secure)
import html, re

def sanitize_text_input(value: str) -> str:
    # Lapis 1: Hapus <script>...</script> beserta seluruh isinya
    value = re.sub(
        r'<script[^>]*>.*?</script>', '',
        value, flags=re.IGNORECASE | re.DOTALL,
    )
    # Lapis 2: Hapus semua tag HTML lainnya (<img>, <iframe>, dsb.)
    value = re.sub(r'<[^>]+>', '', value)
    # Lapis 3: Escape karakter HTML yang tersisa (&, <, >, ", ')
    value = html.escape(value, quote=True)
    # Lapis 4: Batasi panjang untuk mencegah DoS
    return value[:500]

def validate_notes(value: str):
    # Allowlist approach: tolak pola berbahaya sebelum sanitasi
    dangerous_patterns = [
        r'<script', r'javascript:', r'on\w+\s*=',
        r'data:text/html', r'vbscript:', r'expression\(',
    ]
    for pattern in dangerous_patterns:
        if re.search(pattern, value.lower()):
            raise ValidationError(
                "Input mengandung karakter atau pola yang tidak diizinkan."
            )

class Attendance(models.Model):
    notes = models.TextField(
        max_length=500,
        blank=True,
        default='',
        validators=[validate_notes],  # ← validator dipasang di field
    )

    def save(self, *args, **kwargs):
        if self.notes:
            # Sanitasi dijalankan setiap kali model disimpan
            self.notes = sanitize_text_input(self.notes)
        super().save(*args, **kwargs)
```


3. Fitur Payroll

i. Penjelasan Vulnerability:
    Code Injection (CWE-94) terjadi ketika sistem menerima input pengguna yang tidak tervalidasi dan mengeksekusinya secara langsung sebagai instruksi program. Pada kasus kalkulasi gaji, jika menggunakan fungsi dynamic execution bawaan bahasa pemrograman (seperti eval() pada Python) untuk menghitung total tunjangan atau potongan dari form, penyerang dapat menyisipkan skrip atau perintah operasi sistem berbahaya yang akan dieksekusi langsung oleh server.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
(Contoh implementasi pada fitur 3: fungsi generate payroll)

Sebelum (Vulnerable)
    Sistem menangkap input string dari form dan mengevaluasinya menggunakan fungsi eval() yang niat awalnya digunakan untuk kalkulasi aritmatika. Namun, karena tidak ada batasan, penyerang dapat menyisipkan string kode Python berbahaya.
```
# views.py (Vulnerable)
def generate_payroll(request):
    if request.method == 'POST':
        # Rentan code injection krn mengeksekusi string mentah menjadi kode Python
        allowance = eval(request.POST.get('allowance'))
        deduction = eval(request.POST.get('deduction'))
        # Kalkulasi dilanjutkan...
```

Sesudah (Secure)
    Sistem melarang dynamic execution dan memaksa perubahan tipe data (type-casting) secara ketat menjadi float.
```
# views.py (Secure)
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
        # ... (kode dilanjutkan ke pembuatan Payroll)
```
iii. Penjelasan Teknik Mitigasi:
    Sistem akan memblokir penggunaan fungsi dynamic execution seperti eval(). Mitigasi dilakukan dengan menangkap input teks (allowance dan deduction) dan langsung melakukan type-casting spesifik ke tipe data numerik yaitu float(). Melalui mekanisme ini, jika penyerang mencoba menyisipkan skrip kode (misalnya os.system('rm -rf /')), sistem hanya akan melihatnya sebagai string biasa, gagal mengonversinya menjadi angka (menghasilkan ValueError), dan secara otomatis menolak eksekusi manipulasi tersebut.

4. Fitur Performance Evaluation

Contoh Implementasi pada Fitur 4:

Sebelum (Vulnerable)

```
To Do
```

Sesudah (Secure)
    
```
To Do
```

5. Fitur Leave (Manajemen Cuti)

Kerentanan yang relevan adalah CWE-79 (Cross-Site Scripting) dan CWE-94 (Code Injection). Pada fitur cuti, input yang paling berisiko adalah reason karena nilai tersebut akan ditampilkan kembali di halaman riwayat dan review.

Sebelum
```
reason = request.POST.get('reason', '')
LeaveRequest.objects.create(
    employee=request.user,
    start_date=start_date,
    end_date=end_date,
    reason=reason,
)
```

Sesudah
```
reason = _sanitize_reason(request.POST.get('reason', ''))

LeaveRequest.objects.create(
    employee=request.user,
    start_date=start_date,
    end_date=end_date,
    reason=reason,
)

def _attach_safe_reason(items):
    for item in items:
        item.safe_reason = escape(item.reason)
    return items
```

Teknik mitigasi yang digunakan pada fitur Leave untuk mencegah Code Injection dan XSS (CWE-79 serta CWE-94) adalah dengan melakukan sanitasi input di sisi server sebelum data disimpan ke database, lalu melakukan escaping kembali ketika data ditampilkan di halaman riwayat atau review. Fungsi `_sanitize_reason()` menghapus null byte dan spasi berlebih sehingga input tidak bisa disisipkan dengan karakter tersembunyi yang berbahaya, sedangkan `_attach_safe_reason()` memastikan seluruh isi `reason` yang dipakai di template sudah di-escape menggunakan `escape()`. Dengan alur ini, walaupun pengguna memasukkan payload seperti `<script>alert('XSS')</script>` atau elemen HTML lain, nilai tersebut hanya diperlakukan sebagai teks biasa dan tidak akan dijalankan oleh browser saat halaman dibuka.


### Broken Authentication

1. Fitur Manage User Account dan Profil

Serangan ini terjadi ketika aplikasi tidak menangani proses autentikasi dan penyimpanan kata sandi dengan baik. Misalnya, jika password disimpan dalam bentuk teks asli (plaintext) atau menggunakan algoritma hashing yang sudah lemah dan mudah dipecahkan seperti MD5 atau SHA1. Dalam kondisi seperti ini, jika database berhasil diakses oleh pihak yang tidak berwenang, seluruh akun pengguna bisa langsung diambil alih tanpa perlu adanya suatu usaha tambahan. Selain itu, masalah juga bisa muncul jika sistem autentikasi memiliki celah, seperti mekanisme login yang bisa dibypass atau pengelolaan session yang tidak aman sehingga pengguna lain bisa mengakses akun tanpa izin. Kerentanan ini berkaitan dengan beberapa kategori dalam CWE, yaitu  CWE-256 (Plaintext Storage of Password), yaitu kondisi ketika password disimpan dalam bentuk teks asli tanpa perlindungan sehingga sangat mudah disalahgunakan jika database bocor, CWE-916 (Use of Password Hash With Insufficient Computational Effort) yang menunjukkan penggunaan algoritma hashing yang lemah atau terlalu cepat sehingga mudah dipecahkan oleh penyerang, CWE-307 (Improper Restriction of Excessive Authentication Attempts) yaitu ketika sistem tidak membatasi jumlah percobaan login sehingga memungkinkan terjadinya brute force attack, CWE-613 (Insufficient Session Expiration) yang terjadi ketika session pengguna tidak dikelola dengan baik, misalnya tidak diakhiri setelah logout atau dibiarkan aktif terlalu lama sehingga berisiko disalahgunakan oleh pihak lain. Selain itu, juga terdapat CWE-306 (Missing Authentication for Critical Function) yang menggambarkan kondisi di mana fitur penting dalam sistem dapat diakses tanpa proses autentikasi yang memadai dan CWE-204 (Observable Response Discrepancy) yang terjadi ketika aplikasi memberikan respon yang berbeda untuk kondisi login yang berbeda, misalnya "username tidak ditemukan" dan "password salah" sehingga penyerang dapat menebak akun yang valid melalui teknik user enumeration.

Sebelum (Vulnerable)
```
def create_user(request):
    user = User.objects.create(
        username=request.POST['username'],
        password=request.POST['password']
    )
    user.save()

def profile_user(request):
    # tidak ada pengecekan sesi
    user = User.objects.get(username=request.session['username'])
    return render(request, 'profil.html', {'user': user})
```

Sesudah (Secure)
```
# pembatasan brute force pada Login
cache_key = f'login_attempts_{request.META.get("REMOTE_ADDR")}'
attempts  = cache.get(cache_key, 0)
if attempts >= 5:
    messages.error(request, "Terlalu banyak percobaan gagal. Silakan coba lagi dalam 5 menit.")
    return render(request, 'login.html')
user = authenticate(request, username=username, password=password)

# hashing password & proteksi halaman untuk ubah password
@login_required(login_url='/login/')
def profile_user(request):
    user = request.user
    if request.method == 'POST':
        # ... logika validasi password lama ...
        user.set_password(new_password) # agar di hash
        user.save()
        update_session_auth_hash(request, user) # agar sesi tidak mati
```

Teknik mitigasi yang digunakan untuk menangani Broken Authentication mencakup beberapa lapis keamanan. Pertama, untuk mencegah brute-force attack (CWE-307), sistem mencatat alamat IP pengguna dan membatasi percobaan login maksimal sebanyak lima kali menggunakan sistem cache; jika melebihi batas, akun atau IP akan dikunci sementara selama lima menit. Kedua, sistem tidak menyimpan kata sandi dalam bentuk teks asli, melainkan memanfaatkan fungsi set_password() bawaan Django yang secara otomatis melakukan hashing menggunakan algoritma kuat (seperti PBKDF2) yang ditambahkan dengan salt acak untuk menghindari eksploitasi data (CWE-256, CWE-916). Ketiga, untuk melindungi akses ke halaman sensitif (CWE-306), setiap rute dilindungi dengan decorator @login_required yang memaksa pengguna yang belum terautentikasi untuk kembali ke halaman login. Terakhir, untuk menjaga integritas sesi (CWE-613), saat kata sandi diubah, fungsi update_session_auth_hash() dipanggil untuk memastikan sesi pengguna saat ini tetap valid tanpa merusak token autentikasi.  

2. Fitur Absensi

Contoh Implementasi pada Fitur 2:

Sebelum (Vulnerable)

```
To Do
```

Sesudah (Secure)
    
```
To Do
```

3. Fitur Payroll

i. Penjelasan Vulnerability:
    Broken Access Control (CWE-285) terjadi ketika sistem gagal membatasi hak akses secara efektif, sehingga pengguna dapat mengeksekusi fungsionalitas yang di luar wewenang atau haknya. Dalam sistem Payroll, vulnerability ini sangat berbahaya terutama jika berujung pada terjadinya vulnerability Insecure Direct Object Reference/IDOR (CWE-639). Pada kasus IDOR, penyerang cukup memanipulasi IDOR (seperti payroll_id pada URL) untuk mengintip informasi gaji sensitif milik karyawan lain tanpa terdeteksi oleh sistem.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
(Contoh implementasi pada fitur 3: Payroll - fungsi view_payslip)

Contoh Implementasi pada Fitur 3:

Sebelum (Vulnerable)
    Pada versi ini, sistem langsung mengambil data payroll dari database hanya bermodalkan ID dari URL. Tidak ada validasi autentikasi (apakah pengguna sudah login) maupun validasi otorisasi kepemilikan objek, sehingga kerentanan IDOR sangat terbuka (karyawan A bisa melihat slip gaji karyawan B hanya dengan menebak/mengubah ID URL).
```
# views.py (Vulnerable)
def view_payslip(request, payroll_id):
    # Rentan BAC & IDOR krn mengambil data langsung tanpa memvalidasi siapa yang merequest
    payroll = Payroll.objects.get(payrollId=payroll_id)

    # Data sensitif langsung dirender ke layar
    return render(request, 'payslip.html', {'payroll': payroll})
```

Sesudah (Secure)
    Fungsi diamankan secara berlapis (defense in depth). Sistem memvalidasi status login menggunakan decorator, mengamankan kueri pencarian objek, dan menerapkan pengecekan otorisasi tingkat objek (object-level access control).
```
# views.py (Secure)
@login_required(login_url='login')
def view_payslip(request, payroll_id):
    # Mengamankan query agar tidak crash jika ID tidak ditemukan
    payroll = get_object_or_404(Payroll, payrollId=payroll_id)

    # mitigasi IDOR & BAC dgn validasi kepemilikan objek dan struktur RBAC
    # Make sure user yg login adalah pemilik slip gaji (atau HR/Finance)
    if payroll.employee != request.user and request.user.role not in ['HR', 'Finance']:
        raise PermissionDenied("Anda tidak memiliki akses ke slip gaji karyawan lain.")

    return render(request, 'payslip.html', {'payroll': payroll})
```

iii. Penjelasan Teknik Mitigasi:
    Mitigasi diterapkan secara menyeluruh pada level controller (views.py). Pertama, decorator @login_required memastikan hanya pengguna terautentikasi yang dapat mengakses rute ini. Kedua, untuk memitigasi IDOR secara spesifik, sistem menerapkan access control tingkat objek dengan memverifikasi secara langsung relasi data, di mana sistem mengecek apakah pengguna yang sedang meminta request (request.user) adalah pemilik sah dari objek slip gaji tersebut (payroll.employee). Pengecualian hak akses eksklusif hanya diberikan kepada pengguna dengan Role 'HR' atau 'Finance'. Jika evaluasi otorisasi gagal, sistem menolak eksekusi dan memicu exception PermissionDenied yang menghasilkan respons HTTP 403.

4. Fitur Performance Evaluation

Contoh Implementasi pada Fitur 4:

Sebelum (Vulnerable)

```
To Do
```

Sesudah (Secure)
    
```
To Do
```

5. Fitur Leave (Manajemen Cuti)

Kerentanan yang relevan adalah CWE-306 (Missing Authentication for Critical Function) dan CWE-285/CWE-862 (Improper Authorization). Pada fitur cuti, aksi review dan hapus hanya boleh dilakukan oleh user yang memang berwenang.

Sebelum
```
def update_leave_status(request, leave_id, action):
    leave_request = LeaveRequest.objects.get(id=leave_id)
    leave_request.status = action
    leave_request.save()

def delete_leave_request(request, leave_id):
    leave_request = LeaveRequest.objects.get(id=leave_id)
    leave_request.delete()
```

Sesudah
```
@login_required(login_url='login')
def update_leave_status(request, leave_id, action):
    if request.method != 'POST':
        messages.error(request, 'Metode tidak diizinkan.')
        return redirect('pengajuan_cuti')

    if not (_is_hr(request.user) or (_is_manager(request.user) and leave_request.employee.manager == request.user)):
        messages.error(request, 'Anda tidak berhak mereview pengajuan ini.')
        return redirect('pengajuan_cuti')

    if leave_request.status != 'Pending':
        messages.error(request, 'Pengajuan ini sudah diproses sebelumnya.')
        return redirect('pengajuan_cuti')
```

Teknik mitigasi yang digunakan untuk mengatasi Broken Authentication dan Improper Authorization pada fitur Leave (CWE-306, CWE-285, dan CWE-862) adalah dengan menutup seluruh endpoint perubahan status menggunakan `@login_required`, lalu menambahkan pengecekan role dan kepemilikan data sebelum aksi approve atau reject dijalankan. Artinya, meskipun seseorang mengetahui URL review, ia tetap tidak bisa mengubah status jika bukan HR atau Manager yang memang bertanggung jawab atas karyawan tersebut. Selain itu, sistem juga hanya mengizinkan pengubahan data ketika status pengajuan masih `Pending`, sehingga data yang sudah diproses tidak bisa dipaksa berubah lagi. Kombinasi pembatasan method, role check, ownership check, dan status check ini membuat aksi review hanya bisa dilakukan oleh pihak yang sah dan sesuai alur bisnis yang ditentukan.

### CSRF (Cross-Site Request Forgery)

1. Fitur Manage User Account dan Profil

Serangan ini terjadi ketika aplikasi tidak bisa membedakan apakah sebuah permintaan benar-benar dikirim oleh pengguna atau dipaksa untuk dikirimkan oleh pihak lain yang bukan pengguna aslinya. Dalam kondisi ini, penyerang bisa memanfaatkan sesi pengguna yang masih aktif atau kondisi pengguna yang sudah login untuk mengirimkan permintaan berbahaya ke server, misalnya mengubah data atau melakukan aksi tertentu tanpa sepengetahuan pengguna. Kerentanan ini termasuk dalam CWE-352, yaitu serangan yang mengeksploitasi kepercayaan aplikasi terhadap sesi pengguna tanpa memastikan keaslian permintaan tersebut.

Sebelum
```
<form method="POST" action="/delete_user/">
    <input type="hidden" name="user_id" id="delete_user_id">
    <button type="submit">Hapus User</button>
</form>
```

Sesudah
```
<form method="POST" action="{% url 'delete_user' %}">
    {% csrf_token %}
    <input type="hidden" name="user_id" id="delete_user_id">
    <div class="flex w-full gap-3">
        <button type="button" onclick="closeDelete()" class="flex-[2] px-4 py-1 border rounded">
            Batal
        </button>
        <button type="submit" class="flex-[3] px-4 py-1 bg-red-600 text-white rounded">
            Hapus
        </button>
    </div>
</form>
```

Teknik mitigasi yang diterapkan untuk mengatasi serangan CSRF adalah dengan menggunakan Synchronizer Token Pattern. Setiap elemen `<form>` dengan metode POST diwajibkan untuk menggunakan tag {% csrf_token %} yang disediakan oleh Django. Tag ini berfungsi untuk menyisipkan input field tersembunyi yang berisi token kriptografis acak yang unik dan terikat secara spesifik dengan sesi pengguna yang sedang aktif. Ketika formulir disubmit, middleware server akan mencocokkan token yang dikirim dari klien dengan token yang tersimpan di sesi server. Apabila token tersebut tidak cocok, tidak valid, atau tidak ada sama sekali, seperti pada kasus ketika penyerang mencoba mengirimkan request dari situs eksternal, maka server akan langsung menolak permintaan tersebut sehingga operasi yang merugikan tidak dapat dieksekusi.

2. Fitur Absensi

3. Fitur Payroll

i. Penjelasan Vulnerability:
    Cross-Site Request Forgery (CWE-352) adalah vulnerability di mana penyerang memanipulasi browser pengguna yang sudah terautentikasi (misal pada HR yang sedang login) untuk mengirimkan HTTP request palsu ke aplikasi target. Dalam konteks fitur Payroll, jika form tidak dilindungi, penyerang dapat menipu HR untuk mengeklik tautan atau memuat halaman dari situs web eksternal (cross-origin) yang secara diam-diam mengeksekusi form pembuatan draf gaji (Generate Payroll) tanpa sepengetahuan HR tersebut.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
(Contoh implementasi pada fitur 3: Payroll - generate_payroll.html)

Sebelum (Vulnerable): 
    Pada versi ini, form pengiriman data tidak memiliki token CSRF. Ketiadaan token ini menyebabkan server tidak dapat membedakan apakah request POST berasal dari aplikasi internal atau hasil eksekusi paksa dari domain eksternal.
```
<form method="POST" action="{% url 'generate_payroll' %}">
    <div class="mb-4">
        <label class="block text-sm font-medium text-gray-700 mb-1">Pilih Karyawan</label>
        <select name="employee_id" required class="w-full border border-gray-300 rounded px-3 py-2">
            <option value="">-- Pilih Karyawan --</option>
            </select>
    </div>

    <button type="submit" class="w-full bg-primary hover:bg-primary-hover text-white font-bold py-2 px-4 rounded transition duration-200">
        Generate Draft Gaji
    </button>
</form>
```

Sesudah (Secure): 
    Pada versi yang sudah aman atau secure, form diamankan dengan menyisipkan template tag {% csrf_token %} bawaan Django. CSRF token berfungsi sebagai pengaman web untuk memastikan permintaan (request) yang masuk berasal dari pengguna sah, bukan serangan Cross-Site Request Forgery.
```
<form method="POST" action="{% url 'generate_payroll' %}">
    {% csrf_token %} <div class="mb-4">
        <label class="block text-sm font-medium text-gray-700 mb-1">Pilih Karyawan</label>
        <select name="employee_id" required class="w-full border border-gray-300 rounded px-3 py-2">
            <option value="">-- Pilih Karyawan --</option>
            </select>
    </div>

    <button type="submit" class="w-full bg-primary hover:bg-primary-hover text-white font-bold py-2 px-4 rounded transition duration-200">
        Generate Draft Gaji
    </button>
</form>
```

iii. Penjelasan Teknik Mitigasi:
    Sistem mencegah serangan CSRF dengan menerapkan pendekatan Synchronizer Token Pattern. Saat tag {% csrf_token %} disematkan pada form, Django akan secara otomatis menyisipkan sebuah elemen <input type="hidden"> yang berisi nilai token unik. Token ini dibuat menggunakan hash kriptografi dan terikat secara spesifik pada session pengguna yang sedang aktif. Saat form POST dikirim, CsrfViewMiddleware di sisi server bertugas untuk mencocokkan token dari form tersebut dengan token yang valid di server. Sebuah situs eksternal penyerang tidak mungkin bisa membaca atau menebak token ini karena terhalang oleh aturan Same-Origin Policy pada browser. Oleh karena itu, apabila ada request berbahaya yang dikirim dari luar domain atau token tidak cocok, server akan langsung menggagalkan permintaan tersebut dan mengembalikan status HTTP 403 Forbidden.

5. Fitur Leave (Manajemen Cuti)

Kerentanan yang relevan adalah CWE-352 (Cross-Site Request Forgery). Semua aksi yang mengubah data pada fitur cuti dilakukan melalui POST dan wajib membawa token CSRF.

Sebelum
```
<form method="POST" action="{% url 'delete_leave' leave.id %}">
    <button type="submit">Hapus</button>
</form>
```

Sesudah
```
<form method="POST" id="leaveForm">
    {% csrf_token %}
    <input type="hidden" name="action" value="submit_leave">
    <button type="submit">Kirim Pengajuan</button>
</form>

<form id="deleteModalForm" method="POST" action="">
    {% csrf_token %}
    <button type="submit">Hapus</button>
</form>
```

Teknik mitigasi yang digunakan untuk mencegah CSRF (CWE-352) pada fitur Leave adalah dengan mewajibkan token CSRF di setiap form yang mengubah data, baik pada form pengajuan cuti maupun form hapus yang muncul di modal konfirmasi. Token ini dibuat dan diverifikasi otomatis oleh Django sehingga setiap request POST harus membawa token yang cocok dengan sesi pengguna aktif. Jika request dikirim dari halaman eksternal, token tidak ada, atau token sengaja dipalsukan, middleware Django akan langsung menolak permintaan tersebut sebelum aksi create, delete, atau review dijalankan. Dengan cara ini, permintaan berbahaya yang memanfaatkan sesi login user tidak dapat mengeksekusi perubahan data pada pengajuan cuti.

### SQL/Database Injection

1. Fitur Manage User Account dan Profil

Serangan ini terjadi ketika aplikasi langsung memasukkan input dari pengguna ke dalam query database tanpa adanya pengecekan yang memadai. Biasanya hal ini terjadi karena query dibuat dengan cara menggabungkan string secara langsung atau menggunakan teknik string concatenation. Penyerang bisa saja memanfaatkan celah ini dengan memasukkan karakter atau potongan query tertentu, misalnya ' untuk mengubah maksud dari query tersebut. Akibatnya, query yang seharusnya hanya mengambil data tertentu bisa berubah menjadi mengambil semua data, melewati proses login, atau bahkan mengakses informasi sensitif dari tabel lain. Kondisi seperti ini dikenal sebagai SQL Injection (CWE-89) yaitu ketika input dari pengguna tidak ditangani dengan aman sehingga dapat memengaruhi cara query database dijalankan.

Sebelum
```
def search_user(request):
    search_query = request.GET.get('q')
    # memungkinkan karakter ' OR '1'='1 untuk masuk
    query = f"SELECT * FROM users WHERE full_name LIKE '%{search_query}%'"
    cursor.execute(query)
```

Sesudah
```
users = User.objects.all()
managers = User.objects.filter(role='Manager')
q = request.GET.get('q', '').strip()

if q:
users = users.filter(Q(full_name__icontains=q) | 
                     Q(username__icontains=q) | 
                     Q(email__icontains=q) | 
                     Q(employee_code__icontains=q) |
                     Q(role__icontains=q))
```

Teknik mitigasi yang digunakan untuk serangan SQL Injection adalah dengan menghindari eksekusi perintah SQL secara mentah atau raw SQL strings yang digabungkan dengan input pengguna. Sebagai gantinya, sistem sepenuhnya menggunakan Django Object-Relational Mapping (ORM) untuk berkomunikasi dengan database. Saat melakukan pencarian menggunakan metode `.filter()` yang dikombinasikan dengan objek Q untuk kondisi OR, Django di belakang layar akan secara otomatis mengonversi operasi ini menjadi parameterized queries atau prepared statements. Dengan mekanisme ini, input apapun yang dimasukkan pengguna, termasuk karakter ' atau sintaks operasi SQL berbahaya akan diperlakukan secara ketat sebagai nilai data biasa atau literal data, bukan sebagai instruksi eksekusi sehingga memastikan logika perintah SQL tetap utuh dan aman.

2. Fitur Absensi

3. Fitur Payroll

i. Penjelasan Vulnerability:
    SQL/Database Injection (CWE-89) adalah jenis vulnerability di mana penyerang dapat memanipulasi parameter (seperti ID dari URL atau input form) untuk mengubah struktur kueri basis data. Jika aplikasi menyusun kueri pembaruan data dengan cara menggabungkan string secara manual, penyerang dapat menyisipkan perintah SQL ilegal untuk memanipulasi nilai database secara sewenang-wenang tanpa terdeteksi.
    
ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
(Contoh implementasi pada fitur 3: Payroll - fungsi update_payroll)

Sebelum (Vulnerable): 
    Pembaruan data draf gaji menggunakan eksekusi SQL mentah (raw query) yang digabungkan langsung dengan input ID dan form dari pengguna.
```
# views.py (Vulnerable)
def update_payroll(request, payroll_id):
    if request.method == 'POST':
        allowance = request.POST.get('allowance')
        deduction = request.POST.get('deduction')

        # Rentan SQL Injection krn menyisipkan input langsung ke dalam syntax SQL update
        cursor.execute(f"UPDATE payroll SET allowance={allowance}, deduction={deduction} WHERE payrollId='{payroll_id}'")
```

Sesudah (Secure): 
    Seluruh interaksi pencarian dan pembaruan database diwajibkan menggunakan abstraksi Object-Relational Mapping (ORM) dari Django.
```
# views.py (Secure)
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
        # ... (kode dilanjutkan ke AuditLog)
```

iii. Penjelasan Teknik Mitigasi:
    Sistem memitigasi terjadinya manipulasi database dengan melarang penggunaan raw SQL (seperti cursor.execute()). Sebagai gantinya, pencarian dan pembaruan data dialihkan sepenuhnya kepada ORM bawaan Django (get_object_or_404 dan payroll.save()). ORM menggunakan parameterized queries (kueri berparameter), yang memastikan engine SQLite memperlakukan input pengguna (payroll_id, allowance, deduction) murni sebagai nilai parameter data. Karakter khusus SQL (seperti ' atau --) yang mungkin disisipkan penyerang akan disanitasi secara otomatis, sehingga tidak akan pernah dieksekusi sebagai perintah modifikasi basis data.

5. Fitur Leave (Manajemen Cuti)

Kerentanan yang relevan adalah CWE-89 (SQL Injection). Pada fitur cuti, seluruh akses data dibuat lewat Django ORM, bukan raw SQL string.

Sebelum
```
query = f"SELECT * FROM leave_request WHERE employee_id = {request.user.id}"
```

Sesudah
```
personal_requests = list(_base_leave_queryset().filter(employee=request.user))
team_requests = list(_base_leave_queryset().filter(employee__manager=request.user)) if _is_manager(request.user) else []
pending_requests = list(_base_leave_queryset().filter(status='Pending'))
```

Teknik mitigasi yang digunakan untuk mencegah SQL Injection (CWE-89) pada fitur Leave adalah dengan menggunakan Django ORM untuk seluruh akses data, bukan raw SQL string yang digabung secara manual. Query seperti `.filter(employee=request.user)` dan `.filter(status='Pending')` diterjemahkan oleh Django menjadi parameterized query di level database, sehingga nilai dari user tidak pernah diperlakukan sebagai bagian dari sintaks SQL. Selain itu, penggunaan `_base_leave_queryset()` dengan `select_related('employee', 'reviewed_by')` membantu mengambil relasi data secara efisien tanpa membuka celah penyusunan query mentah. Dengan pendekatan ini, data pengajuan cuti tetap aman, query tetap terstruktur, dan input pengguna tidak bisa mengubah logika perintah database.

## Screenshot Aplikasi
![alt text](image/login.png)
![alt text](image/profil.png)
![alt text](image/manage.png)

![alt text](image/pengajuan_cuti-form.png)
![alt text](image/pengajuan_cuti-riwayat_pribadi.png)
![alt text](image/pengajuan_cuti-riwayat_tim.png)
![alt text](image/pengajuan_cuti-riwayat_semua.png)
![alt text](image/pengajuan_cuti-approve_reject.png)

## Hasil Test-Case

1. TC-SQLi-01
![alt text](image/sqli-01-pma.png)

2. TC-SQLi-02
![alt text](image/sqli-02-pma.png)

3. TC-SQLi-03
![alt text](image/sqli-03-pma.png)

4. TC-SQLi-04j

5. TC-CI-01
![alt text](image/ci-01-cuti.png)

6. TC-CI-02
![alt text](image/ci-02-pma.png)

7. TC-CI-03
![alt text](image/ci-03-pma.png)

8. TC-CI-04j
![alt text](image/ci-04-pma.png)

9. TC-BA-01
![alt text](image/ba-01-pma.png)

10. TC-BA-02
![alt text](image/ba-02-pma.png)

11. TC-BA-03
![alt text](image/ba-03-pma.png)

12. TC-BA-04
![alt text](image/ba-04-pma.png)

13. TC-BA-05
![alt text](image/ba-05-pma.png)

14. TC-CSRF-01
![alt text](image/csrf-01-pma.png)

15. TC-CSRF-02
![alt text](image/csrf-02-pma.png)

16. TC-CSRF-03

17. TC-CSRF-04j

Selain dari screenshot di atas, hal ini juga dapat dibuktikan melalui keberhasilan testcase pada unit test yang terdapat di file tests.py pada masing-masing fitur atau aplikasi. Contohnya, pengujian pada main/tests.py yang mencakup fitur manage account dan profil telah menunjukkan bahwa seluruh fungsi berjalan sesuai dengan yang diharapkan.

# Petunjuk Instalasi

# Video Demo dan Penjelasan
