# Praktikum 09 — Binary Tree Kustom & Traversal (DFS dan BFS)

**Mata kuliah:** INF105 — Struktur Data

## Identitas Mahasiswa

- Nama: [Muchammad Ichwanul Azis]
- NIM: [250403010028]

## Struktur Folder

```text
pertemuan-09/
├── README.md
├── custom_queue.py
├── praktikum_09.py
└── test_praktikum_09.py
```

## Cara Menjalankan

Jalankan program utama:

```bash
python praktikum_09.py
```

Jalankan pengujian otomatis:

```bash
python -m unittest -v
```

## Hasil yang Diharapkan

Untuk pohon pada modul (A sebagai root; B dan C anak A; D dan E anak B; F anak kanan C):

| Properti / Traversal | Hasil |
|---|---|
| Tinggi pohon (edge) | `2` |
| Jumlah node | `6` |
| Jumlah leaf | `3` |
| Pre-Order (NLR) | `['A', 'B', 'D', 'E', 'C', 'F']` |
| In-Order (LNR) | `['D', 'B', 'E', 'A', 'C', 'F']` |
| Post-Order (LRN) | `['D', 'E', 'B', 'F', 'C', 'A']` |
| BFS / Level-Order | `['A', 'B', 'C', 'D', 'E', 'F']` |

Studi kasus ukuran direktori menghasilkan **18.000 KB**, yaitu 2.400 + 600 + 15.000 KB.

## Jawaban Pertanyaan Analisis

### 1. Kategori pohon pada Tugas 1

Pohon tersebut bukan Full Binary Tree karena simpul C hanya memiliki satu anak, yaitu F. Pohon tersebut juga bukan Complete Binary Tree karena terdapat posisi anak kiri C yang kosong, sedangkan anak kanan C terisi. Pohon tersebut bukan Perfect Binary Tree karena tidak semua simpul internal memiliki dua anak dan semua daun tidak berada pada level yang sama. Pohon ini juga bukan Skewed Binary Tree karena tidak membentuk satu jalur tunggal; root A memiliki dua anak dan B juga memiliki dua anak.

Jadi, berdasarkan empat kategori yang disebutkan dalam soal, pohon tersebut **tidak termasuk Full, Complete, Perfect, maupun Skewed Binary Tree**.

### 2. Mengapa penghitungan ukuran folder atau penghapusan direktori menggunakan Post-Order?

Post-Order mengunjungi subtree kiri, subtree kanan, kemudian simpul induk (Left–Right–Node). Pada hierarki direktori, ukuran total folder induk baru dapat dihitung setelah ukuran seluruh subfolder dan berkas di dalamnya diketahui. Demikian pula, saat menghapus direktori, isi di dalam direktori harus dihapus terlebih dahulu sebelum direktori induknya dihapus. Jika induk diproses lebih dahulu seperti pada Pre-Order, induk dapat diproses ketika anak-anaknya masih ada. Karena itu, Post-Order sesuai untuk operasi yang membutuhkan pemrosesan anak sebelum induk.

### 3. Apakah Pre-Order dan Post-Order saja cukup untuk rekonstruksi unik?

Tidak selalu. Pre-Order dan Post-Order saja tidak cukup untuk merekonstruksi Binary Tree secara unik, terutama jika simpul hanya memiliki satu anak. Contoh dua pohon berbeda berikut memiliki urutan yang sama:

**Pohon 1 — B sebagai anak kiri A:**

```text
    A
   /
  B
```

**Pohon 2 — B sebagai anak kanan A:**

```text
  A
   \
    B
```

Keduanya memiliki Pre-Order `['A', 'B']` dan Post-Order `['B', 'A']`, tetapi struktur pohonnya berbeda. Informasi In-Order diperlukan untuk membedakan posisi subtree dalam rekonstruksi umum. Catatan: rekonstruksi dari Pre-Order dan In-Order pada implementasi praktikum mengasumsikan nilai setiap simpul unik.

## Dokumentasi Pengujian

Lampirkan screenshot hasil menjalankan `python praktikum_09.py` dan `python -m unittest -v` di bagian ini setelah pengujian dilakukan pada komputer Anda.

## Pengumpulan ke GitHub

Dari direktori repositori utama, jalankan:

```bash
git status
git add pertemuan-09/
git commit -m "docs & feat(pertemuan-09): complete BinaryTree lab, traversal, and unit tests"
git push origin main
```

Salin URL folder `pertemuan-09` di GitHub ke form pengumpulan SPADA.