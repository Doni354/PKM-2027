# Analisis Potensi HKI & Penelusuran *Prior Art* Paten — `MINYCEK` (PKM-KC 2027)

*Dokumen internal arsip ideasi/HKI (terpisah dari naskah proposal) untuk bekal pendaftaran Paten Sederhana, Hak Cipta, dan Desain Industri apabila prototipe `MINYCEK` telah selesai dibangun dan diuji.*

**Tanggal Penelusuran Live:** 26 Desember 2026  
**Basis Data yang Diperiksa:** **PDKI DJKI Indonesia** (`https://pdki-indonesia.dgip.go.id`) & **Google Patents** (`https://patents.google.com`)

---

## 1. Kesimpulan Cepat: Apakah `MINYCEK` Punya Potensi HKI / Paten?

**YA — SANGAT KUAT.**  
Dari penelusuran *prior art* paten Indonesia (PDKI DJKI) maupun global (Google Patents), **belum ditemukan satu pun paten yang menggabungkan keempat elemen berikut dalam satu perangkat portabel genggam (*handheld*) untuk UMKM**:
1. **Probe celup koaksial `Stainless Steel 316`–`PTFE`** (pipa luar 6 lubang sirkulasi `Ø4 mm` + as inti `Ø6 mm` + `RG174 ≤ 12 cm` + `C_block 100 pF NP0/C0G` + `IC TLC555CP` + *stall guard* air);
2. **Celah optik transmisi terbuka `5 mm`** (`LED putih 5 mm` + `fotodioda bening 5 mm` + coran epoksi bening `120°C`) dengan rutin ***active ambient-light subtraction* (`V_ON − V_OFF`)**;
3. **Sensor suhu `DS18B20` terintegrasi di ujung probe** untuk *Auto Temperature Compensation* (`ATC`) & *Thermal Guard* `30°C–80°C`; dan
4. **Arsitektur *Hybrid Soft-Sensor* berbasis *Multi-Output Edge Machine Learning* luring di `ESP32`** yang memetakan 3 sinyal fisik menjadi profil mutu 4 parameter (`%FFA`, `%TPM`, status Kadar Air, & Zona Oksidasi/Peroksida) serta secara khusus memisahkan **bias bumbu gelap sehat** dan **anomali kontaminasi air** dari jelantah murni.

---

## 2. Daftar *Prior Art* Terdekat (Terverifikasi di PDKI DJKI & Google Patents)

### A. Paten Domestik Indonesia (PDKI DJKI)

| No. Paten / Permohonan | Status & Pemegang | Ringkasan Teknologi | Perbedaan Tegas (*Inventive Step*) vs `MINYCEK` |
| :--- | :--- | :--- | :--- |
| **`IDS000002680`** *(App. `SID201808182`)* | **Diberi Paten Sederhana** (2019–2028) · Universitas Diponegoro (Heri Sugito dkk.) | Alat uji kualitas minyak goreng **skala meja lab (*benchtop*)**: laser hijau 532 nm, polarisator/analisator, **tegangan tinggi DC 0–9 kV**, pelat sejajar 3×5 cm, kuvet 5 cm³, & webcam 15 MP. [Tautan PDKI](https://pdki-indonesia.dgip.go.id/link/5349443230313830383138327c706174656e74) | `MINYCEK` berupa **tongkat celup portabel genggam tegangan aman 5 V**, tanpa kuvet, tanpa laser/tegangan tinggi 9 kV, memakai koaksial `SS316` + optik `5 mm` + *Edge-ML* `ESP32`. |
| **`S00202411365`** | **Ditolak** (Paten Sederhana, 2024) | Sistem ***electronic nose* (sensor gas)** + *embedded ML* klasifikasi 3 kelas minyak. [Tautan PDKI](https://pdki-indonesia.dgip.go.id/link/5330303230323431313336357c706174656e74) | `MINYCEK` tidak memakai sensor gas (uap), melainkan **fusi imersi dielektrik–optik–suhu langsung dalam cairan minyak**. |

### B. Paten Global Terdekat (Google Patents)

| No. Paten | Negara & Tahun | Pemegang | Ringkasan & Perbedaan vs `MINYCEK` |
| :--- | :---: | :--- | :--- |
| **`US5818731A`** | US (1998 — **Kedaluwarsa**) | Univ. of Guelph (Mittal dkk.) | Paten dual-modalitas terdekat (kapasitor pelat sejajar multi-lapis + laser dioda 675 nm) dengan ambang tetap (*fixed threshold*). **Kedaluwarsa**, tanpa probe koaksial `SS316`, tanpa `V_ON − V_OFF`, & tanpa *Edge-ML* anti-bumbu/air. [Google Patents](https://patents.google.com/patent/US5818731A/en) |
| **`US9927415B2`** | US/DE/EP (2018 — Aktif, **Non-ID**) | Xylem Analytics Germany | Elektroda koaksial/konsentris + sensor suhu untuk `%TPM` pada *fryer*. **Hanya kapasitif** (tanpa kanal optik pemisah bumbu gelap, tanpa *Edge-ML*, tidak terdaftar di Indonesia). [Google Patents](https://patents.google.com/patent/US9927415B2/en) |
| **`CN202305460U`** | Tiongkok (2012, *Utility Model*) | Qin Wen | Sensor kapasitif pelat sejajar stainless (9×9 cm) + `DS18B20`. **Hanya kapasitif** (tanpa koaksial 6 lubang, tanpa optik `5 mm`, tanpa *Edge-ML* `ESP32`). [PDF Paten](https://patentimages.storage.googleapis.com/e9/3e/df/c214d9db593d08/CN202305460U.pdf) |
| **`CN117616266A`** | WO/EP/US/CN (2024) | GEA Food Solutions | Radar gelombang terpandu (*guided-wave radar*) + optik dalam ruang alir **lini penggorengan industri besar**. Bukan alat genggam portabel UMKM. [PDF Paten](https://patentimages.storage.googleapis.com/69/fb/35/57d4c3e4b577c7/CN117616266A.pdf) |
| **`CN106662561A`** | WO/CN/SG (2017) | NUS (Zhou Weibiao) | Multi-probe dielektrik + viskositas untuk prediksi TPC. Tanpa optik transmisi koreksi bumbu gelap & bukan tongkat koaksial tunggal. [PDF Paten](https://patentimages.storage.googleapis.com/4e/18/67/496bab19b96a0a/CN106662561A.pdf) |

---

## 3. Peta 3 Jalur Pendaftaran HKI untuk `MINYCEK` (DJKI Indonesia)

| Jenis HKI | Objek yang Didaftarkan | Estimasi Biaya Jalur Perguruan Tinggi / Mahasiswa (DJKI) | Prioritas & Waktu Daftar |
| :--- | :--- | :--- | :--- |
| **1. Hak Cipta Program Komputer** *(Paling Cepat & Murah — Terbit <1 Hari via e-HakCipta)* | Kode sumber *firmware* `ESP32` + *pipeline* kalibrasi & model `edge_model.h` + aplikasi PWA **`MinyCek`** | ±Rp200.000 (UMK/Lembaga Pendidikan, sering disubsidi Sentra KI Telkom University!) | **Segera setelah prototipe & aplikasi selesai diuji** (bisa masuk Laporan Akhir PKM-KC / PIMNAS!). |
| **2. Paten Sederhana (*Utility Model*)** | **Konstruksi mekanik-elektronik ujung sensor celup 3-in-1** (pipa koaksial `SS316` 6 lubang + as inti `PTFE` + celah optik `5 mm` bersegel epoksi + `DS18B20` terhubung zona kering `0% PCB tercelup` + modul pemroses koreksi silang `R_cross`) | ±Rp200.000–Rp450.000 (pengajuan + pemeriksaan substantif tarif UMK/PT; biasanya difasilitasi Sentra KI / Bandung Techno Park / LPPM Tel-U) | **Saat prototipe fisik teruji lab KAN** — WAJIB daftar **SEBELUM** memublikasikan rincian konstruksi teknis ke jurnal atau YouTube! |
| **3. Desain Industri** *(Opsional)* | Tampilan luar ergonomis bodi genggam `MINYCEK` (gagang PETG + cincin batas celup + tata letak layar/LED) | ±Rp250.000 (tarif UMK/PT) | Opsional jika nanti diarahkan ke komersialisasi / P2MW / startup. |

---

## 4. Peringatan Penting Anti-Kehilangan Hak Paten (*Grace Period*!)

> [!WARNING]
> **Jangan Publikasi Detail Klaim Konstruksi Sebelum Tanggal Pengajuan (*Filing Date*) Paten Sederhana!**
> Di UU Paten Indonesia (UU No. 13 Tahun 2016 jo. UU No. 65 Tahun 2024), pengungkapan publik di jurnal ilmiah, repositori GitHub publik, atau video YouTube **bisa menggugurkan kebaruan (*novelty*)** apabila melewati *grace period* (6 bulan untuk pameran resmi/ilmiah tertentu).
> - **Aman untuk sekarang:** Simpan repositori GitHub dalam status **Private** untuk gambar kerja detail bubut & skematik akhir, dan di video medsos PKM cukup tampilkan wujud luar + demo hasil tanpa membedah seluruh gambar toleransi pemesinan sebelum kamu berkonsultasi dengan **Sentra KI / LPPM Telkom University Surabaya**.

---

## 5. Draf Awal Ide Klaim Paten Sederhana *(Untuk Disimpan & Dimatangkan Bareng Sentra KI Tel-U)*

**Klaim Mandiri (Contoh Kerangka):**
> *Suatu perangkat portabel celup multifungsi untuk skrining multiparameter mutu minyak goreng, dicirikan oleh integrasi pada satu batang celup tahan panas (`Stainless Steel 316`) yang memisahkan mutlak zona celup basah dari zona elektronika kering di gagang atas, terdiri dari: (a) sensor dielektrik koaksial berupa pipa luar berlubang sirkulasi samping enam buah dan as inti konsentris berpenyekat dua cincin `PTFE` terhubung melalui kapasitor pemblokir arus searah (`DC-blocking`) ke osilator CMOS berdeteksi macet (*stall*) untuk kontaminasi air; (b) celah optik transmisi terbuka berukuran `5 mm` di bawah zona koaksial memuat pemancar cahaya tampak dan fotodioda bening bersegel epoksi tahan panas yang dioperasikan dengan pengurangan cahaya lingkungan aktif (`V_ON − V_OFF`); (c) sensor suhu digital kedap air pada ujung paling bawah sebagai kompensasi suhu otomatis dan pengaman termal (`30°C–80°C`); serta (d) unit pemroses mikrokontroler tertanam yang memadukan ketiga sinyal menggunakan rasio koreksi silang dielektrik-optik untuk membedakan minyak berbumbu gelap layak pakai, degradasi polar (`%FFA`/`%TPM`), zona oksidasi, dan anomali kontaminasi air secara luring.*

