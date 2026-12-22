# Master Blueprint Induk PKM-KC 2027: Pemetaan 100% RAB, 3D Hardware, Kalibrasi Lab KAN, Edge-ML, & Aplikasi `MinyCek`

**Skema:** PKM-KC 2027 — S1 Rekayasa Perangkat Lunak, Telkom University Surabaya  
**Nama Kerja Aplikasi:** **`MinyCek`** *(dapat diubah sewaktu-waktu sesuai kesepakatan akhir tim)*  
**Total Anggaran RAB Terpetakan:** **Rp8.500.000,00** *(Belmawa Rp7.500.000 + Perguruan Tinggi Rp1.000.000 — 100% sinkron dengan Lampiran 2 [draft-proposal-pkm-kc-2027-v2.md](file:///d:/Project/PKM-2027/03-proposal/draft-proposal-pkm-kc-2027-v2.md))*  
**Aset 3D & Visual Terkait:** [probe-pkm-kc-2027.blend](file:///d:/Project/PKM-2027/02-ideasi/assets/probe-pkm-kc-2027.blend) | Folder Render: `02-ideasi/assets/renders/`

---

## 1. Audit & Pemetaan 100% Item RAB (`Rp8.500.000`) ke 5 Domain Sistem

Tabel di bawah memetakan **seluruh 17 baris pengeluaran di Lampiran 2 RAB** agar setiap rupiah dan setiap komponen fisik jelas masuk ke domain mana, dipasang di bagian mana, dan apa fungsinya.

### Ringkasan Alokasi per 5 Domain

| Domain | Fokus Peran dalam Sistem | Total Dana RAB (Rp) | Persentase |
| :--- | :--- | :---: | :---: |
| **Domain 1 — Ujung Sensor Celup 3-in-1** | Fisik 3 sensor tahan panas (`25–80°C`, 0% PCB tercelup): Dielektrik Koaksial, Optik 5 mm, Suhu `DS18B20` + jasa bubut | 1.080.000 *(+ porsi sensor dari paket elektronik)* | — |
| **Domain 2 — Elektronika Gagang, Daya, & Casing** | Otak `ESP32`, `TLC555`, `OLED 0,96"`, 3 LED, buzzer, tombol, `18650`, `TP4056`, PCB, casing `PETG` + jasa cetak 3D/PCB | 3.140.000 | — |
| **Domain 3 — Workshop, Sampel Uji, & Kalibrasi Lab KAN** | Peralatan rakit (`multimeter`, `solder`), sampel minyak 30 L, botol kaca + alkohol 96%, uji resmi Lab KAN (5 sampel), transport | 3.380.000 | — |
| **Domain 4 — Pipeline Data, Edge-ML, & Aplikasi `MinyCek`** | Sewa *server/hosting/domain* (4 bulan) untuk sinkronisasi log & basis data direktori pengepul jelantah Surabaya | 250.000 | — |
| **Domain 5 — Administrasi & Luaran Wajib PKM-KC** | Kertas HVS 2 rim + ATK logbook uji + biaya *Ads* 3 unggahan wajib media sosial PKM | 650.000 | — |
| **TOTAL TERPETAKAN (VERIFIKASI 100% RAB)** | **17 Pos Lampiran 2 Proposal v2** | **8.500.000** | **100,00%** |

---

### Matriks Detail Setiap Item RAB → Lokasi Fisik & Cara Pakainya

#### A. Domain 1 — Ujung Sensor Celup 3-in-1 (`SS316` – `PTFE` – `Epoxy` – `DS18B20`)
*Tujuan: membaca 3 besaran fisis sekaligus dalam 1 kali celup ke minyak hangat (`25–80°C`) tanpa ada papan PCB yang menyentuh minyak.*

| Pos RAB | Komponen Fisik Konkret | Vol. RAB | Total RAB (Rp) | Dipasang di Mana & Fungsinya |
| :--- | :--- | :---: | :---: | :--- |
| Bahan #4 | **Pipa `SS316` (`OD 12/ID 10 mm`) + As `SS316` (`Ø 6 mm`)** | 6 set | *(dlm Rp660.000)* | **Sensor 1 (Dielektrik Koaksial):** Membentuk kapasitor silinder (celah minyak `2 mm`, 6 lubang sirkulasi `Ø 4 mm`). Pipa luar = `GND`, As inti = `Sinyal`. |
| Bahan #4 | **Batang `PTFE / Teflon` (`Ø 12 mm`)** | 6 set | *(dlm Rp660.000)* | **Insulator Anti-Korslet:** Dibubut jadi 2 ring (`OD 10/ID 6 × 5 mm`) tahan `260°C` menahan As `Ø 6 mm` tepat di tengah pipa + coakan `2 mm` jalur kabel belakang. |
| Bahan #4 | **Resin *Epoxy* Tahan Panas (`>120°C`, Araldite 2-komponen)** | 6 set | *(dlm Rp660.000)* | **Segel Kedap Minyak:** Mengecor 100% kaki kawat & solderan `LED 5 mm`, `Photodiode 5 mm`, dan ruang belakang `DS18B20` (*curing* 24 jam). |
| Bahan #4 | **Kabel Koaksial Mini `RG174`** | 6 set | *(dlm Rp660.000)* | **Kabel Anti-Noise Dielektrik:** Kawat inti dibaut `M3` ke puncak As `SS316`, serabut *shield* disolder ke dinding dalam pipa luar (`GND`), naik ke `IC TLC555`. |
| Bahan #2 | **Probe Suhu `DS18B20 Waterproof Stainless`** | 6 unit | *(dlm Rp810.000)* | **Sensor 3 (Suhu Digital):** Menonjol konsentris di ujung paling bawah melalui tutup `SS316` + O-Ring Viton. Kirim suhu (`±0,5°C`) via `OneWire GPIO 5` untuk ATC & *Thermal Guard*. |
| Bahan #2 | **`LED 5 mm Superbright` + `Photodiode 5 mm`** | 6 psg | *(dlm Rp810.000)* | **Sensor 2 (Optik Transmisi `5 mm`):** Saling berhadapan melintasi celah minyak `5 mm` di jendela bawah pipa untuk ukur kekeruhan (Hukum Beer–Lambert). |
| Lain-lain #1 | **Jasa Bengkel Bubut Presisi `SS316` & `PTFE`** | 6 set | 420.000 | Membubut 4 part mekanik sesuai [10_gambar_kerja_bengkel_bubut_ss316_ptfe.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/10_gambar_kerja_bengkel_bubut_ss316_ptfe.png) di bengkel bubut lokal Surabaya (area Ngagel/Rungkut/Wonokromo). |

#### B. Domain 2 — Elektronika Gagang, Pengkondisi Sinyal, Daya, & Casing `PETG`
*Tujuan: mengonversi sinyal 3 sensor, menjalankan inferensi Edge-ML luring di `ESP32`, menampilkan status instan di gagang, dan mengirim log via BLE/Wi-Fi.*

| Pos RAB | Komponen Fisik Konkret | Vol. RAB | Total RAB (Rp) | Dipasang di Mana & Fungsinya |
| :--- | :--- | :---: | :---: | :--- |
| Bahan #1 | **Modul `ESP32 DevKit V1 (30-Pin)` + Soket Pin & *Jumper/Header*** | 6 unit | 720.000 | **Otak Utama (Tengah Gagang):** Membaca `PCNT`, `ADC1`, `OneWire`; menjalankan *Edge-ML C++* luring; simpan 200 log ke `NVS`; kirim data via `BLE GATT / Wi-Fi`. |
| Bahan #2 | **`IC TLC555 DIP-8` + Soket 8-Pin + Resistor/Kapasitor Presisi 1%** | 6 set | *(dlm Rp810.000)* | **Pengkondisi Sinyal (Perfboard):** `TLC555` + `R 1%` ubah kapasitansi minyak (`pF`) → frekuensi (`Hz`) ke `GPIO 4`; `R 4,7 kΩ` *pull-up* `DS18B20`; `R 10 kΩ` pembagi `Photodiode`; `R 220 Ω` pembatas arus LED. |
| Bahan #2 | **`OLED 0,96" I2C (SSD1306)` + 3 LED Status (H/K/M) + *Buzzer* Aktif** | 6 set | *(dlm Rp810.000)* | **Antarmuka Lokal (Muka Depan Gagang):** Tampilkan `%TPM`, suhu, & status (`LAYAK/WASPADA/JELANTAH/AIR`) `<10 detik` langsung di gagang tanpa wajib buka HP. |
| Bahan #3 | **Baterai `Li-Ion 18650` + Holder + `TP4056 USB-C` + Sakelar & Tombol Ukur** | 6 set | 390.000 | **Catu Daya Portabel (Rongga Bawah Gagang):** Daya baterai isi ulang via *charger* HP `USB-C`, sakelar ON/OFF samping, & 1 tombol tekan ukur (`GPIO 23`). |
| Bahan #5 | **Filamen Cetak 3D `PETG` Tahan Hangat** | 3 rol | 540.000 | **Casing Gagang 2-Shell:** Bahan cetak gagang ergonomis putih + grip *charcoal* + penutup probe (tahan hangat `~80°C`, lebih kuat dari PLA). |
| Bahan #6 | **PCB Tembaga/*Perfboard*, Timah Bebas Timbal, *Heatshrink*, Mur-Baut `M3`** | 3 set | 300.000 | **Papan Rakit & Pengunci:** Menyatukan `TLC555` + resistor tanpa kabel *jumper* longgar; 4 baut `M3` mengunci 2 belahan casing `PETG`. |
| Lain-lain #2 | **Jasa Cetak 3D Casing `PETG` & Fabrikasi PCB Lokal** | 4 batch | 380.000 | Cetak casing 2 belahan `.STL` & PCB lokal di vendor Surabaya. |

#### C. Domain 3 — Workshop Perakitan, Sampel Uji, & Kalibrasi Lab Terakreditasi KAN
*Tujuan: menjamin perakitan anti-korslet dan menghasilkan data latih **ground truth** resmi dari laboratorium pangan terakreditasi KAN.*

| Pos RAB | Item Konkret | Vol. RAB | Total RAB (Rp) | Kegunaan & Tahap Eksekusi |
| :--- | :--- | :---: | :---: | :--- |
| Bahan #7 | **Sampel Minyak Goreng Uji (SNI, Curah, Bumbu UMKM)** | 30 liter | 600.000 | Pembuatan 5 sampel kunci (`S1–S5`), kurva pencampuran proporsional (*blending curve*), uji kasus tepi bumbu gelap & kontaminasi air 1–3%. |
| Bahan #8 | **Botol Sampel Kaca Kedap & Alkohol Teknis 96%** | 5 set | 250.000 | Aturan **Botol Kembar** (Botol A dicelup prototipe, Botol B dikirim ke Lab KAN di hari sama) + alkohol 96% pembersih ujung probe antar-sampel. |
| Bahan #9 | **Peralatan Bantu Perakitan (Solder, Multimeter Digital, Tang/Pinset)** | 3 buah | 480.000 | Solder rangkaian `TLC555`/kabel sensor & **tes wajib multimeter mode Ohm (`OL`)** sebelum dicolok ke `ESP32`. |
| Sewa #1 | **Uji Laboratorium Terakreditasi KAN (SNI 7709:2019)** | 5 sampel | 1.000.000 | **Sumber Data Kalibrasi *Edge-ML*:** Uji resmi `FFA`, Bilangan Peroksida, & Kadar Air untuk `S1–S5` di BB Labkesmas / BSPJI / Sucofindo Surabaya (pagu maks. Rp1 juta). |
| Transport #1–2 | **Transportasi Lokal UMKM, Lab KAN, & Bengkel Bubut/3D Print** | 22 trip | 1.050.000 | Observasi & uji coba 5–10 UMKM Surabaya (10 trip) + antar/jemput sampel Lab KAN & bengkel bubut/3D print (12 trip). |

#### D. Domain 4 & Domain 5 — Software Cloud, Administrasi, & Publikasi Wajib PKM-KC

| Domain | Pos RAB | Item Konkret | Vol. RAB | Total RAB (Rp) | Kegunaan |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Domain 4** | Sewa #2 | **Sewa *Server / Hosting / Domain* Aplikasi `MinyCek`** | 4 bulan | 250.000 | Hosting PWA `MinyCek`, *backup* riwayat uji UMKM (opsional saat daring), & pembaruan direktori titik setor jelantah Surabaya. |
| **Domain 5** | Bahan #10 | **Kertas HVS A4 (2 Rim) & ATK Logbook Uji** | 2 paket | 200.000 | Lembar kuesioner UEQ-S UMKM, label anti-minyak botol sampel `S1–S5`, dan buku *logbook* laboratorium. |
| **Domain 5** | Lain-lain #3 | **Biaya *Ads* Iklan Berbayar Media Sosial PKM** | 3 kali | 450.000 | Memenuhi luaran wajib 3 unggahan ber-*Ads* media sosial PKM-KC (batas maks. Rp500.000). |

> **Verifikasi Aritmetika RAB:** `720.000 + 810.000 + 390.000 + 660.000 + 540.000 + 300.000 + 600.000 + 250.000 + 480.000 + 200.000` *(Belanja Bahan = Rp4.950.000)* + `1.000.000 + 250.000` *(Sewa = Rp1.250.000)* + `450.000 + 600.000` *(Transport = Rp1.050.000)* + `420.000 + 380.000 + 450.000` *(Lain-lain = Rp1.250.000)* = **Rp8.500.000,00 (100% cocok)**.

---

## 2. Alur Lengkap Data: Dari Celup Minyak → Kalibrasi Lab KAN → Edge-ML → Penyimpanan → Aplikasi `MinyCek`

### Tahap A — Kalibrasi Ilmiah *Offline* (Sebelum Alat Dipakai Pedagang)
Model *Edge Machine Learning* **TIDAK ditebak sendiri**, melainkan **dikalibrasi resmi menggunakan data hasil uji kimia Laboratorium Terakreditasi KAN (`SNI 7709:2019`)**:
1. **Pengambilan 5 Sampel Kunci (`S1–S5`):** Minyak baru (`S1`), pakai ringan `2×` (`S2`), transisi `4–5×` (`S3`), **bumbu gelap sehat `2×`** (`S4`), dan jelantah pekat `>8×` (`S5`).
2. **Aturan Botol Kembar:** Setiap sampel dibagi dua — **Botol A** diukur oleh prototipe (`Hz`, `ADC`, `°C`), **Botol B** diuji kimia di **Lab KAN (BB Labkesmas / BSPJI Surabaya)** untuk memperoleh sertifikat LHU resmi (`FFA %`, `Bilangan Peroksida`, `Kadar Air %`).
3. **Ekspansi Dataset (>150 Titik Valid):** Sampel tersertifikasi `S1` & `S5` dicampur proporsional (`100:0`, `75:25`, `50:50`, `25:75`, `0:100`) × 5 suhu (`35–75°C`) × 5 pengulangan + sampel kontrol kontaminasi air `1–3%`.
4. **Pelatihan & Ekspor C++ (`scikit-learn` → `ESP32`):**
   - Fitur rekayasa: frekuensi terkompensasi suhu $\Delta f_{\text{comp}}(T_{\text{oil}})$, atenuasi optik $A_{\text{opt}}$, suhu $T_{\text{oil}}$, dan rasio silang $R_{\text{cross}} = \Delta f_{\text{comp}} / (A_{\text{opt}} + \epsilon)$.
   - **Model 1:** Regresi Polinomial → estimasi indeks degradasi **`%TPM`** (terkorelasikan ke ambang SNI 7709:2019).
   - **Model 2:** *Decision Tree Classifier* (`max_depth ≤ 5`) → 4 kelas tegas: **`0: LAYAK`**, **`1: WASPADA`**, **`2: JELANTAH`**, **`3: ANOMALI AIR`**.
   - Model diekspor menjadi fungsi C++ statis (*zero dynamic allocation*) di *firmware* `ESP32`.

### Tahap B — Eksekusi Saat Pedagang Mencelupkan Alat (`< 10 Detik`, 100% Luring)
1. **Akuisisi:** Tombol ukur (`GPIO 23`) ditekan → `ESP32` mengambil 20 pembacaan serentak dari `GPIO 4 (PCNT Hz)`, `GPIO 34 (ADC1 Optik)`, dan `GPIO 5 (OneWire DS18B20)` lalu menerapkan *trimmed moving average*.
2. ***Thermal Guard*:** Jika suhu $< 25^\circ\text{C}$ atau $> 80^\circ\text{C}$, inferensi dibatalkan, *buzzer* berbunyi panjang, dan OLED menampilkan peringatan suhu aman.
3. **Inferensi *Edge-ML*:** Model C++ terkalibrasi Lab KAN menghitung `%TPM` dan kelas status secara luring di SRAM `ESP32`.
4. **Output Instan di Gagang:** Layar `OLED 0,96"` menampilkan angka (mis. `TPM 18.4% | 58°C | LAYAK` atau `TPM 28.6% | 62°C | JELANTAH`), LED status menyala sesuai kelas, dan *buzzer* berbunyi pendek 1×.

### Tahap C — Penyimpanan Lokal & Pengiriman ke Aplikasi `MinyCek`
- **Di Dalam `ESP32` (*Offline-First*):** Hasil uji langsung disimpan ke memori non-volatil **`NVS / SPIFFS` (*Ring Buffer* 200 rekaman)** agar data tidak pernah hilang meskipun ponsel pedagang sedang mati atau tidak ada sinyal internet.
- **Format Paket JSON Ringkas (dikirim lewat `BLE GATT` utama atau *fallback* `Wi-Fi SoftAP HTTP`):**
  ```json
  {
    "id": 42,
    "ts_rel": 14820,
    "tpm": 28.6,
    "cls": "JELANTAH",
    "temp": 62.1,
    "opt": 0.74
  }
  ```
- **Di Dalam Aplikasi `MinyCek` (PWA / Mobile Android):**
  - Data diterima lewat **Web Bluetooth / BLE Client** → disimpan lokal ke **`IndexedDB` / SQLite** (tetap bisa dibuka tanpa internet) dan disinkronkan ke *cloud hosting* saat ponsel terhubung internet.

---

## 3. Desain Fitur Aplikasi Pendamping UMKM **`MinyCek`** & Direktori Jual Jelantah Surabaya

> **Batasan Jujur Sistem (Penting untuk Review PKM-KC):**  
> Prototipe celup 3-in-1 **mengukur kelayakan/mutu minyak (`%TPM`, suhu, status)** — **BUKAN mengukur volume liter** minyak jelantah yang dimiliki pedagang. Oleh karena itu, fitur penyaluran jelantah di **`MinyCek`** berfungsi sebagai **sistem peringatan & direktori rekomendasi tempat jual jelantah** ketika status **JELANTAH** terdeteksi (jika pedagang ingin mengetahui estimasi rupiah, tersedia kalkulator **input manual opsional** jumlah liter/botol yang mereka tampung sendiri).

### 4 Modul Inti Aplikasi `MinyCek`
1. **Dasbor Cek & Status Real-Time (BLE):** Menerima data otomatis dari tongkat probe dan menerjemahkannya ke bahasa non-teknis bagi pedagang (mis. *"Warna gelap karena bumbu, tapi polaritas masih aman — TETAP LAYAK dipakai"* atau *"Kadar kerusakan tinggi — segera ganti & jangan dibuang ke selokan"*).
2. **Riwayat Pengetesan & Grafik Tren Harian:** Melacak histori seluruh pengujian per wajan/hari agar pedagang bisa melihat pola penurunan mutu minyaknya sendiri.
3. **Saran & Direktori Tempat Jual Jelantah Surabaya** *(muncul otomatis saat status **JELANTAH** terdeteksi)*:
   - **Bank Sampah Induk Surabaya (BSIS)** — Jl. Ngagel Timur No. 26, Surabaya *(setor langsung / tabungan minyak jelantah warga & UMKM)*.
   - **UCollect (Pertamina Patra Niaga × Noovoleum)** — titik *UCollect Box* otomatis di SPBU Pertamina & mitra publik Surabaya *(estimasi tukar saldo e-wallet **Rp4.000–Rp6.000/liter**)*.
   - **TUKR (PT Medan Bioenergy Nusantara)** — layanan jemput (*pick-up*) area Surabaya & gudang Pergudangan Meiko Abadi VI Blok A-02, Driyorejo Gresik *(cocok untuk kumpulan jelantah UMKM kuliner)*.
   - Dilengkapi tombol **Arah Google Maps / Kontak Penjemputan** + **Kalkulator Estimasi Rupiah *(Input Manual Liter Opsional)***.
4. **Edukasi Keamanan Pangan & SOP Penampungan:** Panduan praktis menyaring remahan, mendinginkan minyak sebelum dimasukkan ke botol plastik tertutup, serta penjelasan singkat mengapa jelantah dijernihkan tetap tidak aman digoreng ulang.

---

## 4. Indeks Seluruh Aset 3D, Poster Blueprint, & Video Demo

| Aset | Jenis | Isi Utama |
| :--- | :---: | :--- |
| [01_hero_produk_utuh_L5_1.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/01_hero_produk_utuh_L5_1.png) | PNG Full HD | Wujud luar tongkat celup 3-in-1 utuh (Gambar L5.1) |
| [02_closeup_oled_ui.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/02_closeup_oled_ui.png) | PNG Full HD | Close-up layar OLED `18.4% | LAYAK`, 3 LED, & tombol |
| [03_exploded_internal_handle.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/03_exploded_internal_handle.png) | PNG Full HD | Exploded gagang internal (2-shell PETG, ESP32, TLC555, 18650, TP4056) |
| [04_cutaway_ujung_sensor_3in1_L5_2.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/04_cutaway_ujung_sensor_3in1_L5_2.png) | PNG Full HD | Irisan 180° ujung sensor 3-in-1 (Gambar L5.2) |
| [05_blueprint_breakdown_ujung_3in1.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/05_blueprint_breakdown_ujung_3in1.png) | PNG Full HD | Blueprint 3D breakdown ujung 3-in-1 + jalur kabel internal |
| [06_blueprint_wiring_esp32_3d.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/06_blueprint_wiring_esp32_3d.png) | PNG Full HD | Blueprint 3D wiring & pemetaan lengkap pin `ESP32` |
| [07_detail_sensor1_dielektrik_koaksial.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/07_detail_sensor1_dielektrik_koaksial.png) | PNG Full HD | Macro Deep-Dive Sensor 1: Dielektrik Koaksial (`%TPM` & Air) |
| [08_detail_sensor2_optik_transmisi_5mm.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/08_detail_sensor2_optik_transmisi_5mm.png) | PNG Full HD | Macro Deep-Dive Sensor 2: Optik Transmisi `5 mm` + Epoxy |
| [09_detail_sensor3_suhu_ds18b20_dan_rakit.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/09_detail_sensor3_suhu_ds18b20_dan_rakit.png) | PNG Full HD | Macro Deep-Dive Sensor 3: `DS18B20` & Urutan Rakit 7 Part |
| [10_gambar_kerja_bengkel_bubut_ss316_ptfe.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/10_gambar_kerja_bengkel_bubut_ss316_ptfe.png) | PNG Full HD | Gambar kerja ukuran milimeter untuk tukang bubut Surabaya |
| [11_knolling_semua_komponen_rab_per_domain.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/11_knolling_semua_komponen_rab_per_domain.png) | PNG Full HD | **Knolling 3D seluruh 24+ komponen fisik RAB per Domain** |
| [12_mockup_aplikasi_minycek_umkm.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/12_mockup_aplikasi_minycek_umkm.png) | PNG Full HD | **Mockup 4 layar Aplikasi `MinyCek` & Saran Jual Jelantah Surabaya** |
| [13_master_blueprint_full_utuh_end_to_end.png](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/13_master_blueprint_full_utuh_end_to_end.png) | PNG QHD (`2560×1440`) | **Poster Master Blueprint Full Utuh 1 Lembar (RAB → 3D → Lab KAN → Edge-ML → `MinyCek`)** |
| [video_master_blueprint_end_to_end_pkm_kc.mp4](file:///d:/Project/PKM-2027/02-ideasi/assets/renders/video_master_blueprint_end_to_end_pkm_kc.mp4) | MP4 28 dtk | **Video Demo End-to-End 5 Babak** (Knolling → Rakit → Celup Minyak → Edge-ML/BLE → `MinyCek`) |

