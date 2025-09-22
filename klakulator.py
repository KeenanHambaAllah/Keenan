#nama : M Juang K P A
#NIM :2511511012
#lokal : Pengenalan teknik komputer, teknik komputer B.

def kalkulator():
    while True: #menciptakan loop takkan berhenti kecuali ada 'break'.
        print("\nKalkulator Orang Sigma") #print untuk mencetak tulisan yang ada pada kurungnya
        try:  #try adalah bagian penampung kode. disinilah kode dilihat dan di tes apakah memiliki error atau tidak.
            angka1 = float(input("Masukkan angka pertama: ")) #penggunaan angka input disini adalah agar dapat melanjutkan teks tanpa pergi dari string, dimana print hanya mencetak teks.
            angka2 = float(input("Masukkan angka kedua: ")) #float digunakan agar bisa mengubah nilai menjadi bentuk desimal atau pecahan

            print("\nPilih operasi:") #penggunaan \n mewakili baris baru
            print("1. Penjumlahan (+)")
            print("2. Pengurangan (-)")
            print("3. Perkalian (*)")
            print("4. Pembagian (/)")
            print("5. Keluar")

            pilihan = input("Masukkan pilihan (1/2/3/4/5): ") #karena ada menu pilihan maka jika ada pilihan dengan imput 1 sampai 5 antara if, elif atau else yang akan terjadi.

            if pilihan == '1': #adalah kemungkinan pada kode, jika memilih '1' maka yang dihasilkan adalah hasil yaitu angka 1 + angka 2
                hasil = angka1 + angka2
                operator = '+'
            elif pilihan == '2':            #elif singkatan dari else if adalah apanila pada kemungkinan if tidak terpenuhi, maka jika terpenuhi syarat untuk elif akan digantikan olehnya.
                hasil = angka1 - angka2
                operator = '-'
            elif pilihan == '3':
                hasil = angka1 * angka2
                operator = '*'
            elif pilihan == '4':
                if angka2 == 0: #sudah diberi batasan apabila angka 2 itu = 0 maka akan lanjut kembali ke menu karena tidak bisa pembagian dengan nol.
                    print("Error: Pembagian dengan nol tidak diperbolehkan.")
                    continue  # kembali ke menu
                hasil = angka1 / angka2
                operator = '/'
            elif pilihan == '5':  
                print("Thanks for using this calculator service, have a nice day, byee!")
                break  # keluar dari loop dan teks print akan ditampilkan
            else:#else akan dieksekusikan secara otomatis jika if dan elif tidak memenuhi.jadi jika ada hasil yang tidak valid maka menu tersebut akan langsung terbuka.
                print("\nNggak bener ni, pilihan kan cuma 1 sampai 5. Gimana sih ??.")#pada kode ini, jika else ter trigger, maka akan di print teks dan mengulang ke menu
                print("coba lagi") 
                continue

            print(f"\nHasil: {angka1} {operator} {angka2} = {hasil}") #jika if ataupun else terpenuhi maka lanjut menunjukkan hasil
        except ValueError: #kecuali ada error, maka akan diminta mengisi input kembali
            print("Input tidak valid. Mau nyari apasih ? Harap masukkan angka yang bener.")

# Menjalankan kalkulator
kalkulator()

#semoga dapat nilai 100
#hashtag A+
#insyallah jadi hacker andal
