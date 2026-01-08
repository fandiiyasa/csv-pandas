# ==========================================
# Aplikasi Analisis Data Pasien Kesehatan
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt


# =========================
# Membaca Dataset
# =========================
def load_data():
    data = pd.read_csv("data_pasien.csv")
    data['tanggal_periksa'] = pd.to_datetime(data['tanggal_periksa'])
    return data


# =========================
# Ringkasan Data
# =========================
def tampilkan_ringkasan(data):
    print("\n=== RINGKASAN DATA ===")
    print("Jumlah data pemeriksaan :", len(data))
    print("Jumlah pasien unik      :", data['id_pasien'].nunique())
    print("Umur minimum            :", data['umur'].min())
    print("Umur maksimum           :", data['umur'].max())


# =========================
# Analisis Kesehatan
# =========================
def analisis_kesehatan(data):
    print("\n=== ANALISIS KESEHATAN ===")

    rata_tekanan = data['tekanan_darah'].mean()
    rata_gula = data['gula_darah'].mean()
    rata_kolesterol = data['kolesterol'].mean()

    print(f"Rata-rata Tekanan Darah : {rata_tekanan:.2f}")
    print(f"Rata-rata Gula Darah    : {rata_gula:.2f}")
    print(f"Rata-rata Kolesterol    : {rata_kolesterol:.2f}")

    # Kategori kesehatan berdasarkan tekanan darah
    def kategori(tekanan):
        if tekanan < 130:
            return "Normal"
        elif tekanan <= 145:
            return "Perlu Waspada"
        else:
            return "Risiko Tinggi"

    data['kategori_kesehatan'] = data['tekanan_darah'].apply(kategori)

    print("\nJumlah Pasien per Kategori:")
    print(data['kategori_kesehatan'].value_counts())


# =========================
# Visualisasi Grafik
# =========================
def tampilkan_grafik(data):
    print("\nMenampilkan grafik tren kesehatan...")

    data_sorted = data.sort_values('tanggal_periksa')

    # Grafik Tekanan Darah
    plt.figure()
    plt.plot(data_sorted['tanggal_periksa'], data_sorted['tekanan_darah'])
    plt.xlabel("Tanggal Pemeriksaan")
    plt.ylabel("Tekanan Darah")
    plt.title("Tren Tekanan Darah Pasien")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # Grafik Gula Darah
    plt.figure()
    plt.plot(data_sorted['tanggal_periksa'], data_sorted['gula_darah'])
    plt.xlabel("Tanggal Pemeriksaan")
    plt.ylabel("Gula Darah")
    plt.title("Tren Gula Darah Pasien")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


# =========================
# Menu CLI
# =========================
def menu():
    print("\n=== MENU ANALISIS KESEHATAN ===")
    print("1. Tampilkan Ringkasan Data")
    print("2. Analisis Kesehatan Pasien")
    print("3. Tampilkan Grafik Tren Kesehatan")
    print("4. Keluar")


# =========================
# Program Utama
# =========================
def main():
    data = load_data()

    while True:
        menu()
        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            tampilkan_ringkasan(data)
        elif pilihan == "2":
            analisis_kesehatan(data)
        elif pilihan == "3":
            tampilkan_grafik(data)
        elif pilihan == "4":
            print("Program selesai. Terima kasih.")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
