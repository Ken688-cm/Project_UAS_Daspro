import json
import os
from datetime import datetime, timedelta

FILE_DATA = "data_jurnal.json"

jurnal = {}

def muat_data():
    global jurnal
    if os.path.exists(FILE_DATA):
        with open(FILE_DATA, "r", encoding="utf-8") as f:
            jurnal = json.load(f)

def simpan_data():
    with open(FILE_DATA, "w", encoding="utf-8") as f:
        json.dump(jurnal, f, indent=2, ensure_ascii=False)

def id_baru():
    if not jurnal:
        return "1"
    return str(max(int(k) for k in jurnal) + 1)

def data_terurut():
    """Kembalikan list (id, data) diurutkan dari tanggal terlama."""
    return sorted(jurnal.items(), key=lambda item: item[1]["tanggal"])

def input_angka(pesan, minimal, maksimal):
    while True:
        try:
            nilai = int(input(pesan))
            if minimal <= nilai <= maksimal:
                return nilai
        except ValueError:
            pass
        print(f"  Masukkan angka {minimal}-{maksimal}.")

def input_jam(pesan):
    while True:
        teks = input(pesan).strip()
        try:
            datetime.strptime(teks, "%H:%M")
            return teks
        except ValueError:
            print("  Format harus HH:MM, contoh 23:30")

def input_tanggal():
    while True:
        teks = input("Tanggal (YYYY-MM-DD, kosongkan = hari ini): ").strip()
        if not teks:
            return datetime.now().strftime("%Y-%m-%d")
        try:
            datetime.strptime(teks, "%Y-%m-%d")
            return teks
        except ValueError:
            print("  Format harus YYYY-MM-DD, contoh 2026-11-16")

def hitung_durasi(jam_tidur, jam_bangun):
    """Hitung durasi tidur (jam), aman untuk tidur melewati tengah malam."""
    t = datetime.strptime(jam_tidur, "%H:%M")
    b = datetime.strptime(jam_bangun, "%H:%M")
    if b <= t:
        b += timedelta(days=1)
    return round((b - t).total_seconds() / 3600, 1)

def saran(rata_tidur, rata_stres):
    hasil = []
    if rata_tidur < 6:
        hasil.append("Tidurmu kurang. Usahakan 7-9 jam per malam.")
    elif rata_tidur <= 9:
        hasil.append("Durasi tidurmu sudah ideal, pertahankan!")
    else:
        hasil.append("Tidurmu cukup panjang. Coba jaga jadwal tidur tetap teratur.")

    if rata_stres >= 7:
        hasil.append("Stres tinggi. Coba olahraga ringan, napas dalam, atau cerita ke orang terdekat.")
    elif rata_stres >= 4:
        hasil.append("Stres sedang. Sempatkan waktu istirahat dan aktivitas yang kamu suka.")
    else:
        hasil.append("Stres rendah. Bagus, tetap jaga keseimbangan harianmu.")

    if rata_tidur < 6 and rata_stres >= 7:
        hasil.append("Kurang tidur + stres tinggi. Jika berlangsung lama, pertimbangkan konsultasi ke tenaga profesional.")
    return hasil

def tambah_catatan():
    print("\n--- Tambah Catatan ---")
    tanggal = input_tanggal()
    jam_tidur = input_jam("Jam tidur (HH:MM)  : ")
    jam_bangun = input_jam("Jam bangun (HH:MM) : ")
    kualitas = input_angka("Kualitas tidur (1-5)  : ", 1, 5)
    stres = input_angka("Tingkat stres (1-10) : ", 1, 10)
    catatan = input("Catatan (opsional)   : ").strip()

    durasi = hitung_durasi(jam_tidur, jam_bangun)
    jurnal[id_baru()] = {
        "tanggal": tanggal,
        "jam_tidur": jam_tidur,
        "jam_bangun": jam_bangun,
        "durasi": durasi,
        "kualitas": kualitas,
        "stres": stres,
        "catatan": catatan,
    }
    simpan_data()
    print(f"Tersimpan! Durasi tidur: {durasi} jam.")


def tampilkan_data():
    data = data_terurut()
    if not data:
        print("\nBelum ada catatan.")
        return
    print(f"\n{'No':<4}{'Tanggal':<12}{'Tidur':<7}{'Bangun':<8}{'Durasi':<8}{'Kualitas':<9}{'Stres':<6}Catatan")
    print("-" * 70)
    for i, (_, d) in enumerate(data, 1):
        print(f"{i:<4}{d['tanggal']:<12}{d['jam_tidur']:<7}{d['jam_bangun']:<8}"
              f"{d['durasi']:<8}{d['kualitas']:<9}{d['stres']:<6}{d['catatan']}")


def lihat_catatan():
    print("\n--- Semua Catatan ---")
    tampilkan_data()


def ringkasan():
    data = data_terurut()
    if not data:
        print("\nBelum ada data untuk diringkas.")
        return
    terakhir = [d for _, d in data[-7:]]  # 7 catatan terakhir
    rata_tidur = sum(d["durasi"] for d in terakhir) / len(terakhir)
    rata_kualitas = sum(d["kualitas"] for d in terakhir) / len(terakhir)
    rata_stres = sum(d["stres"] for d in terakhir) / len(terakhir)

    print(f"\n--- Ringkasan {len(terakhir)} Catatan Terakhir ---")
    print(f"Rata-rata durasi tidur  : {rata_tidur:.1f} jam")
    print(f"Rata-rata kualitas tidur: {rata_kualitas:.1f} / 5")
    print(f"Rata-rata tingkat stres : {rata_stres:.1f} / 10")
    print("\nSaran:")
    for s in saran(rata_tidur, rata_stres):
        print(f"  - {s}")
    print("\n(Catatan: ini hanya panduan umum, bukan diagnosis medis.)")


def hapus_catatan():
    data = data_terurut()
    tampilkan_data()
    if not data:
        return
    nomor = input_angka("\nNomor yang dihapus (0 = batal): ", 0, len(data))
    if nomor == 0:
        return
    del jurnal[data[nomor - 1][0]]
    simpan_data()
    print("Catatan dihapus.")

def main():
    muat_data()

    menu = {
        "1": ("Tambah catatan", tambah_catatan),
        "2": ("Lihat semua catatan", lihat_catatan),
        "3": ("Ringkasan & saran", ringkasan),
        "4": ("Hapus catatan", hapus_catatan),
    }

    while True:
        print("\n=== WELLNESS TRACKER: Tidur & Stres ===")
        for k, (nama, _) in menu.items():
            print(f"{k}. {nama}")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "0":
            print("Sampai jumpa, jaga kesehatanmu!")
            break
        if pilihan in menu:
            menu[pilihan][1]()
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
