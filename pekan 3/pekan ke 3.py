def main():
    try:
        with open('transaksi_kotor.txt', 'r') as file_input:
            with open('laporan_bersih.txt', 'w') as file_output:
                # Tulis header
                file_output.write("LAPORAN TRANSAKSI BERSIH\n")
                file_output.write("=========================\n\n")

                grand_total = 0  # Inisialisasi total keseluruhan

                for baris in file_input:
                    baris = baris.strip()  # Bersihkan spasi di awal dan akhir
                    if not baris:  # Lewati baris kosong
                        continue
                    
                    data_potongan = baris.split(',')  # Pecah data berdasarkan koma

                    # Proses setiap bagian
                    id_bersih = data_potongan[0].strip().upper()  # ID Transaksi
                    nama_bersih = data_potongan[1].strip().title()  # Nama Produk
                    jumlah_bersih = int(data_potongan[2].strip())  # Jumlah
                    harga_satuan_bersih = float(data_potongan[3].strip())  # Harga Satuan

                    # Hitung total harga
                    total_harga = jumlah_bersih * harga_satuan_bersih
                    grand_total += total_harga  # Tambahkan ke grand total

                    # Tulis ke file output
                    string_output = f"ID: {id_bersih} | Produk: {nama_bersih} | Jumlah: {jumlah_bersih} | Total Harga: Rp {total_harga}\n"
                    file_output.write(string_output)

                # Tulis footer
                file_output.write(f"\n--- ANALISIS SELESAI ---\n")
                file_output.write(f"Total Keseluruhan: Rp {grand_total}\n")

        print("Proses pembersihan data selesai. Laporan disimpan di laporan_bersih.txt")

    except FileNotFoundError:
        print("File transaksi_kotor.txt tidak ditemukan.")

if __name__ == "__main__":
    main()
