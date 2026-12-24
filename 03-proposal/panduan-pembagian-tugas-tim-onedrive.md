# Panduan Pembagian Tugas PKM-KC 2027 — `MINYCEK` (Sinkron OneDrive & Trello)

**Skema & Tema:** PKM-KC 2027 — **Tema 2: Kesehatan dan Gizi Masyarakat**  
**Judul Resmi Final (18 kata — Pola Pemenang PIMNAS-39):**
> **MINYCEK: PERANGKAT PORTABEL SKRINING DEGRADASI MINYAK GORENG BERBASIS FUSI DIELEKTRIK-OPTIK DAN EDGE MACHINE LEARNING UNTUK KEAMANAN PANGAN UMKM**

**Link Papan Trello Tim:** https://trello.com/b/AeRkC0Dr/pkm-kc-2027-minycek

**Komposisi & Pembagian Peran Tim (5 Mahasiswa S1 RPL — Telkom University Surabaya):**
1. **Doni** *(Ketua)* → **Arsitektur** (pegang Bab 2, Bab 3 Edge-ML/Statistika, & koordinasi)
2. **Syahril** → **Latar Belakang** (pegang Bab 1 & daftar pustaka kesehatan/lokal)
3. **Daffa** → **Prototype** (pegang Bab 3.2–3.3 alat/app `MinyCek` & Lampiran 5)
4. **Arthes** → **RAB** (pegang Bab 4 & Lampiran 2 Justifikasi RAB)
5. **Nathan (Nathania)** → **Dokumenter & UI/UX** (pegang Administrasi Lampiran 1, 3, 4 & review desain UI/UX `MinyCek` + visual proposal)

*(Pengingat Administrasi Panduan PKM-KC Hal. 7 Poin 6: Pastikan ke-5 mahasiswa aktif mencakup **minimal 2 angkatan berbeda**.)*

---

## 1. Alur Kerja Trello (`PKM-KC 2027 — MINYCEK`)

Papan Trello menggunakan 5 kolom kerja:
`Backlog (Pasca-Natal)` → **`Wajib Clear Hari Ini (Buat Info progres ke Bu arni sebelum natal)`** → **`Ongoing`** → **`Review`** → **`Done`**

**Inti Tugas Hari Ini (24 Des 2026 — 15–25 menit per orang):**
Karena draf v3 (`draft-proposal-pkm-kc-2027-v3-inti.pdf` pas **10 halaman Arab** & `lampiran-teknis-v3.pdf` pas **7 halaman utuh**) sudah disiapkan di OneDrive, fokus utama tim hari ini adalah:
1. **Pahami** benar-benar bagian yang jadi tanggung jawabmu supaya siap saat bimbingan/tanya-jawab dengan Bu Arni.
2. **Review & kasih masukan** jujur jika ada kalimat, hitungan, desain alat, atau tampilan UI yang masih kurang pas.
3. **Lengkapi yang masih kurang** (berkas administrasi/NIM di Drive & info kontak Lab KAN Surabaya).
4. Tulis komentar singkat di kartumu lalu geser ke **`Review`** sebelum **24 Desember 2026 pukul 17.00 WIB** (setelah dicek, kartu digeser ke **`Done`**).

---

## 2. Rincian Tugas Hari Ini (Sinkron 1-to-1 dengan Trello)

### A. **Syahril** — Latar Belakang (`Bab 1` & Sitasi Kesehatan/Lokal • ±20 menit)
- **Tujuan:** Pastikan beneran paham isi Bab 1 biar siap kalau ditanya Bu Arni, plus bantu koreksi kalau ada kalimat, data, atau sitasi yang masih kurang pas.
- [ ] Baca Bab 1 di `v3-inti.pdf` (hal. 1–3) biar paham alur masalahnya dari WHO → Kemenkes SKI 2023 → Surabaya/Sidoarjo.
- [ ] Cek 13 sitasi di Bab 1 udah cocok semua sama Daftar Pustaka (hal. 7–10) belum, sekalian cek kalau ada typo/kalimat kaku.
- [ ] Tulis di komentar kartu: rangkuman singkat Bab 1 pakai bahasamu sendiri + minimal 1 masukan (kalau udah oke tulis aja udah aman), terus geser ke **`Review`**.

### B. **Daffa** — Prototype (`Bab 3.2–3.3` Alat/App `MinyCek` & `Lampiran 5` • ±25 menit)
- **Tujuan:** Paham bentuk fisik 3 sensor + casing + `ESP32` + app `MinyCek`, kasih masukan jujur ini beneran sanggup dirakit & di-coding dalam 4 bulan nggak, sama cariin kontak lab uji minyak di Surabaya.
- [ ] Baca `Bab 3.2` & `Lampiran 5` (hal. 3–7: tabel 9 komponen termasuk Casing PETG & Batang `SS316` 6 lubang + pin `ESP32`) sama cek bentar `03-hardware-blueprint/panduan-wujud-3-sensor-dan-rakit-rpl.md` & video animasi 3D.
- [ ] Kasih masukan jujur di komentar: bagian alat 3-in-1 atau app `MinyCek` mana yang masih bikin bingung, keribetan, atau perlu disederhanain.
- [ ] Cari & tempel nomor kontak resmi **BSPJI Surabaya / PT Sucofindo Surabaya** di komentar (buat tanya harga 4 param abis Natal), terus geser ke **`Review`**.

### C. **Arthes** — RAB (`Bab 4` & `Lampiran 2` • ±20 menit)
- **Tujuan:** Paham struktur dana kita (**Belmawa Rp7,5 jt + PT Rp500 rb = Rp8 jt**), cek apakah ada harga komponen yang ketinggian/kemurahan atau barang yang kelewat masuk, plus pastiin nggak ada salah hitung.
- [ ] Buka `Tabel 5` (`v3-inti.pdf` hal. 7) & `Lampiran 2` (`lampiran-teknis-v3.pdf` hal. 1), pahami batas tiap pos (`60% / 15% / 30% / 15%`).
- [ ] Hitung ulang Belmawa (`Rp7,5 jt`) + PT (`Rp500 rb`) = `Rp8 jt` & cek persentasenya (`57% / 15% / 17,5% / 10,5%`; Lab KAN `Rp975 rb <= Rp1 jt`; operasional `86,88%`).
- [ ] Cek kewajaran harga & kelengkapan barang: ada alat/bahan yang kelupaan masuk atau harganya meleset jauh nggak?
- [ ] Tulis hasil cek hitung + masukan soal harga/barang di komentar (kalau udah aman tulis aja RAB aman), terus geser ke **`Review`**.

### D. **Nathan (Nathania)** — Dokumenter & UI/UX (`Lampiran 1, 3, 4` & Desain `MinyCek` • 2 Kartu, ±30 menit)
- **Kartu 1 — Berkas Administrasi & NIM di Drive:**
  - [ ] Cek Biodata 5 orang + Biodata Bu Arni (pastiin kolomnya **`NIP/NUPTK`**) di Drive — catat mana yang masih kosong.
  - [ ] Cek Surat Pernyataan Ketua: pastiin judulnya udah pakai judul baru 18 kata (`MINYCEK: ...`), tahun **2027**, & link `https://s.id/PanduanGenAI`.
  - [ ] Tulis list Nama Lengkap (PDDikti) + NIM ke-5 anggota & status kelengkapan berkas di komentar (buat `Lampiran 3`), terus geser ke **`Review`**.
- **Kartu 2 — Review Desain UI/UX `MinyCek` & Visual Proposal:**
  - [ ] Baca singkat konsep `MINYCEK` (`Bab 1.1` & `3.2`), terus lihat `Gambar 7` (Mockup 4 Layar `MinyCek`) & `Gambar L5.2` (Infografis komponen).
  - [ ] Tulis masukan desain di komentar (tata letak, warna, keterbacaan buat pedagang UMKM, atau grafik/visual yang masih bisa dipoles).
  - [ ] Sekalian lempar 1 ide singkat konsep visual untuk postingan medsos PKM kita nanti di komentar, terus geser ke **`Review`**.

### E. **Doni (Ketua)** — Arsitektur & Koordinasi (`Ongoing` & `Wajib Clear Hari Ini`)
- **Kartu 1 (`Ongoing`):** Upload draf v3 final ke OneDrive & invite 4 anak ke Trello.
- **Kartu 2:** Cek semua komentar masukan dari Syahril, Daffa, Arthes, & Nathan di kolom **`Review`**, pindahin yang aman ke **`Done`**, terus kirim draf v3 + info progres tim ke Bu Arni sebelum libur Natal.

---

## 3. Rencana Lanjutan — Kolom `Backlog (Pasca-Natal)`

1. **Cari link harga asli bahan-bahan RAB (Arthes):** Abis Natal cek harga asli barang-barang `Lampiran 2` di Tokopedia/Shopee Surabaya lalu kumpulin link-nya di Excel/Sheets.
2. **Tanya harga uji lab 4 param & mulai nyicil siapin alat (Daffa & Doni):** Kontak BSPJI Surabaya / Sucofindo buat pastiin tarif 4 param (`FFA`, `Peroksida`, `Air`, `%TPM`) aman di bawah Rp1 jt, cek bengkel bubut `SS316/PTFE`, dan nyicil konsep coding `ESP32` + app `MinyCek`.
3. **Main ke 2–3 warung penyetan sekitar kampus buat observasi singkat (Syahril):** Januari mampir ke 2–3 warung buat ngobrol santai kebiasaan ganti minyak + izin foto dikit buat bukti data lapangan Bab 1.
4. **Gabungin PDF final, bikin 3 desain konten medsos, & cek Turnitin <= 25% (Nathan & Tim):** Target beres akhir Februari sebelum seleksi internal 12 Maret (`Doni_TelkomUniversity_PKM-KC.pdf`, scan ttd basah + materai Rp10.000, 3 desain Ads, Turnitin Bagian Inti $\le 25\%$).
