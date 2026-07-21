"""
=========================================================
 APLIKASI PENGHITUNG GAJI KARYAWAN
 Praktikum Algoritma dan Pemrograman II
 Prodi Teknik Informatika - Fakultas Teknologi Informasi
 Universitas Bale Bandung
=========================================================
Ketentuan Aplikasi:
1. Program menggunakan list dan dict.
2. Pakai menu.
3. Data yang diinput disimpan ke file text.
4. Aplikasi dapat menampilkan dan menghapus data di file text.
"""

import os

FILE_NAME = "data_gaji.txt"

# List of dict -> tempat menyimpan seluruh data karyawan selama program berjalan
data_karyawan = []

# ---------------------------------------------------------
# Tabel-tabel ketentuan (dict) sesuai rumus pada soal
# ---------------------------------------------------------
GAJI_POKOK = {
    "A": 200000,
    "B": 350000
}

TUNJANGAN = {
    "A": {"NIKAH": 50000, "BELUM": 25000},
    "B": {"NIKAH": 75000, "BELUM": 60000}
}


def hitung_prosentase_potongan(gaji_pokok):
    """Menentukan prosentase potongan iuran berdasarkan gaji pokok."""
    if gaji_pokok <= 300000:
        return 0.05
    else:
        return 0.10


def hitung_gaji(golongan, status):
    """
    Menghitung gaji pokok, tunjangan, potongan iuran, dan gaji bersih
    berdasarkan golongan (A/B) dan status (NIKAH/BELUM).
    Mengembalikan dict berisi rincian gaji.
    """
    golongan = golongan.upper()
    status = status.upper()

    gaji_pokok = GAJI_POKOK[golongan]
    tunjangan = TUNJANGAN[golongan][status]
    prosentase = hitung_prosentase_potongan(gaji_pokok)
    potongan_iuran = (gaji_pokok + tunjangan) * prosentase
    gaji_bersih = gaji_pokok + tunjangan - potongan_iuran

    return {
        "gaji_pokok": gaji_pokok,
        "tunjangan": tunjangan,
        "prosentase": prosentase,
        "potongan_iuran": potongan_iuran,
        "gaji_bersih": gaji_bersih
    }


def input_data():
    """Menu 1: Input data karyawan baru, hitung gaji, simpan ke list & file text."""
    print("\n=== INPUT DATA KARYAWAN ===")
    nama = input("Nama Karyawan       : ").strip()

    while True:
        golongan = input("Golongan (A/B)       : ").strip().upper()
        if golongan in GAJI_POKOK:
            break
        print("Golongan tidak valid! Masukkan A atau B.")

    while True:
        status_input = input("Status (Nikah/Belum) : ").strip().upper()
        if status_input in ("NIKAH", "BELUM"):
            break
        print("Status tidak valid! Masukkan Nikah atau Belum.")

    hasil = hitung_gaji(golongan, status_input)

    # Simpan sebagai dict, dimasukkan ke dalam list data_karyawan
    karyawan = {
        "nama": nama,
        "golongan": golongan,
        "status": status_input,
        "gaji_pokok": hasil["gaji_pokok"],
        "tunjangan": hasil["tunjangan"],
        "potongan_iuran": hasil["potongan_iuran"],
        "gaji_bersih": hasil["gaji_bersih"]
    }
    data_karyawan.append(karyawan)

    simpan_ke_file(karyawan)
    tampilkan_slip(karyawan)
    print("Data berhasil disimpan!\n")


def tampilkan_slip(karyawan):
    """Menampilkan slip gaji satu karyawan ke layar."""
    print("\n----------- SLIP GAJI -----------")
    print(f"Nama Karyawan : {karyawan['nama']}")
    print(f"Golongan (A/B): {karyawan['golongan']}")
    print(f"Satus (Nikah/Belum): {karyawan['status'].capitalize()}")
    print(f"Gaji Pokok    : Rp. {karyawan['gaji_pokok']:,.0f}".replace(",", "."))
    print(f"Tunjangan     : Rp. {karyawan['tunjangan']:,.0f}".replace(",", "."))
    print(f"Potongan Iuran: Rp. {karyawan['potongan_iuran']:,.0f}".replace(",", "."))
    print(f"Gaji Bersih   : Rp. {karyawan['gaji_bersih']:,.0f}".replace(",", "."))
    print("----------------------------------")


def simpan_ke_file(karyawan):
    """Menyimpan satu record data karyawan ke file text (mode append)."""
    with open(FILE_NAME, "a") as f:
        baris = (
            f"{karyawan['nama']}|{karyawan['golongan']}|{karyawan['status']}|"
            f"{karyawan['gaji_pokok']}|{karyawan['tunjangan']}|"
            f"{karyawan['potongan_iuran']}|{karyawan['gaji_bersih']}\n"
        )
        f.write(baris)


def baca_file():
    """Membaca seluruh isi file text dan mengembalikan list of dict."""
    hasil = []
    if not os.path.exists(FILE_NAME):
        return hasil

    with open(FILE_NAME, "r") as f:
        for baris in f:
            baris = baris.strip()
            if not baris:
                continue
            kolom = baris.split("|")
            if len(kolom) != 7:
                continue
            hasil.append({
                "nama": kolom[0],
                "golongan": kolom[1],
                "status": kolom[2],
                "gaji_pokok": float(kolom[3]),
                "tunjangan": float(kolom[4]),
                "potongan_iuran": float(kolom[5]),
                "gaji_bersih": float(kolom[6])
            })
    return hasil


def tampilkan_data():
    """Menu 2: Menampilkan seluruh data karyawan yang ada di file text."""
    print("\n=== DAFTAR DATA GAJI KARYAWAN ===")
    semua_data = baca_file()

    if not semua_data:
        print("Belum ada data tersimpan.\n")
        return

    print(f"{'No':<4}{'Nama':<15}{'Gol':<5}{'Status':<8}{'Gaji Pokok':<14}"
          f"{'Tunjangan':<12}{'Potongan':<12}{'Gaji Bersih':<14}")
    print("-" * 84)
    for i, d in enumerate(semua_data, start=1):
        print(f"{i:<4}{d['nama']:<15}{d['golongan']:<5}{d['status']:<8}"
              f"{d['gaji_pokok']:<14,.0f}{d['tunjangan']:<12,.0f}"
              f"{d['potongan_iuran']:<12,.0f}{d['gaji_bersih']:<14,.0f}")
    print()


def hapus_data():
    """Menu 3: Menghapus salah satu data karyawan dari file text berdasarkan nomor."""
    print("\n=== HAPUS DATA GAJI KARYAWAN ===")
    semua_data = baca_file()

    if not semua_data:
        print("Belum ada data untuk dihapus.\n")
        return

    for i, d in enumerate(semua_data, start=1):
        print(f"{i}. {d['nama']} - Golongan {d['golongan']} - Gaji Bersih Rp.{d['gaji_bersih']:,.0f}")

    try:
        pilihan = int(input("\nPilih nomor data yang ingin dihapus (0 untuk batal): "))
    except ValueError:
        print("Input tidak valid.\n")
        return

    if pilihan == 0:
        print("Dibatalkan.\n")
        return

    if pilihan < 1 or pilihan > len(semua_data):
        print("Nomor tidak ditemukan.\n")
        return

    dihapus = semua_data.pop(pilihan - 1)

    # Tulis ulang file text tanpa data yang dihapus
    with open(FILE_NAME, "w") as f:
        for d in semua_data:
            baris = (
                f"{d['nama']}|{d['golongan']}|{d['status']}|"
                f"{d['gaji_pokok']}|{d['tunjangan']}|"
                f"{d['potongan_iuran']}|{d['gaji_bersih']}\n"
            )
            f.write(baris)

    print(f"Data atas nama '{dihapus['nama']}' berhasil dihapus.\n")


def tampilkan_menu():
    print("=" * 45)
    print("     APLIKASI PENGHITUNG GAJI KARYAWAN")
    print("=" * 45)
    print("1. Input Data & Hitung Gaji")
    print("2. Tampilkan Semua Data Gaji")
    print("3. Hapus Data Gaji")
    print("4. Keluar")
    print("=" * 45)


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            input_data()
        elif pilihan == "2":
            tampilkan_data()
        elif pilihan == "3":
            hapus_data()
        elif pilihan == "4":
            print("Terima kasih telah menggunakan aplikasi ini.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.\n")


if __name__ == "__main__":
    main()
