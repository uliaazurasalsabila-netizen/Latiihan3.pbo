# SOAL 2: KELAS USER 

class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.login_attempts = 0  # Atribut login_attempts

    def describe_user(self):
        print(f"Nama Lengkap: {self.first_name} {self.last_name}")

    def greet_user(self):
        print(f"Halo, {self.first_name} {self.last_name}!")

    # Metode menambah login attempts sebesar 1
    def increment_login_attempts(self):
        self.login_attempts += 1
        print(f"Login attempts bertambah menjadi: {self.login_attempts}")

    # Metode mengatur ulang login attempts menjadi 0
    def reset_login_attempts(self):
        self.login_attempts = 0
        print(f"Login attempts direset menjadi: {self.login_attempts}")

# EKSEKUSI SOAL 2
# Membuat objek dari kelas User
user = User("Budi", "Santoso")

# Panggil increment_login_attempts() beberapa kali
user.increment_login_attempts()
user.increment_login_attempts()
user.increment_login_attempts()

# Cetak nilai login_attempts untuk memastikan nilainya telah ditambah
print(f"Nilai login_attempts saat ini: {user.login_attempts}")

# Panggil reset_login_attempts()
user.reset_login_attempts()

# Cetak login_attempts lagi untuk memastikan nilainya telah diatur ulang
print(f"Nilai login_attempts setelah reset: {user.login_attempts}")