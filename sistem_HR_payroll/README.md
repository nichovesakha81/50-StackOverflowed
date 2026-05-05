# Dokumen Pekerjaan

## Deskripsi Aplikasi

Aplikasi HR & Payroll ini adalah suatu aplikasi yang dibuat untuk membantu perusahaan dalam menjalankan berbagai fungsi pengelolaan sumber daya manusia atau yang biasa dilakukan oleh human resource (HR) dan fungsi penggajian secara efisien, aman, dan akurat. Sistem ini bertujuan untuk membuat proses administrasi yang sebelumnya manual menjadi suatu proses yang terintegrasi, cepat, dan otomatis. Dengan adanya aplikasi ini, pihak manajemen dan tim HR dapat memantau data operasional karyawan secara real-time, mengurangi human error dalam perhitungan kompensasi, dan meningkatkan produktivitas perusahaan. Pengembangan aplikasi ini dibagi menjadi lima fitur utama, di mana masing-masing fitur dikembangkan oleh setiap anggota kelompok. Berikut adalah kelima fitur yang telah diimplementasikan : 

1. Manage User Account & Profil

   Fitur inti untuk melakukan manajemen pengguna, yaitu membuat pengguna baru (create), membaca informasi tentang pengguna (read), mengubah informasi pengguna (update), dan menghapus pengguna (delete). Pembuatan akun dan fungsionalitas fitur ini dibatasi secara ketat berdasarkan peran otorisasi (Role-Based Access Control) yang terdiri dari 5 role valid, yaitu Employee, Manager, HR, Finance, dan Admin. Admin adalah orang yang memiliki hak untuk melakukan CRUD dalam data pengguna, sedangkan role lainnya hanya memiliki hak untuk membaca (read) tanpa mengubah, menambahkan, atau menghapus data apapun.
2. Absensi
   
3. Payroll
   
4. Performance Evaluation
   
5. Leave (Manajemen Cuti)
   

Stack teknologi yang digunakan dalam aplikasi ini menggunakan backend berbasis Python dengan framework Django. Framework Django dipilih karena sifatnya yang robust, mudah digunakan, serta penggunaan arsitektur Model-View-Template yang dapat membuat pengembangan aplikasi menjadi lebih efisien. Dari sisi keamanan, sistem memanfaatkan berbagai fitur bawaan Django, seperti perlindungan otomatis terhadap SQL Injection melalui penggunaan Object-Relational Mapping (ORM), penerapan algoritma kriptografi seperti PBKDF2 untuk memastikan password pengguna tersimpan dalam bentuk hash dan bukan plaintext, serta mekanisme proteksi terhadap serangan Cross-Site Request Forgery (CSRF) melalui penggunaan token pada setiap form. Untuk frontend, digunakan HTML5 dan CSS3 dengan framework Tailwind CSS untuk menghasilkan tampilan antarmuka yang modern, responsif, dan rapi. Pada bagian front end, juga digunakan integrasi JavaScript untuk fitur interaktif seperti modal agar sistem dapat berfungsi dengan optimal. Selain itu, sistem menggunakan database relasional (RDBMS) yang dikelola melalui Django ORM sehingga memudahkan proses pengelolaan data serta migrasi struktur tabel yang berkaitan.

## Implementasi Secure Coding
Kelima fitur dalam aplikasi telah menerapkan prinsip secure coding untuk memitigasi berbagai ancaman keamanan yang mungkin terjadi, khususnya Code Injection, Broken Authentication, CSRF, dan SQL Injection. Berikut akan dijelaskan mengenai keempat kerentanan yang diidentifikasi berdasarkan referensi Common Weakness Enumeration (CWE), kode sebelum dan sesudah sebagai perbandingan, dan teknik mitigasi yang dilakukan.

### Code Injection
Pada vulnerability ini, kerentanan yang dimitigasi mencakup CWE-79 (Cross-Site Scripting) dan CWE-94 (Code Injection), yaitu kondisi di mana aplikasi menampilkan kembali input pengguna tanpa proses sanitasi atau escaping yang memadai. Hal ini memungkinkan penyerang menyisipkan kode berbahaya seperti <script> atau <iframe> yang dapat dieksekusi di browser korban. 


### Broken Authentication

Pada vulnerability ini, kerentanan yang dimitigasi mencakup CWE-287 (Improper Authentication), CWE-522 (Insufficiently Protected Credentials), dan CWE-916 (Weak Password Hashing). Kerentanan ini muncul ketika sistem menyimpan password dalam bentuk plaintext atau menggunakan algoritma hashing yang lemah dan ketika mekanisme autentikasi dapat di-bypass atau session tidak dikelola dengan baik. 

### CSRF (Cross-Site Request Forgery)

Pada aspek CSRF (Cross-Site Request Forgery), kerentanan yang dimitigasi merujuk pada CWE-352, yaitu serangan yang memanfaatkan sesi pengguna yang sudah terautentikasi untuk mengirimkan permintaan tidak sah ke server. 

### SQL/Database Injection

Pada aspek SQL/Database Injection, kerentanan yang ditangani mengacu pada CWE-89 (SQL Injection), yaitu kondisi di mana input pengguna disisipkan langsung ke dalam query database tanpa sanitasi. Hal ini memungkinkan penyerang memanipulasi query untuk mengakses atau mengekstrak data sensitif. 

## Screenshot Aplikasi


## Hasil Test-Case

# Petunjuk Instalasi

# Video Demo dan Penjelasan
