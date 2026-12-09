# Soal 1 - Game Character (class, object, __init__, self, method, inheritance)
# Baca instruksi lengkap di README.md pada folder ini.


class Character:
    """Karakter dasar dalam sebuah game."""

    def __init__(self, name, max_hp):
        """
        Simpan name dan max_hp.
        Buat juga atribut hp yang nilai awalnya penuh (sama dengan max_hp).
        """
        # TODO
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp

    def take_damage(self, amount):
        """Kurangi hp. hp tidak boleh di bawah 0. amount <= 0 diabaikan."""
        # TODO
        if amount > 0:
            if self.hp >= amount:
                self.hp -= amount
            else:
                self.hp = 0

    def heal(self, amount):
        """
        Tambah hp. hp tidak boleh melebihi max_hp. amount <= 0 diabaikan.
        Karakter yang sudah mati (hp == 0) tidak bisa disembuhkan.
        """
        # TODO
        if amount > 0 and self.hp != 0:
            self.hp += amount
            if self.hp > self.max_hp:
                self.hp = self.max_hp
                

    def is_alive(self):
        """Kembalikan True jika hp lebih dari 0, selain itu False."""
        # TODO
        if self.hp > 0:
            return True

    def get_info(self):
        """Kembalikan string dengan format 'Arthur | HP: 80/100'."""
        # TODO
        return f"{self.name} | HP: {self.hp}/{self.max_hp}."


# TODO: buat class Mage yang MEWARISI Character.
#
# Mage punya atribut tambahan max_mana dan mana (nilai awal mana penuh),
# serta method cast_spell(target, cost, damage), restore_mana(amount),
# dan get_mana_info().
# Baca detailnya di README.md.

class Mage(Character):
    def __init__(self, name, max_hp, max_mana):
        super().__init__(name, max_hp)
        self.max_mana = max_mana
        self.mana = max_mana

    def cast_spell(self, target, cost, damage):
        if self.is_alive() and (self.mana >= cost):
            self.mana -= cost
            target.take_damage(damage)
            return True
        else:
            return False

    def restore_mana(self, amount):
        if amount > 0:
            self.mana += amount
            if self.mana > self.max_mana:
                self.mana = self.max_mana

    def get_mana_info(self):
        """Kembalikan mana dengan format 'Merlin | MANA: 30/50'."""
        return f"{self.name} | MANA: {self.mana}/{self.max_mana}."


if __name__ == "__main__":
    # TODO: buat minimal dua Character dan satu Mage, panggil method-nya,
    #       lalu print hasilnya untuk memastikan semuanya berjalan.

    # windshaker = Character("windshaker", 130, 70)
    # earthranger = Character("earthranger", 150, 60)
    # luna = Mage("luna", 100, 90)

    merlin = Mage("Merlin", 80, 140)
    goblin = Character("Goblin", 40)
    luna = Character("Luna", 60)

    print(merlin.cast_spell(goblin, 20, 15))
    print(merlin.cast_spell(goblin, 60, 15))
    print(merlin.cast_spell(luna, 50, 20))

    print(merlin.get_info())
    goblin.heal(30)
    print(goblin.get_info())
    print(luna.get_info())

    merlin.restore_mana(40)
    print(merlin.get_mana_info())
