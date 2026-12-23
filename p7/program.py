jumlah_motor = 0
jumlah_mobil = 0
total_masuk = 0
total_keluar = 0

while True:
    print("\n=== PARKIR INDOMARET ===")
    print("1. Kendaraan Masuk")
    print("2. Kendaraan Keluar")
    print("3. Lihat Jumlah Kendaraan")
    print("4. Keluar Program")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        print("\n1. Motor")
        print("2. Mobil")
        jenis = input("Pilih kendaraan: ")

        if jenis == "1":
            jumlah_motor += 1
            total_masuk += 1
            print("Motor berhasil masuk.")

        elif jenis == "2":
            jumlah_mobil += 1
            total_masuk += 1
            print("Mobil berhasil masuk.")

        else:
            print("Pilihan kendaraan tidak valid.")

    elif pilihan == "2":
        print("\n1. Motor")
        print("2. Mobil")
        jenis = input("Pilih kendaraan: ")

        if jenis == "1":
            if jumlah_motor > 0:
                jumlah_motor -= 1
                total_keluar += 1
                print("Motor berhasil keluar.")
            else:
                print("Tidak ada motor di parkiran.")

        elif jenis == "2":
            if jumlah_mobil > 0:
                jumlah_mobil -= 1
                total_keluar += 1
                print("Mobil berhasil keluar.")
            else:
                print("Tidak ada mobil di parkiran.")

        else:
            print("Pilihan kendaraan tidak valid.")

    elif pilihan == "3":
        total = jumlah_motor + jumlah_mobil

        print("\n=== DATA PARKIR ===")
        print("Jumlah motor:", jumlah_motor)
        print("Jumlah mobil:", jumlah_mobil)
        print("Total kendaraan:", total)
        print("Total kendaraan masuk:", total_masuk)
        print("Total kendaraan keluar:", total_keluar)

    elif pilihan == "4":
        print("Program selesai.")
        break

    else:
        print("Menu tidak valid.")
