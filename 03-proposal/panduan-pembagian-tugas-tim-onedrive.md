# Panduan Pembagian Tugas Pembuatan Proposal PKM-KC 2027 (Tim 5 Orang — Siap OneDrive)

**Skema & Tema:** PKM-KC 2027 — **Tema 2: Kesehatan dan Gizi Masyarakat**  
**Judul Usulan (19 kata):**
> **PROTOTIPE ALAT UJI KELAYAKAN MINYAK GORENG BERBASIS FUSI MULTISENSOR DAN EDGE MACHINE LEARNING TERINTEGRASI APLIKASI UNTUK KEAMANAN PANGAN UMKM**

**Komposisi & Pembagian Peran Tim (5 Mahasiswa S1 RPL — Telkom University Surabaya):**
1. **Doni** *(Ketua Tim)* → **PIC Arsitektur**
2. **Syahril** → **PIC Latar Belakang**
3. **Daffa** *(Mobile Dev)* → **PIC Prototype**
4. **Arthes** → **PIC RAB**
5. **Nathan (Nathania)** *(UI/UX & Illustrator)* → **PIC Dokumenter & Integrator Visual**

*(Pengingat Administrasi Panduan PKM-KC Hal. 7 Poin 6: Pastikan ke-5 mahasiswa aktif mencakup **minimal 2 angkatan berbeda**.)*

---

## 1. Pemetaan Peran Tim → Sistematika Penulisan Resmi PKM-KC

Sesuai arahan Bu Arni agar pembagian tugas mengikuti **sistematika penulisan proposal**, berikut tanggung jawab resmi tiap anggota:

| Nama | Peran Tim | Kepemilikan Sistematika Proposal Resmi | Output Wajib untuk OneDrive |
| :--- | :--- | :--- | :--- |
| **Syahril** | **Latar Belakang** | **Bab 1 (1.1 Latar Belakang s.d. 1.5 Luaran)** & **Daftar Pustaka (Bagian Kesehatan/Lokal)** | Bab 1 bebas salah ketik, seluruh angka/tahun/sitasi (WHO, Kemenkes, Qin, Jia, Surabaya/Sidoarjo) klop 100% dengan Daftar Pustaka + catatan singkat survei 2–3 pedagang sekitar kampus. |
| **Doni** *(Ketua)* | **Arsitektur** | **Bab 2 (Tinjauan Pustaka & State of the Art)**, **Bab 3 (3.2 Edge-ML & 3.3 Protokol Uji Statistika)**, & **Final Quality Gate** | Konsistensi teori, tabel *State of the Art*, arsitektur *Edge-ML*, protokol uji statistika (Shapiro–Wilk, Pearson/Spearman, ANOVA), serta review akhir sebelum bimbingan. |
| **Daffa** | **Prototype** | **Bab 3 (3.2 Hardware 3-in-1, BLE/Wi-Fi, Aplikasi `MinyCek`, & 3.3 Kalibrasi Lab KAN)** & **Lampiran 5 (Gambaran Teknologi)** | Spesifikasi ujung celup `SS316`–`PTFE`–Epoksi, pin `ESP32`, alur integrasi BLE GATT ke aplikasi `MinyCek`, & konfirmasi tarif uji SNI 7709:2019 ke BSPJI Surabaya / Sucofindo. |
| **Arthes** | **RAB** | **Bab 4 (4.1 Anggaran Biaya & 4.2 Jadwal Kegiatan)** & **Lampiran 2 (Justifikasi RAB Rinci)** | Verifikasi harga pasar aktual (Tokopedia/Shopee Surabaya & bengkel lokal), cek ulang semua perkalian/penjumlahan (`Total = Rp8.500.000`, 0 salah hitung, 0 item terlarang), & simpan bukti link belanja. |
| **Nathan (Nathania)** | **Dokumenter** | **Format Dokumen, Penggabungan OneDrive, Lampiran Administrasi (1, 3, 4, 6), Audit Visual/UI `MinyCek`, Medsos ber-Ads, & Turnitin** | 1 berkas PDF final `Doni_TelkomUniversity_PKM-KC.pdf` (gabungan `v3-inti` + `lampiran-teknis` + Biodata 5 orang + Biodata Bu Arni `NIP/NUPTK` + Surat Pernyataan bermeterai Rp10.000 + Turnitin $\le 25\%$) + draf visual 3 konten medsos ber-Ads. |

---

## 2. Instruksi Aksi Konkret di OneDrive (Siap Copy-Paste ke Grup Tim)

Setelah **Doni** mengunggah 2 berkas terbaru ke OneDrive:
1. `draft-proposal-pkm-kc-2027-v3-inti.docx` *(Bagian Inti pas 10 halaman: Daftar Isi + Bab 1–4 + Daftar Pustaka)*
2. `lampiran-teknis-v3.docx` *(Lampiran 2 RAB Rinci, Lampiran 3 Susunan Tim 5 Orang, & Lampiran 5 Gambaran Teknologi)*

Masing-masing anggota langsung mengerjakan checklist bagiannya:

### A. Tugas **Syahril** — PIC Latar Belakang (Bab 1 & Daftar Pustaka Kesehatan/Lokal)
- [ ] Baca ulang **Bab 1 (1.1–1.5)** dan pastikan piramida data (**WHO 2022 → SKI Kemenkes 2023 → Forest Plot Penyakit PubMed → Kasus Surabaya & Sidoarjo → Solusi**) mengalir tajam tanpa salah ketik.
- [ ] Cocokkan setiap sitasi di Bab 1 (`WHO 2022/2025`, `Kemenkes 2024`, `Qin 2021`, `Jia 2018`, `Ng 2014`, `Ganesan 2019/2020`, `Fanani 2018`, `Hikmah 2024`, `Ayudia 2025`, `Hutajulu 2020`, `Sudaryadi 2022`, `Testo 2024`, `Dendi 2024`) dengan **Daftar Pustaka** — pastikan semua penulis lengkap tanpa `et al.`/`dkk`.
- [ ] **Tugas Lapangan Ringan (Januari):** Minta izin foto + tanya singkat 2–3 pedagang penyetan/gorengan sekitar kampus sebagai bukti observasi primer tambahan.

### B. Tugas **Doni (Ketua)** — PIC Arsitektur (Bab 2, Bab 3 Edge-ML/Uji Statistika, & Quality Gate)
- [ ] Kunci akurasi **Bab 2** (Tabel Parameter Mutu, Grafik Dielektrik & $R^2$, dan Tabel *State of the Art* 7 baris).
- [ ] Pastikan alur **Edge-ML** (`trimmed moving average`, *thermal guard* $25\text{–}80^\circ\text{C}$, rasio $R_{\text{cross}}$, Regresi Polinomial + *Decision Tree* C++ statis) serta **Protokol Uji Statistika** (Shapiro–Wilk, Pearson $r$/Spearman $\rho$, One-Way ANOVA/Kruskal–Wallis $\alpha = 0{,}05$, *Confusion Matrix*) di **Bab 3** siap dieksekusi di Python (`scipy.stats` & `scikit-learn`).
- [ ] Lakukan review akhir atas revisi Syahril, Daffa, dan Arthes sebelum diserahkan ke Nathan untuk penggabungan PDF final.

### C. Tugas **Daffa** — PIC Prototype (Hardware 3-in-1, Firmware/BLE `MinyCek`, Lab KAN, & Lampiran 5)
- [ ] Review **Bab 3.2** dan **Lampiran 5**: pastikan dimensi ujung celup `SS316`–`PTFE`–epoksi, pemetaan pin `ESP32` (`GPIO 4, 5, 25, 34, 21/22`), komunikasi BLE GATT JSON (`{id, tpm, cls, temp, opt}`), dan 4 modul aplikasi **`MinyCek`** realistis dikerjakan dalam 4 bulan.
- [ ] Konfirmasi tarif resmi uji **SNI 7709:2019** (FFA, Bilangan Peroksida, Kadar Air) ke **BSPJI Surabaya / PT Sucofindo Surabaya** agar pos `5 sampel × Rp200.000 = Rp1.000.000` tervalidasi.
- [ ] Cek target uji di **Tabel 4** (terutama sinkronisasi BLE $\ge 95\%$, latensi $< 3$ detik, dan tahanan celup `OL`).

### D. Tugas **Arthes** — PIC RAB (Bab 4 & Lampiran 2 Justifikasi RAB)
- [ ] Buka **Lampiran 2** di `lampiran-teknis-v3.docx`, lalu cek harga pasar aktual tiap baris di Tokopedia/Shopee Surabaya & jasa bengkel/3D print; simpan link buktinya di sheet Excel terpisah.
- [ ] Verifikasi ulang **100% perkalian & penjumlahan**:
  - Total = **Rp8.500.000** (Belmawa Rp7.500.000 + PT Rp1.000.000)
  - Bahan **58,24%** ($\le 60\%$), Sewa **14,71%** ($\le 15\%$, Uji Lab KAN pas Rp1.000.000), Transportasi **12,35%** ($\le 30\%$), Lain-lain **14,71%** ($\le 15\%$, termasuk Ads Rp450.000)
  - **0 item $> \text{Rp1.000.000}$** dan **Rp0 konsumsi, honor, atau kuota pribadi tim**.
- [ ] Sinkronkan angka akhir antara **Tabel 5 (Bab 4.1)** dan **Lampiran 2** serta bantu pencatatan dataset kalibrasi saat tahap uji nanti.

### E. Tugas **Nathan (Nathania)** — PIC Dokumenter, Audit Visual/UI, Penggabungan OneDrive, & Turnitin
- [ ] Gabungkan berkas di OneDrive menjadi **1 file utuh** sesuai urutan resmi Panduan PKM-KC 2026:
  1. `draft-proposal-pkm-kc-2027-v3-inti.docx` *(Daftar Isi s.d. Daftar Pustaka — **WAJIB $\le 10$ halaman inti!**)*
  2. **Lampiran 1** *(Biodata 5 mahasiswa + Biodata Bu Arni berkolom **`NIP/NUPTK`** dari file administrasi Drive — scan 1 halaman penuh tanda tangan basah asli!)*
  3. **Lampiran 2** *(Justifikasi RAB dari `lampiran-teknis-v3.docx`)*
  4. **Lampiran 3** *(Susunan Tim 5 orang — lengkapi Nama Lengkap PDDikti & NIM)*
  5. **Lampiran 4** *(Surat Pernyataan Ketua — cek judul 19 kata terbaru, tahun **2027**, tautan **`https://s.id/PanduanGenAI`**, materai Rp10.000, scan 1 halaman penuh)*
  6. **Lampiran 5** *(Gambaran Teknologi dari `lampiran-teknis-v3.docx`)*
  7. **Lampiran 6** *(Hasil Uji Similaritas Turnitin/iThenticate khusus Bagian Inti **$\le 25\%$**)*
- [ ] Audit ketajaman seluruh grafik (Gambar 1–7) dan mockup **`MinyCek`** saat diekspor PDF A4, cek format wajib (TNR 12 pt, spasi 1,15, margin `4-3-3-3`, tanpa sampul/abstrak/pengesahan, penamaan `Doni_TelkomUniversity_PKM-KC.pdf`), dan siapkan desain visual 3 unggahan wajib media sosial ber-Ads.
