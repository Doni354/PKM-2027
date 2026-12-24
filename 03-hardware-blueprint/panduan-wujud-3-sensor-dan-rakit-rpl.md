# Panduan Wujud Asli 3 Sensor, Tanggung Jawab 10 Komponen, Katalog Belanja, & SOP Rakit (Tim S1 RPL)

> **Judul Resmi Proposal:** `MINYCEK: PERANGKAT PORTABEL SKRINING DEGRADASI MINYAK GORENG BERBASIS FUSI DIELEKTRIK-OPTIK DAN EDGE MACHINE LEARNING UNTUK KEAMANAN PANGAN UMKM`

Panduan ini disusun khusus untuk **Doni (Ketua / Arsitektur)** dan **Daffa (PIC Prototype)** agar paham 100% bentuk fisik nyata setiap komponen (termasuk casing & batang berlubang), link beli terverifikasi di marketplace Indonesia (prioritas Surabaya/Sidoarjo), batas kerja bengkel bubut vs rakit sendiri, serta **bagaimana minyak goreng mengalir menyentuh ketiga sensor dalam 1 kali pencelupan pada rentang suhu aman `30°C–80°C`**.

---

## 1. Jawab Kebingungan Utama: Wujud 3 Sensor & Dari Mana Mereka Dapat Sampel Minyak?

Banyak yang mengira ketiga sensor adalah 3 modul elektronik kotak yang dijejalkan ke dalam pipa. **Bukan!** Hanya **1 sensor** yang berupa probe beli jadi (`DS18B20`), sementara **Sensor 1** dirakit dari 2 pipa/batang logam dan **Sensor 2** hanya sepasang "lampu kecil 5 mm". Tidak ada satu pun papan PCB atau chip `ESP32`/`TLC555` yang masuk ke minyak.

```mermaid
flowchart TB
  subgraph GAGANG["GAGANG ATAS (KERING — Cetak 3D PETG, TIDAK TERCELUP MINYAK)"]
    ESP["ESP32 DevKitC WROOM-32 + OLED 0,96 + 3 LED + Buzzer + 18650 + TP4056 + Boost MT3608 5,0V"]
    TLC["IC TLC555CP DIP-8 + C_block 100pF NP0 (dekat leher probe) — Ubah Kapasitansi jadi Frekuensi Hz"]
  end

  subgraph BATANG["BATANG CELUP STAINLESS 316 (Hanya bagian bawah cincin batas yang masuk minyak 30–80°C)"]
    S1["ZONA 1 — SENSOR DIELEKTRIK KOAKSIAL (Pipa SS316 Ø12mm + As SS316 Ø6mm, potong 55mm / zona aktif 45mm)\n• Tukang bubut mengebor 6 lubang samping Ø4mm di pipa luar.\n• Saat dicelup, MINYAK MASUK LEWAT 6 LUBANG mengisi celah 2mm di antara pipa & as!"]
    S2["ZONA 2 — SENSOR OPTIK TRANSMISI (LED Putih/Visible 5mm + Photodiode 5mm Bening)\n• Terpasang saling berhadapan melintasi JENDELA CELAH TERBUKA 5mm.\n• Membaca V_ON - V_OFF (ambient light subtraction) agar kebal lampu warung.\n• Semua kaki di belakangnya dicor penuh Resin Epoxy 120°C (Dextone/J-B Weld)."]
    S3["ZONA 3 — SENSOR SUHU DS18B20 WATERPROOF (Ujung Paling Bawah)\n• Kapsul silinder besi Ø6mm × 50mm (beli jadi kedap air).\n• Menonjol keluar di tutup bawah (dijepit O-ring) sehingga LANGSUNG MENYENTUH MINYAK."]
  end

  S1 -->|"Kabel Koaksial RG174 pendek (≤12 cm) via C_block 100pF NP0"| TLC -->|"GPIO 4 (PCNT + stall guard)"| ESP
  S2 -->|"Kabel silikon naik lewat alur belakang kering"| ESP
  S3 -->|"3 kabel (VCC, GND, DATA GPIO 5) naik lewat alur belakang kering"| ESP
```

### Analogi Cepat Saat Menjelaskan ke Dospem / Juri
1. **Sensor 1 (Dielektrik Koaksial = "Kapasitor Silinder Isi Minyak"):**
   Bayangkan sedotan besi besar (**pipa luar Ø12 mm**) dan batang besi kecil di tengahnya (**as inti Ø6 mm**) yang diganjal 2 cincin putih (**Teflon PTFE**) supaya **tidak pernah bersentuhan/korslet**. Di antara pipa luar & as tengah ada celah kosong **2 mm**. Karena pipa luar dibor **6 lubang samping Ø4 mm**, begitu dicelup minyak langsung mengalir memenuhi celah 2 mm itu. Makin rusak minyaknya (makin polar / `%TPM` naik), kapasitansi celah itu membesar → frekuensi detak `IC TLC555CP` di gagang atas langsung melambat!
2. **Sensor 2 (Optik Transmisi = "Senter Mini + Mata Cahaya"):**
   Di bawah zona pipa dielektrik ada ruang/jendela terbuka **5 mm**. Di sisi kiri terpasang **LED 5 mm Biru/Putih** (senter) dan di sisi kanan terpasang **Photodiode 5 mm Bening** (penerima cahaya). Minyak goreng mengalir terbuka di ruang 5 mm di antara keduanya. Semua kaki kabel di belakangnya **dicor penuh resin epoxy bening tahan panas 120°C** sehingga minyak tidak pernah menyentuh tembaga/solderan.
3. **Sensor 3 (Suhu `DS18B20 Waterproof` = "Termometer Kapsul Stainless"):**
   Beli jadi di toko elektronika (bentuknya persis kapsul besi kecil Ø6 mm × 50 mm). Ujung kapsulnya menonjol di paling bawah tongkat agar langsung merasakan suhu minyak dalam <5 detik, sementara kabelnya ditarik naik lewat rongga belakang ke gagang `ESP32`.

### Peta Tanggung Jawab 10 Komponen Utama (Termasuk Casing & Batang Berlubang!)

Hafalkan tabel ini sebelum presentasi — setiap bagian (termasuk casing luar dan batang berlubang) punya tugas spesifik yang bisa langsung kamu jelaskan secara teknis:

| No | Komponen Utama | Wujud Fisik Nyata | Tanggung Jawab Utama dalam Sistem `MINYCEK` |
| :-: | :--- | :--- | :--- |
| 1 | **Casing Gagang Atas (`PETG` 3D Print)** | Rumah genggam plastik kokoh cetak 3D tahan panas (bagian kering atas) berisi dudukan layar OLED, tombol, LED, & port USB-C | **Pelindung kering ergonomis:** mengisolasi 100% PCB, `ESP32`, `TLC555CP`, & baterai dari cipratan minyak panas (0% PCB tercelup). |
| 2 | **Batang Celup Luar `SS316` Berlubang 6** | Pipa stainless *food-grade* `OD 12 / ID 10 mm × 80 mm`, memiliki **6 lubang samping `Ø4 mm`**, jendela optik `5 mm`, & cincin batas celup oranye | **Fungsi ganda (mekanik + sensor):** jadi pelindung luar yang mengalirkan minyak bebas gelembung lewat 6 lubang `Ø4 mm`, sekaligus **elektroda luar (`GND`)** Sensor 1. |
| 3 | **As Inti `SS316` & 2 Cincin `PTFE`** | Batang pejal `Ø6 mm` (potong `55 mm`, zona aktif `45 mm`, ujung atas drat `M3`) + 2 cincin putih Teflon (`tebal 5 mm`, tahan `260°C`) | **Elektroda dalam (`+`) & isolator:** menjaga jarak celah minyak konsentris tepat `2 mm` tanpa pernah korslet dengan pipa luar. |
| 4 | **Sensor 2 Optik Transmisi (`5 mm`)** | `LED Putih 5 mm` + `Fotodioda Bening 5 mm` berhadapan di celah `5 mm`, seluruh kaki belakang dicor resin epoksi bening `120°C` | **Koreksi silang warna bumbu:** mengukur kejernihan/kegelapan minyak (`V_ON − V_OFF`, kebal lampu warung) agar minyak bumbu gelap sehat tidak salah vonis jelantah. |
| 5 | **Sensor 3 Suhu (`DS18B20 Waterproof`)** | Kapsul stainless `Ø6 × 50 mm` menonjol di tutup bawah `SS316` + O-ring silikon | **ATC & *Thermal Guard* `30°C–80°C`:** mengompensasi efek suhu pada sinyal dielektrik & menolak ukur bila minyak `<30°C` (mendekati titik beku sawit `~20–24°C`) atau `>80°C`. |
| 6 | **Chip Osilator `IC TLC555CP` (DIP-8)** | IC timer CMOS 8 kaki + kapasitor `C_block 100 pF NP0/C0G` + `decoupling 100 µF/100 nF` + `bleed MΩ` dekat pangkal probe | **Konverter kapasitansi → frekuensi (`Hz`):** mengubah kapasitansi mikro (`pF`) minyak menjadi pulsa digital untuk `ESP32`, sekaligus memicu deteksi *stall* saat terkena air. |
| 7 | **Mikrokontroler `ESP32 WROOM-32`** | Board dual-core `240 MHz` (`PCNT`, `ADC1`, `OneWire`, `NVS`, `BLE/Wi-Fi`) | **Otak komputasi *Edge-ML*:** membaca 3 sensor, menjalankan model C++ luring (`<1 ms`) menghasilkan `%FFA`, `%TPM`, & 4 kelas, menyimpan 200 log, dan mengirim JSON lewat BLE. |
| 8 | **Antarmuka Lokal (`OLED` + LED + Buzzer)** | Layar `OLED 0,96" I2C`, 3 LED (Hijau/Kuning/Merah), *buzzer* `3,3 V`, & tombol ukur | **Umpan balik instan di dapur UMKM:** pedagang langsung melihat `%FFA`, `%TPM`, suhu, & status warna tanpa wajib memegang ponsel. |
| 9 | **Modul Daya Stabil (`18650 + TP4056 + MT3608`)** | Baterai `Li-Ion 18650`, charger `TP4056 USB-C 3-IC`, & *step-up boost* `MT3608` (`5,0 V`) | **Jaminan suplai `5,0 V` anti-*brownout*:** mencegah `ESP32` *reset* saat BLE/Wi-Fi menyala walau tegangan baterai turun ke `3,4 V`. |
| 10 | **Aplikasi Pendamping `MinyCek`** | Aplikasi PWA *offline-first* (`BLE GATT` + *fallback* Wi-Fi lokal, `Rp0` server) | **Pelacakan & ekonomi sirkular:** dasbor non-teknis, grafik tren 7 hari per wajan, edukasi keamanan pangan, & direktori setor jelantah ke BSIS/pengepul Surabaya. |

---

## 2. Katalog Belanja Nyata Terverifikasi (Tokopedia Surabaya / Bandung / Jakarta)

> **5 Peringatan Kritis Anti-Salah-Beli & Anti-Gagal-Rakit (Hasil Audit Elektro + Verifikasi Datasheet):**
> 1. **JANGAN BELI ARALDITE untuk cor optik!** Datasheet resmi Araldite Standard/Rapid hanya tahan **65°C (maks. 80°C)** — bisa melunak di minyak hangat. Wajib pakai **Dextone Rapid Epoxy 5 Menit Clear (120°C)** atau **J-B Weld ClearWeld (121°C, tahan oli & non-konduktif)**. Selain itu, epoxy tidak menempel ke Teflon PTFE, jadi coran hanya mengunci kaki LED/Photodiode di dudukannya (logam/alur mekanis).
> 2. **Photodiode WAJIB BENING (*Clear / Visible Light*) + LED Putih 5 mm**, BUKAN photodiode hitam (IR)! Gunakan LED Putih *broad-spectrum* + kontrol PWM + rutin ***ambient light subtraction*** (`V_ON − V_OFF`) agar tidak saturasi pada minyak sawit berbumbu gelap dan kebal cahaya lampu warung.
> 3. **IC WAJIB kode `TLC555CP` kemasan `PDIP-8`** (8 kaki tancap lubang) + **kapasitor *DC-blocking* `100 pF` NP0/C0G**, BUKAN `NE555` (butuh 5V) dan BUKAN `TLC555CDR` (SMD).
> 4. **Kabel `RG174`** punya kapasitansi parasitik **±96 pF/meter** → potong **sependek mungkin ($\le 10\text{–}12\text{ cm}$)** dengan menempatkan PCB mini `TLC555CP` sedekat mungkin di pangkal bawah gagang (zona kering).
> 5. **WAJIB pakai *Boost Converter* `MT3608` (setel `5,0 V` sebelum dipasang!)** antara `TP4056 OUT+` dan pin `VIN/5V ESP32`! Jangan sambungkan `18650 (3,7 V)` langsung ke `VIN ESP32` karena regulator AMS1117 butuh $\ge 4{,}5\text{ V}$ (akan *brownout/reset* saat BLE/Wi-Fi nyala!).

| No | Komponen | Wujud Fisik Nyata & Ukuran (mm) | Kata Kunci Cari | Toko & Link Terverifikasi (Tokopedia) | Harga Aktual (Rp) |
| :-: | :--- | :--- | :--- | :--- | :---: |
| 1 | **Probe Suhu `DS18B20` Waterproof** | Kapsul stainless ujung tertutup **Ø6 × 50 mm**, kabel hitam 1 m (3 helai: Merah VCC, Hitam GND, Kuning/Biru DATA) | `DS18B20 waterproof probe 1m` | [CNC STORE BANDUNG](https://www.tokopedia.com/cncstorebandung/sensor-suhu-ds18b20-waterproof-probe-pengukur-suhu-tahan-air-untuk-arduino-uno-esp32-dan-proyek-elektronika-1733033168864511550) | 16.000 |
| 2 | **Photodiode 5 mm Bening (Clear)** | Persis LED bening **Ø5 × 8,6 mm**, 2 kaki (kaki pendek/sisi rata = Katoda), chip silikon kotak tampak di dalam | `photodiode 5mm bening clear` | [Alef (Surabaya)](https://www.tokopedia.com/alef/photodioda-5-mm-photodiode-clear-bening-photo-dioda-diode-foto) · [Arduinouno](https://www.tokopedia.com/arduinouno/photodioda-photodiode-clear-5mm-super-quality-for-fast-line-sensor-ori) | 2.500 – 4.000 |
| 3 | **LED 5 mm Superbright Biru / Putih** | Kubah bening **Ø5 × 8,6 mm**, 2 kaki (kaki panjang = Anoda `+`). Biru 450–455 nm paling peka pada degradasi minyak! | `LED 5mm super bright bening biru` | [Ulti Teknik (Surabaya)](https://www.tokopedia.com/ulti-teknik/led-5mm-body-clear-nyala-merah-hijau-kuning-biru-putih-1731299622746490404) · [JIWANALA (Surabaya)](https://www.tokopedia.com/jiwanala/dioda-led-bening-led-diode-clear-dip-5mm-white-putih) | 350 – 500 |
| 4 | **IC `TLC555CP` (PDIP-8)** | IC hitam 8 kaki lubang tancap (**9,8 × 6,35 mm**, pitch 2,54 mm), versi LinCMOS jalan langsung di 3,3V ESP32 | `TLC555CP DIP 8` | [Lisu Instruments (Depok)](https://www.tokopedia.com/lisuinstrument/original-tlc555-tlc555cp-lincmos-low-power-timer-pdip-8-texas-instru) | 3.000 – 10.000 |
| 5 | **Kabel Koaksial `RG174` (50 Ω)** | Kabel hitam lentur **OD 2,8 mm** (inti tembaga + isolator putih + serabut *shield* + jaket hitam) | `kabel coaxial RG174 meteran` | [PLATINUM Audiophile](https://www.tokopedia.com/platinumaudiophi/kabel-rg174-rf-coaxial-cable-tembaga-eceran-meteran-1732763739510375821) | 7.000 / m |
| 6 | **Pipa `Stainless Steel 316/L` OD 12 / ID 10 mm** | Pipa logam *seamless* kilap *food grade*, **OD 12 mm, ID 10 mm, tebal dinding 1 mm** (potongan 25 cm) | `pipa tubing stainless 316 OD 12mm ID 10mm` | [Oninstr (Tangsel)](https://www.tokopedia.com/oninstr/pipa-kapiler-tube-stainless-steel-316-l-12mmx10mmx250mm-seamless-kilap) *(offline Sby: Jl. Semarang / Margomulyo)* | 47.000 / 25 cm |
| 7 | **As Bulat `SS316/L` Ø6 mm** | Batang logam pejal (padat) *food grade*, **diameter 6 mm** (potongan 1 m cukup banyak kepala probe!) | `as stainless 316 6mm` | [EDGE METAL](https://www.tokopedia.com/edge-metal/as-stainless-316-dia-6mm-x-1meter-as-sus-316l-food-grade-1734530579647989346) | 31.100 / 1 m |
| 8 | **Batang Teflon `PTFE Rod` Ø12 mm** | Batang plastik putih susu licin & padat, **Ø12 mm**, tahan ~204–260°C, isolator listrik ($\varepsilon_r \approx 2{,}1$) | `teflon batangan PTFE rod 12mm` | [MK DAMAI](https://www.tokopedia.com/mk-damai/teflon-batangan-12mm-x-500mm-teflon-as-teflon-ptfe-rod) | 14.000 – 30.000 / 50 cm |
| 9 | **Resin Epoxy Bening Tahan Panas (120°C)** | 2-komponen bening 1:1 (set 5 mnt, *full cure* 24 jam sebelum kena minyak panas), rating **120–121°C** | `Dextone Rapid Epoxy 5 Menit Clear` / `JB Weld ClearWeld` | [PIK HARDWARE — Dextone 30gr](https://www.tokopedia.com/pikhardware/lem-epoxy-rapid-5-menit-dextone-clear-30gr-lem-besi-campur-bening-rapid-e356d) · [Global Chemical — J-B Weld 14ml](https://www.tokopedia.com/globalchemid/jb-weld-clear-weld-quick-setting-epoxy-clear-5-minutes-1730764847136081153) | 17.000 (Dextone) / 77.500 (J-B Weld) |
| 10 | **`ESP32 DevKit V1` 30-Pin** | Board PCB hitam **51,5 × 28 mm**, 30 pin header (15 kiri + 15 kanan), USB-C/Micro-USB | `ESP32 DOIT DevKit V1 30 pin` | [HwThinker (Surabaya)](https://www.tokopedia.com/hwthinker/esp32-esp-32-doit-devkit-v1-30-pin-wifi-bluetooth-ble-dual-core-board-esp32-ch9102-78877) | 47.000 – 63.000 |
| 11 | **`OLED 0,96"` I2C (4-Pin) + `TP4056` USB-C + `MT3608 5V`** | Layar **27 × 27 mm** (4-pin I2C) + charger `TP4056` 3-IC + modul *boost* `MT3608` (**setel trimpot ke 5,0 V** sebelum masuk `VIN ESP32`!) + kapasitor `100 pF NP0/C0G` | `OLED 0.96 I2C 4 pin`, `TP4056 Type C protection`, `MT3608 step up 5V` | [Nofgi Piston (Sidoarjo) — OLED](https://www.tokopedia.com/nofgipiston/oled-display-128x64-0-96-inch-white-i2c-lcd-oled-module) · [CNC Store — TP4056](https://www.tokopedia.com/cncstorebandung/modul-charger-baterai-tp4056-1a-micro-usb-type-c-lithium-battery-3-7v-protection-1732132364106761790) | 22.950 + 4.000 + 6.000 |

**Subtotal Belanja 1 Unit Prototipe Aktual:** sekitar **Rp248.000 – Rp310.000** (di luar baterai 18650, jasa bubut ±Rp50–70rb/set, dan cetak 3D PETG).

---

## 3. Siapa Mengerjakan Apa? (Bengkel Bubut vs Rakit Sendiri oleh Tim)

Kamu tidak perlu punya mesin bubut atau bingung memotong stainless! Bagi kerja seperti ini:

### A. Yang Diserahkan ke Bengkel Bubut Lokal Surabaya *(Bawa Gambar Kerja `10_gambar_kerja_bengkel_bubut_ss316_ptfe.png` + Bahan mentah No. 6, 7, 8)*
1. **Part 1 — Pipa Luar `SS316` (OD 12 / ID 10 mm):** Potong panjang `80 mm`, bor **6 lubang samping Ø4 mm** (3 pasang berselang-seling untuk jalan keluar-masuk minyak), dan buat celah jendela bawah untuk dudukan sensor optik.
2. **Part 2 — As Inti `SS316` (Ø6 mm):** Potong panjang `55 mm`, lalu di salah satu ujungnya buat **lubang drat ulir baut M3** (supaya kabel inti `RG174` tinggal dijepit baut M3 tanpa perlu menyolder langsung ke stainless!).
3. **Part 3 — 2× Cincin Penyekat `PTFE` (Putih):** Bubut dari batang Teflon Ø12 mm menjadi **OD 10 mm** (pas masuk ketat ke dalam pipa), **lubang tengah ID 6 mm** (pas menahan as inti di tengah), tebal `5 mm`, dan coak sedikit di sisi luarnya (~2 mm) untuk jalur lewat kabel optik & kabel `DS18B20`.
4. **Part 4 — Tutup Bawah `SS316`:** Potongan cincin dengan lubang tengah **Ø6,2 mm** untuk menjepit kapsul `DS18B20` bersama O-ring karet tahan panas.

### B. Yang Dirakit Sendiri oleh Tim (Doni & Daffa di Lab/Kosan — Cuma Butuh Obeng, Solder, Lem Epoxy, & Multimeter!)

Ikuti **7 langkah urutan rakit** ini:

1. **Langkah 1 — Pasang Kabel `RG174` (Potong sependek mungkin `≤ 10–12 cm`!):**
   - Kupas ujung kabel `RG174`: pisahkan **kawat tembaga tengah** dan **anyaman serabut luar (*shield*)**.
   - Jepit kawat tengah ke ujung atas **As Inti SS316 Ø6 mm** pakai baut M3 + ring kuningan.
   - Jepit/solder anyaman *shield* ke dinding atas **Pipa Luar SS316 Ø12 mm** (bagian atas kering yang tidak pernah masuk minyak) → ini jadi jalur `GND` pipa luar.
2. **Langkah 2 — Rakit Sensor 1 (Dielektrik Koaksial) & TES ANTI-KORSLET WAJIB:**
   - Selipkan **Ring PTFE Atas** ke ujung as inti, masukkan as ke tengah **Pipa Luar SS316**, lalu kunci dari bawah dengan **Ring PTFE Bawah**.
   - **TES WAJIB:** Atur **multimeter ke mode Ohm ($\Omega$ / Buzzer)**. Tempelkan probe merah ke As Inti dan probe hitam ke Pipa Luar. Layar **WAJIB menampilkan `OL` (putus total / tidak bunyi)**. Jika bunyi/nyambung, berarti as menyentuh pipa — betulkan posisi ring PTFE sebelum lanjut!
3. **Langkah 3 — Rakit & Cor Sensor 2 (Optik LED 5mm + Photodiode 5mm Clear):**
   - Solder kabel silikon tipis (tahan panas) ke 2 kaki **LED 5mm Biru/Putih** dan 2 kaki **Photodiode 5mm Bening**; bungkus tiap kaki dengan *heat-shrink* kecil agar kaki `+` dan `-` tidak menempel.
   - Posisikan LED (sisi kiri) dan Photodiode (sisi kanan) **saling berhadapan lurus melintasi celah terbuka 5 mm** tepat di bawah Ring PTFE Bawah (pastikan hanya bagian **kubah kaca bening** yang menghadap ke celah minyak 5 mm!).
   - Aduk **Dextone Rapid Clear (120°C)** atau **J-B Weld ClearWeld (121°C)** rasio 1:1, lalu **cor penuh seluruh kaki dan solderan di belakang LED & Photodiode** (jaga permukaan kubah depan tetap bersih tidak tercoreng lem!). Diamkan **24 jam (*full cure*)** sampai keras seperti kaca.
4. **Langkah 4 — Pasang Sensor 3 (`DS18B20 Waterproof`) di Ujung Paling Bawah:**
   - Masukkan kapsul stainless `DS18B20` melewati lubang tutup bawah + **O-ring karet Viton/Silikon** agar kapsul menonjol keluar ~15–20 mm di ujung bawah probe.
   - Tarik 3 kabel `DS18B20` bersama kabel optik naik melewati alur belakang kering menuju batang atas.
5. **Langkah 5 — Sambung Gagang PETG, `MT3608 5V`, & Perfboard `TLC555CP` + `ESP32`:**
   - **WAJIB KALIBRASI `MT3608` DULU:** Sambungkan `18650 → TP4056 OUT+/OUT- → MT3608 IN+/IN-`, ukur `MT3608 OUT+` pakai multimeter dan putar trimpot hingga tepat **`5,00 V`** sebelum menyambungkannya ke pin `5V/VIN` `ESP32`!
   - **Catatan Meja Solder — Anti-Ripple & Anti-Drift:** Pasang **kapasitor *decoupling* `100 µF` (elektrolit) + `100 nF` (keramik)** di jalur `3,3 V` sedekat mungkin ke pin daya (`Pin 8`–`Pin 1`) `IC TLC555CP` untuk meredam *switching ripple* frekuensi tinggi dari `MT3608` agar frekuensi tidak *jitter*. Setelah memasang **kapasitor *DC-blocking* `100 pF NP0/C0G`** seri di jalur inti elektroda menuju `Pin 2 & 6` `TLC555` (`RG174 ≤ 12 cm`), uji kapasitansi seri total ($\approx 13\text{–}20\text{ pF}$) dan tambahkan ***bleed resistor* orde `MΩ`** (mis. `4,7–10 MΩ`) ke `GND` bila titik sambungan antara `C_block` dan probe menunjukkan *drift* muatan saat uji *bench*.
   - Tancapkan `IC TLC555CP` ke **soket IC 8-pin** sedekat mungkin ke pangkal probe, lalu `Pin 3 (OUT)` ke **`GPIO 4` ESP32** (`PCNT`).
   - Pasang `DS18B20` ke **`GPIO 5`** (+ resistor *pull-up* `4,7 kΩ` ke `3,3V`), `LED Putih 5 mm` ke **`GPIO 25`** (+ resistor `100–220 Ω`, PWM adaptif), `Photodiode` ke **`GPIO 34` (`ADC1`)** (+ resistor `10 kΩ`, baca `V_ON − V_OFF`), `OLED 0,96"` ke **`GPIO 21/22` (`I2C`)**, 3 LED status ke `GPIO 16–18`, buzzer ke `GPIO 19`, dan tombol ukur ke `GPIO 23`.
6. **Langkah 6 — Uji Kering (*Bench Test*):**
   - Nyalakan `ESP32`, buka *Serial Monitor*: cek di udara bebas frekuensi `TLC555` stabil, tegangan `ADC1` fotodioda tinggi saat LED menyala dan turun saat celah 5 mm ditutup kertas, dan suhu `DS18B20` menunjukkan suhu ruang (~28–31°C).
7. **Langkah 7 — Uji Basah & Ketahanan Panas:**
   - Celupkan ujung probe ke minyak sawit baru hangat **75°C selama 15 menit** (pastikan batas minyak di bawah cincin batas celup!). Cek tidak ada kebocoran ke gagang atas, frekuensi berubah stabil, dan setelah dibersihkan alkohol 96% tes ulang multimeter tetap **`OL`**.

