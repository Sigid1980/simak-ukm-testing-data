# SIMAk-UKM: skrip dan data uji black-box

Repositori ini berisi skrip pengujian black-box dan hasil uji aplikasi SIMAk-UKM (modul Skrining Faktor Risiko PTM), sebagai data pendukung naskah publikasi.

**Semua data di sini fiktif.** Nama mahasiswa, NIM, nomor HP, email, dan hasil pengukuran dibuat hanya untuk pengujian. Tidak ada data skrining asli.

## Isi

| File | Keterangan |
|---|---|
| `scripts/setup.php` | Membuat database SQLite uji dan akun fiktif (password uji `Rahasia123`) |
| `scripts/bbtest.py` | Menjalankan 27 kasus uji black-box lewat API aplikasi |
| `scripts/seed_api.py`, `scripts/seed_shots.php` | Mengisi data contoh fiktif untuk tangkapan layar |
| `scripts/shots.js`, `scripts/shots_en.js` | Mengambil tangkapan layar dengan Playwright (versi Indonesia dan Inggris) |
| `results/result.json` | Hasil mentah pengujian |
| `results/table.md` | Tabel hasil pengujian (bahasa Indonesia) |
| `results/en_rows.py` | Tabel hasil pengujian (bahasa Inggris) |

## Cara menjalankan

1. Siapkan source code aplikasi SIMAk-UKM (`simak-app`) dan PHP 8.1+ dengan ekstensi `pdo_sqlite`.
2. Buat database uji: `php scripts/setup.php /path/ke/simak-app`
3. Jalankan server lokal: `php -S 127.0.0.1:8765 -t /path/ke/simak-app`
4. Jalankan pengujian: `python3 scripts/bbtest.py`

## Lisensi

Skrip dirilis dengan lisensi MIT (lihat `LICENSE`). Data hasil uji di folder `results/` boleh dipakai ulang dengan menyebutkan sumbernya (CC BY 4.0).
