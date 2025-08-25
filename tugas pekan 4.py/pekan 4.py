# Struktur Data Survei
SURVEI = [
    {
        "pertanyaan": "Apa bahasa pemrograman favoritmu?",
        "opsi": ["Python", "JavaScript", "Java", "C++"]
    },
    {
        "pertanyaan": "Apa sistem operasi yang paling sering kamu gunakan?",
        "opsi": ["Windows", "macOS", "Linux"]
    },
    {
        "pertanyaan": "Tim mana yang akan menang di final piala dunia?",
        "opsi": ["Argentina", "Prancis", "Brasil", "Jerman"]
    }
]

# Inisialisasi hasil dengan 0 suara
hasil_polling = {}
for item_survei in SURVEI:
    for opsi in item_survei["opsi"]:
        hasil_polling[opsi] = 0

# Loop Utama
print("============================================")
print(" SELAMAT DATANG DI APLIKASI POLLING")
print("============================================")
for item_survei in SURVEI:
    print(f"Pertanyaan: {item_survei['pertanyaan']}")
    
    # Tampilkan Opsi
    for opsi in item_survei["opsi"]:
        print(f" - {opsi}")
    
    # Loop Validasi Input
    while True:
        jawaban_user = input("Jawaban Anda: ")
        if jawaban_user in item_survei["opsi"]:
            hasil_polling[jawaban_user] += 1
            print("--- Terima kasih! ---")
            break
        else:
            print("Jawaban benar . Silakan pilih dari opsi yang tersedia.")

# Menampilkan Hasil
print("============================================")
print(" HASIL POLLING")
print("============================================")
for opsi, jumlah in hasil_polling.items():
    print(f"{opsi} : {jumlah} suara")
print("============================================")
