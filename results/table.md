| No | Kelompok | Skenario | Masukan | Hasil yang diharapkan | Hasil aktual | Status |
| --- | --- | --- | --- | --- | --- | --- |
| TC01 | Autentikasi | Login dengan username dan password benar | admin / password benar | Masuk, peran administrator | HTTP 200, role administrator | Sesuai |
| TC02 | Autentikasi | Login dengan password salah | admin / password salah | Ditolak dengan pesan kesalahan | HTTP 401: Username atau password salah. | Sesuai |
| TC03 | Autentikasi | Pembatasan percobaan login gagal | 6 kali login gagal berturut-turut | Percobaan ke-6 diblokir 15 menit | kode: [401, 401, 401, 401, 401, 429] | Sesuai |
| TC04 | Keamanan | Permintaan POST tanpa token CSRF yang benar | Header X-CSRF salah | Ditolak | HTTP 419: Sesi kedaluwarsa. Muat ulang halaman. | Sesuai |
| TC05 | Keamanan | Perintah ubah data lewat GET | GET a=skrining_save | Ditolak, metode tidak diizinkan | HTTP 405 | Sesuai |
| TC06 | Autentikasi | Akun dengan password awal membuka data | Akun baru belum ganti password | Tidak menerima data skrining apa pun | jumlah data: 0 | Sesuai |
| TC07 | Autentikasi | Ganti password dengan password lemah | password baru "pendek" | Ditolak, minimal 8 karakter huruf dan angka | HTTP 400: Password baru minimal 8 karakter dengan huruf dan angka. | Sesuai |
| TC08 | Skrining | Input skrining dengan nilai normal | IMT 20,8; TD 110/70; GDS 90; kolesterol 150 | Tersimpan, hasil risiko rendah (hijau) | HTTP 200, risk hijau | Sesuai |
| TC09 | Skrining | Input skrining dengan tekanan darah tinggi | TD 150/95 mmHg | Hasil perlu dirujuk (merah) | HTTP 200, risk merah | Sesuai |
| TC10 | Skrining | Input skrining dengan IMT gemuk dan pra-hipertensi | BB 76 kg, TB 1,70 m (IMT 26,3); TD 125/75 | Hasil perlu pemantauan (kuning) | HTTP 200, risk kuning | Sesuai |
| TC11 | Skrining | Input skrining dengan gula darah sewaktu tinggi | GDS 210 mg/dl | Hasil perlu dirujuk (merah) | HTTP 200, risk merah | Sesuai |
| TC12 | Skrining | Input skrining dengan faktor risiko merokok | Pengukuran normal, merokok = Ya | Hasil perlu pemantauan (kuning) | HTTP 200, risk kuning | Sesuai |
| TC13 | Validasi | Simpan skrining tanpa nama | Nama kosong | Ditolak: nama wajib diisi | HTTP 400: Nama lengkap wajib diisi | Sesuai |
| TC14 | Validasi | Tinggi badan diisi dalam sentimeter | TB 160 | Ditolak: tinggi badan dalam meter | HTTP 400: Tinggi badan dalam meter, misalnya 1,60 | Sesuai |
| TC15 | Validasi | Tekanan darah di luar batas wajar | Sistolik 400 | Ditolak: tekanan darah tidak wajar | HTTP 400: Tekanan darah tidak wajar | Sesuai |
| TC16 | Hak akses | Mahasiswa mencoba menginput skrining | login mahasiswa, simpan skrining | Ditolak (403) | HTTP 403: Anda tidak punya akses untuk tindakan ini. | Sesuai |
| TC17 | Hak akses | Puskesmas mencoba menginput skrining | login puskesmas, simpan skrining | Ditolak (403) | HTTP 403 | Sesuai |
| TC18 | Hak akses | Dosen menimpa skrining yang diinput petugas lain | dosen1 menyimpan ulang data mahasiswa yang diskrining duta | Ditolak (403) | HTTP 403: Mahasiswa ini sudah diskrining petugas lain. Hubungi Duta AOC atau Admin untuk memperbarui. | Sesuai |
| TC19 | Hak akses | Mahasiswa melihat data skrining | login mhs1 | Hanya data miliknya sendiri yang tampil | 1 data, NIM ['2201001'] | Sesuai |
| TC20 | Hak akses | Dosen melihat daftar mahasiswa | login dosen1 | Hanya status sudah/belum skrining, tanpa jawaban dan hasil | 3 baris, 0 baris berisi jawaban/hasil | Sesuai |
| TC21 | Hak akses | Puskesmas melihat daftar rujukan | login puskesmas | Hanya mahasiswa berstatus merah, tanpa isian formulir lengkap | 1 baris, NIM ['2201002'], kolom ['a', 'hasil', 'hp', 'nama', 'nim', 'prodi', 'tl'] | Sesuai |
| TC22 | Hak akses | Duta AOC melihat data skrining | login duta | Seluruh data dan jawaban tampil | 3 baris lengkap | Sesuai |
| TC23 | Rujukan | Puskesmas mencatat tindak lanjut | NIM merah, status Dijadwalkan | Tersimpan | HTTP 200 | Sesuai |
| TC24 | Rujukan | Puskesmas mencatat tindak lanjut mahasiswa tidak dirujuk | NIM berstatus hijau | Ditolak: rujukan tidak ditemukan | HTTP 400: Rujukan tidak ditemukan. | Sesuai |
| TC25 | Hak akses | Mahasiswa mencoba mencatat tindak lanjut | login mahasiswa | Ditolak (403) | HTTP 403 | Sesuai |
| TC26 | Hak akses | Non-admin mencoba menambah akun administrator | login duta, tambah user | Ditolak (403) | HTTP 403 | Sesuai |
| TC27 | Administrasi | Admin menambah akun baru | username pkm2, peran puskesmas | Tersimpan, akun wajib ganti password saat masuk pertama | HTTP 200 | Sesuai |
| TC28 | Aktivitas AOC | Duta mencatat aktivitas skrining | jenis Skrining PTM | Tersimpan berstatus Menunggu | HTTP 200, AOC-0001 | Sesuai |
| TC29 | Hak akses | Duta mencoba memverifikasi aktivitasnya sendiri | login duta, verifikasi | Ditolak (403) | HTTP 403 | Sesuai |
| TC30 | Aktivitas AOC | Dosen meminta perbaikan tanpa catatan | status Perlu diperbaiki, catatan kosong | Ditolak: catatan wajib | HTTP 400: Tulis catatan perbaikan dulu. | Sesuai |
