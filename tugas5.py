# Tugas 5 - Python Function and Class

# 1. Function
def greet(nama: str) -> str:
    return f"Halo, {nama}!"


def tambah(a: float, b: float = 0.0) -> float:
    return a + b


def rata_rata(angka: list[float]) -> float:
    if len(angka) == 0:
        return 0.0
    return round(sum(angka) / len(angka), 2)


# 2. Class
class Student:
    def __init__(self, nama: str, nim: str):
        self.nama = nama
        self.nim = nim
        self.nilai = []   # awal kosong

    def tambah_nilai(self, skor: float):
        self.nilai.append(skor)

    def rata_nilai(self) -> float:
        return rata_rata(self.nilai)

    def status(self, threshold: float = 70.0) -> str:
        if self.rata_nilai() >= threshold:
            return "LULUS"
        return "TIDAK LULUS"

    def __str__(self) -> str:
        return f"Student(nama='{self.nama}', nim='{self.nim}', rata={self.rata_nilai()}, status={self.status()})"


# 3. Demo
if __name__ == "__main__":
    print("=== FUNCTIONS ===")
    print(f"greet('Arifian') -> {greet('Arifian')}")
    print(f"tambah(5, 7) -> {tambah(5, 7)}")
    print(f"tambah(10)   -> {tambah(10)}")
    print(f"rata_rata([80, 90, 100]) -> {rata_rata([80, 90, 100])}")
    print(f"rata_rata([]) -> {rata_rata([])}")
    print()

    print("=== CLASS STUDENT ===")
    mhs1 = Student("Budi", "A123")
    mhs1.tambah_nilai(80)
    mhs1.tambah_nilai(90)
    mhs1.tambah_nilai(75)
    print(f"mahasiswa 1 : {mhs1}")
    print(f"rata-rata nilai : {mhs1.rata_nilai()}")
    print(f"status : {mhs1.status()}")
    print()

    mhs2 = Student("Sari", "B456")
    mhs2.tambah_nilai(60)
    mhs2.tambah_nilai(65)
    print(f"mahasiswa 2 : {mhs2}")
    print(f"rata-rata nilai : {mhs2.rata_nilai()}")
    print(f"status : {mhs2.status()}")
