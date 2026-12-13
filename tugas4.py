# Tugas 4 - Python Programming

# 1. List - Access & Manipulation
data = ["Budi", 20, 170.5, True, "ngoding", 3.14]   # mixed list, 6 elements

print("=== 1. List - Akses & Manipulasi ===")
print(f"data : {data}")
print(f"elemen pertama : {data[0]}")
print(f"elemen terakhir : {data[-1]}")
print(f"slicing [0:3]   (start:stop) : {data[0:3]}")
print(f"slicing [1:6:2] (start:stop:step) : {data[1:6:2]}")
print(f"slicing [::-1]  (dibalik) : {data[::-1]}")
print()

print(f"sebelum : {data}")
data.append(99)
print(f"setelah append(99) : {data}")
print()

print(f"sebelum : {data}")
data.insert(1, "siswa")
print(f"setelah insert(1, 'siswa') : {data}")
print()

print(f"sebelum : {data}")
data.extend([7, 8])
print(f"setelah extend([7, 8]) : {data}")
print()

print(f"sebelum : {data}")
removed = data.pop()
print(f"setelah pop() -> yang dihapus {removed} : {data}")
print()

print(f"sebelum : {data}")
data.remove("ngoding")
print(f"setelah remove('ngoding') : {data}")
print()

# 2. Tuple - Immutability & Unpacking
point = (10, 20, 30, 40, 50)

print("=== 2. Tuple - Immutability & Unpacking ===")
print(f"tuple : {point}")
print(f"panjang : {len(point)}")
print(f"elemen pertama : {point[0]}")
print(f"elemen terakhir : {point[-1]}")
print(f"elemen di indeks 2 : {point[2]}")

first, second, *rest = point
print(f"unpacking -> pertama = {first}, kedua = {second}, sisanya = {rest}")
print()

# 3. Set - Uniqueness & Set Operations
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print("=== 3. Set - Keunikan & Operasi Himpunan ===")
print(f"set_a : {set_a}")
print(f"set_b : {set_b}")
print(f"gabungan (a | b) : {set_a | set_b}")
print(f"irisan (a & b) : {set_a & set_b}")
print(f"selisih (a - b) : {set_a - set_b}")
print(f"selisih simetris (a ^ b) : {set_a ^ set_b}")
print()

duplicates = ["a", "b", "a", "c", "b", "a"]
print(f"list dengan duplikat : {duplicates}")
print(f"setelah set() -> duplikat hilang : {set(duplicates)}")
print()

# 4. Dictionary - Key/Value Basics
student = {"nama": "Budi", "nim": "2110512001", "angkatan": 2022, "kota": "Bandung"}

print("=== 4. Dictionary - Key/Value Dasar ===")
print(f"mahasiswa : {student}")

student["jurusan"] = "Informatika"          # add new key
print(f"setelah tambah key 'jurusan' : {student}")

student["kota"] = "Jakarta"                 # change value
print(f"setelah ubah 'kota' : {student}")

del student["angkatan"]                     # delete key
print(f"setelah hapus 'angkatan' : {student}")
print()

print(f"keys() : {student.keys()}")
print(f"values() : {student.values()}")
print(f"items() : {student.items()}")
print()

print("iterasi items :")
for key, value in student.items():
    print(f"{key} : {value}")
print()

# 5. Nested Structures (List of Dictionaries)
books = [
    {"judul": "Laskar Pelangi", "penulis": "Andrea Hirata", "tahun": 2005},
    {"judul": "Perahu Kertas", "penulis": "Dee Lestari", "tahun": 2003},
    {"judul": "Sang Pemimpi", "penulis": "Andrea Hirata", "tahun": 2006},
    {"judul": "Negeri 5 Menara", "penulis": "Ahmad Fuadi", "tahun": 2009},
]

print("=== 5. Nested Structures (List Berisi Dictionary) ===")
print("daftar buku :")
for i, book in enumerate(books, start=1):
    print(f"{i}. {book['judul']} — Penulis: {book['penulis']}, Tahun: {book['tahun']}")
print()

tahun_min = 2005
filtered = [book for book in books if book["tahun"] >= tahun_min]
print(f"buku terbit >= {tahun_min} :")
for i, book in enumerate(filtered, start=1):
    print(f"{i}. {book['judul']} — Penulis: {book['penulis']}, Tahun: {book['tahun']}")
print()

# 6. Comprehension & Utilities
numbers = list(range(1, 21))
evens = [n for n in numbers if n % 2 == 0]
squares = [n ** 2 for n in numbers]

print("=== 6. Comprehension & Utilitas ===")
print(f"angka : {numbers}")
print(f"angka genap : {evens}")
print(f"kuadrat : {squares}")
print()

parity = {n: "genap" if n % 2 == 0 else "ganjil" for n in range(1, 11)}
print(f"dict comprehension : {parity}")
print()

sentence = "Belajar Python itu Menyenangkan"
unique_letters = {ch for ch in sentence.lower() if ch.isalpha()}
print(f"kalimat : {sentence}")
print(f"huruf unik (lowercase) : {unique_letters}")
print()

# 7. Membership & Simple Search
fruits = ["apel", "mangga", "jeruk"]
number_set = {1, 2, 3, 4, 5}

print("=== 7. Keanggotaan & Pencarian Sederhana ===")
print(f"buah : {fruits}")
print(f"'mangga' ada di list : {'mangga' in fruits}")
print(f"'durian' ada di list : {'durian' in fruits}")

if "mangga" in fruits:
    print(f"posisi 'mangga' : indeks {fruits.index('mangga')}")
print()

print(f"number_set : {number_set}")
print(f"3 ada di set : {3 in number_set}")
print(f"10 ada di set : {10 in number_set}")
