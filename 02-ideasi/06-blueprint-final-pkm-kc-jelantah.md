# Blueprint Final PKM-KC 2027: Prototipe Probe Cerdas 3-in-1 Deteksi Kelayakan Minyak Goreng UMKM

**Dokumen Acuan:** [PKM-KC-2026_fix.pdf](file:///d:/Project/PKM-2027/01-context/PKM-KC-2026_fix.pdf) | [GEMINI.md](file:///d:/Project/PKM-2027/GEMINI.md) | **Draf Proposal v1:** [draft-proposal-pkm-kc-2027-v1.md](file:///d:/Project/PKM-2027/03-proposal/draft-proposal-pkm-kc-2027-v1.md)  
**Status Keputusan:** **FINAL PKM-KC — Opsi 2 Dipilih Tim (Tema 2: Kesehatan dan Gizi Masyarakat)** — Tanpa Corong *Pre-Filter*; Fokus **1 Tongkat Celup 3-in-1 (mirip *Testo 270*)** + **Edge-ML Offline (`ESP32`)** + **1 Aplikasi Pendamping Ringan**  
**Komposisi Tim:** Full Mahasiswa S1 Rekayasa Perangkat Lunak (Telkom University Surabaya)  
**Target Terdekat:** Draf Proposal Review Minggu Depan (Pertengahan Desember 2026) → Seleksi Internal Kampus (**12 Maret 2027**)

---

## 1. Ringkasan Keputusan Final, Masalah-Urgensi, & Draf Judul Baku PKM-KC

### A. Keputusan Ruang Lingkup yang Dikunci
1. **Skema:** **PKM-KC (Karsa Cipta)** — luaran utama berupa **prototipe fungsional yang siap diuji coba** (*bukan* produk massal skala 1:1 seperti PKM-KI), dengan bobot penilaian terbesar di **Kontribusi Solusi & IPTEK (25%)**, **Kreativitas Gagasan (20%)**, dan **Kemutakhiran IPTEK (20%)**.
2. **Wujud Fisik:** **1 Unit Tongkat Probe Celup 3-in-1** tanpa corong terpisah. Dalam **1 kali celup** (`25°C–80°C`), alat membaca **3 sinyal sekaligus**:
   - **Dielektrik** (pipa koaksial *Stainless Steel 316* + *spacer* PTFE → IC `TLC555`)
   - **Optik Cahaya / Kekeruhan** (LED 5mm + *Photodiode* 5mm berhadapan dicor *epoxy* tahan panas)
   - **Suhu** (`DS18B20` tahan air)
3. **Panggung Keunggulan Anak S1 RPL:** Mengolah ketiga sinyal secara **offline di dalam chip `ESP32`** (*Edge Machine Learning*) menjadi estimasi **`%TPM`** (*Total Polar Materials*), prediksi kategori **`FFA`** (*Free Fatty Acid* / Asam Lemak Bebas), dan deteksi anomali (minyak berbumbu gelap yang masih layak vs jelantah rusak vs oplosan air), lalu menyinkronkan log ke **1 Aplikasi Pendamping** (*Mobile/PWA*) untuk menghubungkan penyaluran jelantah ke pengepul biodiesel.

### B. Ringkasan Problem, Urgensi, & Dampak (Siap Masuk Bab 1 Proposal)
- **Masalah Faktual:** Pedagang gorengan UMKM memakai minyak goreng berulang kali melampaui batas aman pangan (`%TPM ≥ 24%` / FFA `> 0,3%` sesuai SNI 7709:2019), sementara minyak jelantah yang sudah rusak sering dibuang sembarangan ke saluran air atau dijernihkan secara visual (adsorben/pemucatan) dan dipakai ulang—padahal pemucatan warna **tidak menghilangkan senyawa polar dan polimer karsinogenik**.
- **Kesenjangan Alat Eksisting:** Alat ukur industri standar seperti **`Testo 270`** berharga **Rp16–19 juta** (tidak terjangkau oleh UMKM maupun pengepul skala mikro). Sebaliknya, prototipe murah berbasis sensor warna/optik saja gagal saat menguji minyak berbumbu gelap (mis. minyak goreng ayam bumbu atau rempah yang masih baru tapi berwarna keruh).
- **Solusi & Dampak Terukur PKM-KC:** Prototipe probe 3-in-1 dengan estimasi BoM **±Rp410.000/unit** (hemat >97% dibanding *Testo 270*), menggabungkan sensor dielektrik–optik–suhu dan *Edge-ML* terkalibrasi laboratorium terakreditasi **KAN (SNI ISO/IEC 17025)** agar pedagang maupun pengepul biodiesel memiliki alat skrining cepat (`< 10 detik`), objektif, dan terintegrasi pencatatan jelantah ke pengepul resmi (seperti **TUKR Surabaya** atau **Bank Sampah Induk Surabaya**).

### C. Perbedaan & Kebaruan Produk (*State of the Art*)

| Pembanding | `Testo 270` (Standar Industri) | Prototipe PKM/Arduino Warna Biasa | **Prototipe PKM-KC Kita (3-in-1 + Edge-ML)** |
| :--- | :--- | :--- | :--- |
| **Metode Sensor** | Kapasitif dielektrik + suhu | Hanya optik warna (`TCS3200`/`TCS34725`) atau pH | **Fusi 3-in-1 (Dielektrik Koaksial + Optik Transmisi + Suhu)** |
| **Kelemahan Utama** | Harga **Rp16–19 juta**; tanpa konektivitas aplikasi & pelacakan jelantah | Salah deteksi pada **minyak berbumbu gelap**; banyak berhenti di kabel *jumper* | Terkalibrasi terhadap minyak berbumbu gelap & deteksi kontaminasi air lewat **Edge-ML** |
| **Korelasi Kelayakan** | Langsung `%TPM` | Subjektif warna/RGB | Estimasi **`%TPM` + Prediksi Kategori `FFA`** berbasis uji lab **KAN (SNI 7709:2019)** |
| **Integrasi Hilir** | Tidak ada (stand-alone) | Tidak ada | **Aplikasi Pendamping (BLE/Wi-Fi)** untuk log & penjadwalan setor jelantah ke pengepul biodiesel |
| **Biaya Produksi** | Rp16.000.000 – Rp19.000.000 | ±Rp150.000 – Rp250.000 (belum tahan panas) | **±Rp410.000/unit** (ujung *Stainless Steel 316* + PTFE + *Epoxy >120°C*) |

### D. Judul Final Terpilih & Alternatif Baku PKM-KC (Sesuai Voting Tim Opsi 2)
*Aturan wajib: ≤ 20 kata, HURUF KAPITAL, Bahasa Indonesia baku, tanpa singkatan/akronim tidak baku, menonjolkan kegiatan & hasil utama.*

1. **Judul Terpilih *(Voting Tim Opsi 2 — Tema 2: Kesehatan & Gizi Masyarakat, 18 kata)*:**  
   `PROTOTIPE ALAT UJI KELAYAKAN MINYAK GORENG BERBASIS FUSI MULTISENSOR DAN PEMBELAJARAN MESIN TEPI UNTUK KEAMANAN PANGAN USAHA MIKRO`
2. **Alternatif Tema 2 (18 kata):**  
   `RANCANG BANGUN PROTOTIPE UJI KELAYAKAN MINYAK GORENG BERBASIS SENSOR DIELEKTRIK OPTIK DAN SUHU UNTUK KEAMANAN PANGAN USAHA MIKRO`
3. **Arsip Opsi Hulu–Hilir Biodiesel *(Tidak Dipilih)*:**  
   `PROTOTIPE ALAT DETEKSI DEGRADASI MINYAK GORENG BERBASIS FUSI MULTISENSOR DAN PEMBELAJARAN MESIN TEPI UNTUK RANTAI PASOK BIODIESEL`

---

## 2. Visual Produk Jadi & Arsitektur Sistem End-to-End

### A. Visual 3D Wujud Prototipe & Arsitektur Dalam Alat
1. **Wujud Luar Prototipe Tongkat Celup 3-in-1 (Skala Genggam mirip *Testo 270*):**  
   [probe-kc-produk-jadi-3d.jpg](file:///d:/Project/PKM-2027/02-ideasi/assets/probe-kc-produk-jadi-3d.jpg)
2. **Desain Cutaway / Exploded Internal Gagang & Ujung Sensor 3-in-1:**  
   [probe-kc-ujung-sensor-3in1-3d.jpg](file:///d:/Project/PKM-2027/02-ideasi/assets/probe-kc-ujung-sensor-3in1-3d.jpg)

> **Catatan Visual untuk Lampiran 5 Proposal:** Kedua gambar di atas sudah langsung bisa dipakai sebagai ilustrasi awal pada *draft* **Lampiran 5 (Gambaran Teknologi yang akan Dikembangkan)** sambil dilengkapi diagram blok sistem berikut dan skema *wiring* di Sub-bab 3.

### B. Diagram Arsitektur Sistem End-to-End

```mermaid
flowchart LR
  subgraph TIP["1. Ujung Celup 3-in-1 Tahan Panas (SS316 + PTFE + Epoxy)"]
    S1["Sensor Dielektrik Koaksial\n(Pipa SS316 + Inti SS316)"]
    S2["Sensor Optik Transmisi\n(LED 5mm + Photodiode 5mm)"]
    S3["Sensor Suhu Celup\n(Probe Waterproof DS18B20)"]
  end

  subgraph COND["2. Pengkondisi Sinyal"]
    OSC["IC TLC555 DIP-8\n(Ubah Kapasitansi -> Frekuensi Hz)"]
    DIV["Pembagi Tegangan 10k Ohm\n(Arus Cahaya -> Tegangan ADC)"]
    PULL["Resistor Pull-Up 4,7k Ohm\n(Bus Digital OneWire)"]
  end

  subgraph MCU["3. Gagang Utama: ESP32 DevKit + Daya USB-C 18650"]
    ACQ["Akuisisi Data & Thermal Guard\n(Validasi Suhu 25C - 80C)"]
    ML["Edge-ML Inference (C++ Offline)\nEstimasi %TPM + Prediksi Kelas FFA"]
    UI["OLED 0,96 Inci + 3 LED + Buzzer\n(Tampil Status < 10 Detik)"]
    MEM["Memori Flash Offline + BLE / Wi-Fi"]
  end

  subgraph APP["4. Panggung RPL: Aplikasi Pendamping (Mobile / PWA)"]
    LOG["Rekap Riwayat Uji Harian Pedagang"]
    PICK["Notifikasi & Jadwal Setor Jelantah\nke Pengepul (TUKR / BSIS)"]
  end

  S1 --> OSC -->|"Pulsa Digital (GPIO 4)"| ACQ
  S2 --> DIV -->|"Sinyal Analog (GPIO 34)"| ACQ
  S3 --> PULL -->|"Suhu Digital (GPIO 5)"| ACQ
  ACQ --> ML --> UI
  ML --> MEM -->|"Bluetooth BLE / Wi-Fi Sync"| LOG --> PICK
```

---

## 3. Blueprint Hardware & *Wiring Pin* `ESP32` (100% Lokal untuk Tim RPL)

Seluruh komponen di bawah ini **tidak memakai chip SMD mikroskopis dan tidak ada komponen impor wajib**. Semua bisa dibeli langsung di Tokopedia/Shopee (banyak penjual di Surabaya) dan dirakit dengan solder standar oleh tim S1 RPL.

### A. *Bill of Materials* (BoM) 1 Unit Prototipe & Kata Kunci Pencarian

| No | Bagian Sistem | Komponen Konkret | Fungsi di Prototipe | Kata Kunci Beli (Tokopedia/Shopee Surabaya) | Est. Harga 1 Unit |
| :-: | :--- | :--- | :--- | :--- | :---: |
| 1 | **Otak & Konektivitas** | **ESP32 DevKit V1 (30-Pin)** | Membaca 3 sensor, menjalankan model *Edge-ML*, menampilkan hasil di OLED, dan kirim data via BLE/Wi-Fi. | `ESP32 DevKit V1 30 pin Type C` | Rp55.000 |
| 2 | **Ujung Dielektrik (Logam)** | **Pipa SS316 (`Ø 12 mm`, tebal 1 mm)** + **As/Batang SS316 (`Ø 6 mm`)** + **Batang PTFE/Teflon (`Ø 12 mm`)** | Kapasitor silinder koaksial anti-panas. Minyak mengisi celah di antara pipa luar (`GND`) dan batang dalam (`Sinyal`). | `Pipa stainless 316 OD 12mm` + `As stainless 316 6mm` + `Batang teflon PTFE 12mm` | Rp60.000 *(bahan)* + Rp50.000 *(jasa bubut)* |
| 3 | **Pembaca Dielektrik** | **IC `TLC555CP` / `NE555` (DIP-8 kaki besar)** + Soket IC 8-pin + 2 Resistor presisi 1% (`100 kΩ` / `1 MΩ`) + Kabel Coaxial mini `RG174` (30 cm) | Mengubah perubahan kapasitansi minyak (`pF`) menjadi sinyal kotak berfrekuensi (Hz) yang dibaca pin digital `ESP32`. | `IC TLC555 DIP8`, `soket IC 8 pin`, `resistor metal film 1%`, `kabel coaxial RG174` | Rp20.000 |
| 4 | **Sensor Optik Celup** | **1× LED Putih/Biru 5mm** + **1× Photodiode 5mm** + Resistor `220 Ω` & `10 kΩ` + **Epoxy Resin Tahan Panas (>120°C)** | Mengukur penurunan cahaya menembus celah minyak 5 mm (kekeruhan & polimerisasi). Kaki disegel rapat memakai *epoxy* tahan panas. | `LED 5mm superbright`, `photodiode 5mm bening`, `lem epoxy araldite tahan panas` | Rp35.000 |
| 5 | **Sensor Suhu Celup** | **Probe Suhu `DS18B20` Waterproof Stainless** + Resistor `4,7 kΩ` | Mengukur suhu minyak (`25°C–80°C`) untuk kompensasi suhu otomatis (ATC) & mencegah salah ukur saat minyak terlalu panas/beku. | `DS18B20 waterproof stainless probe` | Rp22.000 |
| 6 | **Antarmuka Lokal** | **OLED `0,96"` I2C (SSD1306)** + **3 LED (Hijau/Kuning/Merah)** + **Buzzer Aktif 3,3V/5V** + **1 Push Button** | Menampilkan `%TPM`, suhu, dan status layak/rusak langsung di gagang alat dalam `< 10 detik` tanpa harus membuka HP. | `OLED 0.96 I2C SSD1306`, `buzzer aktif 5V`, `push button tactile` | Rp45.000 |
| 7 | **Daya Portabel** | **Baterai Li-Ion `18650` (2600 mAh)** + Holder + **Modul Charger `TP4056` USB-C (dengan proteksi)** + Switch ON/OFF | Catu daya portabel agar alat bisa dibawa ke gerobak pedagang & dicas pakai charger HP USB-C biasa. | `Baterai 18650 original`, `TP4056 Type C proteksi`, `saklar geser mini` | Rp50.000 |
| 8 | **Wadah & Papan Rakit** | **Casing Cetak 3D (Filamen PETG)** + **PCB Lubang (*Perfboard*) 5×7 cm** (atau cetak PCB 1-layer lokal) + Header Female | Menyatukan modul di dalam gagang tanpa kabel berantakan serta membungkus rangkaian dengan PETG yang lebih tahan hangat dibanding PLA. | Jasa `3D printing PETG Surabaya` + `PCB lubang FR4 5x7` | Rp73.000 |
| **TOTAL** | **BoM 1 Unit Prototipe** | — | — | — | **Rp410.000** |

*(Verifikasi hitung 1 unit: `55.000 + (60.000 + 50.000) + 20.000 + 35.000 + 22.000 + 45.000 + 50.000 + 73.000 = Rp410.000`).*

### B. Peta *Wiring Pin* `ESP32 DevKit V1` (Tinggal Ikut Saat Rakit)

| Pin ESP32 | Terhubung ke Komponen | Tipe Pin / Protokol | Komponen Wajib Tambahan & Catatan Kritis |
| :--- | :--- | :--- | :--- |
| **`GPIO 4`** | **Pin 3 (`OUT`) IC `TLC555`** | Digital Input / **PCNT** (*Pulse Counter*) | Hitung frekuensi pulsa otomatis di hardware ESP32 (presisi tinggi tanpa membebani CPU). |
| **`GPIO 5`** | **Kabel Kuning (`DATA`) `DS18B20`** | Digital **OneWire** | Wajib pasang **resistor `4,7 kΩ`** antara `GPIO 5` dan `3,3V` (*pull-up*). |
| **`GPIO 34`** | **Titik Tengah Pembagi Tegangan `Photodiode`** | **ADC1_CH6** (Analog Input) | Pakai `ADC1` (`GPIO 32–39`) karena `ADC2` bentrok saat Wi-Fi aktif! Rangkaian: `3,3V` → `Photodiode` *(bias mundur)* → titik baca `GPIO 34` → `Resistor 10 kΩ` → `GND`. |
| **`GPIO 25`** | **Anoda (`+`) LED Pemancar Optik 5mm** | Digital Output / PWM | Wajib lewat **resistor `220 Ω`** agar LED tidak putus dan intensitas cahayanya stabil. |
| **`GPIO 21` & `GPIO 22`** | **`OLED 0,96" I2C` (`SDA` & `SCL`)** | Bus **I2C** | `SDA → GPIO 21`, `SCL → GPIO 22`, `VCC → 3,3V`, `GND → GND`. |
| **`GPIO 16, 17, 18`** | **LED Hijau (`16`), Kuning (`17`), Merah (`18`)** | Digital Output | Masing-masing lewat resistor `220 Ω` ke `GND`. |
| **`GPIO 19`** | **Positif (`+`) Buzzer Aktif** | Digital Output | Berbunyi pendek 1x saat pengukuran selesai / panjang saat suhu salah (`< 25°C` atau `> 80°C`). |
| **`GPIO 23`** | **Tombol Ukur (*Push Button*)** | Digital Input (`INPUT_PULLUP`) | Kaki satunya ke `GND` (tanpa resistor eksternal). |
| **`VIN` / `3V3` & `GND`** | **Keluaran `TP4056` + Saklar + Baterai `18650`** | Daya | Pasang **dioda Schottky / LDO `3,3V` (`AMS1117-3.3` atau `HT7333`)** atau masuk lewat pin `5V`/`VIN` sesuai regulasi tegangan stabil agar pembacaan `ADC` & `TLC555` tidak goyang saat baterai melemah. |

---

### C. Panduan Deep-Dive: Cara Merakit Ujung Sensor Celup 3-in-1 (Bagian Tersulit!)

Ini bagian yang paling dikhawatirkan anak RPL karena berhubungan langsung dengan minyak hangat dan cairan. Jika mengikuti 4 langkah di bawah ini, **0% papan elektronik yang masuk ke minyak**:

#### Langkah 1: Bawa Gambar Ukuran Ini ke Bengkel Bubut Lokal Surabaya
Kamu tidak perlu memotong stainless sendiri. Datang ke bengkel bubut (banyak di area Ngagel, Rungkut, atau Tambak Sari Surabaya) membawa bahan pipa SS316 + as SS316 + batang PTFE, lalu minta dibuatkan:
1. **Selongsong Luar (Elektroda GND):** Pipa SS316 `Ø luar 12 mm`, `Ø dalam 10 mm`, panjang `80 mm`. Minta bor **6 lubang sirkulasi (`Ø 4 mm`)** di sisi samping bawah supaya minyak mudah keluar-masuk dan tidak ada gelembung udara terjebak.
2. **Batang Inti Dalam (Elektroda Sinyal):** As SS316 `Ø 6 mm`, panjang `65 mm`, bagian ujung atas ada lubang baut kecil (`M3`) untuk menjepit kabel *core* coaxial `RG174`.
3. **2 Ring Penyekat PTFE/Teflon:** Ring silinder berlubang tengah `Ø 6 mm` dan diameter luar pas masuk `10 mm` (tebal `5 mm`). Fungsinya mengganjal as dalam supaya tetap berada tepat di tengah pipa luar dan **tidak pernah bersentuhan (anti-korslet)**, serta tahan suhu hingga `260°C`.

#### Langkah 2: Susun Celah Optik 5 mm di Bagian Bawah Ujung Sensor
Di bawah ujung batang koaksial (masih di dalam perpanjangan selongsong stainless berjendela), pasang dudukan untuk sensor optik:
- Buat 2 lubang berhadapan tepat lurus pada jarak **5 mm** (lebar celah minyak).
- Masukkan **LED 5mm** di lubang kiri dan **Photodiode 5mm** di lubang kanan sehingga lensa kubah keduanya **saling menatap** melalui celah minyak `5 mm`.
- **Kunci Penting:** Hanya bagian lensa depan LED & Photodiode yang menghadap ke celah minyak. Semua kaki kawat tembaga dan solderan kabelnya berada di belakang dinding penyekat.

#### Langkah 3: Teknik *Epoxy Potting* Anti-Bocor & Tahan Panas
1. Solder kabel tipis tahan panas (`kabel silikon AWG 26`) ke masing-masing kaki LED, Photodiode, dan kabel coaxial `RG174` (inti ke as dalam SS316, serabut *shield* ke pipa luar SS316).
2. Pasang *heatshrink* di tiap sambungan solder agar tidak saling bersentuhan.
3. Aduk **Epoxy Resin 2-komponen tahan panas** (mis. *Araldite Standard/Rapid* atau *Epoxy High-Temp* tahan `>120°C`, bukan lem tembak yang meleleh di suhu `70°C`!).
4. Tuang *epoxy* mengisi penuh ruang di belakang LED, Photodiode, serta sambungan kabel atas pipa koaksial sehingga **100% kedap cairan dan uap minyak**. Diamkan **24 jam** hingga mengeras sempurna (*curing*).
5. Pasang probe suhu **`DS18B20`** (sudah berbungkus stainless pabrik dari toko) menempel sejajar di sisi luar ujung sensor memakai klem stainless mini / selongsong *epoxy*.

#### Langkah 4: Tes Wajib Sebelum Colok ke `ESP32` (Pakai Multimeter Rp70rb!)
1. Putar multimeter ke mode **Continuity / Ohm (`Ω`)**: sentuhkan probe merah ke batang inti dalam dan probe hitam ke pipa luar stainless. **Harus menunjukkan `OL` (Putus / Tidak Nyambung)!** Jika bunyi *beep*, berarti ada serpihan logam/korslet di ring PTFE—perbaiki dulu sebelum disambung ke rangkaian.
2. Ukur resistansi antara semua kaki kabel optik terhadap bodi stainless → harus **`OL`**.
3. Celupkan ujung sensor ke air hangat `75°C` selama 5 menit, lalu cek apakah ada rembesan ke sisi kabel belakang. Jika kering dan tetap `OL`, ujung sensor **100% aman dipakai ke minyak!**

---

## 4. Teori Ilmiah & Protokol Kalibrasi Lab KAN (`%TPM` vs `FFA`)

Bagian ini menjawab pertanyaanmu: *"Tinggal kalibrasi alatnya agar sama dengan hasil uji lab, kan?"* — **Betul, dan ini kunci utama bobot Kontribusi IPTEK (25%) di PKM-KC.**

### A. Kejujuran Ilmiah: `%TPM` vs `FFA`
Agar tidak dikritik reviewer pangan/kimia, catat perbedaan prinsip ukur berikut:
1. **Korelasi Langsung ke `%TPM`:** Senyawa polar hasil oksidasi & hidrolisis saat menggoreng meningkatkan **konstanta dielektrik minyak** ($\varepsilon_r$ minyak sawit baru `~3,0–3,2` naik menuju `>3,5–4,6` pada jelantah; Šegatin *et al.*, 2020; *Jurnal Fisika Papua*, 2023). Kapasitansi celah koaksial $C \propto \varepsilon_r$ mengubah frekuensi osilator `TLC555` ($f \approx \frac{1{,}44}{(R_1 + 2R_2)(C_{\text{kabel}} + C_{\text{minyak}})}$) secara langsung sehingga berkorelasi kuat dengan **`%TPM`** ($R^2 \approx 0{,}83\text{–}0{,}95$ pada probe kapasitif literatur Elsevier 2015).
2. **Korelasi Optik terhadap Kekeruhan/Polimerisasi:** Transmisi cahaya LED ke *Photodiode* mengikuti hukum **Beer–Lambert** ($I = I_0 e^{-\alpha c d}$); kenaikan kekeruhan/polimer menurunkan tegangan keluaran `GPIO 34`.
3. **Korelasi Tidak Langsung ke `FFA`:** Sensor elektronik **tidak melakukan titrasi kimia FFA secara langsung**. Namun, peningkatan `%TPM` dan oksidasi termal berjalan beriringan dengan hidrolisis trigliserida yang menaikkan kadar **Asam Lemak Bebas (FFA)**. Oleh karena itu, model *Edge-ML* kita memprediksi **kategori FFA (Layak `< 0,3%` SNI 7709:2019 vs Waspada vs Jelantah Bahan Baku Biodiesel `< 5%`) secara tidak langsung melalui kalibrasi statistik terhadap hasil uji lab KAN**.

### B. Protokol Uji Lab Terakreditasi KAN (5–6 Sampel Kunci, Anggaran ≤ Rp1.000.000)
Karena tidak memakai lab kampus, seluruh pengujian *ground truth* langsung dikirim ke **BSPJI Surabaya** (*Balai Standardisasi dan Pelayanan Jasa Industri Surabaya*, Jl. Jagir Wonokromo — sangat dekat dari Telkom University Surabaya) atau **PT Sucofindo Cabang Surabaya** (terakreditasi **KAN SNI ISO/IEC 17025**) dengan parameter acuan **SNI 7709:2019** (Kadar Asam Lemak Bebas / FFA, Bilangan Peroksida, dan Kadar Air/Kotoran):

| Kode Sampel | Sumber Minyak Uji | Tujuan Ilmiah di Model Kalibrasi |
| :-: | :--- | :--- |
| **`S1`** | Minyak sawit kemasan baru SNI (`0x` goreng) | Titik dasar (*baseline*) minyak segar (`FFA < 0,15%`). |
| **`S2`** | Minyak goreng pakai ringan (`2x` goreng tahu/tempe) | Titik tengah masih layak pangan. |
| **`S3`** | Minyak pakai berulang (`4–5x` goreng) | Mendeteksi zona kritis transisi mendekati batas aman SNI (`FFA ~0,3%`). |
| **`S4`** | Minyak **baru/2x goreng berbumbu gelap** (mis. ayam ungkep/rempah) | **Uji kasus tepi (*edge case*)!** Warna gelap tapi masih layak → membuktikan prototipe kita tidak tertipu warna seperti alat optik biasa. |
| **`S5`** | Jelantah pedagang gorengan adonan tepung (`>8x` goreng) | Titik konfirmasi limbah jelantah rusak + kelayakan bahan baku biodiesel. |
| **`S6` *(Opsional)* ** | Jelantah pekat pedagang gorengan (`>12x` goreng) | Titik batas atas kerusakan polimer & FFA tinggi. |

### C. Trik Ilmiah Memperbanyak Dataset ML dari 5–6 Hasil Uji Lab
Dengan hanya 5–6 hasil lab berlogo KAN, data untuk melatih *Machine Learning* bisa tampak terlalu sedikit. Cara sah secara ilmiah untuk memperbanyak dataset menjadi **>150 titik data valid** tanpa biaya lab tambahan:
1. **Kurva Pencampuran Proporsional (*Blending Curve*):** Campurkan sampel terukur lab `S1` (baru) dan `S5` (jelantah teruji lab) dengan rasio volume presisi **`100:0`, `75:25`, `50:50`, `25:75`, `0:100`** sehingga nilai FFA referensinya terinterpolasi linear.
2. **Sapuan Suhu (*Temperature Sweep*):** Ukur tiap campuran pada **5 tingkat suhu (`35°C, 45°C, 55°C, 65°C, 75°C`)** sambil memanaskan perlahan di wadah minyak (menghasilkan kurva kompensasi suhu ATC yang presisi).
3. **Pengulangan & Uji Kontaminasi Air:** Lakukan **5 pengulangan** per titik + tambahkan sampel kontrol **minyak tercampur 1%–3% tetes air** (air memiliki $\varepsilon_r \approx 80$, membuat frekuensi anjlok drastis — ini jadi label kelas **`Anomali Air`**!).
4. **Target Metrik Keberhasilan Teknis (Klaim Objektif Bab 3):**
   - Koefisien determinasi regresi kalibrasi $R^2 \ge 0{,}85$.
   - *Mean Absolute Error* (MAE) estimasi `%TPM` $\le 2{,}0\%$.
   - Akurasi klasifikasi 4 kelas (*Layak*, *Waspada*, *Jelantah*, *Anomali Air*) $\ge 85\%$.
   - Waktu respons total per pengukuran $< 10$ detik dengan *repeatability error* (RSD) $< 3\%$.

---

## 5. Kurikulum Belajar Hardware Khusus Anak S1 RPL (Dari Nol dalam 1–2 Minggu)

Anggap saja merakit hardware itu persis seperti menyusun *microservices* fisik. Kamu tidak perlu jadi ahli elektro untuk menyelesaikan prototipe ini — cukup kuasai **4 modul praktis** berikut:

### Modul 1 — Cara Kerja Pin `ESP32` (Analogi *Interface* & *API*)
- **Digital Output (`GPIO 16/17/18/19/25`):** Sama seperti `boolean` (`HIGH = 3,3V = true`, `LOW = 0V = false`). Dipakai menyalakan LED dan Buzzer.
- **Digital Input (`GPIO 23`):** Membaca klik tombol (`LOW` saat ditekan ke `GND`).
- **ADC (`GPIO 34`):** Seperti fungsi *parser* `float mapVoltage(0..4095)` yang mengubah terang-gelap cahaya *Photodiode* menjadi angka `0–4095`.
- **I2C (`GPIO 21/22`) & OneWire (`GPIO 5`):** Sama seperti protokol serial/JSON di hardware — cukup panggil *library* standar (`Adafruit_SSD1306`, `DallasTemperature`) di Arduino IDE / PlatformIO, tidak perlu bikin dari nol.
- **PCNT (`GPIO 4`):** *Hardware interrupt counter* bawaan ESP32 yang menghitung berapa kali sinyal dari `TLC555` naik-turun dalam 1 detik (satuan Hertz).

### Modul 2 — Cara Kerja Rangkaian `TLC555` & Optik Tanpa Pusing Rumus Berat
- **`TLC555`** cuma punya 8 kaki dan tidak perlu diprogram! Tugasnya persis seperti **oscillator / generator detak jantung**:
  - Pin 2 & 6 disambung ke ujung **pipa stainless koaksial** (yang bertindak sebagai **kapasitor C**).
  - Saat minyak makin rusak (`%TPM` naik), "kapasitas penampung muatan" C membesar → pengisian daya lewat resistor jadi sedikit lebih lambat → **frekuensi keluaran di Pin 3 turun** (atau periode naik).
  - Kamu cukup menguji di *breadboard* dengan 1 kapasitor keramik biasa dulu (mis. `100 pF`) untuk memastikan `ESP32` sudah bisa membaca frekuensi ribuan Hz di *Serial Monitor*, baru ganti ke ujung stainless!
- **Optik `LED + Photodiode`:** LED menembakkan cahaya menembus celah minyak 5 mm. Makin keruh minyak, makin sedikit foton yang sampai ke Photodiode → tegangan di `GPIO 34` berubah.

### Modul 3 — Teknik Merakit Fisik Anti-Gagal untuk Anak Software
1. **Mulai dari *Breadboard* dulu:** Jangan menyolder apa pun sebelum semua kode (`OLED + DS18B20 + Photodiode + TLC555`) jalan lancar di *breadboard* pakai kabel *jumper*.
2. **Aturan Solder Aman:** Panaskan pad PCB & kaki komponen bersamaan 1–2 detik, sentuhkan timah ke kakinya (bukan ke ujung besi solder), lepas timah lalu lepas solder. Pakai **soket IC 8-pin** untuk `TLC555` supaya IC-nya tidak kepanasan saat disolder dan mudah dicabut-pasang kalau mau diganti.
3. **Cara Ngomong ke Jasa Lokal Surabaya:**
   - **Ke Bengkel Bubut:** Bawa sketsa lingkaran konsentris ukuran pasti (`OD 12 mm / ID 10 mm`, `as 6 mm`, `ring PTFE 10 mm lubang 6 mm`, `6 lubang sirkulasi 4 mm`). Bilang saja: *"Mas, minta tolong bubut spacer teflon biar as 6mm ini bisa masuk pas tengah di dalam pipa 12mm ini tanpa nyentuh dindingnya, sama bor 6 lubang sirkulasi di pinggir pipa."*
   - **Ke Jasa 3D Print:** Kirim file `.STL` gagang 2 belahan (kiri-kanan pakai 4 baut M3), pilih material **PETG** (bukan PLA biasa yang cepat melunak kalau kena uap panas wajan), *infill* 25–30%.

### Modul 4 — Panggung Utama Anak RPL: *Pipeline* Python `scikit-learn` → C++ `ESP32`
1. Kumpulkan data CSV dari `ESP32` via *Serial Monitor* berisi kolom: `freq_hz, light_adc, temp_c, label_sampel, tpm_ref, ffa_ref`.
2. Di laptop pakai Python (`pandas` + `scikit-learn`):
   - Latih **Regresi Polinomial / Ridge / Random Forest Regressor** untuk memprediksi angka kontinu `%TPM`.
   - Latih **Decision Tree Classifier (kedalaman `max_depth=4–5`)** untuk klasifikasi 4 kelas (`0: Layak`, `1: Waspada`, `2: Jelantah`, `3: Anomali Air`).
3. Konversi model ke fungsi `if-else` / koefisien C++ (pakai `micromlgen` atau cetak aturan pohon keputusan) lalu tempel ke `main.cpp` firmware `ESP32`. **Alat jadi 100% pintar tanpa butuh koneksi internet saat mengukur!**
4. Buat **1 Aplikasi Pendamping (Flutter / React PWA)** yang terhubung lewat **Bluetooth Low Energy (BLE)** atau Wi-Fi untuk menyedot riwayat pengukuran dari flash `ESP32` dan membuat rekap setor jelantah ke pengepul.

### Skrip Penjelasan 60 Detik (Siap Pakai saat Responsi Dospem / Presentasi)
> *"Alat yang kami bangun adalah prototipe probe celup 3-in-1 mirip Testo 270, tetapi biaya komponennya sekitar Rp410 ribu. Dalam satu kali celup ke minyak hangat, ujung sensor stainless–PTFE mengukur perubahan konstanta dielektrik untuk mendeteksi `%TPM`, celah optik LED–photodiode yang dicor epoxy tahan panas mengukur kekeruhan, dan probe `DS18B20` mengoreksi suhunya. Ketiga sinyal itu langsung diolah oleh model Edge Machine Learning di dalam ESP32 menjadi status kelayakan pangan atau jelantah—sekaligus mencegah salah baca pada minyak berbumbu gelap maupun oplosan air. Nilai ambangnya nanti dikalibrasi resmi terhadap hasil uji lab terakreditasi KAN di BSPJI Surabaya mengacu SNI 7709:2019, dan hasil ujinya disinkronkan ke aplikasi pendamping untuk pencatatan penyaluran jelantah ke pengepul biodiesel."*

---

## 6. Pembagian Peran Full Tim S1 RPL (Lampiran 5) & Kerangka RAB PKM-KC (Lampiran 4)

### A. Pembagian Peran Fungsional Rekayasa (Tanpa Gelar `CEO/CTO`)
*Cocok untuk 3–5 mahasiswa S1 RPL (disesuaikan jumlah anggota aktif timmu sekarang):*

| Peran Fungsional | Fokus Tanggung Jawab Utama di PKM-KC | Output Terukur |
| :--- | :--- | :--- |
| **Ketua & Arsitek Sistem / *Edge-ML*** | Manajemen jadwal & logbook Simbelmawa, integrasi alur kalibrasi lab KAN, serta pelatihan & ekspor model *Machine Learning* Python ke C++ `ESP32`. | Model kalibrasi ($R^2 \ge 0{,}85$), naskah proposal, laporan kemajuan/akhir. |
| **Pengembang *Embedded Firmware* & Integrasi Sensor** | Akuisisi sinyal `ESP32` (`PCNT`, `ADC1`, `OneWire`, `I2C`), kompensasi suhu, tampilan OLED/LED/Buzzer, serta komunikasi BLE/Wi-Fi. | Firmware `ESP32` stabil, dokumentasi *wiring* & hasil uji *repeatability*. |
| **Desainer Mekanis Probe & Pengujian Lab** | Koordinasi bengkel bubut SS316/PTFE, proses *epoxy potting*, desain casing 3D PETG, pengambilan sampel minyak, serta pengurusan uji lab KAN (BSPJI/Sucofindo). | Prototipe fisik kedap cairan, SHU resmi Lab KAN, video prototipe. |
| **Pengembang Aplikasi Pendamping & Publikasi** | Pembuatan aplikasi Mobile/PWA penerima log BLE/Wi-Fi + fitur rekap setor jelantah ke pengepul, pengelolaan 3 konten ber-Ads medsos PKM. | Aplikasi pendamping fungsional, akun medsos aktif sesuai aturan PKM. |

### B. Kerangka RAB PKM-KC (Memenuhi Lampiran 4 & Hal. 10–11 `PKM-KC-2026_fix.pdf`)

- **Sumber Dana:** Belmawa **Rp7.500.000** *(rentang wajib Rp6–8 juta)* + Perguruan Tinggi **Rp1.000.000** *(wajib ada, maks. Rp2 juta)* = **Total Rp8.500.000**.
- **Aturan Kritis Terpenuhi:** Bahan ≤ 60%, Sewa & Jasa ≤ 15% (**Sewa Lab ≤ Rp1.000.000**), Transportasi ≤ 30%, Lain-lain ≤ 15% (**Ads Medsos ≤ Rp500.000**), Operasional ≥ 80%, tanpa item terlarang (no honor/konsumsi, no sewa laptop/HP, no beli alat >Rp1jt/item).

| No | Jenis Pengeluaran (Sesuai Lampiran 4) | Rincian Item & Perhitungan | Sumber Dana | Subtotal Pos (Rp) | Persentase |
| :-: | :--- | :--- | :--- | :---: | :---: |
| **1** | **Belanja Bahan** *(maks. 60% = Rp5.100.000)* | • Paket komponen elektronik 6 unit prototipe & cadangan (`ESP32`, `TLC555`, `DS18B20`, optik, OLED, baterai 18650, `TP4056`): `6 × Rp320.000 = Rp1.920.000`<br>• Material ujung sensor SS316, batang PTFE, epoxy tahan panas >120°C, kabel coaxial `RG174`: `6 set × Rp110.000 = Rp660.000`<br>• Filamen PETG, PCB lokal/perfboard, timah solder, mur-baut presisi: `3 paket × Rp280.000 = Rp840.000`<br>• Bahan sampel minyak uji (sawit SNI, curah, minyak bumbu gelap, botol kaca, alkohol pembersih): `1 paket × Rp850.000 = Rp850.000`<br>• Peralatan bantu perakitan & ATK (< Rp1jt/item: multimeter, solder station mini, tang presisi, 2 rim HVS + tinta): `1 paket × Rp680.000 = Rp680.000` | Belmawa: `Rp4.450.000`<br>PT: `Rp500.000` | **4.950.000** | **58,24%** ✓ |
| **2** | **Belanja Sewa** *(maks. 15% = Rp1.275.000)* | • Uji laboratorium terakreditasi KAN (BSPJI Surabaya / Sucofindo: FFA, Peroksida, Air/Kotoran SNI 7709:2019 — 5 sampel kunci): `5 sampel × Rp200.000 = Rp1.000.000` *(batas maks. Rp1jt Hal. 10 Poin 7 ✓)*<br>• Sewa server/domain/hosting sinkronisasi & akses jurnal ilmiah rujukan (`≤ 6 bulan`): `4 bulan × Rp62.500 = Rp250.000` | Belmawa: `Rp1.000.000`<br>PT: `Rp250.000` | **1.250.000** | **14,71%** ✓ |
| **3** | **Perjalanan / Transportasi Lokal** *(maks. 30% = Rp2.550.000)* | • Transport pengambilan sampel minyak UMKM gorengan & koordinasi pengepul jelantah Surabaya: `10 trip × Rp45.000 = Rp450.000`<br>• Transport pengantaran/pengambilan sampel uji Lab KAN (BSPJI Surabaya) & bengkel bubut/3D print lokal: `12 trip × Rp50.000 = Rp600.000` | Belmawa: `Rp800.000`<br>PT: `Rp250.000` | **1.050.000** | **12,35%** ✓ |
| **4** | **Lain-lain** *(maks. 15% = Rp1.275.000)* | • Jasa bengkel bubut presisi pipa SS316 & spacer PTFE: `6 set × Rp50.000 = Rp300.000`<br>• Jasa percetakan 3D casing PETG & cetak PCB lokal: `3 batch × Rp100.000 = Rp300.000`<br>• *Ads* (iklan berbayar) 3 unggahan wajib media sosial PKM (`≤ Rp500.000`): `3 kali × Rp150.000 = Rp450.000`<br>• Biaya komunikasi & paket data pengujian (`≤ Rp100.000/bln`): `4 bulan × Rp50.000 = Rp200.000` | Belmawa: `Rp1.250.000`<br>PT: `Rp0` | **1.250.000** | **14,71%** ✓ |
| **—** | **GRAND TOTAL** | `4.950.000 + 1.250.000 + 1.050.000 + 1.250.000` | **Belmawa: Rp7.500.000**<br>**PT: Rp1.000.000** | **8.500.000** | **100%** ✓ |

*(Cek komposisi Operasional vs Administrasi: Operasional minimal `Rp7.700.000` / `90,59%` ≥ 80% ✓; Administrasi/Publikasi + ATK maksimal `Rp800.000` / `9,41%` ≤ 20% ✓).*

---

## 7. *Action Plan* 7 Hari Menuju Draf Proposal Review Minggu Depan

Karena observasi lapangan & uji lab fisik baru dikerjakan di Januari–Februari, fokus **minggu ini** cukup menyiapkan **draf proposal matang** untuk direview Bu Arni:

1. **Hari 1 (Rapat Tim 30 Menit):** Bagikan dokumen blueprint ini + 2 gambar 3D ke tim. Sepakati pilihan **Judul (Opsi 1/2/3)**, **Tema PKM**, dan **pembagian peran 3–5 anggota** di Lampiran 5.
2. **Hari 2 (Konfirmasi ke Bu Arni):** Kirim update singkat ke Bu Arni bahwa tim resmi mengarahkan konsep menjadi **PKM-KC** tanpa corong terpisah, fokus pada **Prototipe Probe 3-in-1 + Edge-ML** dengan validasi uji Lab KAN (BSPJI/Sucofindo).
3. **Hari 3–4 (Draft Bab 1 & Bab 2):** Tulis Bab 1 (Masalah, Urgensi kuantitatif, Kesenjangan *Testo 270* vs sensor warna, Kebaruan 3-in-1 + *Edge-ML*) dan Bab 2 (Dielektrik minyak, Beer-Lambert optik, SNI 7709:2019, 6 jurnal rujukan + sitasi Harvard lengkap tanpa `et al.`).
4. **Hari 5–6 (Draft Bab 3, Bab 4, & Lampiran 5):** Susun Bab 3 (Desain sistem, *wiring*, protokol kalibrasi 6 sampel + kurva pencampuran/suhu, metrik uji), Bab 4 (RAB Rp8,5 jt + Jadwal 4 bulan), dan Lampiran 5 (masukkan gambar 3D + diagram arsitektur).
5. **Hari 7 (Self-Audit Halaman & Format):** Cek ketat aturan format PKM-KC (`Times New Roman 12`, spasi `1,15`, margin `4-3-3-3`, bagian inti `≤ 10 halaman`, tanpa sampul/abstrak) sebelum diserahkan ke Bu Arni minggu depan.

