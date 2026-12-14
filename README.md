# Project_UAS_Daspro

Program ini dibuat untuk membantu orang memantau kebiasaan tidur dan tingkat stresnya sendiri, lalu memberi feedback yang sederhana agar mereka bisa memperbaiki pola hidupnya, ini sejalan dengan SDGs 3 "Kehidupan Sehat dan Sejahtera", yang salah satu fokusnya adalah menjaga kesehaatan fisik dan mental dari pengguna.

Mengapa saya memilih tidur dan stress?
karena dua hal ini saling berkaitan dan sangat memengaruhi kesehatan manusia, sebagai contohnya akan dibahas di bawah ini:

1. Kurang tidur bisa menurunkan konsentrasi, memengaruhi suasana hati dan melemahkan daya tahan tubuh
2. Stres yang berlangsung lama dapat mengganggu kualitas tidur, danj kurang tidur membuat stres makin sulit di atur/dikelola
3. Banyak orang terutama MAHASISWA da PEKERJA, tidak sadar seberapa buruk pola tidur dan stresnya karena tidak pernah mencatatnya. Biasanya hanya terasa "capek" tanpa tahu penyebabnya

Oleh karena itu program ini dapat memberikan solusi dari persoalan yang dihadapi:
1. mencatat jam tidur dan durasi otomatis setiap hari
2. Skala tingkat stres yang di kelola secara rutin
3. semua catatan tersimpan dan dapat dilihat kembali oleh pengguna, sehingga pengguna tidak lupa
4. Terdapat ringkasan rata rata dan saran berdasarkan 7 data catatan terakhir

dan PERLU DI INGAT bahwa program ini bukan sebagai alat diagnosis medis, fungsi dari program ini sebagai jurnal pribadi dan pengingat kesadaran diri. Saran yang saya berikan hanya panduan umum saja yang sduah saya atur di dalam program, untuk diagnosis lebih dalam, pengguna dapat datang kepada Fasilitas kesehatan

Penyusun ini antara lain:
1. Veni Asnita L Sihotang 261712003
2. Samuel Christian Wijaya 261712008
3. Nazila Salsabila 261712018
4. Fahril Maylano 261712021
5. Realoveclay Diamond 261712045

Demo Program: 
1. Jalankan program

Buka terminal di folder program, lalu ketik python wellness_tracker.py.
Program otomatis memuat data lama dari data_jurnal.json, lalu menampilkan menu:
Tambah catatan
Lihat semua catatan
Ringkasan & saran
Hapus catatan
Keluar

2. Tambah catatan (menu 1)

Ketik 1, lalu isi data satu per satu:
Tanggal, format YYYY-MM-DD, contoh 2026-12-14
Jam tidur, contoh 23:30
Jam bangun, contoh 05:30
Kualitas tidur, angka 1–5
Tingkat stres, angka 1–10
Catatan singkat, contoh "banyak tugas"
Program menghitung durasi tidur otomatis (contoh: 6,0 jam). Tidur yang lewat tengah malam juga dihitung benar.
Catatan langsung tersimpan ke file JSON.

3. Tunjukkan validasi input (masih di menu 1)

Coba ketik jam 25:00 atau 2330 → ditolak, program minta format HH:MM.
Coba ketik kualitas 9 atau huruf → ditolak, program minta angka 1–5.
Poin yang ditekankan: program tidak error, hanya meminta input ulang.

4. Lihat semua catatan (menu 2)

Ketik 2. Semua catatan tampil dalam bentuk tabel, urut dari tanggal terlama.
Tunjukkan bahwa catatan yang baru ditambahkan sudah ada di tabel.

5. Ringkasan dan saran (menu 3)

Ketik 3. Program menghitung rata-rata dari maksimal 7 catatan terakhir:
rata-rata durasi tidur
rata-rata kualitas tidur
rata-rata tingkat stres
Setelah itu muncul saran sesuai hasilnya:
tidur < 6 jam → disarankan tidur 7–9 jam
stres ≥ 7 → disarankan olahraga atau latihan napas
kalau keduanya terjadi bersamaan → disarankan konsultasi ke tenaga profesional
Sebutkan bahwa saran ini panduan umum, bukan diagnosis medis.

6. Hapus catatan (menu 4)

Ketik 4, lalu pilih nomor catatan yang mau dihapus.
Coba nomor yang tidak ada (contoh 99) → ditolak.
Ketik 0 untuk batal, atau nomor yang benar untuk menghapus. Perubahannya langsung disimpan.

7. Keluar (menu 0)

Ketik 0, program selesai.
Supaya penyimpanan permanen terlihat, jalankan program lagi dan buka menu 2: catatan tadi masih ada.

