"""Rental Kendaraan Senja - pencatatan kendaraan yang disewakan.

Ada dua jenis kendaraan:
- Vehicle         : kendaraan biasa
- ElectricVehicle : kendaraan listrik (turunan Vehicle) yang punya baterai
"""


class Vehicle:
    """Kendaraan biasa yang bisa disewa."""

    def __init__(self, plate, brand, daily_rate):
        """
        Simpan plate (plat nomor), brand (merek), dan daily_rate (tarif sewa per hari).
        Kendaraan baru belum disewa (is_rented = False)
        dan belum pernah disewa (total_rental_days = 0).
        """
        self.plate = plate
        self.brand = brand
        self.daily_rate = daily_rate
        self.is_rented = False
        self.total_rental_days = 0

    def get_info(self):
        """
        Kembalikan string ringkasan kendaraan, contoh:
        'B 1234 XY | Toyota | Rp 300000/day | available'
        Status berisi 'rented' jika sedang disewa, selain itu 'available'.
        """
        # status = "rented" if self.is_rented else "available"
        status = "rented" if self.is_rented else "available"
        print(f"{self.plate} | {self.brand} | Rp {self.daily_rate}/day | {status}")
        return status

    def price_for(self, days):
        """Kembalikan total biaya sewa untuk `days` hari berdasarkan tarif kendaraan ini."""
        # return days * 300000
        return days * self.daily_rate

    def rent(self, days):
        """
        Sewakan kendaraan selama `days` hari.
        Berhasil (return True) jika kendaraan sedang tidak disewa dan days > 0:
        kendaraan menjadi disewa dan total_rental_days bertambah sebanyak days.
        Jika gagal, return False dan tidak ada yang berubah.
        """
        if self.is_rented or days <= 0:
            return False
        self.is_rented = True
        self.total_rental_days += days
        return True

    def return_vehicle(self):
        """
        Kembalikan kendaraan yang disewa.
        Jika sedang disewa: kendaraan menjadi tidak disewa, return True.
        Jika tidak sedang disewa: return False.
        """
        if not self.is_rented:
            return False
        self.is_rented = False
        return True


class ElectricVehicle(Vehicle):
    """
    Kendaraan listrik. Punya semua yang dimiliki Vehicle, ditambah baterai.
    battery_level adalah persentase baterai (0 sampai 100).
    """

    def __init__(self, plate, brand, daily_rate, battery_level=100):
        """Siapkan atribut Vehicle, lalu simpan battery_level."""
        super().__init__(
            plate=plate,
            brand=brand,
            daily_rate=daily_rate
        )
        self.battery_level = battery_level

    def has_enough_battery(self, km):
        """True jika baterai cukup untuk menempuh `km` kilometer (butuh km // 10 persen)."""
        return self.battery_level >= km // 10

    def drive(self, km):
        """
        Berkendara sejauh `km` kilometer. Memakai km // 10 persen baterai.
        Berhasil (return True) jika baterai cukup.
        Jika tidak cukup: return False dan baterai tidak berubah.
        """
        if not self.has_enough_battery():
            return False

        if self.battery_level >= (km // 10):
            self.battery_level -= km // 10
        else:
            self.battery_level = 0

        return True
        
    def charge(self, percent):
        """Tambah baterai sebanyak `percent` persen. Baterai tidak boleh melebihi 100."""
        self.battery_level = min(100, self.battery_level + percent)


def main():
    city_car = Vehicle("B 1234 XY", "Toyota", 300000)
    van = Vehicle("D 5678 AB", "Daihatsu", 450000)
    tesla = ElectricVehicle("B 9999 EV", "Tesla", 800000, 80)

    city_car.rent(3)
    tesla.rent(2)
    tesla.drive(300)
    tesla.charge(10)

    for vehicle in (city_car, van, tesla):
        print(vehicle.get_info())
    print("Biaya sewa city_car 3 hari:", city_car.price_for(3))
    print("Baterai tesla:", tesla.battery_level)


if __name__ == "__main__":
    main()
