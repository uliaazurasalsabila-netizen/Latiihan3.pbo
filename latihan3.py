# SOAL 1: KELAS RESTAURANT 

class Restaurant:
    def __init__(self, name, cuisine_type):
        self.name = name
        self.cuisine_type = cuisine_type
        self.number_served = 0  # Atribut dengan nilai default 0

    def describe_restaurant(self):
        print(f"Nama Restoran: {self.name}")
        print(f"Tipe Masakan: {self.cuisine_type}")

    def open_restaurant(self):
        print(f"{self.name} sedang dibuka!")

    # Metode untuk mengatur jumlah pelanggan
    def set_number_served(self, new_number):
        self.number_served = new_number
        print(f"Jumlah pelanggan yang dilayani diatur menjadi: {self.number_served}")

    # Metode untuk menambah jumlah pelanggan
    def increment_number_served(self, additional):
        self.number_served += additional
        print(f"Jumlah pelanggan bertambah {additional}, total sekarang: {self.number_served}")

# EKSESKUSI SOAL 1
# Membuat objek bernama restaurant
restaurant = Restaurant("Sederhana", "Indonesia")

# 1. Cetak jumlah pelanggan yang telah dilayani
print(f"Awal: Jumlah pelanggan dilayani: {restaurant.number_served}")

# 2. Ubah nilai ini dan cetak lagi
restaurant.number_served = 10
print(f"Setelah diubah langsung: Jumlah pelanggan dilayani: {restaurant.number_served}")

# 3. Panggil metode set_number_served() dengan angka baru
restaurant.set_number_served(20)

# 4. Panggil metode increment_number_served()
restaurant.increment_number_served(5)