# TK3

## Dokumen Pekerjaan

### Deskripsi Aplikasi

Aplikasi HR & Payroll adalah suatu aplikasi yang dibuat untuk membantu perusahaan dalam menjalankan berbagai fungsi pengelolaan sumber daya manusia yang biasa dilakukan oleh divisi human resource (HR) dan fungsi penggajian secara efisien, aman, dan akurat. Sistem ini bertujuan untuk membuat proses administrasi yang sebelumnya manual menjadi suatu proses yang terintegrasi, cepat, dan otomatis. Dengan adanya aplikasi ini, pihak manajemen dan tim HR dapat memantau data operasional karyawan secara real-time, mengurangi human error dalam perhitungan kompensasi, dan meningkatkan produktivitas perusahaan. Pengembangan aplikasi ini dibagi menjadi lima fitur utama, di mana masing-masing fitur dikembangkan oleh setiap anggota kelompok. Berikut adalah kelima fitur yang telah diimplementasikan : 

1. Fitur Manage User Account dan Profil

   Fitur ini merupakan fitur inti untuk melakukan manajemen pengguna, yaitu membuat pengguna baru (create), membaca informasi tentang pengguna (read), mengubah informasi pengguna (update), dan menghapus pengguna (delete) melalui halaman manage-account. Pembuatan akun dan fungsionalitas fitur ini dibatasi secara ketat berdasarkan peran otorisasi (Role-Based Access Control) yang terdiri dari 5 role valid, yaitu Employee, Manager, HR, Finance, dan Admin. Admin adalah orang yang memiliki hak untuk melakukan CRUD dalam data pengguna, sedangkan role lainnya hanya memiliki hak untuk membaca (read) identitas dan mengubah (update) password masing-masing akun melalui fitur profil tanpa mengubah, menambahkan, atau menghapus data lainnya. Fitur profile dan manage account hanya dapat diakses setelah pengguna melakukan login dengan kredensial masing-masing. Pada proses pembuatan akun, sistem akan secara otomatis memberikan password default berupa password123. Setelah akun berhasil dibuat, pengguna diwajibkan untuk segera mengganti password tersebut melalui halaman profil setelah login demi menjaga keamanan akun. Penggunaan password default ini bersifat sementara karena sistem belum mendukung pengiriman password otomatis melalui email dikarenakan email yang digunakan belum menggunakan email aktif atau valid.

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

### Implementasi Secure Coding
Kelima fitur dalam aplikasi telah menerapkan prinsip secure coding untuk memitigasi berbagai ancaman keamanan yang mungkin terjadi, khususnya Code Injection, Broken Authentication, CSRF, dan SQL Injection. Berikut akan dijelaskan mengenai keempat kerentanan yang diidentifikasi berdasarkan referensi Common Weakness Enumeration (CWE), kode sebelum dan sesudah sebagai perbandingan, dan teknik mitigasi yang dilakukan.

#### Code Injection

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

#### Broken Authentication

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

3. Fitur Payroll

i. Penjelasan Vulnerability:

Broken Access Control (CWE-285) terjadi ketika sistem gagal membatasi hak akses secara efektif, sehingga pengguna dapat mengeksekusi fungsionalitas yang di luar wewenang atau haknya. Dalam sistem Payroll, vulnerability ini sangat berbahaya terutama jika berujung pada terjadinya vulnerability Insecure Direct Object Reference/IDOR (CWE-639). Pada kasus IDOR, penyerang cukup memanipulasi IDOR (seperti payroll_id pada URL) untuk mengintip informasi gaji sensitif milik karyawan lain tanpa terdeteksi oleh sistem.

ii. Snippet Kode Sebelum (Vulnerable) vs Sesudah (Secure):

(Contoh implementasi pada fitur 3: Payroll - fungsi view_payslip)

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
            evaluator=request.user, # bisa error jika anonymous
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

#### CSRF (Cross-Site Request Forgery)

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
    'django.middleware.csrf.CsrfViewMiddleware', # verifikasi token di sisi server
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

#### SQL/Database Injection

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

### Screenshot Aplikasi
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
![alt text](image/payroll_payslip_list.png)
![alt text](image/payroll_payslip_detail.png)

### Hasil Test-Case

1. TC-SQLi-01  
![alt text](image/sqli-01-pma.png)

2. TC-SQLi-02  
![alt text](image/sqli-02-pma.png)
![alt text](image/sqli-02-performance.png)

3. TC-SQLi-03  
![alt text](image/sqli-03-pma.png)
![alt text](image/sqli-03-performance.png)
![alt text](image/sqli-03-payroll-code.png)

4. TC-SQLi-04j  
![alt text](image/sqli-04-performance.png)

5. TC-CI-01  
![alt text](image/ci-01-cuti.png)
![alt text](image/ci-01-performance.png)
![alt text](image/ci-01-absensi.png)
![alt text](image/ci-01-payroll.png)

6. TC-CI-02  
![alt text](image/ci-02-pma.png)
![alt text](image/ci-02-performance.png)
![alt text](image/ci-02-absensi.png)
![alt text](image/ci-02-payroll.png)

7. TC-CI-03  
![alt text](image/ci-03-pma.png)
![alt text](image/ci-03-performance.png)
![alt text](image/ci-03-absensi.png)
![alt text](image/ci-03-payroll.png)

8. TC-CI-04j  
![alt text](image/ci-04-pma.png)
![alt text](image/ci-04-performance.png)

9. TC-BA-01  
![alt text](image/ba-01-pma.png)

10. TC-BA-02  
![alt text](image/ba-02-pma.png)

11. TC-BA-03  
![alt text](image/ba-03-pma.png)
![alt text](image/ba-03-payroll.png)

12. TC-BA-04  
![alt text](image/ba-04-pma.png)
![alt text](image/ba-04-performance.png)
![alt text](image/ba-04-absensi.png)
![alt text](image/ba-04-payroll.png)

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
![alt text](image/csrf-03-payroll.png) -> Bukti sistem menolak request dari luar domain.

17. TC-CSRF-04j  
![alt text](image/csrf-04j-payroll.png) -> Bukti endpoint update payroll berhasil diblokir dari serangan.
![alt text](image/csrf-04-performance.png)

Selain dari screenshot di atas, hal ini juga dapat dibuktikan melalui keberhasilan testcase pada unit test yang terdapat di file tests.py pada masing-masing fitur atau aplikasi. 

Bukti Final Eksekusi Unit Test dan Security Test (150/150 Passed)
![alt text](image/Final-Test-Results-150-OK.png)

## Petunjuk Instalasi
1. Buka repository GitHub berikut: https://github.com/nichovesakha81/50-StackOverflowed.git
2. Pada halaman repository, tekan tombol Code berwarna hijau, lalu copy link repository yang tersedia
3. Buka terminal atau command prompt 
4. Pindah ke folder tempat project ingin disimpan menggunakan perintah:
 cd lokasi/folder/yang/diinginkan
5. Clone repository ke komputer lokal menggunakan perintah:
git clone https://github.com/nichovesakha81/50-StackOverflowed.git
6. Setelah proses clone selesai, masuk ke folder project:
  cd 50-StackOverflowed\sistem_HR_payroll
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

Untuk melakukan testing pada modul/fitur absensi, Anda diharuskan menggunakan versi django yang compatible. Jika anda menggunakan python versi 3.12, anda dapat menggunakan package django yang terdapat di requirements.txt. Namun, jika python anda versi >=3.14, anda diharuskan menggunakan django versi >=5.2 (pip install "django>=5.2,6.0")

Anda tidak dapat melakukan registrasi atau membuat akun sendiri karena seluruh akun hanya dapat dibuat oleh admin. Oleh karena itu, untuk penggunaan awal Anda dapat login menggunakan beberapa akun yang telah disediakan. Sistem memiliki total 5 role, yaitu admin, manager, HR, finance, dan employee. Seluruh akun menggunakan password default yang sama, yaitu password123.

Berikut daftar username yang valid untuk login:

* admin
* manager
* manager2
* hr
* finance
* budi_emp
* siti_emp
* agus_emp

Username merepresentasikan role masing-masing pengguna. Jika ingin login sebagai employee, gunakan akun seperti budi_emp, siti_emp, atau agus_emp. Jika ingin login sebagai manager, gunakan manager atau manager2. Untuk role lainnya dapat menggunakan username yang sesuai, seperti admin, hr, atau finance.

## Video Demo dan Penjelasan
https://youtu.be/vPM3DynTEu4?si=qWfvn69dz4UxUIeq

# TK4

## Laporan Unit Testing

### 1. Introduction
Dokumen ini berisi laporan hasil unit testing yang dilakukan pada aplikasi Sistem HR & Payroll milik kelompok StackOverflowed. Laporan ini dibuat sebagai bagian dari proses pengecekan apakah aplikasi sudah aman dan berjalan sesuai fungsi yang diharapkan, terutama setelah sebelumnya dilakukan pengujian melalui penetration testing. Dalam konteks ini, unit testing tidak hanya dipakai untuk memastikan fitur aplikasi berjalan sesuai, tetapi juga untuk mengecek apakah mekanisme keamanan yang sudah dipasang benar-benar bekerja. Beberapa keamanan yang diuji antara lain perlindungan terhadap SQL Injection, Code Injection/XSS, Broken Authentication, dan CSRF.

### 2. Objective
Tujuan utama unit testing ini adalah memastikan secara otomatis bahwa seluruh mekanisme keamanan di aplikasi sudah berjalan dengan benar dan konsisten. Selain itu, pengujian ini juga bertujuan untuk:

1. Membuktikan bahwa penerapan secure coding di setiap fitur sudah berhasil mengurangi empat jenis kerentanan yang diuji, yaitu Code Injection (XSS/SSTI), Broken Authentication, CSRF, dan SQL/Database Injection.
2. Mengecek bahwa logika bisnis dan aturan akses berdasarkan peran pengguna (Role-Based Access Control/RBAC) sudah sesuai dengan desain aplikasi.
3. Menghasilkan test suite yang bisa dijalankan ulang kapan saja sebagai bagian dari quality assurance di masa depan.
4. Menyediakan dokumentasi terstruktur yang menghubungkan setiap test case dengan kategori kerentanan yang diuji, supaya cakupan pengujian mudah ditelusuri.

### 3. Scope
Bagian ini menjelaskan ruang lingkup dan batasan pengujian unit testing yang dilakukan.
| Deskripsi | Keterangan |
| :--- | :--- |
| Nama Aplikasi | Sistem HR & Payroll Perusahaan |
| URL | http://127.0.0.1:8000/ (Local Environment) |
| Framework Pengujian | Django TestCase (django.test.TestCase), terintegrasi dengan unittest bawaan Python |
| Catatan | Seluruh pengujian dijalankan pada environment lokal menggunakan database SQLite in-memory yang terpisah, sehingga tidak memengaruhi data pada database utama aplikasi. |

#### 3.1. Assessment Attribute(s)

| Parameter | Value | Keterangan |
| :--- | :--- | :--- |
| Testing Approach | White-box & Black-box | Pengujian dilakukan dengan melihat source code secara langsung (white-box) dan juga lewat simulasi request HTTP seperti pengguna biasa (black-box) |
| Target Criticality | Critical | Aplikasi memproses data sensitif seperti data personal karyawan, draf penggajian, dan riwayat absensi |
| Assessment Nature | Comprehensive & Automated | Seluruh test case dijalankan secara otomatis dan dapat diulang dengan hasil yang sama |
| Proof of Concept (PoC) | Attached via test output | Bukti pengujian ditunjukkan lewat hasil eksekusi test suite dan screenshot hasil running test |

#### 3.2. Fitur yang Diuji

| Aplikasi (Django App) | Fitur | Jumlah Test |
| :--- | :--- | :--- |
| `main` | Manage User Account & Payroll | 30 |
| `absensi` | Fitur Absensi | 62 |
| `pengajuan_cuti` | Fitur Leave (Manajemen Cuti) | 26 |
| `performance` | Fitur Performance Evaluation | 19 |
| **Total** | | **150** |

### 4. Summary

Bagian ini merangkum hasil keseluruhan dari proses unit testing yang telah dilakukan pada aplikasi Sistem HR & Payroll.

* **Target URL:** `http://127.0.0.1:8000/` dan seluruh sub-rutenya `/*`
* **Metode:** Automated Testing menggunakan Django Test Framework dengan pendekatan White-box dan Black-box

Dari total **150 unit test** yang dijalankan, **seluruhnya berhasil lulus (PASSED)** tanpa ada failure maupun error. Hasil ini membuktikan bahwa implementasi secure coding pada seluruh fitur aplikasi telah berhasil memitigasi empat kategori kerentanan utama yang diuji.

**Total: 150/150 Tests Passed**

| Kategori Pengujian | Jumlah Test | Status |
| :--- | :--- | :--- |
| **SQL/Database Injection Prevention** | 11 | Passed |
| **Code Injection / XSS / SSTI Prevention** | 15 | Passed |
| **Broken Authentication Mitigation** | 10 | Passed |
| **CSRF Protection** | 13 | Passed |
| **Fungsionalitas & Logika Bisnis** | Sisa test | Passed |

### 5. Metodologi Unit Testing

**Framework:** 
Django TestCase (django.test.TestCase), yang terhubung dengan modul unittest dari Python.

PPengujian unit pada aplikasi ini dirancang agar dapat dijalankan berulang kali tanpa memerlukan konfigurasi ulang. Dengan demikian, hasil pengujian menjadi konsisten dan dapat diulang kapan pun dibutuhkan. Secara umum, pengujian dilakukan dengan dua pendekatan, yaitu:

* **Black-box testing:** 
Pendekatan ini digunakan untuk menguji aplikasi dari sudut pandang pengguna. Pengujian dilakukan dengan mengirim request HTTP ke endpoint tertentu, kemudian memeriksa respons yang dikembalikan oleh aplikasi, seperti status code, isi halaman, redirect, dan data context. Contohnya, pengujian ini memastikan bahwa pengguna yang belum login akan diarahkan ke halaman login, request tanpa token CSRF ditolak, dan payload berbahaya tidak dirender sebagai HTML aktif.

* **White-box testing:** 
Pendekatan ini digunakan untuk memeriksa bagian internal aplikasi secara langsung. Contohnya, memastikan password disimpan dalam bentuk hash, memverifikasi bahwa sanitasi data dilakukan sebelum data disimpan ke database, serta meninjau source code view untuk memastikan tidak ada penggunaan raw SQL yang berbahaya. Dengan cara ini, keamanan tidak hanya terlihat dari output aplikasi, tetapi juga dari cara implementasi kodenya.

Secara teknis, pengujian mencakup beberapa level, yaitu:

* Unit fungsi, misalnya fungsi sanitize_text_input dan validate_notes
* Unit model, misalnya perilaku model.save(), property, dan validasi clean()
* Unit form, misalnya validasi ClockInForm dan ClockOutForm
* View dan integration test, yaitu pengujian request-response melalui Django test client
* End-to-end integration, misalnya alur lengkap clock in hingga clock out

Untuk pengujian CSRF, digunakan Client(enforce_csrf_checks=True) agar validasi token benar-benar aktif selama pengujian berlangsung. Sementara itu, subTest() digunakan untuk menguji banyak payload dalam satu test case tanpa harus menulis test terpisah satu per satu.

Setiap test diberi label kategori seperti 1a, 1b, 3a, 3b, 4a, Least Privilege, dan Input Validation. Label ini digunakan untuk menunjukkan aspek keamanan atau validasi mana yang sedang diuji, sehingga pemetaan antara test case dan kategori kerentanan menjadi lebih mudah dipahami.

**Perintah eksekusi:**

```
python manage.py test --verbosity=2
```

**Konfigurasi test environment:**

* Database yang digunakan adalah SQLite in-memory (file:memorydb_default?mode=memory&cache=shared), sehingga setiap pengujian berjalan secara terisolasi dan tidak memengaruhi database utama aplikasi.
* Seluruh migrasi database diterapkan otomatis sebelum pengujian dimulai, baik untuk aplikasi internal (main, absensi, pengajuan_cuti, performance) maupun modul bawaan Django (auth, contenttypes, admin, sessions).
* Cache dibersihkan dengan cache.clear() pada setiap tearDown untuk mencegah state seperti rate limiting login ikut terbawa ke test case berikutnya.
* Sebelum pengujian dijalankan, system check tidak menemukan masalah apa pun (System check identified no issues (0 silenced)).

### Struktur Test

Pengujian dibagi berdasarkan aplikasi Django yang merepresentasikan masing-masing fitur utama. Total terdapat 150 unit test yang tersebar pada empat aplikasi sebagai berikut:

| Aplikasi (Django App) | Fitur | Jumlah Test | Fokus Pengujian |
| :--- | :--- | :--- | :--- |
| absensi | Fitur Absensi | 62 | Sanitasi dan escaping notes, server-side timestamp, RBAC, XSS, SQL Injection, CSRF |
| main | Fitur Manage Account dan Payroll | 30 | Autentikasi, hashing password, CRUD user, RBAC, Segregation of Duties, IDOR, XSS/SSTI, SQL Injection, CSRF |
| pengajuan_cuti | Fitur Leave (Manajemen Cuti) | 26 | Pengajuan dan review cuti, sanitasi reason, RBAC, validasi status, XSS, CSRF |
| performance | Fitur Performance Evaluation | 19 | Pembuatan dan pembacaan penilaian, least privilege, escaping feedback, SSTI, SQL Injection, CSRF |
| **Total** | | **150** | |

Rincian kelas test pada masing-masing aplikasi:

| Aplikasi | Kelas Test | Cakupan |
| :--- | :--- | :--- |
| absensi | SanitizeTextInputTest, ValidateNotesTest, AttendanceModelTest, ClockInFormTest, ClockOutFormTest, ClockInViewTest, ClockOutViewTest, MyAttendanceViewTest, AttendanceListViewTest, AttendanceDetailViewTest, AttendanceIntegrationTest | Pengujian fungsi sanitasi, validator, model, form, view, dan integrasi end-to-end |
| main | SQLInjectionTests, CodeInjectionTests, BrokenAuthenticationTests, CSRFProtectionTests, GeneralLogicTests, PayrollSecurityTests | Pengujian empat kategori keamanan, logika CRUD user, dan keamanan modul payroll |
| pengajuan_cuti | LeaveRequestSecurityTests | Pengujian keamanan dan logika bisnis fitur cuti |
| performance | PerformanceEvaluationTests | Pengujian least privilege, code injection, CSRF, SQL injection, dan fungsionalitas |

### Hasil Eksekusi Unit Test

Pengujian dijalankan menggunakan perintah berikut:

```
python manage.py test --verbosity=2
```

Hasil akhir dari eksekusi unit test adalah sebagai berikut:

```
----------------------------------------------------------------------
Ran 150 tests in 363.201s

OK
```

Hasil tersebut menunjukkan bahwa seluruh **150 test berhasil lulus**. Tidak ada satu pun test yang gagal (failure) maupun error selama proses pengujian. Ini membuktikan bahwa fungsi utama aplikasi beserta mekanisme keamanannya telah berjalan sesuai dengan harapan.

![alt text](image/Final-Test-Results-150-OK.png)

### Detail Test Case per Kategori Keamanan

Pengujian unit difokuskan untuk memverifikasi mitigasi terhadap empat kategori kerentanan utama, yaitu Code Injection, Broken Authentication, CSRF, dan SQL/Database Injection. Berikut adalah pemetaan unit test berdasarkan masing-masing kategori tersebut.

#### A. SQL Injection Prevention

Pengujian pada kategori ini bertujuan memastikan bahwa input pengguna tidak dapat digunakan untuk memanipulasi struktur query database. Di sisi white-box, juga dilakukan pemeriksaan langsung untuk memastikan bahwa seluruh interaksi dengan database menggunakan Django ORM dan bukan raw SQL.

| Test Case | Aplikasi | Verifikasi |
| :--- | :--- | :--- |
| test_sqli_01_login_bypass | main | Beberapa payload SQL injection klasik seperti (' OR '1'='1' --, admin'--, dan lainnya) diuji pada form login, tetapi tidak dapat digunakan untuk melewati autentikasi. |
| test_sqli_02_data_extraction_union | main | Payload UNION SELECT pada kolom pencarian Manage Account tidak dapat digunakan untuk mengekstrak data. Hash password, error SQL, dan traceback juga tidak muncul pada response. |
| test_sqli_03_orm_only_whitebox | main | Source code views.py diperiksa menggunakan regex untuk memastikan tidak ada pola raw SQL berbahaya, seperti cursor.execute() dengan f-string atau string concatenation. |
| test_create_user_endpoint_handles_sql_like_payload_safely | main | Endpoint create user pada manage-account diuji dengan payload mirip SQL injection, dan data tetap tersimpan normal tanpa error SQL atau perubahan struktur tabel. |
| test_update_user_endpoint_handles_sql_like_payload_safely | main | Endpoint edit user pada manage-account diuji dengan payload mirip SQL injection, dan update data tetap berhasil tanpa raw SQL atau kebocoran error. |
| test_sql_injection_in_filter_status | absensi | Parameter filter status berisi payload present' OR '1'='1 tetap menghasilkan response normal (200), bukan server error, karena diproses melalui ORM. |
| test_sql_injection_in_notes_field | absensi | Payload '; DROP TABLE absensi_attendance; -- pada field notes tidak menghapus tabel dan hanya diperlakukan sebagai teks biasa. |
| test_filter_by_date_range_uses_orm | absensi | Filter rentang tanggal menggunakan parameterized query melalui ORM dan menghasilkan data yang benar sesuai rentang. |
| test_orm_used_no_raw_sql_in_clock_in_query | absensi | View clock in dipastikan berjalan menggunakan ORM tanpa menimbulkan exception akibat raw SQL. |
| test_sqli_orm_whitebox_performance_views | performance | File views.py pada modul performance diperiksa untuk memastikan tidak ada penggunaan raw SQL yang berbahaya. |
| test_sqli_performance_list_search_no_data_leak | performance | Halaman daftar penilaian tidak membocorkan hash password, error SQL, atau traceback meskipun diberi input yang tidak wajar. |

#### B. Code Injection / XSS / SSTI Prevention

Pengujian pada kategori ini memastikan bahwa input pengguna yang mengandung kode berbahaya (script, tag HTML, atau ekspresi template) tidak dieksekusi, melainkan ditampilkan sebagai teks literal atau ditolak pada tahap validasi. Aplikasi menerapkan dua strategi pertahanan. Pada fitur Absensi, input berbahaya ditolak pada level form (input validation). Sedangkan pada fitur Leave dan Performance, input tetap disimpan namun di-escape pada saat dirender (output escaping melalui auto-escaping Django).

| Test Case | Aplikasi | Verifikasi |
| :--- | :--- | :--- |
| test_ci_02_html_injection | main | Payload tag h1 dan img src=x onerror=... yang dikirim melalui form tambah akun di-escape menjadi entitas HTML (&lt;h1&gt;), tidak dirender sebagai HTML. |
| test_ci_03_template_injection_ssti | main | Payload SSTI seperti {{ 98765+1 }} ditampilkan literal (tidak dievaluasi menjadi 98766), dan {{config.SECRET_KEY}} tidak membocorkan nilai SECRET_KEY. |
| test_ci_04_iframe_injection_employee_data | main | Payload tag iframe pada data karyawan di-escape menjadi &lt;iframe. |
| test_ci_01_xss_script_tag_injection_in_reason | pengajuan_cuti | Payload tag script pada field reason di-escape saat ditampilkan (&lt;script&gt;), meskipun nilai mentah tetap tersimpan di database. |
| test_ci_02_html_injection_in_reason | pengajuan_cuti | Payload HTML campuran (h1, img) pada field reason di-escape saat dirender. |
| test_ci_xss_script_tag_in_feedback_escaped | performance | Tag script pada field feedback di-escape saat ditampilkan di halaman daftar penilaian. |
| test_ci_html_injection_in_feedback_escaped | performance | HTML injection pada feedback di-escape saat dilihat dari sisi Employee. |
| test_ci_iframe_injection_in_feedback_escaped | performance | Payload tag iframe pada feedback di-escape menjadi &lt;iframe. |
| test_ci_ssti_in_feedback_escaped | performance | Payload SSTI {{ 7*7 }} pada feedback ditampilkan sebagai teks literal, tidak dievaluasi. |
| test_ci_xss_escaped_in_detail_view | performance | Payload XSS pada halaman detail penilaian di-escape, memverifikasi tidak ada penggunaan filter safe pada template. |
| test_detail_page_escapes_notes_xss | absensi | Notes pada halaman detail absensi di-escape, bukan dirender sebagai HTML aktif. |
| test_xss_in_filter_input_not_rendered | absensi | Payload XSS pada parameter GET tidak dirender ke HTML. |
| test_xss_attempt_full_workflow_blocked | absensi | Skenario end-to-end: percobaan XSS pada notes ditolak di level form sehingga tidak pernah mencapai database. |
| test_notes_sanitized_on_save | absensi | Field notes disanitasi pada saat model.save() dijalankan, tag script beserta isinya dihapus. |
| test_clock_in_xss_in_notes_is_rejected_at_form_level | absensi | POST clock in dengan payload tag script ditolak (form invalid), tidak ada record tersimpan. |
| test_clock_out_xss_in_notes_rejected | absensi | POST clock out dengan payload tag script ditolak. |

Selain test di atas, fungsi sanitasi pada fitur Absensi juga diuji secara terisolasi melalui kelas SanitizeTextInputTest (11 test) dan ValidateNotesTest (6 test). Pengujian ini secara spesifik memverifikasi penghapusan tag script beserta isinya (termasuk versi huruf besar), tag iframe, payload img onerror, javascript URI, data URI, event handler (onclick), karakter kontrol non-printable (null bytes), proses escaping karakter HTML, serta pembatasan panjang input maksimal 500 karakter.

#### C. Broken Authentication Mitigation

Pengujian pada kategori ini memastikan bahwa proses login, penyimpanan kredensial, dan pengelolaan sesi dilakukan dengan aman. Bagian ini sangat penting karena kelemahan pada autentikasi dapat membuka akses ke data sensitif.

| Test Case | Aplikasi | Verifikasi |
| :--- | :--- | :--- |
| test_ba_00_login_success_with_valid_credentials | main | Login berhasil dengan kredensial yang valid, session aktif, dan pengguna dapat mengakses halaman profil. |
| test_ba_01_password_hashing_verification | main | Password tidak tersimpan sebagai plaintext, melainkan dalam bentuk hash dengan algoritma kuat (pbkdf2_sha256 atau argon2). |
| test_ba_02_brute_force_rate_limiting | main | Setelah 5 percobaan login gagal, percobaan ke-6 ditolak dengan pesan rate limiting ("Terlalu banyak percobaan gagal"). |
| test_ba_03_session_invalidation_after_logout | main | Setelah logout(), session key dihancurkan di sisi server. Percobaan akses langsung ke URL profil menggunakan session lama menghasilkan redirect 302 ke login, membuktikan token lama sudah tidak valid. |
| test_ba_04_access_protected_page_without_login | main | Akses ke halaman terproteksi (profil, manage_account) tanpa login di-redirect (302) ke halaman login. |
| test_ba_05_uninformative_error_messages | main | Skenario username salah dan password salah menampilkan pesan error identik ("Username atau password salah"), mencegah user enumeration. |
| test_ba_04_payroll_harus_login | main | Endpoint payroll seperti generate_payroll, list_draft_payroll, dan my_payrolls hanya dapat diakses jika pengguna sudah login. Akses tanpa login di-redirect ke halaman login. |
| test_ba_04_protected_page_redirects_anonymous_user | pengajuan_cuti | Halaman cuti me-redirect pengguna anonim ke halaman login. |
| test_ba_05_uninformative_error_messages_on_invalid_dates | pengajuan_cuti | Error untuk tanggal yang tidak valid dibuat aman dan konsisten, dan data yang salah tidak masuk ke database. |
| test_func_unauthenticated_access_redirected | performance | Akses ke halaman performance (performance_list, performance_create) tanpa login di-redirect ke halaman login. |

Kontrol akses berbasis peran (Role-Based Access Control / least privilege), yang merupakan bagian dari mitigasi Broken Authentication dan Broken Access Control, juga diverifikasi secara terpisah. Pengujian ini penting karena meskipun pengguna berhasil login, mereka tetap tidak boleh mengakses fitur yang tidak sesuai dengan wewenangnya.

* **Modul Payroll (main):** 
test_rbac_karyawan_diblokir_dari_hr memastikan bahwa karyawan biasa tidak dapat mengakses form HR. test_sod_hr_gabisa_approve_sendiri memastikan prinsip Segregation of Duties (SoD) diterapkan, yaitu HR tidak dapat menyetujui draft gaji yang ia buat sendiri. test_idor_slip_gaji_aman memastikan pencegahan IDOR, sehingga karyawan tidak dapat membuka slip gaji milik karyawan lain.

* **Fitur Absensi (absensi):** 
test_manager_sees_only_subordinates, test_employee_only_sees_own_data, test_manager_cannot_view_other_departments_detail, dan test_employee_cannot_access_attendance_list memastikan data absensi hanya terlihat oleh pihak yang memang berwenang.

* **Fitur Leave (pengajuan_cuti):** 
test_employee_cannot_review_request, test_manager_cannot_review_other_team_request, dan test_non_owner_employee_cannot_delete_request memastikan hak review dan delete dibatasi sesuai peran pengguna.

* **Fitur Performance Evaluation (performance):** 
serangkaian test berlabel test_lp, seperti test_lp_employee_cannot_GET_performance_create, test_lp_employee_cannot_POST_performance_create, test_lp_manager_cannot_evaluate_non_subordinate, dan test_lp_employee_sees_only_own_evaluations_in_list, mmenunjukkan penerapan prinsip least privilege. Artinya, setiap pengguna hanya diberikan akses minimum yang memang diperlukan untuk menjalankan tugasnya.

#### D. CSRF Protection

Pengujian ini memastikan bahwa form dan endpoint yang mengubah data sudah dilindungi oleh token CSRF. CSRF merupakan serangan yang memanfaatkan sesi login pengguna untuk menjalankan aksi tanpa izin. Pengujian dilakukan menggunakan Client(enforce_csrf_checks=True) agar Django benar-benar memeriksa token CSRF saat request dijalankan.

| Test Case | Aplikasi | Verifikasi |
| :--- | :--- | :--- |
| test_csrf_01_token_presence_on_forms | main | Form pada halaman login, Manage Account, dan Profil dipastikan memuat hidden input csrfmiddlewaretoken. |
| test_csrf_02_invalid_token_rejected | main | Request pembuatan akun dengan token CSRF tidak valid ditolak dengan respons HTTP 403. |
| test_csrf_03_valid_token_allows_manage_account_create | main | Request pembuatan akun dengan token CSRF valid diterima, user berhasil dibuat, dan respons tetap normal. |
| test_csrf_04j_update_payroll_wajib_csrf | main | Endpoint update payroll yang di-POST tanpa token CSRF ditolak dengan respons HTTP 403. |
| test_get_renders_csrf_token_in_form | absensi | Halaman form clock in menyertakan token CSRF. |
| test_post_without_csrf_token_returns_403 | absensi | Request clock in tanpa token CSRF menghasilkan respons HTTP 403 Forbidden. |
| test_post_without_csrf_returns_403 | absensi | Request clock out tanpa token CSRF menghasilkan respons HTTP 403 Forbidden. |
| test_csrf_01_page_contains_csrf_token | pengajuan_cuti | Halaman pengajuan cuti memuat token CSRF. |
| test_csrf_02_request_with_invalid_csrf_token_rejected | pengajuan_cuti | Request cuti dengan token CSRF yang tidak valid ditolak (403) dan data tidak tersimpan. |
| test_valid_token_allows_delete_leave_request | pengajuan_cuti | Endpoint delete cuti menerima token CSRF valid dan request penghapusan berhasil diproses. |
| test_csrf_token_present_on_performance_form | performance | Form pembuatan penilaian memuat hidden input csrfmiddlewaretoken. |
| test_csrf_invalid_token_rejected_on_performance_create | performance | Pembuatan penilaian dengan token CSRF invalid ditolak (403), dan tidak ada data penilaian yang dibuat. |
| test_csrf_valid_token_allows_performance_create | performance | Pembuatan penilaian dengan token CSRF valid diterima dan data penilaian berhasil tersimpan. |

#### E. Pengujian Fungsionalitas dan Logika Bisnis

Selain pengujian keamanan, unit test juga dipakai untuk memastikan fitur aplikasi berjalan sesuai aturan bisnis yang telah ditetapkan. Bagian ini penting karena aplikasi yang aman saja belum cukup, aplikasi juga harus berfungsi dengan benar. Pengujian ini antara lain mencakup:

* **Manage Account (main, kelas GeneralLogicTests):** 
Pengujian mencakup operasi CRUD pengguna beserta validasinya, yaitu pembuatan user yang berhasil (test_create_user_success), penolakan username duplikat (test_create_user_duplicate_username), email duplikat (test_create_user_duplicate_email), manager tidak valid (test_create_user_invalid_manager), nilai gaji bukan angka (test_create_user_invalid_salary), dan role tidak valid (test_create_user_invalid_role). Termasuk juga pengujian proses edit dan hapus user (test_edit_user, test_delete_user), serta proses penggantian password beserta validasinya, yaitu penolakan password lama yang salah, konfirmasi password tidak cocok, dan password kurang dari 8 karakter (test_profile_change_password_success, test_profile_change_password_validations).

* **Absensi (absensi, kelas AttendanceModelTest, ClockInFormTest, ClockInViewTest, ClockOutViewTest):** 
Pengujian mencakup perhitungan durasi kerja yang menghasilkan nilai menit yang benar (test_work_duration_calculation), penetapan status late apabila clock in dilakukan setelah pukul 09:00 (test_status_set_to_late_if_clock_in_after_9am), aturan satu record absensi per karyawan per hari (test_unique_per_employee_per_day, test_cannot_clock_in_twice_same_day), validasi bahwa clock out tidak boleh lebih awal dari clock in (test_clean_raises_if_clock_out_before_clock_in), aturan tidak bisa clock out tanpa clock in maupun clock out dua kali (test_cannot_clock_out_without_clocking_in, test_cannot_clock_out_twice), serta pemastian bahwa form tidak memiliki field timestamp karena waktu di-set server-side (test_form_does_not_have_timestamp_field, test_clock_in_uses_server_timestamp_not_client).

* **Leave (pengajuan_cuti, kelas LeaveRequestSecurityTests):** 
Pengujian mencakup alur submit pengajuan cuti yang valid beserta sanitasi reason (test_submit_leave_creates_request_and_sanitizes_reason), penolakan field kosong (test_submit_leave_rejects_empty_fields), penolakan rentang tanggal tidak valid (test_submit_leave_rejects_invalid_date_range), aturan bahwa pengajuan berstatus Approved atau Rejected tidak dapat dihapus maupun direview ulang (test_cannot_delete_approved_request, test_cannot_delete_rejected_request, test_cannot_review_already_reviewed_request), penolakan aksi review yang tidak valid (test_invalid_review_action_rejected), serta pemastian bahwa endpoint review dan delete tidak mengubah data jika diakses dengan method GET (test_delete_request_method_not_post_rejected, test_review_request_method_not_post_rejected).

* **Performance Evaluation (performance, kelas PerformanceEvaluationTests):** 
Pengujian mencakup pembuatan penilaian yang berhasil oleh Manager untuk subordinatnya (test_func_manager_create_evaluation_success), pencegahan duplikasi penilaian untuk karyawan dan periode yang sama (test_func_duplicate_evaluation_rejected), penolakan nilai rating di luar rentang 1 sampai 5 (test_func_invalid_rating_out_of_range_rejected), penolakan field kosong (test_func_empty_fields_rejected), serta kemampuan Admin membuat penilaian untuk karyawan mana pun (test_func_admin_can_create_evaluation_for_any_user).

Pengujian fungsionalitas ini melengkapi pengujian keamanan, sehingga aplikasi tidak hanya terbukti aman dari empat kategori serangan utama, tetapi juga terbukti berjalan dengan benar sesuai alur kerja bisnis Sistem HR & Payroll yang telah dirancang.

## Laporan Penetration Testing

### 1. Introduction
Dokumen laporan ini menjelaskan proses dan hasil penilaian keamanan dengan metode white box yang dilakukan terhadap aplikasi website Sistem HR & Payroll Perusahaan, yaitu website tugas kelompok PKPL yang dibuat oleh kelompok StackOverflowed. Laporan ini memuat berbagai temuan yang diperoleh selama proses pengujian beserta tindakan mitigasi dan rekomendasi praktik terbaik yang dapat diterapkan.

### 2. Objective
Tujuan dari penilaian ini adalah untuk mengevaluasi tingkat keamanan dan mengidentifikasi kerentanan pada aplikasi website Sistem HR & Payroll Perusahaan. Selain itu, penilaian ini juga bertujuan untuk menyediakan laporan akhir keamanan yang mencakup kerentanan yang ditemukan, strategi perbaikan, dan panduan rekomendasi untuk membantu memitigasi risiko dan kerentanan yang teridentifikasi selama proses pengujian berlangsung.

### 3. Scope
Bagian ini menjelaskan ruang lingkup dan batasan dari proyek yang dilakukan.
| Deskripsi | Keterangan |
| :--- | :--- |
| **Nama Aplikasi** | Sistem HR & Payroll Perusahaan |
| **URL** | `http://127.0.0.1:8000/` (Local Environment) |
| **Catatan** | Aplikasi saat ini masih berada pada tahap pengujian internal dan belum di-deploy secara publik sehingga hanya dapat diakses melalui lingkungan lokal (localhost). Proses instalasi dan cara menjalankan aplikasi dapat diperoleh dari petunjuk instalasi yang telah dicantumkan pada bagian sebelumnya. | 

#### 3.1. Assesment Attribute(s)
| Parameter | Value | Keterangan |
| :--- | :--- | :--- |
| **Starting Vector** | Internal | Pengujian dilakukan dari lingkungan lokal dengan akses penuh ke source code |
| **Target Criticality** | Critical | Aplikasi memproses data sensitif seperti data personal karyawan dan draf gaji |
| **Assessment Nature** | Comprehensive & Exploitative | Karena dilakukan di environment testing lokal, pengujian dapat dilakukan secara maksimal tanpa risiko mengganggu server operasional atau production |
| **Assessment Conspicuity** | Overt | Pengujian dilakukan secara terang-terangan karena dilakukan oleh tim internal atau pengembang aplikasi sendiri |
| **Proof of Concept (PoC)** | Attached wherever possible and applicable | Dilampirkan secara detail berupa screenshot dan deskripsi eksekusi pada setiap kerentanan yang diuji |

#### 3.2. Risk Calculation and Classification
Berikut adalah klasifikasi tingkat risiko yang digunakan sebagai standar penilaian dalam pengujian ini:

| Info | Low | Medium | High | Critical |
| :--- | :--- | :--- | :--- | :--- |
| Tidak ada ancaman langsung terhadap sistem (host) atau akun pengguna individual. Namun, informasi sensitif mungkin dapat terungkap kepada penyerang. | Kerentanan mungkin tidak memiliki exploit publik (kode eksploitasi) yang tersedia atau sulit dieksploitasi di dunia nyata. Tingkat kejadian rendah dan patch atau solusi sementara mungkin sudah dirilis oleh vendor. | Kerentanan mungkin tidak memiliki exploit publik atau belum bisa dieksploitasi secara luas. Patch atau solusi sementara mungkin belum dirilis atau belum diterapkan oleh vendor. | Kerentanan dapat dieksploitasi secara publik dengan dampak yang signifikan. Solusi, workaround, atau patch perbaikan biasanya sudah tersedia. | Kerentanan sangat fatal dan dapat dieksploitasi secara publik untuk pengambilalihan sistem (system takeover). Patch atau solusi mungkin belum tersedia oleh vendor. |

### 4. Summary
Bagian ini menjabarkan ringkasan dari hasil pengujian keamanan aplikasi dengan metode white box terhadap aplikasi Sistem HR & Payroll Perusahaan.

* **Target URL:** `http://127.0.0.1:8000/` dan seluruh sub-rutenya `/*`
* **Metode:** Manual Analysis & Automated Analysis (menggunakan ZAProxy & Nmap)

Berdasarkan pengujian mendalam terhadap 4 parameter keamanan utama yang diwajibkan, yaitu Code Injection, Broken Authentication, CSRF, dan SQL/Database Injection, sistem keamanan aplikasi berhasil menahan seluruh simulasi serangan. Hal ini membuktikan bahwa implementasi *secure coding* pada aplikasi telah berjalan dengan baik.

**Total : 0 Vulnerabilities**
| Kategori Serangan | Status Pertahanan Saat Ini | Tingkat Risiko Awal |
| :--- | :--- | :--- |
| **SQL/Database Injection** | Mitigated |  |
| **Code Injection** | Mitigated |  |
| **Broken Authentication** | Mitigated | Critical |
| **CSRF** | Mitigated |  |

### 5. Tahapan Penetration Testing (Methodology)

Pengujian keamanan pada aplikasi Sistem HR & Payroll Perusahaan dilakukan melalui 5 tahapan sesuai dengan instruksi pengujian yang dinyatakan pada soal.

#### Tahap 1: Passive & Active Reconnaissance

Pada tahap awal ini, dilakukan proses pengumpulan informasi untuk mengenali attack surface dari aplikasi. Passive reconnaissance merupakan proses pengumpulan informasi tanpa melakukan interaksi langsung terhadap target, seperti melalui OSINT (Open Source Intelligence), pengecekan domain, DNS lookup, atau identifikasi teknologi yang digunakan oleh aplikasi. Namun, dikarenakan aplikasi Sistem HR & Payroll Perusahaan diuji pada lingkungan pengembangan lokal atau *localhost* dan tidak tersedia secara publik di internet, tahapan passive reconnaissance tidak banyak diterapkan. Keterbatasan akses publik terhadap sistem membuat informasi eksternal mengenai aplikasi hampir tidak tersedia untuk dianalisis. Oleh karena itu, proses pengujian difokuskan pada active reconnaissance, yaitu proses pengumpulan informasi dengan melakukan interaksi langsung terhadap target. Tahap ini bertujuan untuk mengidentifikasi layanan aktif, endpoint aplikasi, port yang terbuka, dan attack surface yang dapat diakses oleh pengguna. Tahapan active reconnaissance ini dilakukan melalui port scanning dan crawling terhadap aplikasi web untuk memperoleh gambaran struktur sistem secara lebih mendalam.

Proses active reconnaissance dilakukan menggunakan dua tools utama, yaitu:

1. **Nmap (Network Mapper)**
   Nmap digunakan untuk melakukan port scanning pada lingkungan lokal untuk mengetahui port dan layanan yang berjalan pada aplikasi. Pengujian dilakukan dengan menggunakan perintah:

   ```
   nmap -p 8000 127.0.0.1
   ```
   
   ![alt text](image/nmap.png)

   Hasil pemindaian menunjukkan bahwa port 8000 berada pada status *open* dan menjalankan layanan HTTP yang digunakan oleh server pengembangan Django. Informasi ini menunjukkan bahwa aplikasi dapat diakses melalui port tersebut dan menjadikannya sebagai *entry point* utama untuk proses pengujian berikutnya. Selain itu, hasil scanning juga membantu memastikan bahwa tidak terdapat layanan lain yang tidak diperlukan namun tetap terbuka pada lingkungan pengujian.

2. **OWASP ZAP (OWASP Zed Attack Proxy)**
   OWASP ZAP digunakan sebagai *intercepting proxy*, *crawler*, dan *vulnerability scanning tool* untuk memetakan struktur aplikasi web dan mengidentifikasi endpoint yang dapat diakses. Pada tahap awal, fitur *Automated Scan* standar milik ZAP hanya berhasil menemukan endpoint `/login/`. Hal ini terjadi karena sebagian besar route aplikasi dilindungi oleh mekanisme autentikasi Django menggunakan dekorator `@login_required` sehingga halaman lain tidak dapat diakses oleh pengguna anonim.
   ![alt text](image/zap-automate.png)

   Untuk mengatasi keterbatasan tersebut, proses reconnaissance dilanjutkan menggunakan fitur *Manual Explore* dengan menggunakan akun pengguna yang sah atau telah terdaftar sebelumnya untuk melewati proses autentikasi. Dengan pendekatan ini, ZAP berhasil melakukan crawling terhadap area aplikasi yang sebelumnya tersembunyi dan memetakan *attack surface* secara lebih menyeluruh. Beberapa endpoint sensitif berhasil diidentifikasi, seperti `/absensi/`, `/manage-account/`, `/profil/`, `/payroll/`, dan beberapa route lainnya. Endpoint-endpoint tersebut kemudian dianalisis lebih lanjut karena berpotensi menjadi target eksploitasi pada tahap pengujian keamanan berikutnya, terutama terkait kontrol akses, validasi input, pengelolaan sesi, dan perlindungan terhadap serangan berbasis autentikasi dan otorisasi.
   ![alt text](image/zap.png)

#### Tahap 2: Threat Modeling

Setelah proses *reconnaissance* selesai dilakukan dan struktur utama aplikasi telah berhasil dipetakan, tahap berikutnya yang akan dilakukan adalah *threat modeling*. Tahap ini bertujuan untuk mengidentifikasi aset penting, aktor sistem, titik masuk (*entry point*), batas kepercayaan (*trust boundary*), dan kemungkinan ancaman keamanan yang dapat dimanfaatkan penyerang pada aplikasi Sistem HR & Payroll Perusahaan. Proses ini dilakukan agar penetration testing dapat difokuskan pada komponen dengan risiko tertinggi dan memiliki dampak paling signifikan terhadap keamanan sistem. 

##### Identifikasi Komponen Sistem

Sebelum melakukan pemetaan ancaman, terlebih dahulu dilakukan identifikasi terhadap komponen-komponen penting dalam aplikasi yaitu sebagai berikut:

**1. Aktor dan Role Pengguna**

Sistem HR & Payroll memiliki beberapa jenis pengguna dengan tingkat hak akses yang berbeda-beda, yaitu:

* **Guest / Unauthenticated User**
  Pengguna anonim yang belum melakukan autentikasi ke dalam sistem dan hanya dapat mengakses halaman publik seperti halaman login.

* **Employee**
  Pengguna atau karyawan dengan hak akses standar yang dapat mengakses fitur profil (`/profil/`), melakukan absensi (`/absensi/`), mengajukan cuti (*leave request*), dan melihat informasi pribadi miliknya sendiri.

* **HR (Human Resources)**
  Pengguna dengan hak akses khusus yang bertanggung jawab dalam pengelolaan sumber daya manusia, seperti memverifikasi dan menyetujui pengajuan cuti (*approve leave request*) serta memantau data absensi karyawan.

* **Finance**
  Pengguna dengan hak akses khusus yang memiliki wewenang dalam mengelola data penggajian, melakukan validasi payroll, dan menghasilkan slip gaji pegawai atau karyawan lainnya.

* **Admin**
  Pengguna dengan hak akses tertinggi yang dapat mengelola akun pengguna, melakukan konfigurasi sistem, mengatur role pengguna, dan mengakses seluruh fitur administratif seperti `/manage-account/`.

**2. Aset Penting dan Data Sensitif**

Aplikasi Sistem HR & Payroll Perusahaan mengelola berbagai data sensitif yang menjadi target utama dalam pengujian keamanan, yaitu:

* Kredensial pengguna (username dan password).
* Data pribadi karyawan seperti nama lengkap, email, dan alamat.
* Informasi finansial berupa nominal gaji, slip payroll, dan status pembayaran.
* Session cookie dan token autentikasi pengguna.
* Data absensi dan evaluasi performa karyawan.

Kebocoran atau manipulasi terhadap data-data tersebut dapat menimbulkan kerugian finansial dan pelanggaran privasi yang tentunya dapat merugikan perusahaan.

**3. Entry Points (Titik Masuk Serangan)**

Beberapa fitur yang menerima input langsung dari pengguna diidentifikasi sebagai *entry point* utama yang berpotensi menjadi target eksploitasi, yaitu:

* Form login pada endpoint `/login/`.
* Form absensi dan catatan kehadiran pada `/absensi/`.
* Fitur pencarian data karyawan (*search bar*).
* Form evaluasi performa.
* Endpoint administratif seperti `/manage-account/`.
* Tombol aksi sensitif seperti *Approve Payroll*, *Generate Payroll*, dan *Delete User*.

Endpoint-endpoint tersebut akan dianalisis lebih lanjut karena memiliki kemungkinan menerima input berbahaya dari pengguna.

**4. Trust Boundaries**

Aplikasi memiliki beberapa batas keamanan (*trust boundary*) yang memisahkan level akses antar pengguna, yaitu:

* **Boundary 1 – Guest vs Authenticated User**
  Batas yang memisahkan pengguna anonim dengan pengguna yang telah login ke sistem. Batas ini dijaga menggunakan mekanisme autentikasi Django seperti `@login_required`.

* **Boundary 2 – Employee vs Privileged Role**
  Batas yang memisahkan pengguna biasa dengan akun yang memiliki hak akses atau hak khusus seperti HR, Finance, dan Admin. Pengamanan dilakukan menggunakan pembatasan otorisasi dan pemeriksaan role pengguna.

* **Boundary 3 – Client vs Server**
  Seluruh input dari sisi client dianggap tidak terpercaya sehingga harus divalidasi kembali di sisi server untuk mencegah manipulasi data dan injeksi kode berbahaya.

##### Identifikasi Ancaman dan Prioritas Pengujian

Berdasarkan hasil analisis komponen sistem, dilakukan pemetaan ancaman terhadap empat kategori keamanan utama yang menjadi fokus pengujian penetration testing, yaitu Broken Authentication, SQL Injection, Code Injection, dan Cross-Site Request Forgery (CSRF).

| No | Topik Keamanan | Endpoint / Fitur Berisiko | Skenario Serangan | Likelihood | Impact | Prioritas |
| -- | ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------ | ----------- |
| 1 | **Broken Authentication** | `/login/`, `/profil/`, `/manage-account/`, `/performance/create/`, `/payroll/`, `/leave/` | Penyerang mencoba melakukan brute force login, mengakses endpoint tanpa autentikasi, atau memanfaatkan kelemahan kontrol akses untuk melihat dan memodifikasi data di luar otoritas role miliknya, seperti employee mencoba mengakses slip gaji karyawan lain atau membuat penilaian performa tanpa hak akses yang sesuai. | High | High | P1 (Kritis) |
| 2 | **SQL Injection** | Search bar pengguna, fitur payroll, fitur performance, riwayat absensi, dan leave management | Penyerang menyisipkan payload SQL seperti `' OR 1=1 --` atau query manipulatif lainnya melalui parameter input dan URL untuk memodifikasi struktur query database dan memperoleh akses terhadap data sensitif seperti data payroll, absensi, evaluasi performa, maupun pengajuan cuti. | Medium | High | P2 (Tinggi) |
| 3 | **Code Injection** | Form absensi, feedback performance, data profil pengguna, alasan cuti | Penyerang memasukkan payload JavaScript atau template berbahaya seperti `<script>alert(1)</script>` atau `{{7*7}}` ke dalam field input yang nantinya dirender kembali pada browser pengguna lain. Jika sanitasi gagal dilakukan, payload dapat mengeksekusi script berbahaya, mencuri session cookie, atau memanipulasi tampilan aplikasi. | Medium | Medium | P3 (Sedang) |
| 4 | **Cross-Site Request Forgery (CSRF)** | Generate payroll, approve payroll, delete user, clock in/out, create performance evaluation, approve leave | Penyerang membuat halaman eksternal berbahaya yang secara otomatis mengirimkan request POST menggunakan sesi aktif korban yang sedang login. Jika endpoint tidak dilindungi token CSRF, aksi sensitif seperti approval payroll, penghapusan akun, atau approval cuti dapat dijalankan tanpa sepengetahuan pengguna yang valid. | Medium | High | P4 (Tinggi) |

##### Analisis Ancaman Keamanan

**1. Broken Authentication**

Ancaman broken authentication berfokus pada kelemahan proses login, pengelolaan sesi, dan kontrol autentikasi pengguna. Penyerang dapat mencoba melakukan *brute force attack*, *credential stuffing*, atau memanfaatkan session cookie yang tidak dihancurkan dengan benar setelah logout. Dampak dari kerentanan ini sangat tinggi karena keberhasilan eksploitasi dapat menyebabkan *account takeover* terhadap akun HR atau Administrator. Jika akun dengan privilege tinggi berhasil diambil alih, penyerang dapat mengakses seluruh data payroll, memodifikasi data karyawan, dan melakukan manipulasi transaksi finansial perusahaan.

**2. SQL Injection**

Ancaman SQL Injection muncul apabila aplikasi membuat query database menggunakan input pengguna tanpa validasi atau *parameterized query*. Penyerang dapat memasukkan karakter khusus untuk mengubah logika query yang dijalankan oleh database. Eksploitasi SQL Injection berpotensi menyebabkan kebocoran data sensitif seperti informasi gaji dan rekening bank karyawan. Dalam kondisi yang lebih parah, penyerang juga dapat menghapus, memodifikasi, atau merusak keseluruhan isi database perusahaan.

**3. Code Injection**

Ancaman code injection terjadi ketika aplikasi tidak berhasil melakukan sanitasi atau escaping terhadap input pengguna sebelum dirender kembali ke halaman web. Penyerang dapat menyisipkan kode JavaScript berbahaya ke dalam form input seperti catatan absensi atau feedback performa. Jika payload berhasil tersimpan (*stored XSS*), skrip akan otomatis dijalankan ketika halaman dibuka oleh pengguna lain, khususnya HR atau Admin. Dampaknya meliputi pencurian session cookie, session hijacking, manipulasi tampilan halaman, dan pengambilalihan akun pengguna lain.

**4. Cross-Site Request Forgery (CSRF)**

Ancaman CSRF terjadi ketika aplikasi menerima request perubahan data penting tanpa melakukan validasi token keamanan yang unik. Penyerang dapat membuat halaman berbahaya yang secara otomatis mengirim request atas nama korban yang sedang login. Pada konteks Sistem HR & Payroll, serangan ini berpotensi digunakan untuk menyetujui payroll palsu, menghapus akun pengguna, atau memodifikasi data penting lainnya tanpa sepengetahuan korban. Dampak finansial dan operasional dari eksploitasi ini tergolong tinggi karena melibatkan integritas data perusahaan.

#### Tahap 3: Scanning & Enumeration
Pada tahap ini dilakukan proses *scanning* dan *enumeration* untuk mengidentifikasi potensi kerentanan keamanan pada aplikasi Sistem HR & Payroll Perusahaan. Proses ini dilakukan dengan otomatis dan manual. *Scanning* merupakan proses pemindaian terhadap sistem untuk menemukan indikasi *vulnerability* yang mungkin terdapat pada aplikasi, sedangkan *enumeration* dilakukan untuk menemukan informasi lebih rinci terkait struktur endpoint, parameter input, mekanisme autentikasi, dan perilaku respons aplikasi terhadap berbagai jenis *payload* pengujian. Tahapan ini menjadi bagian penting dalam penetration testing karena hasil *enumeration* akan digunakan untuk menentukan titik masuk (*attack surface*) yang paling berpotensi dieksploitasi pada tahap berikutnya. Pengujian difokuskan pada empat kategori kerentanan utama, yaitu Code Injection, Broken Authentication, CSRF, dan SQL Injection. 

1. **Automated Scanning**

Pada tahap *automated scanning*, digunakan OWASP ZAP sebagai alat utama untuk melakukan *Active Scan* terhadap struktur aplikasi web yang sebelumnya telah dipetakan pada tahap *reconnaissance*. Proses scanning dilakukan menggunakan fitur *Spider*, *Passive Scan*, *Automated Scan*, dan *Intercept Proxy* untuk mengidentifikasi endpoint, parameter input, dan potensi kerentanan keamanan pada aplikasi Sistem HR & Payroll. Pengujian dilakukan baik pada sesi anonim (*unauthenticated session*) dan sesi pengguna yang telah login (*authenticated session*) menggunakan beberapa role seperti Employee, HR, Finance, dan Admin. Melalui proses ini, sistem berhasil dipetakan secara menyeluruh, termasuk endpoint yang hanya dapat diakses setelah autentikasi. Hasil *automated scanning* menunjukkan bahwa sebagian besar endpoint sensitif telah dilindungi menggunakan mekanisme autentikasi dan otorisasi berbasis *Role-Based Access Control* (RBAC). Pengguna anonim yang mencoba mengakses halaman internal secara langsung akan diarahkan kembali ke halaman login melalui mekanisme redirect otomatis. Selain itu, hasil pemindaian juga menunjukkan bahwa aplikasi telah menerapkan proteksi CSRF pada form berbasis POST, tidak menampilkan *stack trace* database, serta menggunakan mekanisme *auto-escaping* bawaan Django untuk mencegah eksekusi input berbahaya pada halaman web. Selain menggunakan OWASP ZAP, dilakukan pula *port scanning* menggunakan Nmap untuk mengidentifikasi layanan aktif yang berjalan pada lingkungan lokal. Pemindaian dilakukan menggunakan perintah `nmap -p 8000 127.0.0.1` dan menunjukkan bahwa port `8000` berada pada status *open* dan menjalankan layanan HTTP sebagai Django development server. Hasil ini mengonfirmasi bahwa aplikasi berjalan pada satu titik masuk utama (*entry point*) melalui port tersebut dan tidak ditemukan layanan tambahan lain yang terbuka pada lingkungan pengujian.
![alt text](image/zap.png)

2. **Manual Enumeration & Payload Testing**

Meskipun *automated scanning* telah memberikan gambaran awal terhadap kondisi keamanan aplikasi, pengujian manual tetap dilakukan untuk memverifikasi apakah suatu kerentanan benar-benar dapat dieksploitasi atau hanya berupa indikasi teoritis. Proses *manual enumeration* dilakukan menggunakan *browser developer tools*, inspeksi *HTTP request/response*, modifikasi parameter form, dan fitur *intercept request* pada OWASP ZAP. Pengujian difokuskan pada endpoint yang menerima input pengguna, memproses autentikasi, melakukan perubahan data, atau mengakses data sensitif perusahaan. Pada kategori *Broken Authentication & Access Control*, pengujian dilakukan dengan mencoba mengakses endpoint sensitif seperti `/manage-account/`, `/payroll/`, dan `/performance/create/` tanpa autentikasi atau menggunakan role yang tidak sesuai. Hasil pengujian menunjukkan bahwa aplikasi memberikan respons HTTP 302 Redirect menuju halaman login atau HTTP 403 Forbidden ketika pengguna tidak memiliki hak akses yang sesuai. Hal ini mengindikasikan bahwa mekanisme autentikasi dan pembatasan role berhasil diterapkan dengan baik. Pada pengujian *SQL Injection*, dilakukan penyisipan payload seperti `' OR 1=1 --` dan variasi payload manipulatif lainnya pada form login, fitur pencarian pengguna, dan beberapa parameter input. Respons server menunjukkan bahwa aplikasi tetap memproses request secara normal tanpa menampilkan *database error* maupun *stack trace* internal. Selain itu, hasil query tetap terfilter sebagaimana mestinya, yang mengindikasikan bahwa sistem menggunakan Django ORM dan *parameterized query* sehingga input pengguna tidak dieksekusi sebagai instruksi SQL.

Untuk pengujian *Code Injection*, dilakukan penyisipan payload seperti `<script>alert('XSS')</script>`, `"><img src=x onerror=alert(1)>`, dan `{{7*7}}` pada field input seperti catatan absensi, feedback evaluasi performa, dan alasan cuti. Hasil pengujian menunjukkan bahwa payload dirender kembali sebagai *plain text* dengan karakter berbahaya yang telah di-*escape* oleh sistem, misalnya `<` berubah menjadi `&lt;`. Tidak ditemukan eksekusi JavaScript maupun evaluasi template engine sehingga dapat disimpulkan bahwa mekanisme sanitasi dan *auto-escaping* bawaan Django berjalan dengan baik. Pada kategori *Cross-Site Request Forgery (CSRF)*, dilakukan pengujian dengan mengirimkan request POST tanpa menyertakan `csrfmiddlewaretoken` pada endpoint seperti `/generate-payroll/`, `/clock-in/`, dan `/leave/review/`. Server secara konsisten menolak request tersebut dengan respons HTTP 403 Forbidden disertai pesan *"CSRF verification failed"*. Temuan ini menunjukkan bahwa middleware CSRF Django aktif memverifikasi token keamanan pada seluruh request yang melakukan perubahan data.

Dari tahapan tersebut, diperoleh hasil berikut: 

| Topik Keamanan | Endpoint / Fitur Target | Metode / Payload Pengujian | Respons Server | Temuan Awal |
| ------------------------------------------ | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Broken Authentication & Access Control** | `/login/`, `/manage-account/`, `/payroll/`, `/performance/create/` | Akses endpoint tanpa login, brute force login, manipulasi URL payroll ID, akses endpoint admin menggunakan akun Employee | HTTP 302 Redirect ke login, HTTP 403 Forbidden pada akses tidak sah | **Indikasi Aman.** Decorator autentikasi dan RBAC aktif memblokir akses ilegal berdasarkan role pengguna. |
| **SQL Injection** | `/login/`, Search bar pengguna, `/performance/` | Payload: `' OR 1=1 --` | HTTP 200 OK tanpa database error, hasil query tetap terfilter normal | **Indikasi Aman.** Tidak ditemukan raw SQL execution maupun stack trace database. Mengindikasikan penggunaan Django ORM dan parameterized query. |
| **Code Injection** | `/absensi/`, `/performance/`, `/leave/` | Payload: `<script>alert('XSS')</script>`, `"><img src=x onerror=alert(1)>`, `{{7*7}}` | Payload dirender sebagai plain text dan tidak dieksekusi browser | **Indikasi Aman.** Auto-escaping Django aktif dan sanitasi input berhasil mencegah eksekusi script berbahaya.                                    |
| **Cross-Site Request Forgery (CSRF)** | `/generate-payroll/`, `/clock-in/`, `/leave/review/` | Mengirim POST request tanpa `csrfmiddlewaretoken`, replay request dari sesi lain | HTTP 403 Forbidden dengan pesan "CSRF verification failed" | **Indikasi Aman.** Middleware CSRF Django aktif memvalidasi token pada seluruh state-changing request. |

Berdasarkan hasil *automated scanning*, *manual enumeration*, dan *payload testing*, aplikasi Sistem HR & Payroll menunjukkan implementasi kontrol keamanan dasar yang cukup baik pada sebagian besar endpoint penting. Sistem berhasil menerapkan autentikasi berbasis session Django, pembatasan akses menggunakan *Role-Based Access Control* (RBAC), penggunaan Django ORM untuk mitigasi SQL Injection, dan proteksi CSRF pada request berbasis POST. Selain itu, mekanisme *auto-escaping* dan sanitasi input berhasil mencegah eksekusi payload *Cross-Site Scripting (XSS)* dan *Server-Side Template Injection (SSTI)* pada berbagai field input pengguna. Selama proses pengujian, tidak ditemukan indikasi *stack trace leakage*, *database error disclosure*, *raw SQL execution*, dan endpoint administratif yang dapat diakses tanpa autentikasi. 

#### Tahap 4: Exploitation & Testing
Meskipun hasil *scanning* dan *enumeration* menunjukkan bahwa sebagian besar kontrol keamanan telah berjalan dengan baik, seluruh hasil tersebut tetap perlu diverifikasi lebih lanjut melalui tahap Exploitation & Testing. Pada tahap ini, dilakukan proses eksploitasi secara terkontrol dan etis terhadap kerentanan yang berpotensi muncul. Pengujian hanya menargetkan aplikasi Sistem HR & Payroll kelompok sendiri yang berjalan pada lingkungan lokal (localhost), dan dirancang agar tidak merusak integritas data maupun mengganggu fungsi utama aplikasi.

Pengujian berfokus pada empat kategori ancaman utama, yaitu SQL/Database Injection, Code Injection, CSRF, dan Broken Authentication. Karena aplikasi telah mengimplementasikan praktik secure coding yang baik di seluruh fiturnya, seluruh percobaan eksploitasi secara aktual berhasil digagalkan oleh mekanisme pertahanan sistem.

Pada pengujian SQL/Database Injection, eksploitasi dilakukan dengan mengirimkan payload manipulasi query seperti `' OR '1'='1' --` pada form login, serta payload `UNION SELECT` pada fitur pencarian Manage Account. Selain itu, payload destruktif seperti `'; DROP TABLE main_performanceevaluation; --` dicoba disisipkan pada form pembuatan evaluasi kinerja dan parameter catatan absensi. Seluruh serangan ini gagal dieksekusi karena aplikasi mendelegasikan seluruh interaksi database kepada abstraksi Object-Relational Mapping (ORM) bawaan Django. Mekanisme pemrosesan parameterized queries pada operasi `.filter()`, `.create()`, dan `.get()` memastikan bahwa karakter khusus SQL disanitasi dan diperlakukan murni sebagai nilai data (string literal), bukan instruksi eksekusi.

Untuk Code Injection (XSS & SSTI), pengujian eksploitasi menargetkan berbagai input berbasis teks di seluruh modul, seperti feedback (Performance), reason (Cuti), notes (Absensi), serta full_name dan address (Manage Account). Payload yang digunakan meliputi tag `<script>`, injeksi HTML (`<h1>`, `<img>`), injeksi iframe, hingga Server-Side Template Injection (`{{ 7*7 }}`). Eksploitasi ini diblokir oleh dua lapis pertahanan utama. Pada fitur Performance, Cuti, dan Manage Account, mekanisme auto-escaping global dari Django secara otomatis mengonversi karakter berbahaya menjadi entitas HTML (seperti `<` menjadi `&lt;`) sebelum di-render ke output layar. Khusus pada fitur Absensi, diterapkan validasi tambahan di level model melalui fungsi `sanitize_text_input()` yang secara agresif melucuti dan menghapus tag `<script>` beserta seluruh kontennya sebelum data disimpan ke database.

Eksploitasi Cross-Site Request Forgery (CSRF) dilakukan dengan mensimulasikan request modifikasi data yang berasal dari luar domain (cross-origin) atau menggunakan token yang palsu. Pengujian dilakukan secara masif pada operasi write (POST) seperti pembaruan draf payroll, pembuatan penilaian, pengajuan cuti, hapus user, hingga clock-in absensi. Serangan gagal secara absolut dan ditolak dengan status HTTP 403 Forbidden dan pesan "CSRF verification failed". Kegagalan eksploitasi ini merupakan hasil dari kehadiran `CsrfViewMiddleware` yang mewajibkan penyertaan tag `{% csrf_token %}`. Karena token kriptografis unik ini terikat erat pada sesi aktif pengguna, eksekusi paksa lintas-situs tidak dapat dilakukan akibat pembatasan Same-Origin Policy pada browser.

Pada kategori Broken Authentication, eksploitasi difokuskan pada percobaan masuk tanpa izin dan penyalahgunaan hak akses (Broken Access Control / IDOR). Percobaan brute force pada form login dihentikan oleh mekanisme rate limiting yang memblokir IP setelah lima kali kegagalan. Pengambilalihan sesi (session hijacking) pasca-logout gagal karena session token dihancurkan secara permanen oleh server. Selain itu, upaya eksploitasi otorisasi, seperti pengguna anonim yang mencoba masuk atau seorang Karyawan yang mencoba melakukan aksi persetujuan gaji (approve payroll), menyetujui cuti, dan menilai kinerja karyawan lain, seluruhnya berhasil diblokir. Penggunaan dekorator `@login_required` serta validasi Role-Based Access Control (RBAC) pada controller memastikan prinsip Least Privilege berjalan dengan sangat ketat.

#### Tahap 5: Reporting & Remediation
Setelah seluruh proses pengujian selesai dilakukan, hasil penetration testing didokumentasikan ke dalam laporan keamanan. Laporan ini mencakup detail skenario pengujian, langkah pengujian yang dilakukan, bukti hasil testing, dan hasil verifikasi terhadap mekanisme keamanan yang telah diterapkan pada aplikasi. Pengujian dilakukan untuk memastikan bahwa sistem telah berhasil memitigasi berbagai potensi kerentanan keamanan dan mampu memberikan perlindungan terhadap serangan yang diuji. Pada tahap ini juga dijelaskan bagaimana mekanisme keamanan yang telah diimplementasikan bekerja dalam mencegah eksploitasi kerentanan, seperti proteksi terhadap brute force attack, invalidasi session setelah logout, pembatasan akses halaman terproteksi, validasi input, serta penggunaan CSRF token. Penjelasan detail terkait hasil testing dan mitigasi keamanan dijabarkan pada masing-masing kategori pengujian, yaitu Broken Authentication, SQL/Database Injection, Code Injection, dan CSRF.

### 1. Code Injection Prevention

| Deskripsi | Keterangan |
| :--- | :--- |
| **Reference No:** | WEB_VUL_01 |
| **Risk Rating:** | High |
| **Status:** | Mitigated | 
| **Tools Used:** | Browser |

**Vulnerability Description:** 

Code Injection terjadi ketika aplikasi menerima dan memuat kembali teks input dari pengguna tanpa proses sanitasi (sanitization) atau perlindungan keluaran (output encoding). Hal ini membuka celah eksploitasi Cross-Site Scripting (XSS) dan Server-Side Template Injection (SSTI), yang memungkinkan eksekusi skrip jahat pada peramban klien atau template engine server.

**Vulnerability Identified by / How It Was Discovered:** 

Manual Analysis & Automated Analysis (Unit Test)

**Vulnerable URLs / Target Endpoints:**

* http://127.0.0.1:8000/performance/create/ (field feedback)
* http://127.0.0.1:8000/absensi/clock-in/ (field notes)
* http://127.0.0.1:8000/pengajuan-cuti/ (field reason)
* http://127.0.0.1:8000/manage-account/ (field full_name, address)

**Implications / Consequences of not Fixing the Issue:**

Apabila kerentanan ini tidak ditangani, kerentanan Stored XSS dapat memungkinkan payload berbahaya tersimpan di database dan dijalankan secara otomatis saat data diakses oleh pengguna lain, seperti HR, Manager, maupun Admin. Dampaknya dapat berupa pencurian sesi pengguna, pengalihan halaman secara paksa, hingga manipulasi tampilan aplikasi. Selain itu, celah SSTI berpotensi memberikan akses terhadap informasi sensitif pada server, seperti konfigurasi aplikasi atau variabel lingkungan yang seharusnya tidak dapat diakses pengguna. Jika salah satu skenario tersebut berhasil dieksploitasi, penyerang dapat mengambil alih akun pengguna, mencuri data sensitif, dan melakukan aksi berbahaya lainnya yang dapat merusak reputasi perusahaan serta menimbulkan kerugian finansial.

**Implemented Countermeasures:**
Sistem pada aplikasi ini telah mengimplementasikan kontrol keamanan berikut:
* Seluruh variabel data pada template mengikuti mekanisme auto-escaping bawaan Django, serta tidak menggunakan filter `|safe` untuk mencegah injeksi kode berbahaya.
* Modul Absensi menggunakan validasi dan sanitasi input berbasis regex melalui fungsi `sanitize_text_input()` untuk menghapus tag berbahaya seperti `<script>`.
* Data yang dikirim ke modul JavaScript diproses menggunakan filter `|escapejs` agar karakter khusus tidak dapat disalahgunakan dalam script.

**References:**
* https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
* https://owasp.org/Top10/2021/A03_2021-Injection/
* https://cwe.mitre.org/data/definitions/116.html
* https://cwe.mitre.org/data/definitions/20.html
* https://cwe.mitre.org/data/definitions/94.html

#### **Proof of Concept (PoC) & Test Execution:**

**1. TC-CI-01: Script Tag Injection (Stored XSS / Reflected XSS)**

CWE: CWE-79 (Improper Neutralization of Input During Web Page Generation / Cross-site Scripting)

**Langkah Pengujian:**
1. Membuka browser dan melakukan login menggunakan akun dengan hak akses untuk menilai kinerja (pada skenario ini menggunakan akun Admin Budi Santoso).
2. Melakukan navigasi ke halaman form pembuatan penilaian kinerja (http://127.0.0.1:8000/performance/create/).
3. Menambah penilaian karyawan dengan tombol '+ Buat Penilaian'.
4. Pada kolom input Feedback, memasukkan payload XSS berikut: `<script>alert('XSS Performance')</script>`.
5. Menyimpan form penilaian tersebut.
6. Memeriksa hasil render pada halaman daftar penilaian. Sistem dinyatakan aman karena payload tidak dieksekusi oleh browser (tidak ada pop-up alert yang muncul), melainkan dirender secara aman sebagai teks biasa di dalam tabel berkat fungsi auto-escaping Django.
![alt text](image/ci-01-performance.png)
Gambar 1: Tampilan antarmuka daftar penilaian kinerja menunjukkan payload `<script>` dirender sebagai teks biasa.

**Hasil:**  
Browser tidak mengeksekusi skrip (tidak memunculkan pop-up alert). Teks berhasil tersimpan dan tampil secara harfiah pada tabel antarmuka. Hasil View Page Source menunjukkan respons HTML telah dikonversi secara eksplisit dari `<script>` menjadi entitas aman `&lt;script&gt;`.
![alt text](image/pentest-ci-01.png)
Gambar 2: Browser Developer Tools memverifikasi respons HTML telah di-escape menjadi entitas `<script>`.

**Kesimpulan Serangan:**  
MITIGATED. Serangan Stored XSS pada modul performance gagal. Karena aplikasi memanfaatkan mekanisme auto-escaping bawaan Django secara konsisten tanpa filter `|safe`, peramban klien memperlakukannya murni sebagai data tekstual pasif, bukan sebagai blok instruksi skrip aktif.

**2. TC-CI-02 : HTML Injection via Input Field**

CWE: CWE-79 (Improper Neutralization of Input During Web Page Generation / Cross-site Scripting)

**Langkah Pengujian:** 
1. Membuka browser dan melakukan login sebagai Manager (Sisca Kohl) untuk membuat penilaian.
2. Pada form pembuatan penilaian (http://127.0.0.1:8000/performance/create/), menargetkan karyawan Budi Hartono dan memasukkan payload HTML ini pada kolom Feedback: `<h1>Hacked</h1><img src=x onerror=alert(1)>`.
3. Menyimpan form penilaian tersebut lalu melakukan logout.
4. Melakukan login kembali sebagai karyawan yang dinilai, yaitu Employee Budi Hartono.
5. Membuka menu Performance untuk melihat "Riwayat Penilaian Kinerja Saya".
6. Memeriksa baris penilaian dari Sisca Kohl. Sistem dinyatakan aman karena tag HTML `<h1>` tidak membuat teks menjadi tebal/besar, dan gambar yang rusak (`<img>`) tidak memicu peringatan Javascript. Sistem melakukan escaping sehingga tag HTML berubah menjadi entitas teks.
![alt text](image/ci-02-performance.png)
Gambar 3: Tampilan antarmuka daftar penilaian kinerja menunjukkan payload `<h1>` dan `<img>` dirender sebagai teks biasa.

**Hasil:**  
Browser tidak mengeksekusi tag HTML (tidak memunculkan pop-up alert). Teks berhasil tersimpan dan tampil secara harfiah pada tabel antarmuka. Hasil View Page Source menunjukkan respons HTML telah dikonversi secara eksplisit dari tag HTML menjadi entitas aman.
![alt text](image/pentest-ci-02.png)
Gambar 4: Browser Developer Tools memverifikasi respons HTML telah di-escape menjadi entitas `<h1>` dan `<img>`.

**Kesimpulan Serangan:**  
MITIGATED. Eksploitasi HTML Injection dinyatakan tidak aktif. Lapisan rendering Django secara otomatis melakukan pembersihan (sanitasi) keluaran dengan mengubah interpreter tag HTML menjadi string entitas teks biasa, memastikan tidak ada penyusupan elemen visual tak berizin dari luar ekosistem aplikasi.

**3. TC-CI-03 : Template Injection (SSTI)**

CWE: CWE-94 (Improper Control of Generation of Code / Code Injection)

**Langkah Pengujian:**
1. Melakukan login kembali sebagai Manager (Sisca Kohl) dan membuat penilaian baru.
2. Menargetkan karyawan Finance Andi Wijaya dan memasukkan payload ekspresi template engine pada kolom Feedback: `{{ 7*7 }}`.
3. Menyimpan form penilaian dan melakukan logout.
4. Melakukan login menggunakan akun Finance Andi Wijaya dan membuka menu Performance miliknya.
5. Memeriksa baris feedback yang baru saja dibuat. Sistem dinyatakan aman karena ekspresi matematika di dalam kurung kurawal ganda tidak dievaluasi oleh template engine Django menjadi angka "49", melainkan dicetak mentah secara harfiah sebagai `{{ 7*7 }}`.
![alt text](image/ci-03-performance.png)
Gambar 5: Tampilan antarmuka daftar penilaian kinerja menunjukkan payload `{{ 7*7 }}` dirender sebagai teks biasa.

**Hasil:**  
Server tidak memproses ekspresi matematika tersebut menjadi nilai "49". Teks tetap tercetak secara mentah di layar sebagai `{{ 7*7 }}`. Penelusuran dokumen source browser mengonfirmasi tidak ada kebocoran parameter sensitif server (seperti isi variabel `SECRET_KEY`).
![alt text](image/pentest-ci-03.png)
Gambar 6: Source code browser membuktikan teks dikembalikan utuh tanpa melalui kompilasi logika runtime.

**Kesimpulan Serangan:**  
MITIGATED. Eksploitasi Server-Side Template Injection (SSTI) gagal total. Arsitektur template engine Django memperlakukan variabel keluaran yang berasal dari masukan database murni sebagai string statis yang telah selesai dikompilasi sehingga mencegah interpretasi ulang ekspresi dinamis yang dikirimkan oleh penyerang.

**4. TC-CI-04 : Iframe Injection**

CWE: CWE-79 (Improper Neutralization of Input During Web Page Generation / Cross-site Scripting)

**Langkah Pengujian:**
1. Membuka browser dan melakukan login menggunakan akun Manager Dewi Susanti.
2. Masuk ke halaman form pembuatan penilaian kinerja.
3. Memilih bawahan yang akan dinilai (Siti Aisyah) dan mengisi periode (Q3 2025).
4. Memasukkan payload injeksi iframe berikut ke dalam kolom Feedback: `<iframe src="javascript:alert('hr hacked')"></iframe>`.
5. Menyimpan form penilaian tersebut.
6. Memeriksa notifikasi dan baris data terbaru pada halaman rekapitulasi utama. Sistem dinyatakan aman karena browser tidak memunculkan kotak iframe maupun mengeksekusi skrip internalnya. Input dilucuti dan diubah bentuknya menjadi teks string biasa di antarmuka.
![alt text](image/ci-04-performance.png)
Gambar 7: Tampilan antarmuka daftar penilaian kinerja menunjukkan payload `<iframe>` dirender sebagai teks biasa.

**Hasil:**  
Browser tidak berhasil membuat atau menampilkan elemen iframe pada halaman. Akibatnya, kode JavaScript yang terdapat di dalam iframe tersebut tidak dapat dijalankan. Berdasarkan hasil pemeriksaan melalui View Page Source, tag `<iframe>` telah diubah menjadi bentuk teks aman (`&lt;iframe&gt;`) sehingga tidak lagi diproses sebagai elemen HTML aktif oleh browser.
![alt text](image/pentest-ci-04.png)
Gambar 8: Browser Developer Tools memverifikasi respons HTML telah di-escape menjadi entitas `<iframe>`.

**Kesimpulan Serangan:**  
MITIGATED. Serangan Iframe/Code Injection berhasil dimitigasi dengan baik. Tidak digunakannya filter berbahaya seperti `|safe` pada template memastikan seluruh input pengguna diproses melalui mekanisme escaping bawaan Django sebelum ditampilkan kembali ke halaman. Dengan demikian, tag atau skrip berbahaya tidak akan dirender sebagai kode HTML aktif, melainkan hanya ditampilkan sebagai teks biasa sehingga integritas tampilan dan keamanan data aplikasi tetap terjaga.

### 2. Broken Authentication in the application

| Deskripsi | Keterangan |
| --- | --- |
| **Reference No:** | WEB_VUL_02 |
| **Risk Rating:** | High |
| **Status:** | Mitigated | 
| **Tools Used:** | Browser |

**Vulnerability Description:** 

Broken Authentication terjadi ketika aplikasi tidak mengelola sesi atau proses autentikasi pengguna dengan benar. Kerentanan ini mencakup berbagai kelemahan, seperti penyimpanan kredensial yang tidak aman, tidak adanya pembatasan percobaan login, sesi yang tidak diakhiri secara benar setelah logout, endpoint sensitif yang dapat diakses tanpa autentikasi, dan pesan error yang memberikan petunjuk bagi penyerang untuk melakukan enumerasi akun pengguna.

**Vulnerability Identified by / How It Was Discovered:** 

Manual Analysis & Automated Analysis (Unit Test)

**Vulnerable URLs / Target Endpoints:**

* `http://127.0.0.1:8000/login/`
* `http://127.0.0.1:8000/logout/`
* Seluruh endpoint terproteksi seperti `/profil/`, `/manage-account/`, `/generate-payroll/`

**Implications / Consequences of not Fixing the Issue:**

Apabila kerentanan ini tidak dimitigasi, penyerang dapat melakukan berbagai jenis serangan yang dapat berakhir pada pembobolan seluruh keamanan sistem. Penyerang dapat mencoba menebak atau memaksa masuk ke akun pengguna mana pun dengan melakukan brute force, termasuk akun dengan hak khusus seperti admin, HR, dan finance. Selain itu, penyerang juga dapat membajak sesi pengguna yang masih aktif melalui token sesi yang tidak dihancurkan setelah proses logout. Risiko lainnya yang mungkin terjadi adalah penyerang melakukan akses langsung ke halaman atau data sensitif, seperti data karyawan dan draf penggajian, tanpa harus melalui proses autentikasi yang semestinya dilakukan. Kerentanan ini juga memungkinkan terjadinya user enumeration melalui perbedaan pesan error yang ditampilkan sistem sehingga penyerang dapat mengetahui username yang terdaftar. Jika salah satu skenario tersebut berhasil dieksploitasi, penyerang berpotensi mengambil alih akun, memodifikasi data sensitif, dan menyetujui transaksi penggajian secara sepihak yang dapat membahayakan perusahaan.

**Implemented Countermeasures:**
Sistem pada aplikasi ini telah mengimplementasikan kontrol keamanan berikut:
* Penyimpanan password menggunakan algoritma hashing kriptografi yang kuat, yaitu `pbkdf2_sha256` melalui fungsi set_password() bawaan Django sehingga tidak ada kredensial yang tersimpan dalam bentuk plaintext.
* Menerapkan mekanisme rate limiting berbasis cache IP dimana sistem akan mengunci percobaan login sementara selama 5 menit setelah 5 kali percobaan gagal berturut-turut untuk memitigasi serangan brute force.
* Menghancurkan session token secara permanen di sisi server (server-side) ketika pengguna melakukan logout melalui fungsi logout() Django untuk mencegah penggunaan kembali token lama.
* Membatasi pengaksesan suatu end-point atau rute secara ketat dengan menggunakan dekorator seperti @login_required dan @user_passes_test pada seluruh endpoint yang memerlukan autentikasi agar halaman tidak bisa diakses secara langsung oleh pihak yang tidak berwenang.
* Menyamakan pesan error yang ditampilkan pada login agar tidak informatif atau memberikan informasi yang berbeda pada dua skenario kegagalan, yaitu username tidak terdaftar dan password salah. Pesan yang ditampilkan identik pada kedua skenario tersebut untuk mencegah user enumeration.

**References:** 
* https://owasp.org/www-project-top-ten/2017/A2_2017-Broken_Authentication
* https://cwe.mitre.org/data/definitions/256.html
* https://cwe.mitre.org/data/definitions/916.html
* https://cwe.mitre.org/data/definitions/307.html
* https://cwe.mitre.org/data/definitions/306.html
* https://cwe.mitre.org/data/definitions/613.html
* https://cwe.mitre.org/data/definitions/204.html

#### **Proof of Concept (PoC) & Test Execution:**

**1. TC-BA-01 : Password Hashing Verification (White-box)**

CWE: CWE-256 (Plaintext Storage of a Password) dan CWE-916 (Use of Password Hash With Insufficient Computational Effort)

**Langkah Pengujian:**
1. Membuka shell Django menggunakan perintah python manage.py shell.
![alt text](image/pentest-ba-1.png)
2. Membuat user baru, kemudian mengatur password dan menyimpan data user tersebut. Setelah itu, mengambil data user dan menampilkan nilai password yang tersimpan pada database. Dari hasil yang ditampilkan, terlihat bahwa password diawali dengan pbkdf2_sha256, yang menandakan bahwa password telah di-hash menggunakan algoritma hashing PBKDF2 dengan SHA-256 sehingga password tidak disimpan dalam bentuk plaintext. 
![alt text](image/pentest-ba-2.png)

**2. TC-BA-02 : Brute Force / Rate Limiting**

CWE: CWE-307 (Improper Restriction of Excessive Authentication Attempts)

**Langkah Pengujian:** 
1. Mengakses http://127.0.0.1:8000/ untuk membuka halaman login.
2. Memasukkan username yang valid dengan password yang salah sebanyak 5 kali berturut-turut.
![alt text](image/pentest-ba-3.png)
3. Melakukan aktivitas login sekali lagi. Pada percobaan login ke-6 atau percobaan kali ini, sistem menolak request login dan menampilkan pesan peringatan pembatasan percobaan login, yaitu: "Terlalu banyak percobaan gagal. Silakan coba lagi dalam 5 menit." Hal ini menunjukkan bahwa sistem telah menerapkan mekanisme rate limiting untuk mencegah serangan brute force.
![alt text](image/ba-02-pma.png)

**3. TC-BA-03 : Session Token Invalidation setelah Logout (CWE-613)**

CWE: CWE-613 (Insufficient Session Expiration)

**Langkah Pengujian:**
1. Login ke aplikasi menggunakan kredensial yang valid.
2. Mencatat nilai session cookie yang digunakan setelah proses login berhasil.
![alt text](image/pentest-ba-4.png)
3. Melakukan proses logout dari aplikasi.
4. Tanpa melakukan login ulang, mencoba mengakses kembali halaman /profil/ menggunakan session cookie lama.
![alt text](image/pentest-ba-5.png)
5. Memeriksa status code HTTP yang dikembalikan oleh server. Sistem dinyatakan aman karena setelah proses logout dilakukan, server menghancurkan session secara permanen di sisi server. Percobaan akses menggunakan session token lama menghasilkan respons HTTP 302 yang mengarahkan pengguna kembali ke halaman login. Tidak ada konten terproteksi yang berhasil ditampilkan.
![alt text](image/pentest-ba-6.png)

**4. TC-BA-04 : Akses Halaman Terproteksi Tanpa Login (CWE-306)**

CWE: CWE-306 (Missing Authentication for Critical Function)

**Langkah Pengujian:**
1. Menghapus seluruh sesi aktif pada browser untuk memastikan tidak ada session yang masih tersimpan.
2. Mengakses secara langsung URL endpoint sensitif tanpa melakukan login terlebih dahulu, seperti /profil/.
3. Memeriksa status code HTTP dan konten halaman yang dikembalikan oleh server. Sistem dinyatakan aman karena seluruh endpoint terproteksi mengembalikan respons HTTP 302 dan secara otomatis mengarahkan pengguna ke halaman login (/login/). Tidak ada konten, data karyawan, maupun informasi penggajian yang ditampilkan kepada pengguna yang belum terautentikasi.
![alt text](image/ba-04-pma.png)
![alt text](image/ba-04-absensi.png)
![alt text](image/ba-04-payroll.png)

**5. TC-BA-05 : Pesan Error yang Tidak Informatif (CWE-204)**

CWE: CWE-204 (Observable Response Discrepancy)

**Langkah Pengujian:**
1. Melakukan login menggunakan username yang tidak terdaftar di sistem dengan password sembarang.
![alt text](image/ba-05-pma.png)
2. Melakukan login kembali menggunakan username yang valid tetapi dengan password yang salah.
![alt text](image/ba-05-pma.png)
3. Membandingkan kedua pesan error yang ditampilkan dan memastikan bahwa keduanya identik serta tidak memberikan petunjuk mengenai keberadaan username di dalam sistem. Sistem dinyatakan aman karena kedua skenario kegagalan login menampilkan pesan error yang sama, yaitu "Username atau password salah." Aplikasi tidak membocorkan informasi apakah suatu username terdaftar di sistem atau tidak sehingga teknik user enumeration tidak dapat diterapkan.

### 3. Cross-Site Request Forgery (CSRF) in the Application

| Deskripsi | Keterangan |
| :--- | :--- |
| **Reference No:** | WEB_VUL_03 |
| **Risk Rating:** | High |
| **Status:** | Mitigated | 
| **Tools Used:** | Browser Developer Tools (Chrome DevTools), Dokumen HTML Eksternal (csrf_attack.html), Testing Endpoint Manual |

**Vulnerability Description:** 

Cross-Site Request Forgery (CSRF) adalah jenis kerentanan keamanan web di mana penyerang memanipulasi browser target untuk mengirimkan permintaan yang tidak sah (unauthorized request) ke aplikasi web atas nama pengguna yang sudah terautentikasi. Kerentanan ini mengeksploitasi sifat dasar browser yang secara otomatis menyertakan kredensial sesi seperti session cookies pada setiap permintaan HTTP yang dikirimkan ke domain target, meskipun permintaan tersebut dipicu dari situs pihak ketiga yang berbeda (cross-origin). 

Dalam konteks aplikasi HR dan Payroll ini, serangan CSRF dapat terjadi jika sistem menerima permintaan POST untuk mengubah data tanpa memvalidasi identitas dan niat sadar dari pengguna yang mengirimkannya. Penyerang dapat membuat halaman web berbahaya yang dirancang khusus untuk mengirimkan parameter form tertentu secara otomatis ke server lokal aplikasi. Saat pengguna dengan hak akses tinggi (seperti HR atau Finance) membuka halaman berbahaya tersebut dalam keadaan sesi login yang masih aktif, browser akan mengeksekusi request tersebut dengan hak akses penuh pengguna tersebut tanpa adanya konfirmasi lebih lanjut.

**Vulnerable URLs / Target Endpoints:**

Potensi serangan ini menargetkan seluruh rute fungsionalitas yang melakukan modifikasi data atau operasi menulis (state-changing operations) menggunakan metode HTTP POST, misalnya pada modul payroll:
* POST /payroll/generate/ (Fungsi pembuatan draf gaji baru oleh role HR)
* POST /payroll/update/<uuid:payroll_id>/ (Fungsi pengubahan nilai draf gaji oleh role HR)
* POST /payroll/approve/<uuid:payroll_id>/ (Fungsi persetujuan pembayaran gaji oleh role Finance)

**Implications / Consequences of not Fixing the Issue:**

Konsekuensi dari tidak dimitigasinya kerentanan CSRF pada modul Payroll memiliki tingkat risiko finansial yang sangat fatal. Jika celah ini dibiarkan terbuka, beberapa skenario eksploitasi berbahaya yang dapat merugikan integritas finansial perusahaan seperti:

1. Manipulasi nilai kompensasi gaji, di mana penyerang dapat memanfaatkan sesi aktif milik user HR untuk mengubah komponen draf gaji secara sepihak. Dengan menembak endpoint POST /payroll/update/<uuid:payroll_id>/, penyerang dapat menaikkan nilai tunjangan (allowance) atau memangkas nilai potongan (deduction) karyawan tertentu secara tidak sah.
2. Pencairan dana ilegal melalui manipulasi tautan eksternal, penyerang dapat memicu persetujuan draf gaji secara otomatis pada akun Finance melalui rute /payroll/approve/<uuid:payroll_id>/.
3. Ancaman malicious insider, di mana penyerang internal (malicious insider) yang memiliki akses atau berhasil mendapatkan URL spesifik beserta UUID dari draf gaji yang valid dapat menyusun form serangan yang sangat presisi untuk membajak data penggajian sistem.

Seluruh aktivitas manipulasi data ini akan terekam di dalam basis data aplikasi dan Audit Log seolah-olah dilakukan secara sadar oleh personil HR atau Finance yang sah, sehingga dapat mengacaukan validitas audit internal.

**Remediation & Suggested Countermeasures:**
Aplikasi Sistem HR & Payroll ini telah menerapkan strategi defense in depth untuk memastikan seluruh rute POST aman dari manipulasi cross-origin dengan cara:

1. Penerapan Synchronizer Token Pattern, di mana pada sisi frontend, setiap formulir input yang melakukan operasi menulis telah disisipkan template tag {% csrf_token %} secara eksplisit. Mekanisme ini bertugas untuk menyuntikkan token rahasia yang unik, terenkripsi, dan berbeda untuk setiap sesi pengguna ke dalam elemen form secara otomatis sebagai hidden input.
2. Validasi Middleware, di mana pada sisi backend, aplikasi mengaktifkan komponen django.middleware.csrf.CsrfViewMiddleware di dalam konfigurasi global aplikasi. Middleware ini bertugas sebagai penjaga gerbang utama yang melakukan cross validation terhadap token yang dikirimkan oleh klien dengan token yang tersimpan pada sesi server. Jika ada ketidakcocokan atau tokennya tidak ada, request langsung diblokir di awal koneksi.
3. Dekorator proteksi yang spesifik, di mana view penting pada sistem juga dilindungi dengan dekorator @csrf_protect untuk memaksimalkan perlindungan token di tingkat controller.
4. Verifikasi Header Origin dan Referer, di mana sistem melakukan pemeriksaan ketat terhadap Header Origin dan Referer pada setiap request POST yang masuk. Header Origin menginformasikan domain asal dari mana request dipicu, sedangkan Referer menginformasikan URL halaman sebelumnya. Jika request berasal dari luar domain aplikasi atau memuat nilai null origin, sistem akan mendeteksi anomali sumber tersebut dan langsung memutus koneksi sebelum masuk ke logika fitur.

**References:**
* CWE-352: Cross-Site Request Forgery (CSRF)
* OWASP Top 10: Anti-CSRF Mitigation Patterns

#### **Proof of Concept (PoC) & Test Execution:**

**1. TC-CSRF-01: CSRF Token Presence on Forms**

Langkah Pengujian:
1. Melakukan login ke dalam sistem menggunakan akun kredensial yang valid dengan role HR.
2. Membuka halaman formulir Generate Payroll pada rute /payroll/generate/ atau halaman Update Payroll pada rute /payroll/update/<uuid:payroll_id>/.
3. Mengklik kanan pada area form di browser, lalu memilih menu Inspect Element untuk membuka Chrome Developer Tools dan melihat struktur kode HTML form yang dirender.

Hasil: Sistem dinyatakan aman karena di dalam elemen <form> yang menggunakan metode POST, ditemukan sebuah input tersembunyi yang dibuat secara otomatis oleh backend, yaitu <input type="hidden" name="csrfmiddlewaretoken" value="[nilai_token_rahasia]">. Elemen ini juga terimplementasi secara konsisten pada form Update Payroll.

Kesimpulan: MITIGATED. Keberadaan token kriptografis unik ini memastikan bahwa formulir memiliki parameter wajib yang tidak dapat ditebak oleh pihak ketiga.

Bukti Foto terkait TC-CSRF-01  
![alt text](image/csrf-01-payroll.png)
![alt text](image/csrf-01-pma.png)
![alt text](image/csrf-01-performance.png)
![alt text](image/csrf-01-absensi.png)

**2. TC-CSRF-02: Request dengan CSRF Token Invalid Ditolak**

Langkah Pengujian:
1. Berada pada halaman form Payroll dengan sesi login HR yang aktif.
2. Membuka Chrome Developer Tools (Inspect Element) pada bagian hidden input csrfmiddlewaretoken.
3. Melakukan manipulasi langsung pada sisi klien dengan mengubah satu karakter saja pada value token asli yang tertera di browser devtools tersebut untuk menjadikannya tidak valid.
4. Mengklik tombol Submit untuk mengirimkan data draf gaji ke server dengan token yang telah dimanipulasi tersebut.

Hasil: Server mendeteksi bahwa token yang dikirimkan telah mengalami perubahan dan tidak lagi cocok dengan token sesi di sisi server. Permintaan langsung digagalkan dan server mengembalikan respons kesalahan HTTP 403 Forbidden. Logika fungsi pada modul Payroll tidak dieksekusi sama sekali.

Kesimpulan: MITIGATED. Pengujian ini membuktikan bahwa sistem memiliki kemampuan validasi yang sensitif terhadap keaslian token dan menolak segala bentuk modifikasi token dari sisi klien.

Bukti Foto terkait TC-CSRF-02  
![alt text](image/csrf-02-payroll.png)
![alt text](image/csrf-02-pma.png)
![alt text](image/csrf-02-performance.png)
![alt text](image/csrf-02-absensi.png)

**3. TC-CSRF-03 & TC-CSRF-04j: Simulasi Cross-Origin Request pada Modul Finansial**

Kedua test case ini dapat digabungkan secara praktis untuk menghasilkan simulasi serangan. TC-CSRF-03 mewakili metode vektor serangan dari luar domain (Cross-Origin Request), sementara TC-CSRF-04j mewakili target eksploitasinya, yaitu manipulasi nilai gaji pada sistem (Fitur Update Payroll).

Langkah Pengujian:
1. Menyiapkan sebuah file HTML dummy (csrf_attack.html) yang berlokasi di luar domain aplikasi lokal. File ini memuat form POST tersembunyi yang langsung menargetkan endpoint pembaruan draf gaji, dengan payload allowance (tunjangan) yang dimanipulasi menjadi nilai ekstrem.
2. Kode payload serangan yang digunakan adalah sebagai berikut:
```
<html>
  <body>
    <h1>Simulasi Web Hacker, Ngebajak Gaji!</h1>
    <form action="http://127.0.0.1:8000/payroll/update/0a6f12a6-dfe2-45d4-8466-e042f71898e2/" method="POST">
        <input type="hidden" name="employee_id" value="12345-67890">
        <input type="hidden" name="period" value="Hacked 2026">
        <input type="hidden" name="allowance" value="99999999">
        <input type="hidden" name="deduction" value="0">
        <input type="submit" value="Klik untuk Klaim Bonus!">
    </form>
  </body>
</html>
```
3. Memastikan sesi login pengguna dengan otorisasi HR sedang aktif di browser.
4. File csrf_attack.html dibuka pada tab browser baru, lalu tombol "Klik untuk Klaim Bonus!" ditekan untuk memicu eksekusi request secara paksa menggunakan cookie sesi HR yang sah.

Hasil: Meskipun browser mengirimkan cookie sesi secara otomatis, server langsung mendeteksi ketiadaan parameter otentikasi csrfmiddlewaretoken dan anomali pada Header Origin. Server seketika menghentikan proses koneksi dan melempar respons HTTP 403 Forbidden. Pengecekan pada database mengonfirmasi bahwa nilai tunjangan gaji tidak berubah menjadi 99999999.

Kesimpulan: MITIGATED. Eksploitasi pembajakan data finansial berhasil digagalkan. Sistem terbukti aman dari manipulasi eksternal berkat validasi ketat dari lapisan middleware sebagai pelindung.

Bukti Foto terkait TC-CSRF-03  
![alt text](image/csrf-03-absensi.png) 
![alt text](image/csrf-03-payroll.png) -> Bukti sistem menolak request dari luar domain.

Bukti Foto terkait TC-CSRF-04j  
![alt text](image/csrf-04j-payroll.png) -> Bukti endpoint update payroll berhasil diblokir dari serangan.
![alt text](image/csrf-04-performance.png)

### 4. SQL/Database Injection in the application

| Deskripsi | Keterangan |
| :--- | :--- |
| **Reference No:** | WEB_VUL_03 |
| **Risk Rating:** | High |
| **Status:** | Mitigated | 
| **Tools Used:** | Manual Testing (curl/browser), Django Shell |

**Vulnerability Description:** SQL Injection (SQLi) terjadi ketika aplikasi web tidak menetralisir input pengguna dengan benar sebelum memasukkannya ke dalam perintah SQL (database query). Kerentanan ini memungkinkan penyerang untuk menyisipkan atau memanipulasi query yang dikirimkan oleh aplikasi ke database, sehingga perintah yang sebelumnya tidak direncanakan oleh pengembang sistem ikut tereksekusi.

**Vulnerability Identified by / How It Was Discovered:** Manual Analysis & White-box Inspection

**Vulnerable URLs / Target Endpoints:**

* `http://127.0.0.1:8000/login/`
* `http://127.0.0.1:8000/manage-account/` (search bar)
* `http://127.0.0.1:8000/performance/` (list view)
* `http://127.0.0.1:8000/update-payroll/<id>/`

**Implications / Consequences of not Fixing the Issue:**

Apabila kerentanan ini tidak dimitigasi, penyerang dapat mengeksploitasi celah ini untuk melakukan bypass pada mekanisme autentikasi, seperti masuk sebagai admin tanpa menggunakan password yang benar. Penyerang juga dapat melakukan ekstraksi data sensitif dari database, termasuk kredensial pengguna, hash password, data pribadi karyawan, dan informasi penggajian. Selain itu, pada tingkat yang lebih fatal, penyerang berpotensi melakukan modifikasi atau penghapusan data secara masif (seperti menghapus tabel), yang akan mengakibatkan hilangnya integritas dan ketersediaan data pada sistem secara keseluruhan.

**Implemented Countermeasures:**
Sistem pada aplikasi ini telah mengimplementasikan kontrol keamanan berikut:
* Menggunakan ekstensif Django ORM (Object-Relational Mapping) untuk seluruh interaksi dengan database, yang secara otomatis menangani escaping karakter khusus sehingga memisahkan logika kode SQL dari data input pengguna.
* Menerapkan parameterized queries secara internal oleh framework pada fungsi-fungsi dasar seperti `.filter()`, `authenticate()`, dan `.create()`, sehingga input pengguna selalu diperlakukan sebagai nilai parameter (literal string) dan bukan bagian dari struktur eksekusi SQL.
* Menghindari penggunaan eksekusi raw query menggunakan `cursor.execute()` dengan teknik penggabungan string atau string formatting (seperti f-string) yang rentan terhadap injeksi.

**References:** * https://owasp.org/www-project-top-ten/2017/A1_2017-Injection
* https://cwe.mitre.org/data/definitions/89.html

#### **Proof of Concept (PoC) & Test Execution:**

**1. TC-SQLi-01 : Login Bypass via SQL Injection**
* **Langkah Pengujian:** 
1. Buka *browser* dan akses halaman login pada URL `http://127.0.0.1:8000/login/`.
2. Masukkan *payload* yang memanipulasi logika SQL, yaitu `' OR '1'='1' --` pada kolom Username.
3. Masukkan karakter sembarang pada kolom Password.
4. Klik tombol Login untuk melakukan *submit form*.
5. Lakukan analisis *white-box* dengan memeriksa file kode sumber `views.py` pada fungsi *login*.
* **Hasil & Assertion:** *Payload* tidak dieksekusi sebagai perintah *database*. Aplikasi memprosesnya secara aman sebagai *string* literal dan menolak akses dengan pesan ("Username atau password salah"). Analisis kode menunjukkan proses login dibungkus lapisan parameterisasi ORM (`authenticate`).
![alt text](image/sqli-01-pma.png)
![alt text](image/sqli-03-pma.png)

**2. TC-SQLi-02 : Data Extraction & Code Injection via Input Fields**
* **Langkah Pengujian:** 
1. Lakukan proses autentikasi dan akses halaman pengelolaan akun di `http://127.0.0.1:8000/manage-account/`.
2. Sisipkan *payload* ekstraksi data metode UNION, yaitu `' UNION SELECT username, password, null FROM users --` pada *search bar*, lalu tekan Enter.
3. Navigasikan *browser* ke halaman penilaian kinerja di `http://127.0.0.1:8000/performance/`.
4. Masukkan *payload* injeksi HTML/Script berbahaya, yaitu `<h1>Hacked</h1><img src=x onerror=alert(1)>` ke dalam form input *feedback* lalu simpan.
* **Hasil & Assertion:** *Payload* tidak dieksekusi dan tidak dirender sebagai kode aktif. Sistem menampilkannya secara murni sebagai teks biasa (plain text), membuktikan fungsi *escaping* dan parameterisasi ORM berjalan dengan baik.
![alt text](image/sqli-02-pma.png)
![alt text](image/sqli-02-performance.png)

**3. TC-SQLi-03 : Parameterized Query Verification (Automated Unit Test)**
* **Langkah Pengujian:** 
1. Buka aplikasi Terminal atau Command Prompt pada *environment* lokal aplikasi.
2. Eksekusi perintah spesifik berikut untuk menjalankan *unit test* otomatis: `python manage.py test performance.tests.PerformanceEvaluationTests.test_sqli_orm_whitebox_performance_views --verbosity=2`
3. Analisis log keluaran (*output*) pada layar terminal.
* **Hasil & Assertion:** Bukti eksekusi *unit test* tersedia dan menunjukkan seluruh pengujian berhasil dilewati (status `OK`). *Assertion* pada pengujian otomatis ini secara mutlak memvalidasi bahwa seluruh fungsi yang menerima input pengguna aman dari bahaya *code injection* maupun manipulasi SQL.
![alt text](image/sqli-03-performance.png)

**4. TC-SQLi-04 : Defense in Depth (Privilege Bypass Attempt)**
* **Langkah Pengujian:** 
1. Login menggunakan akun tingkat dasar (contoh: Employee).
2. Paksa *browser* untuk mengakses secara langsung URL detail kinerja karyawan lain yang bukan merupakan wewenang dari akun tersebut.
3. Perhatikan respons sistem terhadap permintaan akses tersebut.
* **Hasil & Assertion:** Sistem melakukan pemblokiran absolut dan menampilkan peringatan 403 (Akses Ditolak) beserta pesan error berwarna merah.
![alt text](image/sqli-04-performance.png)

### 5. Missing security headers

| Deskripsi | Keterangan |
| :--- | :--- |
| **Reference No:** | WEB_VUL_05 |
| **Risk Rating:** | Medium |
| **Status:** | Vulnerable | 
| **Tools Used:** | OWASP ZAProxy (ZAP) |

**Vulnerability Description:** 

Kerentanan ini terjadi ketika aplikasi atau server tidak menyertakan HTTP response headers yang berfungsi sebagai mekanisme tambahan untuk meningkatkan keamanan pada sisi klien. Security headers berfungsi untuk memberikan instruksi kepada browser pengguna untuk mengaktifkan berbagai mekanisme perlindungan tambahan saat mengakses aplikasi. Terdapat beberapa header penting yang terdeteksi belum diterapkan pada aplikasi, yaitu Content Security Policy (CSP), X-Frame-Options (perlindungan terhadap clickjacking), X-Content-Type-Options, dan Strict-Transport-Security (HSTS). Tidak adanya header-header tersebut dapat mengurangi lapisan pertahanan aplikasi terhadap berbagai serangan, seperti Cross-Site Scripting (XSS), clickjacking, MIME-sniffing, dan eksploitasi lain yang memanfaatkan kelemahan pada sisi browser pengguna.

**Vulnerability Identified by / How It Was Discovered:** 

Automated Analysis (OWASP ZAProxy)

**Vulnerable URLs / Target Endpoints:**

`http://127.0.0.1:8000/*`
Kerentanan ini bersifat sistemik, yang berarti bahwa kerentanan ini memengaruhi seluruh endpoint dan halaman pada aplikasi karena security headers belum dikonfigurasi pada middleware global aplikasi.

**Implications / Consequences of not Fixing the Issue:**

Meskipun aplikasi telah menerapkan praktik secure coding pada sisi backend, tidak adanya security headers ini dapat membuat browser pengguna menjadi lebih rentan terhadap berbagai serangan berbasis client-side. Tanpa header X-Frame-Options, penyerang dapat memuat aplikasi HR & Payroll ke dalam iframe pada website berbahaya untuk menjebak pengguna melakukan klik pada tombol atau fitur sensitif (clickjacking atau UI redressing). Selain itu, tanpa X-Content-Type-Options, browser dapat melakukan MIME-sniffing, yaitu mencoba menebak jenis file secara otomatis, yang berpotensi menyebabkan file statis dieksekusi sebagai skrip berbahaya. Tidak adanya Content Security Policy (CSP) juga membuat browser tidak memiliki batasan yang jelas terkait sumber resource yang boleh dimuat dan dijalankan, seperti script, stylesheet, maupun gambar. Hal ini dapat meningkatkan risiko eksploitasi berbasis Cross-Site Scripting (XSS) dan injeksi resource berbahaya dari sumber eksternal yang tidak terpercaya.

**Remediation & Suggested Countermeasures:**
Karena kerentanan ini berasal dari konfigurasi server atau environment aplikasi, proses mitigasi dapat dilakukan secara terpusat tanpa perlu mengubah logika utama pada views aplikasi. Disarankan untuk memperbarui konfigurasi settings.py pada Django dengan menerapkan beberapa pengamanan berikut:
* Menambahkan `django.middleware.security.SecurityMiddleware` dan `django.middleware.clickjacking.XFrameOptionsMiddleware` ke dalam daftar `MIDDLEWARE`.
* Mengaktifkan proteksi anti-clickjacking dengan menambahkan konfigurasi `X_FRAME_OPTIONS = 'DENY'`.
* Mencegah eksploitasi MIME-sniffing dengan menambahkan `SECURE_CONTENT_TYPE_NOSNIFF = True`.
* Mengaktifkan perlindungan tambahan terhadap XSS pada browser dengan `SECURE_BROWSER_XSS_FILTER = True`.

**References:** 
* https://owasp.org/www-project-secure-headers/
* https://cwe.mitre.org/data/definitions/693.html
* https://cwe.mitre.org/data/definitions/1021.html
* https://docs.djangoproject.com/en/stable/ref/middleware/#module-django.middleware.security

#### **Proof of Concept (PoC) & Test Execution:**

CWE: CWE-693 (Protection Mechanism Failure) dan CWE-1021 (Improper Restriction of Rendered UI Layers or Frames)

1. Memastikan server lokal Django berjalan pada `127.0.0.1:8000`.
![alt text](image/zap-1.png)
2. Menjalankan OWASP ZAP dan melakukan proses crawling menggunakan fitur Manual Explore dan Automated Scan agar seluruh struktur aplikasi dapat dipetakan ke dalam panel Sites.
![alt text](image/zap-2.png)
3. Setelah proses Active Scan selesai dilakukan, lihat hasil pemindaian pada panel Alerts.
4. Menganalisis hasil scanning yang diberikan oleh OWASP ZAP. Tools tersebut menampilkan beberapa alert berwarna kuning dan oranye dengan tingkat keparahan Low dan Medium. Alert tersebut secara spesifik menyebutkan *Content Security Policy (CSP) Header Not Set*, *Missing Anti-clickjacking Header*, dan *X-Content-Type-Options Header Missing*. Pada hasil alert, juga ditemukan label Systemic yang menunjukkan bahwa tidak adanya security headers tersebut memengaruhi seluruh response HTTP yang dihasilkan aplikasi, bukan hanya pada satu endpoint tertentu.
![alt text](image/zap.png)

### 6. Insecure External Script & Resource Inclusion

| Deskripsi | Keterangan |
| :--- | :--- |
| **Reference No:** | WEB_VUL_06 |
| **Risk Rating:** | Medium |
| **Status:** | Vulnerable | 
| **Tools Used:** | OWASP ZAProxy (ZAP) |

**Vulnerability Description:** 

Kerentanan ini terdeteksi ketika aplikasi web memuat sumber daya atau aset eksternal, seperti library JavaScript, file CSS, dan ikon dari Content Delivery Network (CDN) pihak ketiga tanpa menerapkan mekanisme validasi keamanan tambahan. ZAP mendeteksi dua isu utama dalam kategori ini, yaitu Subresource Integrity (SRI) Attribute Missing dan Cross-Domain JavaScript Source File Inclusion. Tidak adanya atribut keamanan SRI membuat browser tidak dapat memverifikasi integritas file eksternal yang dimuat oleh aplikasi. Akibatnya, aplikasi sepenuhnya mempercayai file yang diunduh dari server pihak ketiga tanpa memastikan apakah isi file tersebut telah dimodifikasi atau disisipi kode berbahaya. Selain itu, penggunaan file JavaScript lintas domain juga meningkatkan risiko apabila server CDN atau sumber eksternal mengalami kebobolan sistem dikarenakan skrip berbahaya dapat dieksekusi langsung pada browser pengguna melalui aplikasi yang sedang diakses.

**Vulnerability Identified by / How It Was Discovered:** 

Automated Analysis (OWASP ZAProxy)

**Vulnerable URLs / Target Endpoints:**

`http://127.0.0.1:8000/*`
Kerentanan ini bersifat sistemik, yang berarti bahwa kerentanan ini ditemukan secara luas pada template HTML utama aplikasi, yaitu `base.html` atau layout utama yang memuat aset eksternal, misalnya framework Tailwind CSS dan dependensi antarmuka lainnya dari CDN pihak ketiga.

**Implications / Consequences of not Fixing the Issue:**

Penggunaan resource eksternal tanpa mekanisme validasi integritas dapat meningkatkan risiko supply chain attack. Jika server pihak ketiga atau CDN tempat penyimpanan script tersebut berhasil dibobol, penyerang dapat mengganti file yang valid dengan script berbahaya, seperti keylogger, cookie stealer, atau malicious JavaScript lainnya. Karena aplikasi tidak melakukan proses verifikasi integritas file, browser pengguna akan tetap memuat dan mengeksekusi script tersebut seolah-olah merupakan bagian resmi dari aplikasi HR & Payroll. Selain itu, pemuatan JavaScript lintas domain (cross-domain JavaScript inclusion) juga meningkatkan risiko eksploitasi apabila pihak ketiga mengalami pembobolan atau melakukan perubahan berbahaya pada resource yang digunakan. Dampak dari kerentanan ini dapat berupa pencurian session pengguna, manipulasi tampilan aplikasi, dan serangan Cross-Site Scripting (XSS) dalam skala besar yang memengaruhi seluruh pengguna aplikasi.

**Remediation & Suggested Countermeasures:**
Untuk memitigasi risiko pembobolan dari resource pihak ketiga, disarankan untuk menerapkan mekanisme Subresource Integrity (SRI) pada seluruh tag `<script>` dan `<link>` yang memuat resource eksternal. Beberapa langkah mitigasi yang dapat diterapkan antara lain:
* Menambahkan atribut integrity yang berisi hash kriptografis, misalnya SHA-384 dari file asli setiap dilakukannya pemanggilan resource eksternal.
* Menambahkan atribut crossorigin="anonymous" agar browser tidak mengirimkan kredensial pengguna saat mengakses resource eksternal tersebut.
* Melakukan pembatasan sumber resource menggunakan Content Security Policy (CSP) agar hanya domain terpercaya yang dapat memuat script ke dalam aplikasi.

**References:**
* https://owasp.org/www-community/controls/Subresource_Integrity
* https://cwe.mitre.org/data/definitions/829.html 
* https://cwe.mitre.org/data/definitions/345.html

#### **Proof of Concept (PoC) & Test Execution:**

CWE: CWE-829 (Inclusion of Functionality from Untrusted Control Sphere) dan CWE-345 (Insufficient Verification of Data Authenticity)

1. Memastikan server lokal Django berjalan pada `127.0.0.1:8000`.
![alt text](image/zap-1.png)
2. Menjalankan OWASP ZAP dan melakukan proses crawling menggunakan fitur Manual Explore dan Automated Scan agar seluruh struktur aplikasi dapat dipetakan ke dalam panel Sites.
![alt text](image/zap-2.png)
3. Setelah proses Active Scan selesai dilakukan, lihat hasil pemindaian pada panel Alerts.
4. Menganalisis hasil scanning yang diberikan oleh OWASP ZAP. Tools tersebut menampilkan beberapa alert berwarna kuning dan oranye dengan tingkat keparahan Low dan Medium. Alert tersebut secara spesifik menyebutkan *Sub Resource Integrity Attribute Missing (Systemic)* dan *Cross-Domain JavaScript Source File Inclusion (Systemic)*. Detail peringatan menunjukkan bahwa aplikasi memuat script dari domain pihak ketiga tanpa menggunakan atribut integrity sehingga browser tidak dapat melakukan proses verifikasi integritas file sebelum dijalankan. Hal ini menandakan bahwa resource eksternal yang digunakan belum memiliki perlindungan tambahan terhadap potensi manipulasi file dari pihak ketiga.
![alt text](image/zap.png)