ulang = "IYA"

while ulang == "IYA":
    print ('TOKO BERKAH SUSU "ANAK SEHAT"')
    print ("-----------------------------")
    Nama_pelanggan = input("Nama Pelanggan: ")
    Merk_susu = input ("Merk Susu [E/B/N]: "). upper()
    Jumlah_Beli = int(input("Jumlah Beli: "))
    print ("---------------------------------------")
    if Merk_susu == "E":
        Merk = "Enfagrow A+3 Madu 800 gr"
        harga = 242000
        diskon = 2
    elif Merk_susu == "B":
        Merk = "Bebelac 4 bebenutri vanila 800 gr"
        harga = 284000
        diskon = 5
    elif Merk_susu == "N":
        Merk = "Nutrilon Royal 3 Madu 1800 gr"
        harga = 367000
        diskon = 10
    total = Jumlah_Beli * harga
    persen_diskon = total * diskon / 100
    total_bayar = total - persen_diskon 
    print ("Nama Pelanggan: ", Nama_pelanggan)
    print ("Merk Susu: ", Merk)
    print ("Jumlah beli: ", Jumlah_Beli)
    print ("Harga: RP ", harga)
    print ("Diskon: RP ", persen_diskon)
    print ("Total bayar: RP ", total_bayar)
    print ("---------------------------------------")
    Uang_bayar = int(input("Uang Bayar: RP "))
    uang_kembali = Uang_bayar - total_bayar
    print ("Uang kembali", uang_kembali)
    print ("---------------------------------------")
    print ("Terimakasi Sudah berbelanja")
    ulang = input ("ingin menginput data kembali? iya/tidak:  "). upper()

print ("terimakasi sudah memakai program ini!!! semoga hari mu menyenangkan HOHOHOHO") 