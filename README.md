\# Tugas Akhir - Pipeline CI



\## Deskripsi

Proyek ini merupakan implementasi Continuous Integration (CI) menggunakan Python. Program yang dibuat adalah kalkulator sederhana dengan fungsi penjumlahan dan pengurangan.



\## Teknologi yang Digunakan

\- Python

\- Pytest

\- Pytest-Cov

\- Ruff

\- Black

\- Pre-commit

\- GitHub Actions



\## Pemeriksaan Kualitas Kode

Pemeriksaan kualitas kode dilakukan menggunakan:

\- Ruff untuk memeriksa kualitas kode.

\- Black untuk memeriksa format kode.

\- Pytest untuk menjalankan pengujian unit.

\- Pytest-Cov untuk mengukur code coverage.

\- Pre-commit untuk menjalankan pemeriksaan otomatis sebelum commit.



\## Menjalankan Pengujian Lokal



Aktifkan virtual environment, kemudian jalankan:



```bash

ruff check .

black --check .

pytest --cov=. --cov-fail-under=80

```



\## Continuous Integration

GitHub Actions menjalankan pemeriksaan lint, format, pengujian unit, dan coverage secara otomatis ketika terjadi push atau Pull Request ke branch `main`.



\## Coverage Gate

Batas minimum code coverage yang ditetapkan adalah 80%.



\## Pre-commit Hook

Pre-commit digunakan untuk menjalankan pemeriksaan Ruff dan Ruff Format secara otomatis sebelum proses commit.



\## Branch Protection

Branch `main` dilindungi menggunakan GitHub Rulesets agar perubahan dilakukan melalui Pull Request.

