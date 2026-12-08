import textwrap

import pytest

from helpers import expect, run_snippet

# ---------------------------------------------------------------- parse_order
PARSE_CASES = {
    "baris normal": ("andi,kopi susu,2,18000", ("andi", "kopi susu", 2, 18000)),
    "spasi dan huruf besar": (" Budi , Teh Tarik ,1,15000\n", ("budi", "teh tarik", 1, 15000)),
    "jumlah nol": ("andi,kopi susu,0,18000", None),
    "jumlah negatif": ("andi,kopi susu,-2,18000", None),
    "harga nol": ("andi,kopi susu,2,0", None),
    "harga negatif": ("andi,kopi susu,2,-18000", None),
    "jumlah dan harga nol": ("andi,kopi susu,0,0", None),
    "jumlah bukan angka": ("andi,kopi susu,dua,18000", None),
    "harga bukan angka": ("eka,es teh,2,abc", None),
    "kurang dari 4 bagian": ("andi,kopi susu,2", None),
    "lebih dari 4 bagian": ("andi,kopi susu,2,18000,extra", None),
    "pelanggan kosong": (",kopi susu,2,18000", None),
    "item kosong": ("andi, ,2,18000", None),
    "baris kosong": ("", None),
}


@pytest.mark.parametrize("line, expected", PARSE_CASES.values(), ids=PARSE_CASES.keys())
def test_parse_order(line, expected):
    expect(f"app.parse_order({line!r})", expected)


# ---------------------------------------------------------------- load_orders
FILE_TEXT = """\
budi,Teh Tarik,1,15000
andi,kopi susu,2,18000
broken line without commas

eka,es teh,2,abc
cici,nasi goreng,2,25000
"""

FILE_ORDERS = [
    ("budi", "teh tarik", 1, 15000),
    ("andi", "kopi susu", 2, 18000),
    ("cici", "nasi goreng", 2, 25000),
]


def test_load_orders_reads_valid_lines(tmp_path):
    path = tmp_path / "orders.txt"
    path.write_text(FILE_TEXT)
    expect(f"app.load_orders({str(path)!r})", FILE_ORDERS)


def test_load_orders_keeps_file_intact(tmp_path):
    path = tmp_path / "orders.txt"
    path.write_text(FILE_TEXT)
    run_snippet(f"import app\napp.load_orders({str(path)!r})\nemit('selesai')")
    if path.read_text() != FILE_TEXT:
        pytest.fail(
            "\nIsi file pesanan berubah setelah dibaca."
            "\nMembaca file tidak boleh mengubah atau menghapus isinya.",
            pytrace=False,
        )


def test_load_orders_missing_file(tmp_path):
    path = tmp_path / "tidak_ada.txt"
    expect(f"app.load_orders({str(path)!r})", [])


# ---------------------------------------------------------------- total_per_customer
def test_total_per_customer_repeat_customers():
    orders = [
        ("andi", "kopi susu", 2, 18000),
        ("budi", "teh tarik", 1, 15000),
        ("andi", "nasi goreng", 1, 25000),
    ]
    expect(f"app.total_per_customer({orders!r})", {"andi": 61000, "budi": 15000})


def test_total_per_customer_empty():
    expect("app.total_per_customer([])", {})


# ---------------------------------------------------------------- unique_items
def test_unique_items_removes_duplicates_and_sorts():
    orders = [
        ("andi", "teh tarik", 1, 15000),
        ("budi", "es teh", 1, 8000),
        ("cici", "teh tarik", 2, 15000),
        ("dedi", "kopi susu", 1, 18000),
        ("andi", "es teh", 1, 8000),
    ]
    expect(f"app.unique_items({orders!r})", ["es teh", "kopi susu", "teh tarik"])


def test_unique_items_empty():
    expect("app.unique_items([])", [])


# ---------------------------------------------------------------- top_customers
TOTALS = {"andi": 127000, "cici": 68000, "budi": 39000, "dedi": 32000}

TOP_CASES = {
    "n = 3": (TOTALS, 3, [("andi", 127000), ("cici", 68000), ("budi", 39000)]),
    "n = 1": (TOTALS, 1, [("andi", 127000)]),
    "n = 0": (TOTALS, 0, []),
    "n lebih besar dari jumlah pelanggan": (
        TOTALS, 10,
        [("andi", 127000), ("cici", 68000), ("budi", 39000), ("dedi", 32000)],
    ),
    "total sama diurutkan nama": ({"b": 50, "a": 50, "c": 10}, 2, [("a", 50), ("b", 50)]),
}


@pytest.mark.parametrize("totals, n, expected", TOP_CASES.values(), ids=TOP_CASES.keys())
def test_top_customers(totals, n, expected):
    expect(f"app.top_customers({totals!r}, {n!r})", expected)


# ---------------------------------------------------------------- discount_rate
DISCOUNT_CASES = {
    0: 0.0,
    49999: 0.0,
    50000: 0.05,
    99999: 0.05,
    100000: 0.10,
    127000: 0.10,
    250000: 0.10,
}


@pytest.mark.parametrize("total, expected", DISCOUNT_CASES.items())
def test_discount_rate(total, expected):
    expect(f"app.discount_rate({total!r})", expected)


# ---------------------------------------------------------------- first_over
def test_first_over_finds_first_matching_customer():
    totals = {"budi": 39000, "andi": 127000, "cici": 150000}
    expect(f"app.first_over({totals!r}, 100000)", "andi")


def test_first_over_none_when_nobody_reaches_limit():
    totals = {"budi": 39000, "andi": 90000}
    expect(f"app.first_over({totals!r}, 100000)", None)


def test_first_over_boundary_and_empty():
    expect("app.first_over({'a': 10, 'b': 100}, 100)", "b")
    expect("app.first_over({}, 100)", None)


# ---------------------------------------------------------------- count_pages
def test_count_pages():
    cases = [(9, 4, 3), (8, 4, 2), (0, 4, 0), (1, 4, 1), (4, 4, 1), (5, 10, 1)]
    code = textwrap.dedent(
        f"""
        import app
        emit([app.count_pages(n, per) for n, per, _ in {cases!r}])
        """
    )
    got = run_snippet(
        code,
        timeout=3,
        slow_message="Kemungkinan kondisi while tidak pernah menjadi False.",
    )
    expected = [c[2] for c in cases]
    if got != expected:
        for (n, per, want), have in zip(cases, got):
            if have != want:
                pytest.fail(
                    f"\nPanggilan : app.count_pages({n}, {per})"
                    f"\nHasilmu   : {have!r}"
                    f"\nHarusnya  : {want!r}",
                    pytrace=False,
                )


# ---------------------------------------------------------------- write_report
def test_write_report_content(tmp_path):
    path = tmp_path / "report.txt"
    lines = ["JUDUL", "baris satu", "baris dua"]
    run_snippet(f"import app\napp.write_report({str(path)!r}, {lines!r})\nemit('selesai')")
    text = path.read_text() if path.exists() else None
    if text != "JUDUL\nbaris satu\nbaris dua\n":
        pytest.fail(
            f"\nIsi filemu : {text!r}"
            "\nHarusnya   : 'JUDUL\\nbaris satu\\nbaris dua\\n'",
            pytrace=False,
        )


def test_write_report_overwrites_old_content(tmp_path):
    path = tmp_path / "report.txt"
    path.write_text("ISI LAMA\n")
    code = textwrap.dedent(
        f"""
        import app
        app.write_report({str(path)!r}, ["baru"])
        app.write_report({str(path)!r}, ["lebih baru"])
        emit('selesai')
        """
    )
    run_snippet(code)
    text = path.read_text()
    if text != "lebih baru\n":
        pytest.fail(
            f"\nIsi filemu : {text!r}"
            "\nHarusnya   : 'lebih baru\\n'  (isi lama harus tertimpa setiap kali menulis)",
            pytrace=False,
        )


# ---------------------------------------------------------------- next_queue_number
def test_next_queue_number_counts_up():
    code = textwrap.dedent(
        """
        import app
        numbers = [app.next_queue_number() for _ in range(3)]
        emit((numbers, app.QUEUE_NUMBER))
        """
    )
    got = run_snippet(code)
    if got != ([1, 2, 3], 3):
        pytest.fail(
            "\nTiga kali app.next_queue_number() lalu app.QUEUE_NUMBER"
            f"\nHasilmu   : {got!r}"
            "\nHarusnya  : ([1, 2, 3], 3)",
            pytrace=False,
        )


# ---------------------------------------------------------------- card_checksum
CHECKSUM_CASES = {
    12345: 15,
    2345: 14,
    2026: 10,
    100: 1,
    999: 27,
    7: 7,
    0: 0,
}


@pytest.mark.parametrize("number, expected", CHECKSUM_CASES.items())
def test_card_checksum(number, expected):
    expect(f"app.card_checksum({number!r})", expected)


# ---------------------------------------------------------------- semua fungsi bersama
FULL_ORDERS_TEXT = """\
budi,Teh Tarik,1,15000
andi,kopi susu,2,18000
cici,nasi goreng,2,25000
andi,Nasi Goreng,1,25000
budi,es teh,3,8000
broken line without commas

dedi,kopi susu,0,18000
cici,kopi susu,1,18000
andi,teh tarik,2,15000
eka,es teh,2,abc
dedi,es teh,4,8000
andi,kopi susu,2,18000
"""

REPORT_LINES = [
    "KAFE SENJA - LAPORAN",
    "pesanan valid  : 9",
    "pelanggan      : 4",
    "item unik      : es teh, kopi susu, nasi goreng, teh tarik",
    "top 3 pelanggan:",
    "1. andi - total 127000 - diskon 10% - bayar 114300",
    "2. cici - total 68000 - diskon 5% - bayar 64600",
    "3. budi - total 39000 - diskon 0% - bayar 39000",
    "pelanggan pertama di atas 100000: andi",
    "halaman struk  : 3",
]


def test_full_report_lines(tmp_path):
    path = tmp_path / "orders.txt"
    path.write_text(FULL_ORDERS_TEXT)
    got = run_snippet(
        f"import app\nemit(app.build_report(app.load_orders({str(path)!r})))",
        timeout=5,
    )
    if got != REPORT_LINES:
        shown = got if isinstance(got, list) else [repr(got)]
        pytest.fail(
            "\nLaporan dari semua fungsi yang digabung belum sesuai."
            "\n\nLaporanmu:\n  " + "\n  ".join(shown)
            + "\n\nHarusnya:\n  " + "\n  ".join(REPORT_LINES),
            pytrace=False,
        )


def test_main_writes_report_file(tmp_path):
    (tmp_path / "orders.txt").write_text(FULL_ORDERS_TEXT)
    code = textwrap.dedent(
        f"""
        import os
        os.chdir({str(tmp_path)!r})
        import app
        app.main()
        app.main()
        emit(open("report.txt").read())
        """
    )
    got = run_snippet(code)
    expected = "\n".join(REPORT_LINES) + "\n"
    if got != expected:
        pytest.fail(
            "\nIsi report.txt setelah app.main() dijalankan dua kali belum sesuai."
            f"\n\nIsi filemu:\n{got if isinstance(got, str) else repr(got)}"
            f"\nHarusnya:\n{expected}",
            pytrace=False,
        )
