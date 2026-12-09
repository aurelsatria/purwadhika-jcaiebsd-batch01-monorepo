# Soal 2 - Bug Hunter: Rental Kendaraan

**Konsep:** class, object, `__init__`, `self`, method, inheritance

## Cerita

Kamu baru bergabung di **Rental Kendaraan Senja**. Developer sebelumnya meninggalkan program pencatatan kendaraan di `rental.py`,
dan hasilnya penuh masalah: ada yang error, ada yang diam-diam menghasilkan data salah.

Ada dua class:

```
Vehicle                      kendaraan biasa
  └── ElectricVehicle        kendaraan listrik (punya baterai)
```

Tugasmu: temukan semua bug di `rental.py`, perbaiki, dan buktikan dengan test.

## Misi

1. Jalankan `pytest tests/test_soal_12.py`. Di awal, hampir semua test gagal.
2. Cari penyebab tiap bug, lalu perbaiki dengan perubahan sekecil mungkin.
3. Catat temuanmu di **`BUG_LOG.md`**: apa penyebabnya dan apa perbaikannya.
4. Ulangi sampai seluruh test lolos, lalu jalankan `python rental.py` dan pastikan keluarannya masuk akal.

## Tiket Bug

Setiap tiket adalah gejala yang dilihat pengguna. Kamu yang harus menemukan baris kode penyebabnya.
Spesifikasi perilaku yang **benar** tertulis di docstring tiap method di `rental.py`.

| ID | Lokasi | Gejala |
| --- | --- | --- |
| BUG-01 | `Vehicle.__init__` | Membuat objek `Vehicle(...)` langsung error: `TypeError: Vehicle() takes no arguments`. |
| BUG-02 | `Vehicle.__init__` | `AttributeError: 'Vehicle' object has no attribute 'brand'`. |
| BUG-03 | `Vehicle.get_info` | `get_info()` mencetak teks ke layar, tetapi saat hasilnya disimpan ke variabel, isinya `None`. |
| BUG-04 | `Vehicle.rent` | Kendaraan yang sama bisa disewa berkali-kali: `is_rented` tidak pernah menjadi `True`. |
| BUG-05 | `Vehicle.price_for` | Kendaraan bertarif Rp 450.000 per hari tetap dihitung dengan tarif yang sama seperti kendaraan lain. |
| BUG-06 | `Vehicle.return_vehicle` | `TypeError: return_vehicle() takes 0 positional arguments but 1 was given`. |
| BUG-07 | `ElectricVehicle` | `ElectricVehicle` tidak punya method milik `Vehicle` seperti `rent`, `price_for`, dan `get_info`. |
| BUG-08 | `ElectricVehicle.__init__` | Objek `ElectricVehicle` tidak punya `plate`, `brand`, `daily_rate`, dan atribut lain milik `Vehicle`. |
| BUG-09 | `ElectricVehicle.drive` | Kendaraan listrik tetap bisa dikendarai walau baterainya tidak cukup, dan baterai bisa menjadi negatif. |
| BUG-10 | `ElectricVehicle.charge` | Setelah `charge()`, nilai `battery_level` tidak berubah. |

## Cara Berburu Bug

Jangan menebak-nebak. Kerjakan **satu bug pada satu waktu** dengan urutan ini:

1. **Reproduce**: jalankan kode yang gagal dan catat hasil yang salah.
2. **Isolate**: persempit ke satu method. Pakai `print()` sementara untuk melihat nilai di dalamnya.
   Untuk melihat semua atribut sebuah objek, pakai `print(vars(objek))`.
3. **Hypothesize**: tulis dugaanmu, "kode ini salah karena ...".
4. **Fix**: ubah sekecil mungkin. Biasanya hanya 1 baris per bug.
5. **Verify**: jalankan ulang test, lalu coba dengan **dua objek** untuk memastikan masing-masing menyimpan state sendiri.

Contoh pada bug lain yang **bukan** bagian dari 10 tiket di atas:

```python
class Pet:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return name + " says hi"
```

| Langkah | Input | Proses | Output |
| --- | --- | --- | --- |
| 1. Reproduce | `Pet("Mochi").speak()` | jalankan | `NameError: name 'name' is not defined`, harusnya `"Mochi says hi"` |
| 2. Isolate | baca pesan error | error terjadi di `speak`, bukan di `__init__` | `name` dicari sebagai variabel biasa dan tidak ditemukan |
| 3. Hypothesize | `name` disimpan di dalam objek | atribut objek harus diakses lewat `self` | dugaan: kurang `self.` |
| 4. Fix | ubah `name` menjadi `self.name` | - | kode diperbaiki |
| 5. Verify | `Pet("Mochi")` dan `Pet("Kopi")` | panggil `speak()` di keduanya | `"Mochi says hi"` dan `"Kopi says hi"` |

## Cara Mengecek

```bash
pytest tests/test_soal_12.py -v      # tampilkan nama tiap test
python soal_12_bug_hunter_rental/rental.py      # jalankan demo
```

Beberapa bug baru terlihat setelah bug lain diperbaiki. Misalnya BUG-02 baru muncul setelah BUG-01 beres. Itu normal.
Test terakhir (`test_full_rental_scenario`) menggabungkan semua class, jadi baru lolos setelah semua bug diperbaiki.

## Aturan

- Jangan mengubah nama class, method, parameter, dan atribut yang sudah ada.
- Jangan mengubah isi folder `tests/`.
- Jangan menulis ulang seluruh `rental.py`. Perbaiki bug-nya saja.
- Jangan `import` library apa pun.

## Petunjuk

Coba dulu tanpa petunjuk. Jika sudah buntu lebih dari 15 menit pada satu bug, buka petunjuk bug itu saja.
Semua petunjuk berbentuk pertanyaan, bukan jawaban.

<details>
<summary>BUG-01 sampai BUG-03</summary>

- **BUG-01:** Method khusus yang dijalankan otomatis saat objek dibuat dieja `__init__`. Bandingkan dengan nama method di kode, huruf demi huruf. Apa yang dilakukan Python jika sebuah class tidak punya `__init__` yang benar?
- **BUG-02:** Apa bedanya `brand = brand` dengan `self.brand = brand`? Setelah `__init__` selesai, variabel mana yang masih hidup?
- **BUG-03:** Apa bedanya `print` dengan `return`? Nilai apa yang diterima pemanggil jika sebuah method tidak punya `return`?

</details>

<details>
<summary>BUG-04 sampai BUG-06</summary>

- **BUG-04:** Di dalam `rent`, `is_rented = True` mengubah apa? Setelah method selesai, apakah nilai itu masih ada? Bandingkan dengan baris `self.total_rental_days += days`.
- **BUG-05:** Buat dua objek dengan tarif berbeda lalu panggil `price_for`. Angka `300000` milik siapa? Dari mana seharusnya tarif diambil agar tiap objek memakai tarifnya sendiri?
- **BUG-06:** Python otomatis mengirim objek pemanggil sebagai argumen pertama sebuah method. Parameter apa yang seharusnya menampungnya? Lalu kenapa `self.is_rented` di dalam method itu tidak dikenali?

</details>

<details>
<summary>BUG-07 sampai BUG-10</summary>

- **BUG-07:** Lihat baris `class ElectricVehicle:`. Bagaimana cara menyatakan bahwa sebuah class adalah turunan dari class lain?
- **BUG-08:** Kerjakan setelah BUG-07. Siapa yang mengisi `plate`, `brand`, dan `daily_rate` pada objek `ElectricVehicle`? Bagaimana class anak meminta class induk menjalankan `__init__`-nya?
- **BUG-09:** Tulis `print(self.has_enough_battery)` sementara di dalam `drive`. Apa yang tercetak: `True`/`False`, atau hal lain? Apa bedanya `self.has_enough_battery` dengan `self.has_enough_battery(km)`?
- **BUG-10:** Bandingkan nama atribut yang ditulis di `charge` dengan nama atribut di `__init__`. Python membuat atribut baru jika kamu menulis ke nama yang belum ada. Coba `print(vars(e))` setelah `charge()` untuk melihat semua atribut objek.

</details>
