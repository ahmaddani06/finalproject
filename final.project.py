# PROGRAM DAFTAR TUGAS

# List untuk menyimpan tugas
daftar_tugas = []

# Fungsi untuk menambah tugas
def tambah_tugas():
    nama = input("Masukkan nama tugas: ")
    tugas = {
        "nama": nama,
        "status": False
    }
    daftar_tugas.append(tugas)
    print(f"Tugas '{nama}' berhasil ditambahkan!\n")

# Fungsi untuk menampilkan semua tugas
def tampilkan_tugas():
    if not daftar_tugas:
        print("\n Belum ada tugas dalam daftar.\n")
    else:
        print("\n===== DAFTAR TUGAS =====")
        for i, tugas in enumerate(daftar_tugas, start=1):
            status = "Selesai" if tugas["status"] else "Belum"
            print(f"{i}. {tugas['nama']} - {status}")
        print()

# Fungsi untuk menandai tugas selesai
def tandai_selesai():
    tampilkan_tugas()
    if daftar_tugas:
        try:
            nomor = int(input("Masukkan nomor tugas yang selesai: "))
            if 1 <= nomor <= len(daftar_tugas):
                daftar_tugas[nomor - 1]["status"] = True
                print(f"Tugas '{daftar_tugas[nomor - 1]['nama']}' selesai!\n")
            else:
                print("Nomor tidak valid!\n")
        except ValueError:
            print("Input harus berupa angka!\n")


# Fungsi untuk menghapus tugas
def hapus_tugas():
    tampilkan_tugas()
    if daftar_tugas:
        try:
            nomor = int(input("Masukkan nomor tugas yang ingin dihapus: "))
            if 1 <= nomor <= len(daftar_tugas):
                tugas_dihapus = daftar_tugas.pop(nomor - 1)
                print(f"Tugas '{tugas_dihapus['nama']}' berhasil dihapus!\n")
            else:
                print("Nomor tidak valid!\n")
        except ValueError:
            print("Input harus berupa angka!\n")


# Menu utama
def menu():
    while True:
        print("===== Daftar Tugas Saya =====")
        print("1.Tambah")
        print("2.Tampilkan")
        print("3.Tandai Selesai")
        print("4.Hapus")
        print("5.Berhenti")

        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            tambah_tugas()
        elif pilihan == "2":
            tampilkan_tugas()
        elif pilihan == "3":
            tandai_selesai()
        elif pilihan == "4":
            hapus_tugas()
        elif pilihan == "5":
            print("Terima kasih, Selamat tinggal!")
            break
        else:
            print("Pilihan tidak valid!\n")


# Menjalankan program
menu()
