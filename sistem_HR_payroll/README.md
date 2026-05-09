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
    Fitur ini memungkinkan Manager untuk memberikan penilaian kinerja secara berkala kepada karyawan yang berada di bawah tanggung jawabnya. Setiap penilaian mencakup periode evaluasi (misalnya Q1 2026), rating numerik skala 1-5 beserta label deskriptifnya (Sangat Kurang hingga Sangat Baik), serta kolom feedback atau komentar yang ditulis oleh Manager. Karyawan (Employee) dapat mengakses halaman penilaian untuk melihat riwayat evaluasi yang telah diberikan kepada mereka. Sistem menerapkan prinsip least privilege secara ketat, yaitu Employee hanya dapat membaca penilaian milik dirinya sendiri dan tidak bisa mengakses penilaian karyawan lain, sementara Manager hanya dapat menilai karyawan yang secara langsung berada di bawah mereka (direct subordinates).
   
5. Leave (Manajemen Cuti)

    Fitur inti untuk pengelolaan pengajuan cuti karyawan, yaitu membuat pengajuan cuti baru (create), melihat riwayat pengajuan cuti (read), melakukan approval atau rejection terhadap pengajuan yang masih berstatus pending (update), serta menghapus pengajuan yang belum diproses (delete). Fitur ini dibatasi berdasarkan peran pengguna agar setiap role hanya dapat melakukan aksi yang sesuai dengan kewenangannya. Setiap role bisa mengajukan cuti dan melihat riwayat pengajuan cuti miliknya pribadi. Employee hanya dapat mengajukan cuti dan melihat riwayat cuti miliknya sendiri, Manager dapat melihat serta memproses pengajuan cuti bawahan dalam timnya, sedangkan HR dapat melihat seluruh pengajuan cuti dan memiliki hak untuk melakukan review dan memproses pengajuan yang masih pending. Setiap pengajuan cuti juga dilengkapi validasi tanggal, sanitasi input alasan cuti, dan proteksi CSRF agar proses pengajuan tetap aman, terstruktur, dan sesuai dengan alur kerja perusahaan.

Stack teknologi yang digunakan dalam aplikasi ini menggunakan backend berbasis Python dengan framework Django. Framework Django dipilih karena sifatnya yang robust, mudah digunakan, serta penggunaan arsitektur Model-View-Template yang dapat membuat pengembangan aplikasi menjadi lebih efisien. Dari sisi keamanan, sistem memanfaatkan berbagai fitur bawaan Django, seperti perlindungan otomatis terhadap SQL Injection melalui penggunaan Object-Relational Mapping (ORM), penerapan algoritma kriptografi seperti PBKDF2 untuk memastikan password pengguna tersimpan dalam bentuk hash dan bukan plaintext, serta mekanisme proteksi terhadap serangan Cross-Site Request Forgery (CSRF) melalui penggunaan token pada setiap form. Untuk frontend, digunakan HTML5 dan CSS3 dengan framework Tailwind CSS untuk menghasilkan tampilan antarmuka yang modern, responsif, dan rapi. Pada bagian frontend, juga digunakan integrasi JavaScript untuk fitur interaktif seperti modal agar sistem dapat berfungsi dengan optimal. Selain itu, sistem menggunakan database relasional (RDBMS) yang dikelola melalui Django ORM sehingga memudahkan proses pengelolaan data serta migrasi struktur tabel yang berkaitan.

## Implementasi Secure Coding
Kelima fitur dalam aplikasi telah menerapkan prinsip secure coding untuk memitigasi berbagai ancaman keamanan yang mungkin terjadi, khususnya Code Injection, Broken Authentication, CSRF, dan SQL Injection. Berikut akan dijelaskan mengenai keempat kerentanan yang diidentifikasi berdasarkan referensi Common Weakness Enumeration (CWE), kode sebelum dan sesudah sebagai perbandingan, dan teknik mitigasi yang dilakukan.

### Code Injection

1. Fitur Manage User Account dan Profil

i. Penjelasan Vulnerability:

Serangan ini terjadi ketika aplikasi mengambil input dari pengguna, seperti nama karyawan atau alamat, lalu menampilkannya kembali di halaman web tanpa proses validasi atau sanitasi yang benar. Hal ini dapat mengakibatkan penyerang dapat menyisipkan kode berbahaya, misalnya `<script>alert('XSS')</script>` ke dalam input tersebut. Jika tidak ditangani dengan baik, kode ini akan dijalankan di browser pengguna lain yang membuka halaman tersebut. Hal ini dapat menimbulkan dampak yang cukup serius, seperti pencurian cookie, pengambilalihan sesi (session hijacking), hingga manipulasi tampilan halaman. Kerentanan ini dikenal sebagai Cross-Site Scripting (XSS) dan termasuk dalam CWE-79. Selain itu, kerentanan ini juga berkaitan dengan CWE-94 (Code Injection) yaitu kondisi di mana aplikasi tidak membatasi atau tidak memproses input pengguna dengan aman sehingga memungkinkan adanya penyisipan kode berbahaya. Kode tersebut dapat berupa script atau elemen seperti `<iframe>` yang berpotensi dijalankan oleh browser korban. Kedua jenis kerentanan ini sama-sama muncul dikarenakan input pengguna tidak ditangani dengan baik sebelum ditampilkan kembali ke pengguna lain.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):

Sebelum (Vulnerable)

Kode ini rentan terhadap serangan XSS karena menggunakan filter |safe yang membuat input pengguna dirender langsung sebagai HTML tanpa escaping. Selain itu, data pengguna langsung dimasukkan ke dalam atribut JavaScript onclick tanpa proteksi sehingga karakter seperti ' dapat memutus string dan memperbolehkan terjadinya penyisipan script berbahaya.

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

Kode menjadi lebih aman karena tidak lagi menggunakan |safe sehingga Django otomatis melakukan HTML escaping terhadap input pengguna. Selain itu, filter |escapejs digunakan untuk mengamankan data yang dimasukkan ke dalam JavaScript agar karakter khusus tidak dapat digunakan untuk menyisipkan script berbahaya.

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

iii. Penjelasan Teknik Mitigasi:

Teknik mitigasi yang digunakan untuk mencegah serangan Code Injection (CWE-94) adalah dengan memastikan bahwa seluruh input pengguna tidak langsung dirender sebagai HTML atau kode yang dapat dieksekusi oleh browser. Pada implementasi vulnerable (sebelum), input pengguna ditampilkan menggunakan `|safe` yang memaksa browser mengeksekusi tag berbahaya atau kode tersebut diproses secara mentah ke dalam fungsi JavaScript yang memungkinkan penyerang menyisipkan skrip untuk dijalankan di sisi client. Untuk mengatasi celah yang memicu Cross-Site Scripting (CWE-79) ini, sistem menggunakan mekanisme auto-escaping bawaan Django, di mana semua variabel yang ditampilkan dengan {{ }} secara otomatis diubah menjadi bentuk teks biasa, misalnya < menjadi `&lt;`. Selain itu, ketika data dimasukkan ke dalam JavaScript, digunakan filter `|escapejs` agar karakter khusus tidak dapat memecah struktur script. Dengan pendekatan ini, meskipun pengguna memasukkan input berbahaya seperti `<script>` atau `<iframe>`, input tersebut hanya akan ditampilkan sebagai teks dan tidak akan dieksekusi oleh browser sehingga risiko XSS (CWE-79) dan Code Injection (CWE-94) dapat diminimalkan.

2. Fitur Absensi

i. Penjelasan Vulnerability:
    Code Injection (CWE-94) atau XSS (CWE-79) terjadi saat sistem menerima input teks dari pengguna dan menampilkannya kembali tanpa proses pembersihan. Pada fitur Absensi, karyawan dapat mengisi kolom keterangan. Jika input ini tidak disanitasi, karyawan yang berniat buruk dapat menyisipkan script berbahaya (misalnya <script>alert('hack')</script>). Saat manajer atau HR membuka detail absensi tersebut, script akan tereksekusi di browser mereka, yang berpotensi mencuri sesi (session hijacking) atau mengambil alih akun.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
(Contoh implementasi pada fitur 2: form input keterangan absensi)

Sebelum (Vulnerable)
    Sistem langsung menyimpan input keterangan ke database dan menampilkannya di template tanpa sanitasi apapun. Karyawan bisa menyisipkan skrip yang akan dieksekusi di browser Manager/Admin.
```
# models.py (Vulnerable)
class Attendance(models.Model):
    notes = models.TextField(blank=True, default='')

    def save(self, *args, **kwargs):
        # Input dari form disimpan apa adanya tanpa sanitasi
        super().save(*args, **kwargs)
        )
```

Sesudah (Secure)
```
# models.py (Secure)
import html
import re
from django.db import models

def sanitize_text_input(value: str) -> str:
    if not value:
        return value
    # Hapus <script>...</script> beserta isi di dalamnya
    value = re.sub(
        r'<script[^>]*>.*?</script>',
        '',
        value,
        flags=re.IGNORECASE | re.DOTALL,
    )
    # Hapus tag HTML lainnya (<img>, <iframe>, <a>, dsb.)
    value = re.sub(r'<[^>]+>', '', value)
    # Escape karakter HTML yang tersisa (&, <, >, ", ')
    value = html.escape(value, quote=True)
    # Hapus karakter kontrol non-printable (kecuali newline & tab yg valid)
    value = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', value)
    # Batasi panjang untuk mencegah buffer overflow / DoS
    return value[:500]

class Attendance(models.Model):
    # ... (field lainnya)
    notes = models.TextField(
        max_length=500,
        blank=True,
        default='',
        validators=[validate_notes],
    )

    def save(self, *args, **kwargs):
        # [1a, 1b] Sanitasi notes sebelum disimpan ke database
        if self.notes:
            self.notes = sanitize_text_input(self.notes)
        # ... 
        super().save(*args, **kwargs)
```
iii. Penjelasan Teknik Mitigasi:
    Sistem memitigasi injeksi kode berlapis (defense-in-depth) tepat sebelum data direkam ke database dengan melakukan override pada fungsi save(). Fungsi sanitize_text_input secara agresif menghapus tag script, menghilangkan seluruh tag HTML lainnya dengan Regular Expression, dan mengubah sisa karakter khusus menjadi entitas HTML (escaping). Selain itu, filter karakter kontrol dan pembatasan panjang teks diterapkan untuk mencegah manipulasi memori.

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

i. Penjelasan Vulnerability:
    Kerentanan Code Injection yang relevan pada fitur ini terdiri dari dua jenis. Pertama adalah Stored Cross-Site Scripting (CWE-79), yaitu kondisi di mana payload berbahaya seperti `<script>` atau `<iframe>` disimpan ke database melalui field feedback, lalu dieksekusi di browser Employee ketika mereka membuka halaman penilaian kinerja miliknya. Kedua adalah Server-Side Template Injection (CWE-94), yaitu kondisi di mana input seperti `{{ 7*7 }}` atau `{{ config.SECRET_KEY }}` dievaluasi oleh template engine Django sebagai ekspresi, bukan sebagai teks literal. Kedua kerentanan ini sama-sama muncul karena data dari pengguna ditampilkan kembali ke halaman tanpa ditangani dengan benar.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
    (Contoh implementasi pada fitur 4: penampilan field feedback di template)

Sebelum (Vulnerable)
    Filter `|safe` memaksa Django merender input pengguna sebagai HTML mentah, membuat script dan iframe bisa langsung dieksekusi oleh browser.
```
# views.py versi rentan, tidak ada pengecekan login atau role
def performance_list(request):
    evaluations = PerformanceEvaluation.objects.all()
    return render(request, 'performance_list.html', {'evaluations': evaluations})
```
```
<!-- performance_list.html versi rentan -->
<td>{{ eval.feedback|safe }}</td>

<!-- performance_detail.html versi rentan -->
<div class="feedback-box">{{ evaluation.feedback|safe }}</div>
```

Sesudah (Secure)
    Tidak ada `|safe` sama sekali pada data yang berasal dari input pengguna. Django auto-escaping aktif secara global menangani seluruh konversi karakter berbahaya.
```
# views.py versi aman
@login_required(login_url='login')
def performance_list(request):
    user = request.user
    if user.role in EVALUATOR_ROLES:
        evaluations = PerformanceEvaluation.objects.filter(
            evaluator=user
        ).select_related('employee', 'evaluator')
    else:
        evaluations = PerformanceEvaluation.objects.filter(
            employee=user
        ).select_related('employee', 'evaluator')
    return render(request, 'performance_list.html', context)
```
```
<!-- performance_list.html versi aman -->
<!-- {{ eval.feedback }} otomatis dikonversi Django:
     <script>  -> &lt;script&gt;
     <iframe   -> &lt;iframe
     {{ 7*7 }} -> ditampilkan sebagai teks literal, tidak dievaluasi -->
<td class="p-3 max-w-xs">
    <p class="text-sm text-gray-600 truncate">{{ eval.feedback }}</p>
</td>

<!-- performance_detail.html versi aman -->
<div class="bg-gray-50 rounded-lg p-4 text-sm text-gray-700 whitespace-pre-wrap">
    {{ evaluation.feedback }}
</div>
```

iii. Penjelasan Teknik Mitigasi:
    Teknik mitigasi yang diterapkan adalah dengan mengandalkan mekanisme auto-escaping bawaan Django yang aktif secara global pada seluruh template. Tidak ada satu pun penggunaan filter `|safe` atau fungsi `mark_safe()` pada data yang berasal dari input pengguna di seluruh template fitur performance. Ketika Manager menginput feedback yang mengandung karakter berbahaya seperti `<script>`, `<iframe>`, atau ekspresi template seperti `{{ 7*7 }}`, Django secara otomatis mengubah karakter `<` menjadi `&lt;`, `>` menjadi `&gt;`, dan karakter kurung kurawal tidak akan pernah diinterpretasikan sebagai ekspresi template karena data tersebut sudah melalui rendering layer yang aman. Hasilnya, payload hanya ditampilkan sebagai teks literal yang terbaca oleh pengguna, bukan dieksekusi sebagai kode. Hal ini telah diverifikasi oleh empat unit test sekaligus: `test_ci_xss_script_tag_in_feedback_escaped`, `test_ci_html_injection_in_feedback_escaped`, `test_ci_iframe_injection_in_feedback_escaped`, dan `test_ci_ssti_in_feedback_escaped`.

5. Fitur Leave (Manajemen Cuti)

i. Penjelasan Vulnerability:
    Kerentanan yang terdapat fitur Leave adalah CWE-79 (Cross-Site Scripting) dan CWE-94 (Code Injection). Risiko ini muncul karena field `reason` berisi input bebas dari pengguna dan nilainya akan disimpan lalu ditampilkan kembali pada halaman riwayat, detail review, atau daftar pengajuan. Jika input tersebut tidak dibatasi, penyerang dapat menyisipkan payload seperti `<script>alert('XSS')</script>`, tag HTML berbahaya, atau karakter khusus yang mencoba memanipulasi tampilan halaman. Dalam skenario yang lebih buruk, konten berbahaya itu dapat dieksekusi oleh browser saat data dirender kembali, sehingga berpotensi mencuri sesi pengguna, mengubah konten halaman, atau memancing aksi review yang keliru.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
(Contoh implementasi pada fitur Leave: penyimpanan dan penampilan reason)

Sebelum (Vulnerable)
```
reason = request.POST.get('reason', '')
LeaveRequest.objects.create(
    employee=request.user,
    start_date=start_date,
    end_date=end_date,
    reason=reason,
)
```

Sesudah (Secure)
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

iii. Penjelasan Teknik Mitigasi:
    Mitigasi pada fitur Leave dilakukan dengan dua lapis pengamanan. Pertama, input `reason` dibersihkan di sisi server melalui `_sanitize_reason()` sebelum disimpan ke database. Proses ini menghapus karakter tersembunyi, merapikan spasi, dan mencegah payload berbahaya masuk ke data yang disimpan. Kedua, saat data ditampilkan kembali, fungsi `_attach_safe_reason()` memastikan nilai `reason` selalu dilewatkan ke `escape()` sehingga karakter seperti `<`, `>`, dan tanda kutip tidak dianggap sebagai HTML atau script, melainkan sebagai teks biasa. Dengan pola ini, walaupun pengguna mencoba mengirim payload berbahaya, isi pengajuan cuti hanya akan tampil sebagai string mentah yang aman dibaca di halaman riwayat maupun halaman review.


### Broken Authentication

1. Fitur Manage User Account dan Profil

i. Penjelasan Vulnerability:

Serangan ini terjadi ketika aplikasi tidak menangani proses autentikasi dan penyimpanan kata sandi dengan baik. Misalnya, jika password disimpan dalam bentuk teks asli (plaintext) atau menggunakan algoritma hashing yang sudah lemah dan mudah dipecahkan seperti MD5 atau SHA1. Dalam kondisi seperti ini, jika database berhasil diakses oleh pihak yang tidak berwenang, seluruh akun pengguna bisa langsung diambil alih tanpa perlu adanya suatu usaha tambahan. Selain itu, masalah juga bisa muncul jika sistem autentikasi memiliki celah, seperti mekanisme login yang dapat dibypass atau pengelolaan session yang tidak aman sehingga pengguna lain dapat mengakses akun tanpa izin. Kerentanan ini berkaitan dengan beberapa kategori dalam CWE, yaitu  CWE-256 (Plaintext Storage of Password), yaitu kondisi ketika password disimpan dalam bentuk teks asli tanpa perlindungan sehingga sangat mudah disalahgunakan jika database bocor, CWE-916 (Use of Password Hash With Insufficient Computational Effort) yang menunjukkan penggunaan algoritma hashing yang lemah atau terlalu cepat sehingga mudah dipecahkan oleh penyerang, CWE-307 (Improper Restriction of Excessive Authentication Attempts) yaitu ketika sistem tidak membatasi jumlah percobaan login sehingga memungkinkan terjadinya brute force attack, CWE-613 (Insufficient Session Expiration) yang terjadi ketika session pengguna tidak dikelola dengan baik, misalnya tidak diakhiri setelah logout atau dibiarkan aktif terlalu lama sehingga berisiko disalahgunakan oleh pihak lain. Selain itu, juga terdapat CWE-306 (Missing Authentication for Critical Function) yang menggambarkan kondisi di mana fitur penting dalam sistem dapat diakses tanpa proses autentikasi yang memadai dan CWE-204 (Observable Response Discrepancy) yang terjadi ketika aplikasi memberikan respon yang berbeda untuk kondisi login yang berbeda, misalnya "username tidak ditemukan" dan "password salah" sehingga penyerang dapat menebak akun yang valid melalui teknik user enumeration.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):

Sebelum (Vulnerable)

Kode ini vulnerable karena password disimpan langsung dari input pengguna tanpa hashing. Selain itu, halaman profil dan manage_account juga tidak memiliki proteksi autentikasi sehingga pengguna yang tidak login atau memiliki role yang sesuai tetap berpotensi dapat mengakses fitur penting.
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
    ... (kelanjutannya dapat dilihat di main/views.py)
```

Sesudah (Secure)

Kode menjadi lebih aman karena sistem membatasi percobaan login maksimal lima kali untuk mencegah brute-force attack. Password juga diamankan menggunakan set_password() agar otomatis di-hash oleh Django, sementara decorator @login_required memastikan hanya pengguna terautentikasi yang dapat mengakses halaman profil dan update_session_auth_hash() menjaga sesi tetap aman setelah perubahan password.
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

# harus sudah login dan hanya boleh role admin saja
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
```

iii. Penjelasan Teknik Mitigasi:

Teknik mitigasi yang digunakan untuk menangani Broken Authentication mencakup beberapa lapis keamanan. Untuk mencegah brute-force attack (CWE-307), sistem mencatat alamat IP pengguna dan membatasi percobaan login maksimal sebanyak lima kali menggunakan sistem cache. Jika melebihi batas, akun atau IP akan dikunci sementara selama lima menit. Selain itu, sistem juga tidak menampilkan pesan error yang terlalu spesifik, seperti memberi tahu apakah username atau password yang salah untuk memitigasi information exposure CWE-204. Sistem juga tidak menyimpan kata sandi dalam bentuk teks asli, melainkan menggunakan fungsi set_password() bawaan Django yang secara otomatis melakukan hashing menggunakan algoritma kuat, yaitu PBKDF2 yang ditambahkan dengan salt acak untuk menghindari eksploitasi data (CWE-256, CWE-916). Untuk melindungi akses ke halaman sensitif (CWE-306), setiap rute atau fungsi tertentu juga dilindungi dengan decorator @login_required yang memaksa pengguna yang belum terautentikasi untuk kembali ke halaman login dan tidak dapat mengakses halaman tersebut. Prinsip least privilege atau pemberian hak akses minimal juga telah diterapkan secara ketat melalui implementasi Role-Based Access Control (RBAC) melalui adanya atribut role pada class User. Setiap role hanya dapat mengakses endpoint yang sesuai dengan otoritasnya menggunakan decorator khusus seperti @user_passes_test yang digunakan di fitur manage-account, misalnya dengan menerapkan fungsi is_system_admin karena hanya admin yang boleh mengakses fitur tersebut. Untuk mencegah penyalahgunaan sesi yang telah kedaluwarsa (CWE-613), session token beserta seluruh datanya di sisi server akan langsung dihapus saat pengguna melakukan logout dengan mengeksekusi fungsi logout() bawaan Django. Akses secara paksa ke endpoint terproteksi tanpa sesi yang valid pun akan selalu diblokir dan menghasilkan redirect otomatis ke halaman login. Terakhir, untuk menjaga integritas sesi saat ada pembaruan kredensial, fungsi update_session_auth_hash() dipanggil ketika kata sandi diubah, memastikan sesi pengguna saat ini tetap berjalan secara valid tanpa merusak token autentikasinya.

2. Fitur Absensi

i. Penjelasan Vulnerability:

Broken Access Control (CWE-284) terjadi ketika pengguna dapat mengakses data atau fungsi di luar wewenang hak akses (role) mereka. Tanpa validasi otoritas yang tegas, seorang pengguna berstatus 'Employee' mungkin bisa membuka halaman detail absensi rekan kerjanya, atau seorang 'Manager' bisa mengintip data dari tim divisi lain, yang berakibat pada kebocoran informasi pribadi dan pelanggaran kerahasiaan (confidentiality).

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure)

Sebelum (Vulnerable)

```
# views.py (Vulnerable)
@login_required
def attendance_detail(request, pk):
    # Hanya mengecek apakah user login, tanpa memvalidasi role atau hierarki manager
    attendance = Attendance.objects.get(pk=pk)
    return render(request, 'absensi/attendance_detail.html', {'attendance': attendance})
```

Sesudah (Secure)
    
```
# views.py (Secure)
from django.core.exceptions import PermissionDenied
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404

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
```
iii. Penjelasan Teknik Mitigasi:
    
Aplikasi mengimplementasikan prinsip Least Privilege dengan memverifikasi kepemilikan data berdasarkan peran (role) pengguna secara langsung di tingkat controller (view). Sistem memastikan bahwa hanya entitas dengan role 'Manager', 'HR', atau 'Admin' yang dapat masuk ke rute detail absensi. Secara spesifik, jika pengguna adalah 'Manager', sistem akan memeriksa struktur hierarki organisasi (getattr(attendance.employee, 'manager', None) != user) untuk memblokir akses secara eksplisit (HttpResponseForbidden) apabila data absensi tersebut bukan milik bawahan langsungnya.

2. Fitur Absensi

i. Penjelasan Vulnerability:
    Broken Access Control (CWE-284) terjadi ketika pengguna dapat mengakses data atau fungsi di luar wewenang hak akses (role) mereka. Tanpa validasi otoritas yang tegas, seorang pengguna berstatus 'Employee' mungkin bisa membuka halaman detail absensi rekan kerjanya, atau seorang 'Manager' bisa mengintip data dari tim divisi lain, yang berakibat pada kebocoran informasi pribadi dan pelanggaran kerahasiaan (confidentiality).

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure)
Sebelum (Vulnerable)

```
# views.py (Vulnerable)
@login_required
def attendance_detail(request, pk):
    # Hanya mengecek apakah user login, tanpa memvalidasi role atau hierarki manager
    attendance = Attendance.objects.get(pk=pk)
    return render(request, 'absensi/attendance_detail.html', {'attendance': attendance})
```

Sesudah (Secure)
    
```
# views.py (Secure)
from django.core.exceptions import PermissionDenied
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404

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
```
iii. Penjelasan Teknik Mitigasi:
    Aplikasi mengimplementasikan prinsip Least Privilege dengan memverifikasi kepemilikan data berdasarkan peran (role) pengguna secara langsung di tingkat controller (view). Sistem memastikan bahwa hanya entitas dengan role 'Manager', 'HR', atau 'Admin' yang dapat masuk ke rute detail absensi. Secara spesifik, jika pengguna adalah 'Manager', sistem akan memeriksa struktur hierarki organisasi (getattr(attendance.employee, 'manager', None) != user) untuk memblokir akses secara eksplisit (HttpResponseForbidden) apabila data absensi tersebut bukan milik bawahan langsungnya.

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

i. Penjelasan Vulnerability:
    Broken Authentication pada fitur ini mencakup dua kerentanan sekaligus. Pertama adalah CWE-306 (Missing Authentication for Critical Function), yaitu kondisi di mana endpoint pembuatan dan pembacaan penilaian dapat diakses tanpa login sama sekali. Kedua adalah pelanggaran prinsip least privilege yang berkaitan dengan CWE-285 (Improper Authorization), yaitu kondisi di mana seorang Employee biasa dapat mengakses atau bahkan membuat penilaian yang seharusnya hanya menjadi hak Manager, HR, atau Admin. Selain itu, tanpa pemfilteran data yang ketat, seorang Employee dapat melihat seluruh penilaian kinerja karyawan lain, padahal seharusnya hanya boleh membaca penilaian miliknya sendiri.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
    (Contoh implementasi pada fitur 4: performance_create dan performance_list)

Sebelum (Vulnerable)
    Tidak ada pengecekan autentikasi maupun otorisasi role. Siapapun, bahkan tanpa login, bisa POST ke endpoint pembuatan penilaian dan seluruh data evaluasi semua karyawan ditampilkan ke siapapun.
```
# views.py versi rentan
def performance_create(request):
    if request.method == 'POST':
        employee_id = request.POST.get('employee')
        employee = User.objects.get(userId=employee_id)
        PerformanceEvaluation.objects.create(
            employee=employee,
            evaluator=request.user,  # bisa error jika anonymous
            period=request.POST.get('period'),
            rating=int(request.POST.get('rating')),
            feedback=request.POST.get('feedback'),
        )
    return render(request, 'performance_form.html', {})

def performance_list(request):
    # semua evaluasi semua karyawan ditampilkan ke siapapun
    evaluations = PerformanceEvaluation.objects.all()
    return render(request, 'performance_list.html', {'evaluations': evaluations})
```

Sesudah (Secure)
    Decorator `@login_required` dipasang di seluruh view performance. Di dalam view, role dicek secara eksplisit dan query database selalu di-filter berdasarkan `request.user` dari session aktif.
```
# views.py versi aman
@login_required(login_url='login')
def performance_create(request):
    user = request.user
    # least privilege: hanya Manager/HR/Admin yang boleh membuat penilaian
    if user.role not in EVALUATOR_ROLES:
        messages.error(request, "Akses ditolak. Hanya Manager/HR/Admin yang dapat membuat penilaian.")
        return redirect('performance_list')
    # ...
    # manager hanya boleh nilai karyawan yang langsung di bawahnya
    if user.role == 'Manager' and employee.manager != user:
        messages.error(request, "Anda hanya dapat menilai karyawan yang berada di bawah Anda.")
        return redirect('performance_list')

@login_required(login_url='login')
def performance_list(request):
    user = request.user
    if user.role in EVALUATOR_ROLES:
        # manager hanya lihat evaluasi yang dia buat sendiri
        evaluations = PerformanceEvaluation.objects.filter(evaluator=user)
    else:
        # employee hanya lihat evaluasi milik dirinya (filter by session user)
        evaluations = PerformanceEvaluation.objects.filter(employee=user)
    return render(request, 'performance_list.html', context)
```

iii. Penjelasan Teknik Mitigasi:
    Mitigasi diterapkan dalam dua lapis pertahanan. Lapis pertama adalah penggunaan decorator `@login_required(login_url='login')` pada seluruh view performance yang memastikan pengguna yang belum terautentikasi akan langsung diarahkan ke halaman login sehingga tidak ada satu pun endpoint yang bisa diakses secara anonim (CWE-306). Lapis kedua adalah penerapan prinsip least privilege di dalam logika view itu sendiri, yaitu pembuatan penilaian (*write access*) hanya diizinkan untuk role Manager, HR, dan Admin. Employee yang mencoba mengakses `performance_create` akan langsung diredirect. Selain itu, seorang Manager hanya dapat menilai karyawan yang terdaftar sebagai subordinat langsungnya (`employee.manager == user`) sehingga tidak ada privilege escalation horizontal antar-Manager. Di sisi pembacaan data (*read access*), query ke database selalu di-filter ketat berdasarkan objek `request.user` dari session aktif sehingga tidak ada risiko kebocoran data antarpengguna. Hal ini telah diverifikasi oleh unit test `test_lp_employee_cannot_GET_performance_create`, `test_lp_employee_cannot_POST_performance_create`, `test_lp_employee_sees_only_own_evaluations_in_list`, dan `test_lp_manager_cannot_evaluate_non_subordinate`.

5. Fitur Leave (Manajemen Cuti)

i. Penjelasan Vulnerability:
    Kerentanan yang terdapat pada fitur Leave adalah CWE-352 (Cross-Site Request Forgery) serta CWE-306 dan CWE-285/CWE-862 yang berkaitan dengan akses ke fungsi penting tanpa kontrol otorisasi yang cukup. Risiko ini muncul ketika endpoint review, approve, reject, atau delete dapat dipanggil hanya dengan mengetahui URL atau mengirim request POST, tanpa memastikan bahwa permintaan tersebut benar-benar berasal dari user yang sah. Dalam kondisi seperti ini, browser user yang sedang login bisa dipaksa mengirim request berbahaya dari halaman eksternal, atau user yang tidak berwenang dapat mencoba mengubah status pengajuan milik orang lain. Dampaknya cukup serius karena status cuti bisa diubah tanpa persetujuan yang benar, sehingga alur approval perusahaan menjadi tidak valid dan data operasional karyawan bisa dimanipulasi.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
(Contoh implementasi pada fitur Leave: update status dan delete request)

Sebelum (Vulnerable)
```
def update_leave_status(request, leave_id, action):
    leave_request = LeaveRequest.objects.get(id=leave_id)
    leave_request.status = action
    leave_request.save()

def delete_leave_request(request, leave_id):
    leave_request = LeaveRequest.objects.get(id=leave_id)
    leave_request.delete()
```

Sesudah (Secure)
```
@login_required(login_url='login')
def update_leave_status(request, leave_id, action):
    if request.method != 'POST':
        messages.error(request, 'Metode tidak diizinkan.')
        return redirect('pengajuan_cuti')

    leave_request = get_object_or_404(LeaveRequest, id=leave_id)

    if not (_is_hr(request.user) or (_is_manager(request.user) and leave_request.employee.manager == request.user)):
        messages.error(request, 'Anda tidak berhak mereview pengajuan ini.')
        return redirect('pengajuan_cuti')

    if leave_request.status != 'Pending':
        messages.error(request, 'Pengajuan ini sudah diproses sebelumnya.')
        return redirect('pengajuan_cuti')
```

iii. Penjelasan Teknik Mitigasi:
    Mitigasi pada fitur Leave dilakukan dengan kombinasi autentikasi, pembatasan method, pemeriksaan otorisasi, dan validasi status data. Decorator `@login_required` memastikan hanya user yang sudah login yang bisa mengakses endpoint perubahan data. Lalu, pengecekan `request.method != 'POST'` menolak aksi yang tidak sesuai alur submit form, sehingga request sembarang tidak bisa langsung memodifikasi data. Setelah itu, sistem memverifikasi kepemilikan dan peran pengguna melalui `_is_hr(request.user)` atau `_is_manager(request.user)` dengan relasi ke `leave_request.employee.manager`, sehingga hanya HR atau manager yang benar-benar bertanggung jawab yang dapat memproses pengajuan. Terakhir, pemeriksaan status `Pending` mencegah data yang sudah disetujui atau ditolak diproses ulang. Dengan lapisan ini, request palsu dari luar domain maupun percobaan akses oleh user yang tidak berwenang akan ditolak sebelum perubahan status dijalankan.

### CSRF (Cross-Site Request Forgery)

1. Fitur Manage User Account dan Profil

i. Penjelasan Vulnerability:

Serangan ini terjadi ketika aplikasi tidak bisa membedakan apakah sebuah permintaan benar-benar dikirim oleh pengguna atau dipaksa untuk dikirimkan oleh pihak lain yang bukan pengguna aslinya. Dalam kondisi ini, penyerang bisa memanfaatkan sesi pengguna yang masih aktif atau kondisi pengguna yang sudah login untuk mengirimkan permintaan berbahaya ke server, misalnya mengubah data atau melakukan aksi tertentu tanpa sepengetahuan pengguna. Kerentanan ini termasuk dalam CWE-352, yaitu serangan yang mengeksploitasi kepercayaan aplikasi terhadap sesi pengguna tanpa memastikan keaslian permintaan tersebut.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):

Sebelum

Form ini rentan terhadap serangan CSRF karena tidak memiliki token verifikasi sehingga penyerang dapat memalsukan request penghapusan user dari situs lain tanpa sepengetahuan pengguna.
```
<form method="POST" action="/delete_user/">
    <input type="hidden" name="user_id" id="delete_user_id">
    <button type="submit">Hapus User</button>
</form>
```

Sesudah

Kode menjadi lebih aman karena menggunakan {% csrf_token %} yang memvalidasi bahwa request benar-benar berasal dari aplikasi dan sesi pengguna yang sah sehingga mencegah serangan CSRF.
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

iii. Penjelasan Teknik Mitigasi:

Teknik mitigasi yang diterapkan untuk mengatasi serangan CSRF adalah dengan menggunakan menggunakan tag {% csrf_token %} yang disediakan oleh Django di setiap elemen `<form>` dengan metode POST. Tag ini berfungsi untuk menyisipkan input field tersembunyi yang berisi token kriptografis acak yang unik dan terikat secara spesifik dengan sesi pengguna yang sedang aktif. Ketika formulir disubmit, middleware server akan mencocokkan token yang dikirim dari klien dengan token yang tersimpan di sesi server. Apabila token tersebut tidak cocok, tidak valid, atau tidak ada sama sekali, seperti pada kasus ketika penyerang mencoba mengirimkan request dari situs eksternal, maka server akan langsung menolak permintaan tersebut sehingga aksi yang merugikan tidak dapat dijalankan.

2. Fitur Absensi

i. Penjelasan Vulnerability:
    CSRF (CWE-352) adalah serangan yang memaksa browser pengguna terautentikasi untuk mengirimkan request yang tidak diinginkan ke aplikasi web. Dalam konteks absensi, penyerang dapat memancing karyawan yang sedang login untuk mengklik tautan di situs luar. Tanpa perlindungan CSRF, situs luar tersebut dapat memicu request POST untuk melakukan Clock In atau Clock Out palsu atas nama karyawan tersebut.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):

Sebelum (Vulnerable)
```
# views.py (Vulnerable)
@login_required
def clock_in(request):
    if request.method == 'POST':
        # Menerima request POST tanpa validasi token origin
        attendance = Attendance(employee=request.user, date=timezone.localdate())
        attendance.save()
        return redirect('absensi:my_attendance')
```

Sesudah (Secure)
```
# views.py (Secure)
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods

@login_required
@csrf_protect          # Verifikasi CSRF token di sisi server
@require_http_methods(["GET", "POST"])
def clock_in(request):
    """
    View Clock In karyawan.
    Security:
    - [3a, 3b] @csrf_protect memastikan CSRF token diverifikasi server-side
    """
    today = timezone.localdate()
    # ...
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
            attendance.save() 
            # ...
```
iii. Penjelasan Teknik Mitigasi:
    Sistem memastikan keaslian setiap request perubahan status (Clock In/Out) dengan menyematkan dekorator @csrf_protect pada fungsi pemrosesan. Dekorator ini memaksa backend untuk melakukan verifikasi silang (mencocokkan token unik terenkripsi yang ada di dalam form dengan token yang disimpan pada session cookie pengguna). Jika token tidak cocok atau tidak ada (yang pasti terjadi jika request berasal dari situs eksternal penyerang), sistem akan menolak request tersebut secara permanen.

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

4. Fitur Performance Evaluation

i. Penjelasan Vulnerability:
    Cross-Site Request Forgery (CWE-352) pada fitur ini dapat terjadi jika form pembuatan penilaian tidak dilindungi token CSRF. Penyerang dapat membuat halaman HTML berbahaya di domain lain yang secara otomatis mengirimkan POST request ke endpoint `/performance/create/` menggunakan sesi Manager yang sedang aktif di browser korban. Hasilnya, penilaian palsu dapat dibuat atas nama Manager tersebut tanpa sepengetahuannya, yang berpotensi merusak integritas data penilaian kinerja karyawan di perusahaan.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
    (Contoh implementasi pada fitur 4: performance_form.html)

Sebelum (Vulnerable)
    Form POST tidak memiliki token CSRF sama sekali. Server tidak dapat membedakan apakah request berasal dari halaman aplikasi yang sah atau dari situs eksternal yang dipaksakan.
```
<!-- performance_form.html versi rentan -->
<form method="POST" action="/performance/create/">
    <select name="employee">...</select>
    <input type="text" name="period">
    <select name="rating">...</select>
    <textarea name="feedback"></textarea>
    <button type="submit">Simpan Penilaian</button>
</form>
```

Sesudah (Secure)
    Tag `{% csrf_token %}` disisipkan di dalam form. Middleware Django memverifikasi token pada setiap POST request sebelum diproses.
```
<!-- performance_form.html versi aman -->
<form method="POST">
    {% csrf_token %}
    <select name="employee">...</select>
    <input type="text" name="period">
    <select name="rating">...</select>
    <textarea name="feedback"></textarea>
    <button type="submit">Simpan Penilaian</button>
</form>
```
```
# django settings.py CsrfViewMiddleware aktif secara default
MIDDLEWARE = [
    # ...
    'django.middleware.csrf.CsrfViewMiddleware',  # verifikasi token di sisi server
    # ...
]
```

iii. Penjelasan Teknik Mitigasi:
    Sistem mencegah serangan CSRF dengan menerapkan Synchronizer Token Pattern bawaan Django. Tag `{% csrf_token %}` disisipkan pada `performance_form.html` yang merupakan satu-satunya form write (POST) pada fitur ini. Saat form dirender, Django menyisipkan sebuah `<input type="hidden">` berisi nilai token unik yang dibuat menggunakan hash kriptografi dan terikat secara spesifik pada session pengguna yang sedang aktif. Middleware `CsrfViewMiddleware` kemudian memverifikasi setiap POST request yang masuk dengan mencocokkan token tersebut. Sebuah situs eksternal tidak mungkin membaca atau menebak token ini karena terhalang oleh aturan Same-Origin Policy pada browser, sehingga request palsu dari domain lain akan selalu gagal. Jika token tidak ada, tidak cocok, atau dimanipulasi, server langsung merespons dengan HTTP 403 Forbidden dan request tidak diproses sama sekali. Hal ini telah diverifikasi oleh dua unit test: `test_csrf_token_present_on_performance_form` (memastikan token hadir di HTML) dan `test_csrf_invalid_token_rejected_on_performance_create` (memastikan token palsu ditolak dengan 403).

5. Fitur Leave (Manajemen Cuti)

i. Penjelasan Vulnerability:
    Kerentanan yang relevan pada fitur Leave adalah CWE-352 (Cross-Site Request Forgery). Risiko ini muncul ketika aplikasi menerima request perubahan data hanya berdasarkan status login pengguna, tanpa memastikan bahwa request tersebut benar-benar berasal dari halaman internal aplikasi. Pada fitur cuti, aksi seperti mengirim pengajuan, menghapus data, atau melakukan review pengajuan bisa menjadi target serangan jika form tidak dilindungi token CSRF. Dalam skenario serangan, user yang sedang login dapat diarahkan ke halaman eksternal yang secara diam-diam mengirim request POST ke aplikasi target. Akibatnya, tindakan seperti penghapusan pengajuan atau pengiriman request palsu dapat dijalankan tanpa sepengetahuan user, sehingga integritas data cuti menjadi terganggu.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
(Contoh implementasi pada fitur Leave: form pengajuan dan form hapus)

Sebelum (Vulnerable)
```
<form method="POST" action="{% url 'delete_leave' leave.id %}">
    <button type="submit">Hapus</button>
</form>
```

Sesudah (Secure)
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

iii. Penjelasan Teknik Mitigasi:
    Mitigasi pada fitur Leave dilakukan dengan menerapkan Synchronizer Token Pattern melalui tag `{% csrf_token %}` di setiap form yang melakukan perubahan data. Saat token ini disisipkan, Django otomatis membuat nilai acak yang terikat pada session pengguna aktif dan memverifikasinya lewat CsrfViewMiddleware pada setiap request POST. Jika token tidak tersedia, tidak cocok, atau request dikirim dari situs lain yang tidak memiliki akses ke token tersebut, server akan langsung menolak permintaan dengan respons 403. Dengan mekanisme ini, request palsu yang mencoba memanfaatkan sesi login user tidak dapat mengeksekusi aksi create, delete, maupun review pada pengajuan cuti.

### SQL/Database Injection

1. Fitur Manage User Account dan Profil

i. Penjelasan Vulnerability:

Serangan ini terjadi ketika aplikasi langsung memasukkan input dari pengguna ke dalam query database tanpa adanya pengecekan yang memadai. Biasanya hal ini terjadi karena query dibuat dengan cara menggabungkan string secara langsung atau menggunakan teknik string concatenation. Penyerang bisa saja memanfaatkan celah ini dengan memasukkan karakter atau potongan query tertentu, misalnya ' untuk mengubah maksud dari query tersebut. Akibatnya, query yang seharusnya hanya mengambil data tertentu bisa berubah menjadi mengambil semua data, melewati proses login, atau bahkan mengakses informasi sensitif dari tabel lain. Kondisi seperti ini dikenal sebagai SQL Injection (CWE-89) yaitu ketika input dari pengguna tidak ditangani dengan aman sehingga dapat memengaruhi cara query database dijalankan.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):

Sebelum

Kode ini rentan terhadap SQL Injection karena input pengguna langsung dimasukkan ke query SQL menggunakan string formatting sehingga penyerang dapat menyisipkan query berbahaya seperti ' OR '1'='1.
```
def search_user(request):
    search_query = request.GET.get('q')
    # memungkinkan karakter ' OR '1'='1 untuk masuk
    query = f"SELECT * FROM users WHERE full_name LIKE '%{search_query}%'"
    cursor.execute(query)
```

Sesudah

Kode menjadi lebih aman karena menggunakan Django ORM dan objek Q sehingga input pengguna diproses secara aman melalui parameterized query dan tidak dieksekusi langsung sebagai perintah SQL.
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

iii. Penjelasan Teknik Mitigasi:

Teknik mitigasi yang digunakan untuk serangan SQL Injection adalah dengan menghindari eksekusi perintah raw SQL strings yang digabungkan dengan input pengguna. Sistem sepenuhnya menggunakan Django Object-Relational Mapping (ORM) untuk berkomunikasi dengan database. Saat melakukan pencarian menggunakan metode `.filter()` yang dikombinasikan dengan objek Q untuk kondisi OR, Django di belakang layar akan secara otomatis mengonversi operasi ini menjadi parameterized queries atau prepared statements. Dengan mekanisme ini, input apapun yang dimasukkan pengguna, termasuk karakter ' atau sintaks operasi SQL berbahaya akan diperlakukan secara ketat sebagai nilai data biasa atau literal data, bukan sebagai instruksi eksekusi sehingga memastikan logika perintah SQL tetap aman dan tidak dapat dimanipulasi.

2. Fitur Absensi  

i. Penjelasan Vulnerability:
    SQL Injection (CWE-89) terjadi ketika input pengguna digunakan untuk merakit perintah SQL secara manual (penggabungan string). Apabila fungsi riwayat absensi dibangun menggunakan raw SQL, karyawan dapat menyisipkan perintah SQL ilegal melalui parameter URL atau kolom input (seperti manipulasi user_id = '1 OR 1=1'), yang dapat mengakibatkan penyerang membaca, memodifikasi, atau menghancurkan seluruh basis data tabel absensi.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):

Sebelum (Vulnerable)
```
# views.py (Vulnerable)
@login_required
def my_attendance(request):
    # Rentan karena menggabungkan string langsung ke perintah SQL
    raw_query = f"SELECT * FROM absensi_attendance WHERE employee_id = '{request.user.id}'"
    attendances = Attendance.objects.raw(raw_query)
    # ...
```

Sesudah (Secure)
```
# views.py (Secure)
@login_required
@require_http_methods(["GET"])
def my_attendance(request):
    """
    Tampilkan riwayat absensi karyawan yang sedang login.

    [Least Privilege] Filter ketat berdasarkan request.user —
    karyawan tidak bisa melihat data karyawan lain.
    """
    today = timezone.localdate()
    # [4a] Semua DB operation menggunakan Django ORM, tidak ada raw SQL
    base_attendances = Attendance.objects.filter(employee=request.user)
    
    today_attendance = base_attendances.filter(date=today).first()
    
    attendances = base_attendances.order_by('-date')[:30] 

    return render(request, 'absensi/my_attendance.html', {
        'attendances': attendances,
        'today_attendance': today_attendance,
        'today': today,
    })
```
iii. Penjelasan Teknik Mitigasi:
    Aplikasi mencegah SQL Injection dengan tidak pernah memberikan toleransi pada penggunaan Raw SQL. Sistem mendelegasikan seluruh interaksi ke basis data melalui Django ORM (Object-Relational Mapping). Perintah seperti .filter(employee=request.user) secara otomatis menggunakan parameterized queries (kueri terparameterisasi) di tingkat koneksi (driver database). Dengan struktur ini, sistem basis data akan selalu menganggap input apapun murni sebagai nilai data (parameter) dan bukan sebagai bagian dari instruksi syntax SQL.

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

4. Fitur Performance Evaluation

i. Penjelasan Vulnerability:
    SQL Injection (CWE-89) pada fitur ini dapat terjadi jika query database dibangun dengan cara menggabungkan string dari input pengguna secara langsung (string concatenation). Pada fitur performance, data seperti `employee_id`, `period`, dan `feedback` yang berasal dari form pengguna berpotensi dijadikan vektor serangan. Sebagai contoh, jika penyerang mengirimkan nilai `period` berupa `Q1 2026'; DROP TABLE main_performanceevaluation; --`, seluruh tabel data evaluasi bisa dihapus permanen dari database. Selain itu, pada operasi SELECT, payload seperti `' OR '1'='1' --` dapat digunakan untuk mengekstrak data seluruh karyawan alih-alih hanya data yang dimaksud.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
    (Contoh implementasi pada fitur 4: performance_list dan performance_create)

Sebelum (Vulnerable)
    Raw SQL dengan f-string langsung menggabungkan input pengguna ke dalam perintah SQL. Penyerang bisa menyisipkan karakter khusus untuk mengubah logika atau menghancurkan database.
```
# views.py versi rentan
def performance_list(request):
    user_id = request.user.id
    # raw SQL dengan string concatenation sangat berbahaya
    query = f"SELECT * FROM main_performanceevaluation WHERE employee_id = '{user_id}'"
    with connection.cursor() as cursor:
        cursor.execute(query)
        rows = cursor.fetchall()
    return render(request, 'performance_list.html', {'rows': rows})

def performance_create(request):
    employee_id = request.POST.get('employee')
    period = request.POST.get('period')
    # penyerang bisa kirim: period = "Q1 2026'; DROP TABLE main_performanceevaluation; --"
    query = f"INSERT INTO main_performanceevaluation (employee_id, period) VALUES ('{employee_id}', '{period}')"
    with connection.cursor() as cursor:
        cursor.execute(query)
```

Sesudah (Secure)
    Seluruh operasi database menggunakan Django ORM. Tidak ada satu pun raw SQL atau string concatenation dalam kode fitur ini.
```
# views.py versi aman, hanya menggunakan Django ORM
@login_required(login_url='login')
def performance_list(request):
    user = request.user
    if user.role in EVALUATOR_ROLES:
        # ORM .filter() menghasilkan parameterized query secara otomatis
        # SQL yang dihasilkan: SELECT ... WHERE evaluator_id = %s (nilai di-bind terpisah)
        evaluations = PerformanceEvaluation.objects.filter(
            evaluator=user
        ).select_related('employee', 'evaluator')
    else:
        # filter by session user (tidak ada string concatenation apapun)
        evaluations = PerformanceEvaluation.objects.filter(
            employee=user
        ).select_related('employee', 'evaluator')

@login_required(login_url='login')
def performance_create(request):
    # ... validasi ...
    # ORM .create() -> semua nilai di-escape dan di-bind sebagai parameter terpisah
    PerformanceEvaluation.objects.create(
        employee=employee, # objek model, bukan string mentah
        evaluator=user,
        period=period, # Django ORM memastikan nilai ini tidak bisa "kabur" ke SQL
        rating=rating_int, # sudah divalidasi sebagai integer 1-5
        feedback=feedback,
    )
```

iii. Penjelasan Teknik Mitigasi:
    Teknik mitigasi yang digunakan adalah dengan menggunakan Django ORM secara eksklusif untuk seluruh operasi database, mulai dari SELECT (via `.filter()`, `.get()`, `.select_related()`), INSERT (via `.create()`), hingga EXISTS (via `.exists()`). Django ORM di balik layar secara otomatis menghasilkan parameterized queries atau prepared statements, di mana nilai input pengguna dipisahkan sepenuhnya dari struktur perintah SQL. Dengan demikian, meskipun pengguna memasukkan karakter berbahaya seperti `'`, `--`, atau `; DROP TABLE`, karakter-karakter tersebut hanya diperlakukan sebagai nilai data literal, bukan sebagai instruksi SQL. Tidak ada satu pun penggunaan `cursor.execute()` dengan f-string, `raw()` query, atau string concatenation dalam kode fitur ini, sebagaimana telah diverifikasi secara otomatis oleh unit test whitebox `test_sqli_orm_whitebox_performance_views` dan `test_sqli_performance_list_search_no_data_leak`.

5. Fitur Leave (Manajemen Cuti)

i. Penjelasan Vulnerability:
    Kerentanan yang terdapat fitur Leave adalah CWE-89 (SQL Injection). Risiko ini muncul ketika aplikasi menyusun query database secara manual dengan cara menggabungkan string dari input pengguna. Pada fitur cuti, data seperti `request.user.id` atau parameter filter lain sangat berbahaya jika dimasukkan langsung ke dalam query SQL mentah, karena penyerang dapat mencoba menyisipkan karakter khusus atau payload tertentu untuk mengubah logika query. Dampaknya, data pengajuan cuti yang seharusnya hanya menampilkan milik user tertentu bisa berubah menjadi menampilkan data semua karyawan, bahkan pada kondisi tertentu dapat dimanfaatkan untuk memanipulasi isi query dan mengakses informasi sensitif yang tidak semestinya terlihat.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):
(Contoh implementasi pada fitur Leave: pengambilan data pengajuan cuti)

Sebelum (Vulnerable)
```
query = f"SELECT * FROM leave_request WHERE employee_id = {request.user.id}"
```

Sesudah (Secure)
```
personal_requests = list(_base_leave_queryset().filter(employee=request.user))
team_requests = list(_base_leave_queryset().filter(employee__manager=request.user)) if _is_manager(request.user) else []
pending_requests = list(_base_leave_queryset().filter(status='Pending'))
```

iii. Penjelasan Teknik Mitigasi:
    Mitigasi pada fitur Leave dilakukan dengan menggunakan Django ORM untuk seluruh akses data, bukan raw SQL string yang digabung manual. Query seperti `.filter(employee=request.user)`, `.filter(employee__manager=request.user)`, dan `.filter(status='Pending')` akan diterjemahkan oleh Django menjadi parameterized query di level database, sehingga nilai input diperlakukan sebagai data biasa, bukan bagian dari sintaks SQL. Selain itu, `_base_leave_queryset()` membantu menjaga struktur query tetap konsisten dan efisien melalui `select_related('employee', 'reviewed_by')`, tanpa perlu menulis query mentah yang berisiko. Dengan pendekatan ini, input pengguna tidak dapat mengubah bentuk query, akses data tetap terkontrol, dan risiko SQL Injection pada fitur Leave dapat ditekan secara signifikan.

## Screenshot Aplikasi
![alt text](image/login.png)
![alt text](image/profil.png)
![alt text](image/manage.png)
![alt text](image/absensi_admin.png)
![alt text](image/absensi_clock_in.png)
![alt text](image/absensi_clock_out.png)
![alt text](image/absensi_detail.png)
![alt text](image/absensi_my_list.png)
![alt text](image/absensi_my_list_after_clock_out.png)
![alt text](image/performance_list.png)
![alt text](image/performance_create.png)
![alt text](image/performance_detail.png)
![alt text](image/performance_edit.png)
![alt text](image/performance_delete.png)
![alt text](image/pengajuan_cuti-form.png)
![alt text](image/pengajuan_cuti-riwayat_pribadi.png)
![alt text](image/pengajuan_cuti-riwayat_tim.png)
![alt text](image/pengajuan_cuti-riwayat_semua.png)
![alt text](image/pengajuan_cuti-approve_reject.png)
![alt text](image/payroll_generate.png)
![alt text](image/payroll_approval.png)
![alt text](image/payroll_update_list.png)
![alt text](image/payroll_update_form.png)
![alt text](image/payroll_my_payrolls.png)
![alt text](image/payroll_payslip_list.png)
![alt text](image/payroll_payslip_detail.png)

## Hasil Test-Case

1. TC-SQLi-01  
![alt text](image/sqli-01-pma.png)

2. TC-SQLi-02  
![alt text](image/sqli-02-pma.png)
![alt text](image/sqli-02-performance.png)

3. TC-SQLi-03  
![alt text](image/sqli-03-pma.png)
![alt text](image/sqli-03-performance.png)

4. TC-SQLi-04j  
![alt text](image/sqli-04-performance.png)

5. TC-CI-01  
![alt text](image/ci-01-cuti.png)
![alt text](image/ci-01-performance.png)
![alt text](image/ci-01-absensi.png)

6. TC-CI-02  
![alt text](image/ci-02-pma.png)
![alt text](image/ci-02-performance.png)
![alt text](image/ci-02-absensi.png)

7. TC-CI-03  
![alt text](image/ci-03-pma.png)
![alt text](image/ci-03-performance.png)
![alt text](image/ci-03-absensi.png)

8. TC-CI-04j  
![alt text](image/ci-04-pma.png)
![alt text](image/ci-04-performance.png)

9. TC-BA-01  
![alt text](image/ba-01-pma.png)

10. TC-BA-02  
![alt text](image/ba-02-pma.png)

11. TC-BA-03  
![alt text](image/ba-03-pma.png)

12. TC-BA-04  
![alt text](image/ba-04-pma.png)
![alt text](image/ba-04-performance.png)
![alt text](image/ba-04-absensi.png)

13. TC-BA-05  
![alt text](image/ba-05-pma.png)

14. TC-CSRF-01  
![alt text](image/csrf-01-payroll.png)
![alt text](image/csrf-01-pma.png)
![alt text](image/csrf-01-performance.png)
![alt text](image/csrf-01-absensi.png)

15. TC-CSRF-02  
![alt text](image/csrf-02-payroll.png)
![alt text](image/csrf-02-pma.png)
![alt text](image/csrf-02-performance.png)
![alt text](image/csrf-02-absensi.png)

16. TC-CSRF-03  
![alt text](image/csrf-03-absensi.png)
![alt text](image/csrf-03-payroll.png)

17. TC-CSRF-04j  
![alt text](image/csrf-04j-payroll.png)
![alt text](image/csrf-04-performance.png)

Selain dari screenshot di atas, hal ini juga dapat dibuktikan melalui keberhasilan testcase pada unit test yang terdapat di file tests.py pada masing-masing fitur atau aplikasi. Contohnya, pengujian pada main/tests.py yang mencakup fitur manage account dan profil telah menunjukkan bahwa seluruh fungsi berjalan sesuai dengan yang diharapkan.

# Petunjuk Instalasi
1. Buka repository GitHub berikut: https://github.com/nichovesakha81/TK3-StackOverflowed
![alt text](image/langkah_instalasi_1.png)
2. Pada halaman repository, tekan tombol Code berwarna hijau, lalu copy link repository yang tersedia
3. Buka terminal atau command prompt 
4. Pindah ke folder tempat project ingin disimpan menggunakan perintah:
 cd lokasi/folder/yang/diinginkan
5. Clone repository ke komputer lokal menggunakan perintah:
git clone https://github.com/nichovesakha81/TK3-StackOverflowed.git
6. Setelah proses clone selesai, masuk ke folder project:
  cd TK3-StackOverflowed\sistem_HR_payroll
  cd sistem_HR_payroll
7. Buat virtual environment untuk Django dengan memasukkan perintah:
  python -m venv venv
8. Aktifkan virtual environment:
  Windows:
    venv\Scripts\activate
  Mac/Linux:
    source venv/bin/activate
9. Install seluruh library yang dibutuhkan dari file requirements.txt:
  pip install -r requirements.txt
10. Jalankan migrasi database:
  python manage.py migrate
11. Jalankan server Django:
  python manage.py runserver
12. Setelah server berhasil berjalan, buka browser lalu akses:
  http://127.0.0.1:8000
13. Maka, sekarang anda sudah masuk ke dalam landing page aplikasi kami, yaitu halaman login
![alt text](image/login.png)

# Video Demo dan Penjelasan


