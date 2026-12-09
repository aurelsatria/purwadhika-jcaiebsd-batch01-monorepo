# Soal 1 - Game Character

**Konsep:** class, object, `__init__`, `self`, method, inheritance (`super().__init__()`)

## Cerita

Kamu membuat sistem karakter untuk game RPG sederhana. Ada karakter biasa (`Character`), dan ada penyihir (`Mage`)
yang punya semua kemampuan karakter biasa, ditambah mana untuk merapal mantra.

Tulis kodemu di **`main.py`**.

## Bagian A - class `Character`

| Bagian | Aturan |
| --- | --- |
| `Character(name, max_hp)` | Menyimpan atribut `name` dan `max_hp`. Membuat atribut `hp` yang nilai awalnya **penuh** (sama dengan `max_hp`). |
| `take_damage(amount)` | Mengurangi `hp` sebanyak `amount`. `hp` tidak boleh di bawah 0. Jika `amount <= 0`, abaikan. |
| `heal(amount)` | Menambah `hp` sebanyak `amount`. `hp` tidak boleh melebihi `max_hp`. Jika `amount <= 0`, abaikan. **Karakter yang sudah mati (`hp == 0`) tidak bisa disembuhkan.** |
| `is_alive()` | Mengembalikan `True` jika `hp` lebih dari 0, selain itu `False`. |
| `get_info()` | **Mengembalikan** (bukan mencetak) string berformat `Arthur \| HP: 80/100`. |

Contoh:

| Kode | Hasil |
| --- | --- |
| `arthur = Character("Arthur", 100)` | `arthur.hp` adalah `100` |
| `arthur.take_damage(30)` | `arthur.hp` menjadi `70` |
| `arthur.take_damage(500)` | `arthur.hp` menjadi `0` (bukan negatif) |
| `arthur.heal(20)` | tidak berubah, karena arthur sudah mati |
| `arthur.get_info()` | `"Arthur \| HP: 0/100"` |

## Bagian B - class `Mage` (inheritance)

`Mage` adalah turunan `Character`. Semua method `Character` harus **diwarisi**, bukan ditulis ulang.

| Bagian | Aturan |
| --- | --- |
| `Mage(name, max_hp, max_mana)` | Menyiapkan atribut `Character` (`name`, `max_hp`, `hp`), lalu menambah atribut `max_mana` dan `mana` (nilai awal penuh). |
| `cast_spell(target, cost, damage)` | Merapal mantra ke objek `target` (boleh `Character` atau `Mage`). Berhasil jika Mage **masih hidup** dan `mana >= cost`: `mana` berkurang sebanyak `cost`, `target` menerima `damage` lewat `take_damage`, lalu mengembalikan `True`. Jika gagal, mengembalikan `False` dan **tidak ada yang berubah**. |
| `restore_mana(amount)` | Menambah `mana` sebanyak `amount`, tidak boleh melebihi `max_mana`. Jika `amount <= 0`, abaikan. |
| `get_mana_info()` | **Mengembalikan** string berformat `Merlin \| MANA: 30/50`. |

Contoh:

| Kode | Hasil |
| --- | --- |
| `merlin = Mage("Merlin", 80, 50)` | `merlin.hp` adalah `80`, `merlin.mana` adalah `50` |
| `goblin = Character("Goblin", 40)` | - |
| `merlin.cast_spell(goblin, 20, 15)` | mengembalikan `True`. `merlin.mana` menjadi `30`, `goblin.hp` menjadi `25` |
| `merlin.cast_spell(goblin, 60, 15)` | mengembalikan `False`. Tidak ada yang berubah |
| `merlin.get_info()` | `"Merlin \| HP: 80/80"` (method milik `Character`) |

## Bagian C - Coba sendiri

Di bagian bawah `main.py` ada blok `if __name__ == "__main__":`. Isi dengan kodemu sendiri:
buat **minimal dua `Character` dan satu `Mage`**, panggil method-nya, lalu `print` hasilnya. Lalu jalankan:

```bash
cd soal_1_game_character
python main.py
```

Contoh keluaran yang mungkin kamu hasilkan:

```
Arthur | HP: 80/100
Goblin | HP: 25/40
Merlin | HP: 80/80
Merlin | MANA: 30/50
```

## Ketentuan

- Nama class, atribut, dan method harus persis seperti di atas.
- Method yang mengubah state (`take_damage`, `heal`, `restore_mana`) tidak perlu mengembalikan apa pun.
- `get_info` dan `get_mana_info` memakai `return`, bukan `print`.
- `Mage` tidak boleh menulis ulang `take_damage`, `heal`, `is_alive`, atau `get_info`.


## Petunjuk

<details>
<summary>Petunjuk 1 - Class, object, dan self</summary>

Class adalah cetakan kue. Object adalah kue yang dicetak. Dari satu cetakan bisa dibuat banyak kue, dan **tiap kue punya hiasannya sendiri**.
`self` adalah kata "aku" milik sebuah objek: ketika `arthur.take_damage(30)` dijalankan, `self` di dalam method itu adalah `arthur`.

| Langkah | Input (kode) | Proses | Output (state objek) |
| --- | --- | --- | --- |
| 1 | `arthur = Character("Arthur", 100)` | Python membuat objek baru, lalu menjalankan `__init__` dengan `self` adalah objek itu | `arthur`: `name="Arthur"`, `max_hp=100`, `hp=100` |
| 2 | `goblin = Character("Goblin", 40)` | objek lain yang terpisah, `__init__` dijalankan lagi | `goblin`: `name="Goblin"`, `max_hp=40`, `hp=40` |
| 3 | `arthur.take_damage(30)` | di dalam method, `self` adalah `arthur` | `arthur.hp` menjadi 70, `goblin.hp` tetap 40 |

Pertanyaan: kenapa `hp` goblin tidak ikut berubah di langkah 3?

</details>

<details>
<summary>Petunjuk 2 - Menjaga batas hp</summary>

Hitung dulu, lalu batasi hasilnya.

| Langkah | Input | Proses | Output |
| --- | --- | --- | --- |
| 1 | `hp = 100`, `take_damage(150)` | `100 - 150` adalah `-50`, lebih kecil dari batas bawah 0 | `hp = 0` |
| 2 | `hp = 90`, `heal(30)` | `90 + 30` adalah `120`, lebih besar dari `max_hp` 100 | `hp = 100` |
| 3 | `hp = 0`, `heal(30)` | karakter sudah mati, cek `is_alive()` dulu | `hp` tetap `0` |

Kamu bisa membatasi dengan `if`, atau dengan fungsi bawaan `max()` dan `min()`.
Pikirkan juga: method mana yang boleh dipakai ulang oleh method lain, misalnya `heal` memanggil `self.is_alive()`?

</details>

<details>
<summary>Petunjuk 3 - Inheritance dan super().__init__()</summary>

Analogi: anak mewarisi **resep dasar** dari orang tuanya, lalu menambahkan **bahan sendiri**.
Di Python, `super().__init__(...)` berarti "orang tua, tolong siapkan bagian dasarnya dulu".

Jejak untuk `Mage("Merlin", 80, 50)`:

| Langkah | Input | Proses | Output (state objek) |
| --- | --- | --- | --- |
| 1 | `Mage("Merlin", 80, 50)` | `Mage.__init__` dijalankan | objek masih kosong |
| 2 | `super().__init__(name, max_hp)` | `Character.__init__` dijalankan pada **objek yang sama** | `name="Merlin"`, `max_hp=80`, `hp=80` |
| 3 | baris sisa di `Mage.__init__` | menambah atribut khusus Mage | `max_mana=50`, `mana=50` |

Pertanyaan: apa yang terjadi pada `merlin.hp` jika baris di langkah 2 dihapus?

</details>

<details>
<summary>Petunjuk 4 - Alur cast_spell</summary>

| Skenario | Input | Proses | Output |
| --- | --- | --- | --- |
| Berhasil | `mana=50`, `cast_spell(goblin, 20, 15)` | Mage hidup, `50 >= 20`, lalu `mana` jadi 30, `goblin.take_damage(15)` | `True`, `goblin.hp` 40 jadi 25 |
| Mana kurang | `mana=50`, `cast_spell(goblin, 60, 15)` | `50 >= 60` salah, berhenti | `False`, tidak ada yang berubah |
| Mage mati | `hp=0`, `cast_spell(goblin, 10, 15)` | `is_alive()` bernilai `False`, berhenti | `False`, tidak ada yang berubah |

Perhatikan: untuk melukai `target`, kamu memanggil **method milik objek lain**: `target.take_damage(...)`.
Urutan pengecekan penting. Kapan sebaiknya `mana` dikurangi: sebelum atau sesudah kamu yakin mantranya berhasil?

</details>
