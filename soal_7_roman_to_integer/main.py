
# Soal 1 - Roman to Integer
# Baca instruksi lengkap di README.md pada folder ini.

# Kamus konversi ini didefinisikan di level global (di luar fungsi apa pun).
ROMAN_VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def roman_to_int(s):
    """
    s      : string angka Romawi yang valid (nilai 1 sampai 3999)
    return : bilangan bulat (int)
    """

    order_roman_values = []

    for roman in s:
        order_roman_values.append(ROMAN_VALUES[roman])

    index = 0
    total = 0

    while index < len(order_roman_values):
        if (index + 1 < len(order_roman_values)) and (order_roman_values[index] < order_roman_values[index + 1]):
            total -= order_roman_values[index]
        else:
            total += order_roman_values[index]

        index += 1

    return total

print(roman_to_int(input()))