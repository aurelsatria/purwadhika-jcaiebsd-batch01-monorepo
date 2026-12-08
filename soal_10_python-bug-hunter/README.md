# Bug Hunter: Kafe Senja

Kamu baru bergabung sebagai developer di **Kafe Senja**. Developer sebelumnya sudah pergi, dan meninggalkan sebuah program
yang membaca catatan pesanan harian (`orders.txt`), menghitung total belanja tiap pelanggan, lalu menulis laporan ke `report.txt`.

Pemilik kafe mengeluh: **program ini penuh masalah**. Ada yang error, ada yang hasilnya salah, bahkan ada yang membuat program macet.
Tugasmu: temukan semua bug di `app.py`, perbaiki, dan buktikan dengan test.

Soal ini mencakup seluruh materi yang sudah dipelajari:

| Materi | Muncul di |
| --- | --- |
| Conditional (`if-elif-else`, operator logika) | BUG-01, BUG-07 |
| Loop (`for`, `while`, `return` di dalam loop) | BUG-08, BUG-09 |
| Collection (list, tuple, dictionary, set) | BUG-04, BUG-05, BUG-06 |
| Function (namespace scope, rekursi) | BUG-11, BUG-12 |
| File handling (baca, tulis, error handling) | BUG-02, BUG-03, BUG-10 |

## Persiapan

```bash
git clone https://github.com/<username-kamu>/python-bug-hunter.git
cd python-bug-hunter
pip install -r requirements.txt     # untuk pytest
```

## Misi

1. Jalankan `pytest`. Di awal, banyak test yang gagal.
2. Cari penyebab tiap bug di `app.py`, lalu perbaiki.
3. Catat temuanmu di **`BUG_LOG.md`**: apa penyebabnya dan apa perbaikannya.
4. Ulangi sampai seluruh test lolos, lalu jalankan `python app.py` dan pastikan laporan yang tercetak masuk akal.

## Tiket Bug

Setiap tiket adalah keluhan dari sisi pengguna. Kamu yang harus mencari **baris kode mana** yang menyebabkannya.

| ID | Fungsi | Keluhan |
| --- | --- | --- |
| BUG-01 | `parse_order` | Pesanan dengan jumlah 0 atau harga 0 tetap tercatat sebagai pesanan valid. |
| BUG-02 | `load_orders` | Program error saat membaca `orders.txt`, dan isi `orders.txt` malah hilang. |
| BUG-03 | `load_orders` | Jika file pesanan tidak ada, program crash. Seharusnya hasilnya daftar kosong. |
| BUG-04 | `total_per_customer` | Pelanggan yang memesan lebih dari sekali hanya terhitung pesanan terakhirnya. |
| BUG-05 | `unique_items` | Program crash saat membuat daftar item unik. |
| BUG-06 | `top_customers` | "Top 3 pelanggan" hanya menampilkan 2 orang. |
| BUG-07 | `discount_rate` | Pelanggan dengan total 127.000 hanya dapat diskon 5%, padahal seharusnya 10%. |
| BUG-08 | `first_over` | Pelanggan pertama yang melewati batas sering tidak ditemukan (hasilnya `None`). |
| BUG-09 | `count_pages` | Program macet dan tidak pernah selesai saat menghitung halaman struk. |
| BUG-10 | `write_report` | Setiap program dijalankan, `report.txt` makin panjang karena laporan lama tidak terhapus. |
| BUG-11 | `next_queue_number` | Program crash saat mengambil nomor antrian. |
| BUG-12 | `card_checksum` | Checksum kartu member benar untuk sebagian nomor, tetapi untuk nomor lain program crash. |

Spesifikasi perilaku yang **benar** tiap fungsi tertulis di docstring-nya di `app.py`.

## Cara Berburu Bug

Jangan menebak-nebak. Pakai urutan berikut, satu bug pada satu waktu:

1. **Reproduce**: jalankan test atau panggilan yang gagal, dan catat hasil yang salah.
2. **Isolate**: persempit ke satu fungsi. Tambahkan `print()` sementara untuk melihat nilai variabel di dalam fungsi.
3. **Hypothesize**: tuliskan dugaanmu, "kode ini salah karena ...".
4. **Fix**: ubah sekecil mungkin. Perbaikan biasanya hanya 1 sampai 3 baris.
5. **Verify**: jalankan ulang test, dan coba beberapa kasus tepi (kosong, nol, batas).

Contoh pada bug lain yang **bukan** bagian dari 12 tiket di atas. Fungsi ini seharusnya menghitung bilangan genap:

```python
def count_even(numbers):
    count = 0
    for n in numbers:
        if n % 2 == 1:
            count += 1
    return count
```

| Langkah | Input | Proses | Output |
| --- | --- | --- | --- |
| 1. Reproduce | `count_even([2, 4, 5])` | jalankan fungsinya | `1`, harusnya `2` |
| 2. Isolate | `print(n, n % 2)` di dalam loop | lihat tiap putaran | `2 0`, `4 0`, `5 1`. Yang dihitung hanya `5` |
| 3. Hypothesize | kondisi `n % 2 == 1` | bandingkan dengan tujuan (menghitung genap) | kondisinya menghitung ganjil, jadi terbalik |
| 4. Fix | ubah `== 1` menjadi `== 0` | - | kode diperbaiki |
| 5. Verify | `[2, 4, 5]`, `[]`, `[1, 3]` | jalankan lagi | `2`, `0`, `0` |

## Cara Mengecek

```bash
pytest                      # semua test
pytest -v                   # tampilkan nama tiap test
pytest -k parse_order       # hanya test untuk satu fungsi
python app.py               # jalankan program yang sesungguhnya
```

Jika ada test yang gagal, pytest menampilkan panggilan fungsi, hasil fungsimu, dan hasil yang diharapkan.
Dua test terakhir (`test_full_report_lines` dan `test_main_writes_report_file`) menggabungkan semua fungsi, jadi sebaiknya dikerjakan paling akhir.

**Peringatan:** karena salah satu bug, menjalankan `python app.py` pada kode awal bisa **menghapus isi `orders.txt`**.
Jika file itu tiba-tiba kosong, pulihkan dengan:

```bash
git checkout -- orders.txt
```

## Aturan

- Jangan mengubah nama fungsi, parameter, dan variabel global yang sudah ada.
- Jangan mengubah isi folder `tests/`.
- Jangan menulis ulang seluruh `app.py`. Perbaiki bug-nya saja.
- Jangan `import` library apa pun.
- Beberapa bug baru terlihat setelah bug lain diperbaiki. Itu normal.

## Petunjuk

Coba dulu tanpa petunjuk. Jika sudah buntu lebih dari 15 menit pada satu bug, buka petunjuk untuk bug itu saja.
Semua petunjuk berbentuk pertanyaan untuk membantu kamu berpikir, bukan jawaban.

<details>
<summary>BUG-01 sampai BUG-03</summary>

- **BUG-01:** Lihat kondisi penolakan di akhir `parse_order`. Uji dengan tangan: `qty = 0` dan `price = 18000`. Berapa nilai tiap bagian kondisi, dan berapa hasil gabungannya?
- **BUG-02:** Error apa yang muncul, dan di baris mana? Apa arti argumen kedua pada `open(path, ...)`? Apa bedanya mode `"r"`, `"w"`, dan `"a"`?
- **BUG-03:** Kerjakan setelah BUG-02. Jalankan `open("tidak_ada.txt")` di terminal dan lihat nama error-nya. Samakah dengan nama exception yang ditangkap di `except`?

</details>

<details>
<summary>BUG-04 sampai BUG-06</summary>

- **BUG-04:** Telusuri dengan tangan untuk pelanggan yang muncul dua kali. Setelah baris kedua diproses, apa isi `totals[customer]`? Apakah nilai lamanya masih dipakai?
- **BUG-05:** Apa tipe data hasil dari `{}`? Bagaimana cara membuat *set* kosong?
- **BUG-06:** Hitung manual: `ranked[:n - 1]` menghasilkan berapa elemen untuk `n = 3`? Dan untuk `n = 0`?

</details>

<details>
<summary>BUG-07 sampai BUG-09</summary>

- **BUG-07:** Masukkan `127000` ke fungsi dan telusuri. Kondisi mana yang cocok lebih dulu? Apakah cabang `elif` kedua pernah bisa dicapai?
- **BUG-08:** Ikuti loop dengan tangan untuk dua pelanggan pertama. Pada putaran pertama, apa yang terjadi jika pelanggan itu belum melewati batas?
- **BUG-09:** Di dalam `while remaining > 0`, nilai apa yang berubah di setiap putaran? Apa yang membuat kondisinya menjadi `False`?

</details>

<details>
<summary>BUG-10 sampai BUG-12</summary>

- **BUG-10:** Jalankan program dua kali berurutan dan lihat `report.txt`. Mode apa yang membuka file untuk ditulis dengan menghapus isi lamanya?
- **BUG-11:** Baca pesan error dengan teliti. Kapan Python menganggap sebuah nama di dalam fungsi sebagai variabel lokal? Apa yang diperlukan agar fungsi boleh **mengubah** variabel global?
- **BUG-12:** Telusuri `12345` lalu `2345` dengan tangan. Kapan fungsi berhenti memanggil dirinya sendiri? Apakah kondisi berhenti itu selalu tercapai untuk semua nomor?

</details>
