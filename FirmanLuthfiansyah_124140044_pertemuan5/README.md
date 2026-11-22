# Pertemuan 5 - Sistem Manajemen Perpustakaan

Nama: Firman Luthfiansyah  
NIM: 124140044
Kelas : RA

## Struktur program

- `library_item.py` berisi abstract class `ItemPerpustakaan` serta class
  turunan `Buku` dan `Majalah`.
- `library.py` berisi class `Perpustakaan` untuk mengelola koleksi.
- `main.py` menjalankan contoh penambahan, pencarian, dan perubahan status item.

## Konsep OOP yang digunakan

1. **Abstract class**: `ItemPerpustakaan` memiliki method abstrak
   `ambil_detail`.
2. **Inheritance**: `Buku` dan `Majalah` mewarisi `ItemPerpustakaan`.
3. **Encapsulation**: koleksi disimpan pada atribut private `__koleksi`,
   sedangkan status item menggunakan atribut protected `_tersedia`.
4. **Property**: atribut `penulis`, `nomor_edisi`, dan `tersedia` dibaca
   melalui property decorator.
5. **Polymorphism**: method `ambil_detail` memberikan hasil berbeda untuk
   objek `Buku` dan `Majalah`.

## Cara menjalankan

Buka terminal di folder `tugas_perpustakaan`, kemudian jalankan:

```text
python main.py
```

