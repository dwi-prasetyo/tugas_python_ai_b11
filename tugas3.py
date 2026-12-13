# Tugas 3 - Python Programming

# 1. Variable Declaration and Data Types
name = "Budi"                                # string
age = 20                                     # integer
height = 170.5                               # float
is_student = True                            # boolean
hobbies = ["membaca", "ngoding", "futsal"]   # list
mixed = ["Budi", 20, 170.5, True]            # mixed list

print("=== 1. Deklarasi Variabel dan Tipe Data ===")
print()
print("string")
print(f"nama : {name}")
print()
print("integer")
print(f"umur : {age}")
print()
print("float")
print(f"tinggi : {height}")
print()
print("boolean")
print(f"mahasiswa : {is_student}")
print()
print("list")
print(f"hobi : {hobbies}")
print()
print("list campur")
print(f"campur : {mixed}")
print()

# 2. String Manipulation
word1 = "python"
word2 = "programming"
sentence = word1 + " " + word2

print("=== 2. Manipulasi String ===")
print(f"teks awal 1 : {word1}")
print(f"teks awal 2 : {word2}")
print(f"hasil gabungan : {sentence}")
print(f"panjang string : {len(sentence)}")
print(f"huruf besar : {sentence.upper()}")
print(f"huruf kecil : {sentence.lower()}")
print()

# 3. Simple Math Operations
num1 = 10
num2 = 3

print("=== 3. Operasi Matematika Sederhana ===")
print(f"penjumlahan : {num1} + {num2} = {num1 + num2}")
print(f"pengurangan : {num1} - {num2} = {num1 - num2}")
print(f"perkalian : {num1} * {num2} = {num1 * num2}")
print(f"pembagian : {num1} / {num2} = {num1 / num2}")
print(f"pembagian bulat : {num1} // {num2} = {num1 // num2}")
print(f"sisa bagi : {num1} % {num2} = {num1 % num2}")
print()

# 4. List and Element Access
fruits = ["apel", "mangga", "jeruk", "pisang", "semangka"]

print("=== 4. List dan Akses Elemen ===")
print(f"list buah : {fruits}")
print(f"elemen pertama : {fruits[0]}")
print(f"elemen terakhir : {fruits[-1]}")

fruits.append("durian")
print(f"setelah append : {fruits}")

fruits.remove("jeruk")
print(f"setelah remove : {fruits}")
print()

# 5. User Input
user_name = input("Masukkan nama kamu : ")
user_age = input("Masukkan umur kamu : ")

print(f"Halo, nama saya {user_name} dan umur saya {user_age} tahun.")
