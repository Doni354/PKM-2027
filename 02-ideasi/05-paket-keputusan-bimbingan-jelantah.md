# Paket Keputusan Bimbingan & *Blueprint Custom PCB* (Topik Minyak Jelantah — PKM-KI 2027)

**Disusun untuk:** Rapat Penentuan Ide Final Bersama Tim (S1 RPL) & Dosen Pembimbing (**Arni Muarifah Amri, S.T., M.T.**)  
**Tujuan Dokumen:** Mengunci **1 fokus produk yang tajam**, memilih **skema & draf judul baku PKM-KI**, menentukan **opsi arsitektur *hardware/custom PCB* yang pasti bisa dirakit**, serta memetakan **standar resmi, tim PKM terdahulu, dan jurnal ilmiah** sebagai dasar proposal.

---

## 1. Klarifikasi Kritis: Posisi Purifikasi UB/UGM vs BPOM

Sebelum memilih fokus, tim wajib memahami fakta pangan berikut agar tidak jatuh di tahap substansi:

- **Kasus Purifikasi UB (`prasetya.ub.ac.id`) & UGM:** Alat pemurnian minyak jelantah UKM keripik/kerupuk umumnya dibuat oleh tim Teknik Pertanian/Pangan/Mesin pada skema **PKM-PI** (filtrasi vakum + adsorben arang aktif/zeolit).
- **Batasan Keamanan Pangan (BPOM & Jurnal Pangan):** Purifikasi adsorben sederhana hanya memperbaiki warna & bau, tetapi **TIDAK menghilangkan senyawa polar & polimer karsinogenik**. Oleh karena itu, **minyak jelantah hasil purifikasi dilarang untuk dikonsumsi ulang manusia**—penyaringan hanya sah untuk **meningkatkan mutu bahan baku non-konsumsi** (biodiesel, bioavtur/SAF, sabun).
- **Kesimpulan untuk Tim RPL:** Jangan membuat alat penjernih agar pedagang bisa menggoreng ulang. Pilih salah satu dari **3 fokus tajam** di bawah ini yang 100% aman secara regulasi pangan dan unggul di ranah *Cyber-Physical / IoT* (**PKM-KI**).

---

## 2. Tiga Opsi Arah Fokus & Draf Judul Baku PKM-KI (Untuk Dipilih Tim & Bu Arni)

*(Seluruh draf judul mematuhi koridor `GEMINI.md`: $\le 20$ kata, Bahasa Indonesia baku, HURUF KAPITAL, tanpa akronim tidak baku).*

### Opsi A *(Recommended)* — Fokus 1 Alat Inspeksi Mutu & *Anti-Fraud* di *Supply Chain* Jelantah
- **Definisi 1 Kalimat:** Alat uji genggam untuk pengepul, Bank Sampah, dan *Micro-Hub* saat menjemput jelantah dari UMKM guna memverifikasi kadar `%TPM` (bukti asli jelantah bukan minyak baru oplosan), kadar air, dan keterlacakan lokasi secara otomatis.
- **Pengguna Akhir Nyata:** Petugas pengepul resmi / Bank Sampah Induk Surabaya / *Micro-Hub* kolektif sentra UMKM.
- **Draf Judul PKM-KI (15 kata):**
  `ALAT INSPEKSI MUTU DAN PELACAKAN ASAL MINYAK JELANTAH BERBASIS SENSOR DIELEKTRIK UNTUK RANTAI PASOK BIODIESEL`
- **Tema PKM:** **Tema 8 (Pelestarian Lingkungan)** atau **Tema 9 (Penguatan UMKM)**.
- **Plus:** Paling tajam (*1 alat, 1 masalah, 1 pembeli*), menjawab langsung kebutuhan auditor **ISCC** (mencegah *fraud* pencampuran minyak sawit baru ke jelantah), dan unit alat yang perlu diproduksi lebih sedikit (cukup 3–5 unit di titik pengepul/hub!).
- **Minus:** Dampak tidak langsung terasa oleh konsumen gorengan di wajan (lebih bersifat B2B logistik hijau).

### Opsi B — Fokus 1 Alat *Self-QC* Kelayakan Minyak Goreng Pangan UMKM Kuliner
- **Definisi 1 Kalimat:** Alat uji cepat kelayakan minyak goreng (`< 24% TPM` vs rusak) yang dipakai langsung oleh dapur katering/UMKM gorengan agar tidak mengonsumsi/menjual makanan dengan minyak karsinogenik maupun membuang minyak yang masih sehat.
- **Pengguna Akhir Nyata:** Pedagang UMKM *deep-frying* (*tahu crispy*, *fried chicken*, *pecel lele*) & dapur katering/SPPG.
- **Draf Judul PKM-KI (16 kata):**
  `PERANGKAT UJI CEPAT KELAYAKAN MINYAK GORENG BERBASIS SENSOR DIELEKTRIK DAN OPTIK UNTUK KEAMANAN PANGAN USAHA MIKRO`
- **Tema PKM:** **Tema 2 (Kesehatan dan Gizi Masyarakat)**.
- **Plus:** Cerita *Problem-First* kesehatan publik sangat menyentuh masyarakat; mematahkan klaim *"sudah ada Testo 270"* lewat selisih harga Rp16–19 jt vs `< Rp500rb`.
- **Minus:** Harus menjelaskan kuat bagaimana pedagang termotivasi memakai alat (mis. lewat *Visual Trust Badge* QR) tanpa merasa "dirazia".

### Opsi C — Paket 2-in-1 (Probe Uji + Corong *Pre-Filter* Non-Konsumsi)
- **Definisi 1 Kalimat:** Sistem hulu–hilir yang menggabungkan Probe TPM untuk uji di gerobak dan Corong *Pre-Filter* 2-tahap (MIU `< 2%`) agar minyak yang sudah rusak langsung tersaring bersih untuk dijual ke pengepul biodiesel.
- **Pengguna Akhir Nyata:** Pedagang UMKM gorengan + pengelola *Micro-Hub* pengepul Surabaya.
- **Draf Judul PKM-KI (16 kata):**
  `SISTEM UJI KELAYAKAN DAN PENYARINGAN PRA-OLAH MINYAK JELANTAH BERBASIS SENSOR DIELEKTRIK UNTUK PENGUMPULAN BAHAN BAKU BIODIESEL`
- **Tema PKM:** **Tema 8 (Pelestarian Lingkungan)**.
- **Plus:** Menutup celah penolakan `UCOllect Box` (endapan tepung) sekaligus menghubungkan kesehatan pangan ke ekonomi sirkular.
- **Minus:** Membawa **2 wujud fisik** (Probe + Corong), sehingga beban manufaktur, RAB, dan fokus narasi proposal harus dikelola ekstra disiplin agar tidak melebar.

### Matriks Ringkas Perbandingan 3 Opsi
| Dimensi | Opsi A (*Supply Chain Probe*) | Opsi B (*Food-Safety Self-QC*) | Opsi C (*2-in-1 Probe + Pre-Filter*) |
| :--- | :---: | :---: | :---: |
| **Skema PKM Terbaik** | **PKM-KI** *(alt: PKM-PI)* | **PKM-KI** *(alt: PKM-K)* | **PKM-KI** |
| **Jumlah Produk Fisik** | **1 Alat** (fokus tinggi) | **1 Alat** (fokus tinggi) | **2 Alat** (Probe + Corong) |
| **Jumlah Unit Uji Lapangan** | 3–5 unit (di pengepul/hub) | 10–15 unit (di UMKM) | 5–10 set (sentra + hub) |
| **Kejelasan Pembeli / Hilirisasi** | **Sangat Jelas** (Pengepul/ISCC) | Sedang (butuh insentif omzet) | Tinggi (ekonomi sirkular) |
| **Risiko Lebar Ruang Lingkup** | **Rendah (Paling Aman)** | Rendah | Sedang |

---

## 3. Perbandingan 3 Opsi Arsitektur Hardware & *Custom PCB*

Menjawab kekhawatiran utama: *"Apakah ujung sensor aman kena minyak panas dan apakah seluruh modul (ESP, pembaca kapasitif, LED, baterai, RTC) bisa disatukan dalam **1 Custom PCB**?"* — **BISA.** Berikut 3 jalur pembuatannya:

| Jalur Arsitektur | Konstruksi Ujung Celup | Desain 1-Board PCB di Gagang | Ketahanan Suhu & Risiko | Kebutuhan Impor | Estimasi BoM |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **Jalur 1 *(Recommended)*** | **Pipa Koaksial *Stainless Steel 316* + Spacer *PTFE*** | **1 Custom Single-Board Mainboard** (`24×88 mm`, 2-layer FR4): uji awal cetak lokal (`TLC555`), final `JLCPCB PCBA` (`FDC1004` + ESP32 + RTC + Charger + OLED/LED dalam 1 papan). | **Tahan `>200°C`** (0% papan PCB yang menyentuh minyak panas!) | Opsional (Uji awal **0% impor**; versi final via jasa bayar JLCPCB ~2 mg) | **Rp375rb** *(lokal)* / **Rp495rb** *(FDC1004)* |
| **Jalur 2** | **PCB IDE Emas ENIG + Lapis PTFE** | **1 Custom Single-Board Mainboard** (wajib `JLCPCB PCBA`). | Terbatas **`40°C–80°C`** (FR4 biasa tidak boleh dicelup terus di `180°C` sesuai temuan jurnal). | **Wajib `JLCPCB`** (ENIG + SMT chip kecil) | **Rp495rb** |
| **Jalur 3 *(100% Lokal)*** | **Pipa Koaksial *Stainless Steel 316* + Spacer *PTFE*** | **1 Custom Carrier PCB Cetak Lokal** (*Elmech/Sirkuitku* Jatim atau *Raftech* Bandung): `TLC555` + modul `ESP32-C3`, `DS3231`, `TP4056`, `OLED` disolder rapi ke 1 papan lokal (tanpa kabel jumper!). | **Tahan `>200°C`** di ujung celup; seluruh komponen tersedia di Tokopedia Sby. | **0% Impor** (100% lokal Indonesia) | **Rp375rb** |

---

## 4. *Blueprint* Teknis: 1-Board *Custom PCB* + Ujung Koaksial Anti-Panas

### A. Tata Letak 4-Zona pada 1 Papan *Custom PCB* (`24 × 88 mm`, 2-Layer FR4)
Seluruh modul elektronik di dalam gagang digabung dalam **1 papan tunggal** (desain di **EasyEDA** / **KiCad**):

```mermaid
flowchart LR
  subgraph TIP["Ujung Celup Koaksial SS316 + PTFE (>200°C Aman)"]
    COAX["Pipa Luar SS316 (Ground Shield)\n+ Inti Dalam SS316 (Sinyal)"]
    TEMP["Probe Suhu DS18B20\n(Tempel di Ujung SS316)"]
    OPT["Jendela Kaca Borosilikat\n+ LED & Photodiode/TSL2561"]
  end

  subgraph PCB["1 Custom Single-Board Mainboard (24 x 88 mm, di Dalam Gagang PETG)"]
    Z1["ZONA 1: Front-End Kapasitif\nIC TLC555 / FDC1004\n+ Header Coaxial Terlindung"]
    Z2["ZONA 2: Otak & Waktu\nESP32-C3 + RTC DS3231\n+ Memori Log Offline 1.000 Data"]
    Z3["ZONA 3: Antarmuka Pedagang\nOLED 0,96\" I2C + LED H/K/M\n+ Buzzer + 1 Tombol"]
    Z4["ZONA 4: Manajemen Daya\nPort USB-C + Charger TP4056\n+ LDO 3,3V + Klip Baterai 18650"]
  end

  COAX -->|Kabel Coax Terlindung| Z1
  TEMP -->|OneWire GPIO 5| Z2
  OPT -->|I2C GPIO 8/9| Z2
  Z1 -->|Pulsa PCNT GPIO 4 / I2C| Z2
  Z2 --> Z3
  Z4 -->|3,3V Stabil| Z1 & Z2 & Z3
```

### B. Fungsi Detail Komponen & Pinout `ESP32-C3`
1. **Ujung Koaksial *Stainless Steel 316* + *Spacer* PTFE (Mengapa Tahan Panas):**
   - Pipa luar `Ø 12 mm` (dihubungkan ke *Ground* sebagai *EMI shield*) dan batang inti dalam `Ø 6 mm` membentuk celah annular `~2 mm` tempat minyak masuk lewat 4 lubang sirkulasi.
   - Kedua logam dipisahkan ring **PTFE/Teflon (tahan hingga `260°C`)**—tidak ada jejak tembaga PCB FR4 maupun solder yang tercelup ke minyak panas!
   - Ujung probe suhu **`DS18B20`** disegel dengan pasta termal di dinding pipa stainless agar membaca suhu minyak `40°C–80°C` dalam `< 5 detik`.
2. **Zona 1 — *Front-End* Pembaca Dielektrik:** Menggunakan **`TLC555` CMOS (opsi lokal)** pada rangkaian *Astable Multivibrator* (`GPIO 4 ESP32 PCNT`) atau **`FDC1004` (opsi presisi 16-bit via `I2C`)** untuk menerjemahkan perubahan konstanta dielektrik minyak menjadi nilai digital.
3. **Zona 2 — Pengendali Utama & Memori Offline:** **`ESP32-C3`** menjalankan kompensasi suhu otomatis (ATC), filter anomali air ($\varepsilon_r \approx 80$), serta menyimpan `1.000` log ber-*timestamp* dari **`RTC DS3231`** ke flash internal untuk *Wi-Fi batch-sync*.
4. **Zona 3 & 4 — Antarmuka & Daya:** **OLED 0,96" + LED 3-Warna + Buzzer** menampilkan hasil `< 10 detik` dalam 1 tombol; baterai **Li-Ion 18650 (2600mAh)** diisi lewat **USB-C `TP4056`** (tahan `±30 hari` mode *deep-sleep*).

---

## 5. Ringkasan Standar Resmi, Peta Tim PKM Terdahulu, & 6 Jurnal Rujukan

### A. Standar Kelayakan Minyak Goreng vs Jelantah
- **SNI 7709:2019 (Minyak Goreng Sawit) & SNI 3741:2013:** Air maks. `0,1%–0,15%`, Asam Lemak Bebas (FFA) maks. `0,3%`, Bilangan Peroksida maks. `10 mek O₂/kg`, Bilangan Asam maks. `0,6 mg KOH/g`.
- **BPOM:** Penggunaan ulang maksimal `2–3 kali`; wajib dibuang bila gelap, tengik, berbusa, atau kental.
- **Ambang Industri *Total Polar Materials* (TPM):** **`< 24%`** = masih layak pakai; **`≥ 24%–27%`** = rusak/toksik (masuk kategori jelantah).

### B. Peta Tim PKM Sebelumnya (2021–2026) — Posisi Diferensiasi Kita
- **PKM-PI (UB, UGM, dll.):** Sudah ramai membuat alat peniris & purifikasi fisik untuk UKM keripik/kerupuk (berbasis teknik pertanian/mesin).
- **PKM-KC:** Banyak tim membuat detektor optik/warna atau pH berbasis Arduino standar (kelemahan: gagal akurat pada minyak berbumbu gelap dan sering berhenti di prototipe kabel jumper).
- **Celah Emas PKM-KI Kita:** Menggabungkan **elektroda koaksial stainless-PTFE** (bebas kerusakan termal) + **1 *Custom PCB* dielektrik+suhu+optik** yang terhubung ke ekosistem nyata (`Supply Chain ISCC` / `Self-QC Pangan` / `2-in-1 Non-Konsumsi`).

### C. 6 Jurnal Ilmiah Terverifikasi untuk Bab 2 Proposal
1. **MDPI *Sensors*:** *"Frying Oil Evaluation by a Portable Sensor Based on Dielectric Constant Measurement"* — membuktikan korelasi kuat konstanta dielektrik terhadap `%TPM`.
2. **Šegatin, N., et al. (2020) — MDPI *Foods*, 9(900):** *"Dielectric Properties and Dipole Moment of Edible Oils Subjected to 'Frying' Thermal Treatment"* — uji degradasi minyak nabati hingga `40` jam penggorengan.
3. **Elsevier *Information Processing in Agriculture* (2015):** *"Capacitive sensor probe to assess frying oil degradation"* — kalibrasi probe kapasitif celup terhadap **`Testo 270`** dengan korelasi $R^2 \approx 0{,}83\text{–}0{,}95$.
4. **Jurnal ELKOM (2019, Indonesia):** *"Pengukuran Karakteristik Dielektrik Minyak Goreng Berdasarkan Lama Pemanasan Menggunakan Rangkaian Sederhana Multivibrator IC 555"* — rujukan langsung untuk rangkaian **`TLC555/NE555`** 100% lokal.
5. **Jurnal Fisika Papua (2023, Indonesia):** Mengukur lonjakan konstanta dielektrik minyak jelantah hingga `4,669` (`100 Hz`) dibandingkan minyak kemasan dan curah baru.
6. **Jurnal Litek Politeknik Negeri Lhokseumawe (2023, Indonesia):** Aplikasi sensor kapasitif konstanta dielektrik untuk pemantauan mutu minyak dan bahan baku biodiesel.

---

## 6. Nilai Keunikan Khas PKM-KI ("Pengganti Kulit Pisang/Singkong" Versi Anak RPL & *Cyber-Physical*)

Tim UB punya nilai tambah ikonik di *adsorben kulit pisang & kulit singkong* karena disiplin ilmunya Teknik Pertanian. Nilai tambah ikonik (**WOW-Factor PKM-KI**) yang membedakan kita dari proyek Arduino/sensor minyak biasa adalah **3 pilar inovasi terpadu** berikut:

1. ***Edge-AI TinyML Oil Fingerprinting* (Fusi 3-Sensor di `ESP32-C3`):**
   - Tidak sekadar mengukur 1 angka, probe membaca **3 dimensi serentak** pada kepala sensor 3-in-1 (**Elektroda Kapasitif/Dielektrik** + **Sensor Warna/Optik RGB-Turbiditas `TCS34725/TSL2561`** + **Sensor Suhu `DS18B20`**).
   - Model klasifikasi ringan di `ESP32-C3` otomatis membedakan **4 kelas kondisi nyata**: *(1) Minyak Layak Berbumbu (Gelap tapi `%TPM < 24%`), (2) Jelantah Asli (`%TPM ≥ 24%`), (3) **Fraud* Oplosan Air atau Campuran Minyak Baru (`%TPM` anjlok tidak wajar)*, dan *(4) Suhu Tidak Valid (`< 40°C` / `> 80°C`)*.
2. ***Hardware-Signed Traceability* (`HMAC-SHA256` + `RTC DS3231`):**
   - Setiap pengukuran di ujung probe langsung diberi tanda tangan kriptografis lokal (**`HMAC-SHA256`**) + stempel waktu `RTC DS3231` agar catatan *Point of Origin* ISCC **tidak bisa dipalsukan** dari aplikasi HP maupun server.
3. **Kepala Sensor Modular 3-in-1 *Quick-Detach* (+ Opsi Kartrid Adsorben Limbah Lokal Non-Konsumsi):**
   - Ujung sensor 3-modul (`Ø 22 × 48 mm`) dirancang *quick-detach* tahan panas agar mudah dicuci atau diganti tanpa membuang gagang utama (minim *e-waste*).
   - *(Khusus jika memilih Opsi C):* Di tingkat *Pre-Filter* hilir, tahap akhir penyaringan dapat memakai **kartrid adsorben limbah lokal (arang sekam padi / ampas kopi / zeolit)** khusus untuk menurunkan FFA/MIU **bahan baku biodiesel non-konsumsi**—sehingga meraih poin keberlanjutan setara tim pangan tanpa melanggar larangan konsumsi ulang BPOM!

---

## 7. Indeks Visual 3D Lengkap (Render Studio) & Status File Produksi CAD/PCB

> **Status File Produksi (`.STL` / `.kicad_pcb`):** **Di-Hold Sementara** sampai keputusan fokus (Opsi A/B/C) & jalur hardware dikunci bersama dosen pembimbing dan setup MCP CAD/KiCad/Blender siap. Untuk rapat tim & bimbingan, seluruh komponen inti sudah divisualisasikan dengan **render 3D studio fotorealistis** berikut di `02-ideasi/assets/`:

### A. Visual 3D Ekosistem & Alat Utama
1. **Gerobak Gorengan Ekosistem Sirkular:** [gerobak-ekosistem-3d.jpg](file:///d:/Project/PKM-2027/02-ideasi/assets/gerobak-ekosistem-3d.jpg)
2. **Probe TPM Hibrida (Wujud Luar 1:1):** [probe-tpm-3d.jpg](file:///d:/Project/PKM-2027/02-ideasi/assets/probe-tpm-3d.jpg)
3. **Arsitektur Internal Probe (*Exploded View*):** [probe-internal-exploded-3d.jpg](file:///d:/Project/PKM-2027/02-ideasi/assets/probe-internal-exploded-3d.jpg)
4. **Corong *Pre-Filter* 2-Tahap + Jeriken 10L:** [prefilter-3d.jpg](file:///d:/Project/PKM-2027/02-ideasi/assets/prefilter-3d.jpg)

### B. Visual 3D Kepala Sensor 3-Modul & Jalur *Custom PCB*
1. **Kepala Sensor 3-in-1 (Elektroda Kapasitif + Warna/Optik + Suhu `DS18B20`):** Tampak jelas di ujung kiri *exploded view* [probe-internal-exploded-3d.jpg](file:///d:/Project/PKM-2027/02-ideasi/assets/probe-internal-exploded-3d.jpg) dan detail penjelasan interaktif di Slide 8 Pitch Deck. *(Render close-up terpisah tertunda karena batas kuota image generator ~5 jam).*
2. **Jalur 1 (*Single-Board SMD Mainboard `24 × 88 mm`* — `FDC1004` + `ESP32-C3` + `RTC` + `OLED` + `USB-C`):** [pcb-jalur1-fdc1004-3d.jpg](file:///d:/Project/PKM-2027/02-ideasi/assets/pcb-jalur1-fdc1004-3d.jpg)
3. **Jalur 2 (*Detachable Tip PCB IDE Emas ENIG `14 × 46 mm`* — Jari Kapasitif + Optik + Suhu):** [pcb-jalur2-ide-tip-3d.jpg](file:///d:/Project/PKM-2027/02-ideasi/assets/pcb-jalur2-ide-tip-3d.jpg)
4. **Jalur 3 (*100% Lokal Carrier PCB `28 × 92 mm`* — `DIP-8 TLC555` + Modul Surabaya/Bandung):** Ditampilkan melalui diagram vektor interaktif pada Slide 8 Pitch Deck *(render 3D fotorealistis terpisah tertunda oleh kuota image generator ~5 jam)*.


