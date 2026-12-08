# Soal 2 - Climbing Stairs (rekursi, memoization, dan file)
# Baca instruksi lengkap di README.md pada folder ini.

CACHE_FILE = "climb_cache.txt"


def load_cache(path):
    """
    Baca file cache dan kembalikan dictionary {n: jumlah_cara}.
    Jika file tidak ada, kembalikan dictionary kosong.
    """
    # TODO
    pass


def save_cache(cache, path):
    """
    Tulis seluruh isi dictionary cache ke file, satu baris per anak tangga,
    dengan format "n,jumlah_cara" dan terurut naik berdasarkan n.
    """
    # TODO
    pass


def climb_stairs(n, cache):
    """
    Kembalikan jumlah cara menaiki n anak tangga (boleh 1 atau 2 langkah sekali naik).
    Fungsi ini HARUS rekursif dan memakai cache (dictionary) sebagai memoization.
    """
    # TODO
    count_ways = 0

    if (n <= 3):
      count_ways += n
    else:
      count_ways += (climb_stairs(n - 1) + climb_stairs(n - 2))

    return count_ways


def count_ways(n, cache_path=CACHE_FILE):
    """
    Gabungkan semuanya: baca cache dari file, hitung dengan climb_stairs,
    simpan cache kembali ke file, lalu kembalikan hasilnya.
    """
    # TODO
    pass
