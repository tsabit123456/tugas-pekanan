# Program Kasir Cerdas

# Sesi Input Barang
print("============================================")
print("SELAMAT DATANG DI PROGRAM KASIR CERDAS!")
print("============================================")

# Input Barang 1
print("--- Masukkan Detail Barang 1 ---")
nama_barang_1 = input("Nama Barang: ")
harga_1 = float(input("Harga Satuan: Rp "))
jumlah_1 = int(input("Jumlah: "))

# Input Barang 2
print("--- Masukkan Detail Barang 2 ---")
nama_barang_2 = input("Nama Barang: ")
harga_2 = float(input("Harga Satuan: Rp "))
jumlah_2 = int(input("Jumlah: "))

# Sesi Kalkulasi
print("Menghitung total...")
total_1 = harga_1 * jumlah_1
total_2 = harga_2 * jumlah_2
subtotal = total_1 + total_2

# Logika Diskon
jumlah_diskon = 0.0
if subtotal > 200000:
    jumlah_diskon = subtotal * 0.10  # Diskon 10%
elif subtotal > 100000:
    jumlah_diskon = subtotal * 0.05  # Diskon 5%

total_akhir = subtotal - jumlah_diskon

# Sesi Output (Cetak Struk)
print("============================================")
print(" STRUK PEMBELIAN ANDA")
print("============================================")
print("Detail Belanja:")
print(f"1. {nama_barang_1} ({jumlah_1} x Rp {harga_1}) = Rp {total_1}")
print(f"2. {nama_barang_2} ({jumlah_2} x Rp {harga_2}) = Rp {total_2}")
print("--------------------------------------------")
print(f"Subtotal : Rp {subtotal}")
print(f"Diskon ({'10%' if subtotal > 200000 else '5%' if subtotal > 100000 else '0%'}) : - Rp {jumlah_diskon}")
print("--------------------------------------------")
print(f"Total yang harus dibayar: Rp {total_akhir}")
print("============================================")
print(" TERIMA KASIH TELAH BERBELANJA!")
print("============================================")
