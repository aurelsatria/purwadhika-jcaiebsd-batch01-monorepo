"""Kafe Senja - pengolah pesanan harian.

Program ini membaca file orders.txt, menghitung total belanja tiap pelanggan,
lalu menulis laporan ke report.txt.

Format satu baris pesanan di orders.txt:
    pelanggan,item,jumlah,harga_satuan
Contoh:
    andi,kopi susu,2,18000
"""

ORDERS_PER_PAGE = 4     # banyak pesanan per halaman struk
QUEUE_NUMBER = 0        # nomor antrian terakhir yang sudah diberikan


def parse_order(line):
    """
    Ubah satu baris teks menjadi tuple (pelanggan, item, jumlah, harga).
    Contoh: "Andi, Kopi Susu ,2,18000" -> ("andi", "kopi susu", 2, 18000)

    Mengembalikan None jika baris tidak valid:
    - bagian yang dipisah koma tidak tepat 4
    - nama pelanggan atau item kosong
    - jumlah atau harga bukan bilangan bulat
    - jumlah atau harga kurang dari atau sama dengan 0
    Nama pelanggan dan item disimpan dalam huruf kecil tanpa spasi di tepi.
    """
    parts = line.strip().split(",")
    if len(parts) != 4:
        return None

    customer = parts[0].strip().lower()
    item = parts[1].strip().lower()
    if customer == "" or item == "":
        return None

    try:
        qty = int(parts[2])
        price = int(parts[3])
    except ValueError:
        return None

    if qty <= 0 or price <= 0:
        return None
    return (customer, item, qty, price)

# print(parse_order("andi,kopi,2,2"))


def load_orders(path):
    """
    Baca file pesanan dan kembalikan list berisi tuple dari parse_order.
    Baris kosong dan baris tidak valid dilewati.
    Jika file tidak ada, kembalikan list kosong.
    """
    orders = []
    try:
        with open(path, "r") as file:
            for line in file:
                order = parse_order(line)
                if order is not None:
                    orders.append(order)
    except FileNotFoundError:
        return []
    return orders

# print(load_orders("orders.txt"))


def total_per_customer(orders):
    """
    Kembalikan dictionary {pelanggan: total belanja}.
    Total belanja = jumlah dari (jumlah * harga) semua pesanan pelanggan itu.
    """
    totals = {}

    for customer, item, qty, price in orders:
        if totals.get(customer, None):
            totals[customer] += qty * price
        else:
            totals[customer] = qty * price

    return totals

# print(total_per_customer([('andi', 'kopi', 1000, 2), ('andi', 'kopi', 1000, 2)]))


def unique_items(orders):
    """
    Kembalikan list nama item yang berbeda-beda (tanpa duplikat),
    terurut abjad.
    """
    items = set()
    for customer, item, qty, price in orders:
        items.add(item)
        # if item not in items:
        #     items.append(item)
    return sorted(list(items))

# print(unique_items([('andi', 'kopi', 1000, 2), ('andi', 'kopi', 1000, 2)]))

def ranking_key(pair):
    """Kunci pengurutan untuk (pelanggan, total): total terbesar dulu, lalu nama abjad."""
    customer, total = pair
    return (-total, customer)

# print(ranking_key(("andi", 10000)))

def top_customers(totals, n):
    """
    Kembalikan n pelanggan dengan total terbesar sebagai list of (pelanggan, total),
    terurut dari yang terbesar. Jika total sama, urutkan berdasarkan nama.
    Jika pelanggan kurang dari n, kembalikan semuanya. Jika n = 0, kembalikan list kosong.
    """
    ranked = sorted(totals.items(), key=ranking_key)
    # return ranked[:n - 1]
    return ranked[:n]

# print(top_customers({
#     "andi": 1000,
#     "budi": 2000,
#     "sindi": 3000,
#     "dodi": 4000
# },5))

def discount_rate(total):
    """
    Besar diskon berdasarkan total belanja:
    - total >= 100000 -> 0.10
    - total >= 50000  -> 0.05
    - selain itu      -> 0.0
    """
    
    if total >= 100000:
        return 0.10
    elif total >= 50000:
        return 0.05
    else:
        return 0.0

# print(discount_rate(127000))


def first_over(totals, limit):
    """
    Kembalikan nama pelanggan PERTAMA (menurut urutan dictionary)
    yang totalnya >= limit. Jika tidak ada, kembalikan None.
    """
    for customer, total in totals.items():
        # print(customer, total)
        if total >= limit:
            return customer
        # else:
        #     continue

# print(first_over({
#     "andi": 1000,
#     "budi": 2000,
#     "sindi": 3000,
#     "dodi": 4000
# }, 3000))

def count_pages(item_count, per_page):
    """
    Hitung jumlah halaman struk jika tiap halaman memuat per_page pesanan.
    Contoh: 9 pesanan, 4 per halaman -> 3 halaman. 0 pesanan -> 0 halaman.
    """
    pages = 0
    remaining = item_count
    while remaining > 0:
        pages += 1
        remaining -= per_page
    return pages

print(count_pages(9, 2))

# def write_report(path, lines):
#     """
#     Tulis semua baris di list `lines` ke file `path`, satu baris per elemen.
#     Isi lama file harus tertimpa.
#     """
#     with open(path, "a") as file:
#         for line in lines:
#             file.write(line + "\n")


# def next_queue_number():
#     """
#     Berikan nomor antrian berikutnya: 1, 2, 3, ... setiap fungsi ini dipanggil.
#     Nomor terakhir disimpan di variabel global QUEUE_NUMBER.
#     """
#     QUEUE_NUMBER += 1
#     return QUEUE_NUMBER


# def card_checksum(number):
#     """
#     Hitung checksum kartu member: jumlah semua digit pada bilangan bulat `number`,
#     dihitung secara REKURSIF.
#     Contoh: 12345 -> 15, 2026 -> 10, 0 -> 0.
#     """
#     if number == 1:
#         return 1
#     return number % 10 + card_checksum(number // 10)


# def build_report(orders):
#     """Susun isi laporan harian sebagai list baris teks."""
#     totals = total_per_customer(orders)

#     lines = ["KAFE SENJA - LAPORAN"]
#     lines.append(f"pesanan valid  : {len(orders)}")
#     lines.append(f"pelanggan      : {len(totals)}")
#     lines.append("item unik      : " + ", ".join(unique_items(orders)))
#     lines.append("top 3 pelanggan:")

#     rank = 1
#     for customer, total in top_customers(totals, 3):
#         rate = discount_rate(total)
#         pay = round(total * (1 - rate))
#         lines.append(
#             f"{rank}. {customer} - total {total} - diskon {int(rate * 100)}% - bayar {pay}"
#         )
#         rank += 1

#     big_spender = first_over(totals, 100000)
#     lines.append("pelanggan pertama di atas 100000: " + (big_spender if big_spender else "-"))
#     lines.append(f"halaman struk  : {count_pages(len(orders), ORDERS_PER_PAGE)}")
#     return lines


# def main():
#     orders = load_orders("orders.txt")
#     lines = build_report(orders)
#     write_report("report.txt", lines)
#     print("\n".join(lines))
#     print("Laporan ditulis ke report.txt")


# if __name__ == "__main__":
#     main()
