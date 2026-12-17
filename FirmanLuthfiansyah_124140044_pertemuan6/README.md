# RESTful API Manajemen Matakuliah (Pyramid + PostgreSQL)

Tugas Praktikum Pengembangan Aplikasi Web (PAW) - Pertemuan 6: Pyramid Framework

## Identitas Praktikan

| Keterangan      | Isi                      |
| --------------- | ------------------------ |
| Nama Lengkap    | FIRMAN LUTHFIANSYAH      |
| NIM             | 124140044                |
| Kelas Praktikum | RA                       |

## Deskripsi

Aplikasi RESTful API berbasis **Pyramid** dengan database **PostgreSQL** untuk mengelola data mata kuliah. Prinsip arsitektur yang diterapkan:

- **Model data (SQLAlchemy ORM)**: model `Matakuliah` dengan method `to_dict()` untuk serialisasi JSON.
- **Migrasi database (Alembic)**: pembuatan tabel dikelola melalui berkas revisi.
- **Routing (URL Dispatch)**: setiap endpoint menggunakan predikat `request_method`.
- **View controller CRUD**: validasi input dan respons status HTTP 200, 400, dan 404.

## Struktur Direktori

```text
FirmanLuthfiansyah_124140044_pertemuan6/
├── README.md
├── requirements.txt
├── alembic.ini
├── run.py                          # menjalankan server
├── api_test.http                   # kumpulan request pengujian
├── screenshots/                    # bukti pengujian
└── pyramid_mahasiswa/
    ├── __init__.py                 # fungsi main() aplikasi
    ├── config.py                   # URL koneksi database
    ├── routes.py                   # konfigurasi routes
    ├── alembic/
    │   ├── env.py
    │   ├── script.py.mako
    │   └── versions/
    │       └── 20261130_create_matakuliah_table.py
    ├── models/
    │   ├── __init__.py             # registrasi model dan session database
    │   ├── meta.py                 # Base untuk model ORM
    │   └── matakuliah.py           # model Matakuliah
    ├── scripts/
    │   └── initialize_db.py        # seeding data awal
    └── views/
        └── matakuliah.py           # view controller CRUD
```

## Model Data

Tabel `matakuliah`:

| Kolom      | Tipe    | Keterangan                           |
| ---------- | ------- | ------------------------------------ |
| `id`       | Integer | Primary key, autoincrement           |
| `kode_mk`  | Text    | Unique, not null (contoh: `IF2110`)  |
| `nama_mk`  | Text    | Not null (contoh: `Pemrograman Web`) |
| `sks`      | Integer | Not null, harus lebih dari 0         |
| `semester` | Integer | Not null, harus lebih dari 0         |

## Daftar Endpoint

| Method   | URL                    | Keterangan              | Status        |
| -------- | ---------------------- | ----------------------- | ------------- |
| `GET`    | `/api/matakuliah`      | Daftar seluruh mata kuliah | 200        |
| `GET`    | `/api/matakuliah/{id}` | Detail mata kuliah      | 200, 404      |
| `POST`   | `/api/matakuliah`      | Menambah mata kuliah    | 200, 400      |
| `PUT`    | `/api/matakuliah/{id}` | Memperbarui mata kuliah | 200, 400, 404 |
| `DELETE` | `/api/matakuliah/{id}` | Menghapus mata kuliah   | 200, 404      |

Aturan validasi:

- `POST` mewajibkan `kode_mk`, `nama_mk`, `sks`, dan `semester`. Jika ada yang kosong atau tidak dikirim, server mengembalikan **400**.
- `sks` dan `semester` harus bilangan bulat **lebih dari 0**. Nilai nol, negatif, desimal, dan teks ditolak dengan **400**.
- `kode_mk` harus unik. Kode yang sudah terdaftar ditolak dengan **400**.
- `PUT` bersifat parsial: hanya field yang dikirim yang diubah, dengan aturan validasi yang sama.
- ID yang tidak ada atau bukan angka menghasilkan **404**.
- Respons error selalu berbentuk `{"error": "pesan kesalahan"}`.

## Instalasi dan Menjalankan

Prasyarat: Python 3.10 atau lebih baru, dan PostgreSQL.

Semua perintah dijalankan dari folder yang berisi `run.py` dan `alembic.ini`.

### 1. Buat database PostgreSQL

Buat database dan user lewat pgAdmin 4 atau psql:

```sql
CREATE DATABASE pyramid_mahasiswa;
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;
\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;
```

Jika user, password, atau nama database berbeda, ubah `DATABASE_URL` pada `pyramid_mahasiswa/config.py`.

### 2. Virtual environment dan dependensi

```bash
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux
python -m pip install -r requirements.txt
```

### 3. Migrasi Alembic (membuat tabel)

```bash
python -m alembic upgrade head
```

### 4. Seeding data awal

```bash
python -m pyramid_mahasiswa.scripts.initialize_db
```

Perintah ini menambahkan 4 mata kuliah (`IF2110`, `IF3140`, `IF2120`, `IF3130`). Aman dijalankan berulang kali karena data yang sudah ada dilewati.

### 5. Menjalankan server

```bash
python run.py
```

Server berjalan di `http://localhost:6543`. Hentikan dengan `Ctrl+C`.

## Pengujian

Pengujian dilakukan dengan cURL (jalankan di terminal kedua saat server aktif). Pengguna Windows PowerShell menggunakan `curl.exe`.

**1. GET semua mata kuliah (200)**

```bash
curl -i http://localhost:6543/api/matakuliah
```

![GET semua](screenshots/01-get-all.png)

**2. GET detail (200)**

```bash
curl -i http://localhost:6543/api/matakuliah/1
```

![GET detail](screenshots/02-get-detail.png)

**3. GET ID tidak ada (404)**

```bash
curl -i http://localhost:6543/api/matakuliah/999
```

![GET 404](screenshots/03-get-404.png)

**4. POST data baru (200)**

```bash
curl -i -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d '{"kode_mk": "IF4010", "nama_mk": "Kecerdasan Buatan", "sks": 3, "semester": 6}'
```

![POST sukses](screenshots/04-post.png)

**5. POST tanpa kode_mk (400)**

```bash
curl -i -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d '{"nama_mk": "Tanpa Kode", "sks": 3, "semester": 2}'
```

![POST 400](screenshots/05-post-400.png)

**6. POST sks tidak valid (400)**

```bash
curl -i -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d '{"kode_mk": "IF9999", "nama_mk": "Uji SKS", "sks": 0, "semester": 2}'
```

![POST sks 0](screenshots/06-post-sks-invalid.png)

**7. PUT memperbarui data (200)**

```bash
curl -i -X PUT http://localhost:6543/api/matakuliah/1 -H "Content-Type: application/json" -d '{"nama_mk": "Pemrograman Web Lanjut", "sks": 4}'
```

![PUT](screenshots/07-put.png)

**8. DELETE (200)**

```bash
curl -i -X DELETE http://localhost:6543/api/matakuliah/5
```

![DELETE](screenshots/08-delete.png)

**9. GET ID yang sudah dihapus (404)**

```bash
curl -i http://localhost:6543/api/matakuliah/5
```

![GET setelah delete](screenshots/09-after-delete-404.png)

Contoh respons `GET /api/matakuliah/1`:

```json
{"matakuliah": {"id": 1, "kode_mk": "IF2110", "nama_mk": "Pemrograman Web", "sks": 3, "semester": 3}}
```

Catatan Windows PowerShell: body JSON memakai tanda kutip yang di-escape, contoh:

```bash
curl.exe -i -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF4010\",\"nama_mk\":\"Kecerdasan Buatan\",\"sks\":3,\"semester\":6}"
```

Alternatif: buka `api_test.http` di VS Code dengan ekstensi **REST Client**, lalu klik *Send Request* pada setiap blok.

## Catatan

- Respons sukses menggunakan status `200 OK` sesuai ketentuan tugas.
- Folder `venv/` dan cache Python tidak diunggah karena sudah tercantum di `.gitignore`.
- Kredensial pada `config.py` hanya untuk pengembangan lokal.