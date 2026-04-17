while True:
    print("\nMenu:")
    print("1. A pangkat B")
    print("2. Hitung pecahan")
    print("0. Keluar")

    pilihan = int(input("Masukkan pilihan: "))

    
    if pilihan == 1:
        a = int(input("Masukkan suatu bilangan bulat: "))
        b = int(input("Masukkan pangkat yang diinginkan: "))

        hasil = 1
        for i in range(1, b + 1):
            hasil *= a
            print(f"Hasil {a} pangkat {i} adalah {hasil}")

    elif pilihan == 2:
        n = int(input("Masukkan jumlah N: "))

        # contoh rumus sederhana: 1 / (n + 1)
        hasil = 1 / (n + 1)

        print("Hasil =", hasil)

    elif pilihan == 0:
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")