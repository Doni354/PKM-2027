# MINYCEK: PERANGKAT PORTABEL SKRINING DEGRADASI MINYAK GORENG BERBASIS FUSI DIELEKTRIK-OPTIK DAN EDGE MACHINE LEARNING UNTUK KEAMANAN PANGAN UMKM

---

# BAB 1. PENDAHULUAN

## 1.1 Latar Belakang

Penyakit Tidak Menular (PTM) menjadi penyebab utama kematian global dan nasional. Data *World Health Organization* (WHO) tahun 2022 mencatat penyakit kardiovaskular (*cardiovascular diseases*, CVD) merenggut **19,8 juta jiwa/tahun** (32% kematian global), meningkat dari 17,9 juta jiwa pada tahun 2019 (World Health Organization, 2025). Di Indonesia, PTM menyumbang **74% dari seluruh kematian** pada data tahun 2022, didominasi oleh **CVD (35%)** dan **kanker (14%)** (World Health Organization, 2022). Pola konsumsi pangan berisiko memperburuk beban ini: Survei Kesehatan Indonesia (SKI) 2023 menunjukkan **37,4%** penduduk usia $\ge 3$ tahun mengonsumsi gorengan atau makanan berlemak setiap hari dan **51,7%** sebanyak 1–6 kali/minggu (total **89,1%** rutin), beriringan dengan tingginya prevalensi hipertensi nasional sebesar **30,8%** pada 2023 (34,1% pada Riskesdas 2018) (Kementerian Kesehatan Republik Indonesia, 2024).

*`[Gambar 1. (A) Proporsi Kematian PTM Indonesia (WHO, data 2022) dan (B) Pola Konsumsi Gorengan Nasional (SKI Kemenkes RI, data 2023) — Donut & Pie Chart]`*

Risiko kesehatan tersebut melonjak tajam ketika pangan digoreng menggunakan minyak yang dipanaskan berulang di atas $180^\circ\text{C}$, yang memicu hidrolisis, oksidasi, dan polimerisasi termal pembentuk asam lemak bebas (*free fatty acids*, FFA), peroksida, senyawa polar total (*total polar materials*, TPM), aldehida polar, serta *polycyclic aromatic hydrocarbons* (PAHs). Meta-analisis *Heart* oleh Qin *et al.* (2021) membuktikan konsumsi tinggi makanan gorengan meningkatkan risiko **penyakit jantung koroner sebesar 22% (`RR 1,22`)**, **kejadian kardiovaskular mayor 28% (`RR 1,28`)**, dan **gagal jantung 37% (`RR 1,37`)**. Secara patofisiologis, minyak nabati teroksidasi memicu stres oksidatif, disfungsi endotel, hipertensi, dan aterosklerosis (Ng *et al.*, 2014). Akumulasi PAH dan aldehida juga bersifat genotoksik, mutagenik, dan memicu karsinogenesis hingga metastasis kanker (Ganesan, Sukalingam dan Xu, 2019; Ganesan dan Xu, 2020), diperkuat meta-analisis 23 studi (9.411 kasus) bahwa paparan asap minyak goreng meningkatkan risiko kanker paru hampir dua kali lipat (`OR 1,98`) (Jia *et al.*, 2018).

*`[Gambar 2. Forest Plot Meta-Analisis Risiko Penyakit Kardiovaskular & Kanker pada 95% Confidence Interval (Qin et al., 2021; Jia et al., 2018)]`*

Di wilayah Surabaya dan Sidoarjo, praktik penggorengan berulang terbukti melampaui baku mutu **SNI 7709:2019** (batas FFA $\le 0{,}30\%$, peroksida $\le 10\text{ mek O}_2/\text{kg}$, kadar air $\le 0{,}10\%$; Badan Standardisasi Nasional, 2019). Pengujian laboratorium di Rungkut Surabaya menemukan **100% (5/5 sampel)** minyak bekas pedagang penyetan melewati batas FFA SNI (Fanani dan Ningsih, 2018); studi di Jl. Gubeng Surabaya Timur mencatat **40% (2/5 pedagang)** mencapai FFA `0,39%–0,51%` (Hikmah, 2024); dan studi pedagang pecel lele di Buduran Sidoarjo membuktikan FFA melampaui SNI sejak penggorengan ke-4 dan ke-6 (Ayudia dan Ulfah, 2025). Uji statistika Hutajulu, Nurjazuli dan Wahyuningsih (2020) menegaskan suhu tinggi ($p = 0{,}006$) dan pH ($p = 0{,}038$) signifikan mempercepat degradasi tersebut.

*`[Gambar 3. (A) Kadar ALB Pedagang Surabaya vs SNI 7709:2019 dan (B) Signifikansi Statistika Suhu & pH (−log10 p-value)]`*

Alat uji standar industri ***testo 270*** buatan **Testo SE & Co. KGaA** ($\pm 2{,}0\%\text{ TPM}$) berharga Rp16.000.000–Rp19.000.000/unit dan bekerja *stand-alone* tanpa pencatatan digital (Testo SE & Co. KGaA, 2024), sedangkan prototipe ekonomis berbasis sensor warna tunggal seperti `TCS3200` (Dendi, Sugiarto dan Wiharso, 2024) rentan bias warna bumbu gelap serta kontaminasi air. Untuk menjawab celah ini, program PKM-KC ini—yang mengunci **Tema 2: Kesehatan dan Gizi Masyarakat**—mengembangkan **MINYCEK**, *portable hybrid soft-sensor* 3-in-1 ekonomis ($\pm\text{Rp650.000/unit}$) berbasis fusi dielektrik–optik–suhu dan ***Multi-Output Edge Machine Learning*** luring pada `ESP32` untuk skrining profil mutu 4 parameter utuh dari minyak baru (SNI) hingga jelantah (`%TPM`), terintegrasi aplikasi pendamping **`MinyCek`** (BLE/Wi-Fi) sebagai perangkat skrining cepat lapangan (*rapid screening*), bukan pengganti uji sertifikasi resmi laboratorium pangan.

## 1.2 Rumusan Masalah
1. Bagaimana merancang ujung sensor celup 3-in-1 tahan panas ($30^\circ\text{C–}80^\circ\text{C}$) yang memadukan kanal dielektrik koaksial, optik transmisi, dan suhu agar tahan terhadap bias bumbu gelap maupun kontaminasi air?
2. Bagaimana membangun *pipeline Edge Machine Learning* luring pada `ESP32` terkalibrasi 4 parameter laboratorium terakreditasi KAN (FFA, bilangan peroksida, kadar air, dan `%TPM`) yang terintegrasi aplikasi **`MinyCek`** melalui BLE/Wi-Fi?
3. Bagaimana memvalidasi keandalan teknis dan penerimaan pengguna (UEQ-S) secara langsung pada pelaku UMKM kuliner Surabaya?

## 1.3 Tujuan
1. Mewujudkan prototipe tongkat celup 3-in-1 tahan panas tanpa PCB tercelup yang membedakan 4 kondisi minyak: *Layak* (termasuk bumbu gelap sehat), *Waspada*, *Jelantah*, dan *Anomali Air*.
2. Menghasilkan *firmware Edge Machine Learning* luring ($<10$ detik) terkalibrasi Lab KAN yang tersinkronisasi dengan aplikasi **`MinyCek`** (riwayat uji, edukasi keamanan pangan, dan rekomendasi penyaluran jelantah ke BSIS/pengepul).
3. Menuntaskan uji keandalan teknis serta uji coba terbatas pada 5–10 UMKM kuliner Surabaya.

## 1.4 Manfaat
1. **Kesehatan Masyarakat:** Menekan paparan pangan tergoreng minyak jelantah beracun pemicu CVD, hipertensi, dan kanker.
2. **Pelaku UMKM Kuliner:** Mencegah kerugian salah buang minyak bumbu yang masih layak sekaligus mengarahkan jelantah rusak ke jalur ekonomi sirkular BSIS.
3. **Pengembangan IPTEK:** Menyediakan referensi fusi multisensor ekonomis dan *Edge Machine Learning* keamanan pangan.

## 1.5 Target Luaran
Luaran wajib mencakup: (1) Laporan Kemajuan; (2) Laporan Akhir; (3) Prototipe fungsional siap uji beserta video prototipe; dan (4) Akun media sosial aktif beriklan (*ads*) sesuai jadwal pada Tabel 1. Potensi luaran tambahan berupa artikel ilmiah serta Hak Kekayaan Intelektual (Hak Cipta *firmware*, model *Edge-ML*, dan aplikasi **`MinyCek`**, serta potensi Paten Sederhana ujung celup 3-in-1).

**Tabel 1.** Jadwal Pengiklanan Wajib Media Sosial PKM-KC

| Tahap Unggahan | Jadwal Target | Fokus Konten Publikasi |
| :--- | :--- | :--- |
| Unggahan Ber-Ads 1 | Bulan 1 (Minggu 3) | Edukasi risiko kesehatan minyak jelantah & konsep prototipe |
| Unggahan Ber-Ads 2 | Bulan 3 (Minggu 1) | Progres fabrikasi probe 3-in-1, kalibrasi Lab KAN, & *Edge-ML* |
| Unggahan Ber-Ads 3 | Bulan 4 (Minggu 2) | Demo hasil prototipe, aplikasi `MinyCek`, & uji coba UMKM Surabaya |

---

# BAB 2. TINJAUAN PUSTAKA

## 2.1 Baku Mutu Kimia–Fisis Minyak Goreng dan Prinsip Fusi Sensor 3-in-1
Degradasi termal minyak nabati mengubah struktur trigliserida non-polar ($\varepsilon_r \approx 2{,}81\text{–}3{,}20$) menjadi senyawa polar ($\varepsilon_r$ melonjak hingga $4{,}67$, naik $+63{,}5\%$) seiring meningkatnya FFA, peroksida, dan TPM (Šegatin, Žontar dan Ulrih, 2020; Usman, Rahman dan Papilaya, 2023). Ambang penolakan keamanan pangan internasional ditetapkan pada $\text{TPM} \ge 24\%\text{–}25\%$ (Šegatin, Žontar dan Ulrih, 2020), sedangkan SNI 7709:2019 mengatur batas kimia domestik (Tabel 2).

**Tabel 2.** Parameter Mutu Kimia–Fisis Minyak Goreng dan Dasar Deteksi Multisensor

| Parameter | Minyak Baru (SNI) | Ambang Rusak / Anomali | Kanal Sensor & Peran dalam Sistem |
| :--- | :---: | :---: | :--- |
| **FFA / ALB** (SNI 7709:2019) | $\le 0{,}30\%$ | $> 0{,}30\%$ | Regresi kuantitatif *Edge-ML* (`%FFA`) berjangkar Lab KAN |
| **Bilangan Peroksida & Air** | $\le 10\text{ mek/kg}$; Air $\le 0{,}1\%$ | $> 10\text{ mek/kg}$; Air $> 0{,}1\%$ | Zona oksidasi dini (PV non-monotonik) & deteksi ambang air ($\varepsilon_r \approx 80$) |
| **`%TPM` & Konstanta Dielektrik** | $< 24\%$; $\varepsilon_r \approx 2{,}8\text{–}3{,}2$ | $\ge 24\text{–}25\%$; $\varepsilon_r > 3{,}5\text{–}4{,}67$ | Elektroda koaksial `SS316`–`PTFE` + `IC TLC555` → regresi kuantitatif `%TPM` |
| **Transmitansi Optik** | Jernih (tinggi) | Keruh/gelap (bumbu atau polimer) | LED–fotodioda $5\text{ mm}$ (koreksi silang bias bumbu gelap) |
| **Suhu Minyak ($T_{\text{oil}}$)** | $30^\circ\text{C–}80^\circ\text{C}$ (kerja) | $< 30^\circ\text{C}$ atau $> 80^\circ\text{C}$ | `DS18B20` (ATC & *thermal guard* > titik beku sawit) |

*`[Gambar 4. (A) Pergeseran εr Minyak Baru vs Jelantah dan (B) Bukti Koefisien Determinasi R² Literatur vs Target Usulan R² ≥ 0,85]`*

Khaled, Aziz dan Rokhani (2015) serta Liu *et al.* (2019) membuktikan sensor kapasitif portabel memprediksi `%TPM` secara akurat ($R^2 = 0{,}83\text{–}0{,}95$) terhadap *testo 270*, sementara Misto, Muhtarom dan Supriyadi (2019) memvalidasi konversi kapasitansi ke frekuensi secara ekonomis memakai multivibrator `IC 555`. Fusi serentak kanal dielektrik, optik transmisi, dan suhu menutup titik buta sensor tunggal: dielektrik tunggal terdistorsi suhu dan cipratan air ($\varepsilon_r \approx 80$), sedangkan optik tunggal seperti `TCS3200` (Dendi, Sugiarto dan Wiharso, 2024) keliru memvonis minyak bumbu gelap yang sehat.

## 2.2 *State of the Art*, *Edge Machine Learning*, dan Aplikasi `MinyCek`
Pemetaan non-linear multisensor membutuhkan pemodelan cerdas. Patil *et al.* (2023) membuktikan *supervised machine learning* pada sinyal kelistrikan minyak mampu memprediksi TPC/TPM dengan $R^2 = 0{,}93\text{–}0{,}97$ melintasi 6 jenis minyak dan 52 titik goreng. Prototipe ini mengadaptasinya menjadi ***Edge Machine Learning*** luring di `ESP32` (regresi polinomial + *Decision Tree* 4 kelas ditranspilasi ke C++ statis) dengan fitur koreksi silang suhu–optik–dielektrik, lalu menyinkronkan log ke aplikasi **`MinyCek`** (riwayat harian, edukasi kesehatan, rekomendasi setor BSIS). Evaluasi penerimaan pengguna mengacu pada *Short User Experience Questionnaire* (UEQ-S) 8 butir (Schrepp, Hinderks dan Thomaschewski, 2017). Posisi kebaruan dirangkum dalam *State of the Art* pada Tabel 3.

**Tabel 3.** *State of the Art* Penelitian Terdahulu dan Produk Eksisting vs Prototipe Usulan

| Studi / Produk | Metode Sensor & Pemrosesan | Capaian Utama | Keterbatasan vs Prototipe Usulan |
| :--- | :--- | :--- | :--- |
| Khaled, Aziz dan Rokhani (2015) | Elektroda IDE kapasitif + LCR meter | $R^2 = 0{,}83\text{–}0{,}90$ terhadap TPC | Memerlukan LCR meter lab; tanpa koreksi bumbu & aplikasi |
| Liu *et al.* (2019) | Sensor dielektrik portabel | Prediksi `%TPM` kuat ($R^2 \le 0{,}95$) | Tanpa fusi optik pemisah bumbu/air & tanpa log aplikasi |
| Misto, Muhtarom dan Supriyadi (2019) | Kapasitif + multivibrator `IC 555` | Deteksi $\varepsilon_r$ ekonomis | Belum tongkat celup tahan panas, tanpa *ML* & tanpa suhu |
| Patil *et al.* (2023) | Impedansi + *supervised ML* | $R^2 = 0{,}93\text{–}0{,}97$ lintas 6 minyak | Skala instrumen lab; belum tertanam (*edge*) & non-UMKM |
| Dendi, Sugiarto dan Wiharso (2024) | Sensor warna `TCS3200` + *Fuzzy* | Klasifikasi warna minyak murah | Bias berat pada bumbu gelap; tidak mendeteksi air/polaritas |
| *testo 270* (Testo SE & Co. KGaA, 2024) | Kapasitif dielektrik + PTC | Standar industri ($\pm 2{,}0\%\text{ TPM}$) | Harga Rp16–19 juta; *stand-alone* tanpa aplikasi/sirkular |
| **Prototipe Usulan + `MinyCek`** | ***Hybrid Soft-Sensor* 3-in-1 + *Edge-ML* C++ `ESP32` + BLE/Wi-Fi** | **4 parameter & 4 kelas $<10\text{ dtk}$, $\pm\text{Rp650 rb}$** | **Minyak baru SNI s.d. jelantah `%TPM`, tahan bumbu/air, + App `MinyCek`** |

---

# BAB 3. TAHAP PELAKSANAAN

## 3.1 Pengumpulan Data Sekunder dan Alur Konstruksi
Tahap awal menghimpun data sekunder: baku mutu SNI 7709:2019, *datasheet* komponen (*testo 270*, `ESP32`, `TLC555`, `DS18B20`), literatur klinis/sensor, serta pemetaan kebiasaan goreng UMKM dan direktori titik setor jelantah Surabaya (BSIS, UCollect, pengepul biodiesel). Seluruh konstruksi dijalankan luring selama 4 bulan di laboratorium Telkom University Surabaya dan mitra uji eksternal mengikuti Gambar 5.

*`[Gambar 5. Bagan Alir Empat Tahap Konstruksi dan Validasi Prototipe PKM-KC]`*

## 3.2 Desain Perangkat Keras 3-in-1, *Pipeline Edge-ML*, dan Aplikasi `MinyCek`
Sistem dibangun berarsitektur *end-to-end* yang memadukan rekayasa ujung celup tahan panas (Gambar 6) dengan kecerdasan perangkat lunak tertanam dan aplikasi **`MinyCek`** (Gambar 7):

1. **Ujung Sensor Celup 3-in-1, Daya Stabil & SOP Lapangan (0% PCB Tercelup):** Pipa luar `SS316` ($\varnothing 12\text{ mm}$, 6 lubang sirkulasi $\varnothing 4\text{ mm}$ agar minyak bebas gelembung) dan as inti `SS316` ($\varnothing 6\text{ mm}$, potong $55\text{ mm}$, zona aktif $45\text{ mm}$) dipisahkan 2 cincin penyekat `PTFE` ($260^\circ\text{C}$) dihubungkan kabel `RG174` pendek ($\le 12\text{ cm}$) melalui kapasitor *DC-blocking* `NP0/C0G` $100\text{ pF}$ ke IC osilator CMOS `TLC555CP` DIP-8 (`GPIO 4 PCNT` + deteksi *stall* air). Celah optik $5\text{ mm}$ memuat `LED` putih $5\text{ mm}$ (PWM `GPIO 25`) dan fotodioda bening $5\text{ mm}$ (`ADC1 GPIO 34`, *ambient subtraction* $V_{\text{ON}} - V_{\text{OFF}}$) bersegel epoksi bening $120^\circ\text{C}$, didampingi probe suhu `DS18B20` *waterproof* (`GPIO 5`). Casing gagang PETG kering menampung `ESP32 WROOM-32`, `OLED 0,96"`, 3 LED status, *buzzer*, serta `18650` + `TP4056 USB-C` + *boost converter* **`MT3608 5,0 V`** ke `VIN` (anti-*brownout*). Rentang kerja dikunci $30^\circ\text{C–}80^\circ\text{C}$ (di atas titik beku parsial sawit $\sim 20\text{–}24^\circ\text{C}$ dan aman bagi epoksi $120^\circ\text{C}$), dilakukan saat *pre-heating* pagi atau *sampling* 1 sendok sayur ($\pm 50\text{ mL}$) didiamkan 2–3 menit (Lampiran 5).
2. ***Pipeline Multi-Output Edge-ML* & Tampilan OLED/LED (`ESP32`, $<10$ Detik):** (i) *Trimmed moving average* 20 sampel; (ii) *Thermal guard* $30^\circ\text{C–}80^\circ\text{C}$; (iii) 4 fitur ($\Delta f_{\text{comp}}(T_{\text{oil}})$, $A_{\text{opt}}$ bebas cahaya lingkungan, $T_{\text{oil}}$, dan $R_{\text{cross}} = \Delta f_{\text{comp}} / (A_{\text{opt}} + \epsilon)$); (iv) *Hybrid Soft-Sensor* C++ statis: Regresi Polinomial ganda (`%FFA` SNI & `%TPM` polar) + *Decision Tree* 4 kelas sekaligus memetakan status Kadar Air (*Normal* vs *Anomali Air* $\varepsilon_r \approx 80$) dan Zona Oksidasi/Peroksida (*Rendah / Waspada Dini / Tinggi*); serta (v) Layar OLED 2 halaman (H1: suhu, status, `%FFA`, `%TPM`; H2: 4 parameter) + 3 LED (Hijau/Kuning/Merah) + *buzzer* dan *ring buffer* 200 log NVS.
3. **Komunikasi BLE/Wi-Fi & Aplikasi Pendamping `MinyCek`:** Sinkronisasi JSON ringkas (`{id, ffa, tpm, air, oks, cls, temp}`) via BLE GATT hemat daya (*fallback* Wi-Fi lokal) ke aplikasi PWA *offline-first* **`MinyCek`** (tanpa biaya server) berisi 4 modul: dasbor 4 parameter non-teknis, grafik tren harian per wajan, edukasi keamanan pangan, serta direktori rekomendasi penyaluran jelantah ke BSIS/pengepul Surabaya.

*`[Gambar 6. (a) Wujud 3D Tongkat Celup dan (b) Breakdown Ujung Sensor 3-in-1 (SS316–PTFE–Epoksi)]`*
*`[Gambar 7. Blueprint Antarmuka 4 Modul Aplikasi Pendamping UMKM 'MinyCek' (Offline-First BLE/Wi-Fi)]`*

## 3.3 Validasi Eksternal Lab KAN, Uji Statistika, dan Evaluasi UMKM
Pengujian kimia diserahkan ke validator eksternal **BB Labkesmas Surabaya (eks BBLK) dan/atau BSPJI / UPT PSMB-LT Surabaya (KAN ISO/IEC 17025)** untuk **4 parameter mutu utuh** pada **3 sampel jangkar utama** (`S1` baru 0×, `S4` bumbu gelap 2×, `S5` jelantah >8×): **FFA** & **`%TPM`** (jangkar regresi kuantitatif; apabila uji kromatografi `%TPM` melebihi pagu di satu balai, `%TPM` divalidasi paralel memakai alat ukur TPM standar terkalibrasi), **Bilangan Peroksida** (validasi zona oksidasi dini karena sifat peroksida non-monotonik pada pemanasan lanjut), dan **Kadar Air** (*baseline* kering pemisah *Anomali Air*). Pencampuran gravimetrik `S1:S5` (5 rasio) pada 5 suhu aman ($35\text{–}75^\circ\text{C}$) $\times 5$ ulangan plus `S4`, kontrol air $1\text{–}3\%$, dan sampel UMKM membentuk **170 titik data**, diuji pada **Python (`scipy.stats`)**: (1) **Shapiro–Wilk**; (2) **Pearson ($r$) / Spearman ($\rho$) & regresi ($R^2$, $p < 0{,}05$)** terhadap FFA & `%TPM`; (3) **One-Way ANOVA / Kruskal–Wallis ($\alpha = 0{,}05$)** antar-4 kelas; serta (4) ***Confusion Matrix*, *Macro F1-Score*, dan UEQ-S** pada 5–10 UMKM Surabaya (Tabel 4).

**Tabel 4.** Indikator Pengujian Keandalan dan Uji Statistika Sistem Terpadu

| Kategori Uji | Parameter & Uji Statistika | Ambang Batas Target | Metode Validasi |
| :--- | :--- | :---: | :--- |
| **Korelasi & Regresi** | Pearson $r$/Spearman $\rho$, $R^2$, MAE, $p$-value | $|r| \ge 0{,}90$; $R^2 \ge 0{,}85$; $p < 0{,}05$; $\text{MAE} \le 0{,}05\%\text{ FFA}$ & $\le 2{,}0\%\text{ TPM}$ | *5-fold CV* 170 data tervalidasi 4 param KAN |
| **Beda Kelas & Klasifikasi** | ANOVA/Kruskal–Wallis, Akurasi, *Macro F1* | $p < 0{,}05$; Akurasi $\ge 85\%$; bias bumbu $< 10\%$ | Uji buta 30 sampel (bumbu & air) |
| **Kecepatan & Presisi** | Waktu respons & RSD | $< 10\text{ dtk}$; $\text{RSD} < 3\%$ | 10 pengukuran berulang pada $55^\circ\text{C}$ |
| **Ketahanan Ujung Celup** | Kedap cairan & stabilitas daya 5V | Resistansi `OL`; 0 *brownout* `MT3608` | Uji celup minyak $75^\circ\text{C}$ selama 15 menit |
| **Sinkronisasi `MinyCek`** | Sukses kirim log & latensi | $\ge 95\%$; latensi $< 3\text{ dtk}$ | 50 siklus BLE GATT & *fallback* Wi-Fi |
| **Penerimaan UMKM** | *Task completion* & skor UEQ-S | $\ge 90\%$ sukses; UEQ-S *Good* | Uji coba terbatas 5–10 UMKM Surabaya |

---

# BAB 4. BIAYA DAN JADWAL KEGIATAN

## 4.1 Anggaran Biaya
Total anggaran sebesar **Rp8.000.000,00** (Belmawa Rp7.500.000,00 + Pendamping PT Rp500.000,00), dengan komposisi operasional **86,88%** ($\ge 80\%$), harga satuan seluruh item $< \text{Rp400.000}$ untuk 3 unit mekanik `SS316–PTFE` (iterasi panas, final Lab KAN/UMKM, cadangan PKP2) + 1 set cadangan modul elektronika, cetak 3D via lab kampus, serta **Rp0 alat permanen, server/hosting, honorarium, konsumsi, dan kuota pribadi tim** (Tabel 5; rincian justifikasi pada Lampiran 2).

**Tabel 5.** Rekapitulasi Rencana Anggaran Biaya

| No | Jenis Pengeluaran | Sumber Dana | Besaran Dana (Rp) | Persentase |
| :-: | :--- | :--- | :---: | :---: |
| 1 | Bahan habis pakai (maks. 60%) | Belmawa / PT | 4.060.000 / 500.000 | 57,00% |
| 2 | Sewa dan jasa (Uji Lab KAN 4 param Rp975 rb + jasa bubut & PCB Rp225 rb; maks. 15%) | Belmawa / PT | 1.200.000 / 0 | 15,00% |
| 3 | Transportasi lokal Surabaya (maks. 30%) | Belmawa / PT | 1.400.000 / 0 | 17,50% |
| 4 | Lain-lain (ads medsos Rp450 rb + dokumen SNI/publikasi Rp390 rb; maks. 15%) | Belmawa / PT | 840.000 / 0 | 10,50% |
| | **Jumlah** | **Belmawa 7.500.000 + PT 500.000** | **8.000.000** | **100,00%** |

## 4.2 Jadwal Kegiatan
Pelaksanaan kegiatan selama 4 bulan disajikan pada Tabel 6.

**Tabel 6.** Jadwal Kegiatan Pelaksanaan Program

| No | Jenis Kegiatan | Bln 1 | Bln 2 | Bln 3 | Bln 4 | Penanggung Jawab |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | Data sekunder, observasi UMKM, desain arsitektur, & pengadaan RAB | █ | | | | Syahril, Doni & Arthes |
| 2 | Pemesinan `SS316`–`PTFE`, *epoxy potting*, & cetak 3D *casing* PETG | █ | █ | | | Daffa & Doni |
| 3 | Perakitan `TLC555`/PCB, *firmware* `ESP32`, & protokol BLE/Wi-Fi | | █ | | | Daffa & Doni |
| 4 | Pengambilan sampel UMKM Surabaya & uji resmi Lab KAN (SNI) | | █ | █ | | Syahril & Daffa |
| 5 | Pelatihan *Edge-ML*, uji statistika (Pearson/ANOVA), & transpilasi C++ | | | █ | | Doni & Arthes |
| 6 | Pengembangan UI/App `MinyCek` & uji coba UEQ-S 5–10 UMKM | | | █ | █ | Daffa & Nathania |
| 7 | Publikasi medsos ber-*ads*, video prototipe, & pelaporan akhir | █ | █ | █ | █ | Nathania & Syahril |

---

# DAFTAR PUSTAKA

*(25 Pustaka Terverifikasi — Gaya Harvard Seragam, Semua Penulis Lengkap, Tanpa `et al.`/`dkk`)*

1. Amadea, A., Syifa, N.R. dan Kusumaningrum, H. (2024) 'Strategi Komunikasi Pemasaran BSIS untuk Meningkatkan Penjualan Minyak Jelantah Selama Bulan Ramadhan Melalui Media Sosial', *RELASI: Jurnal Penelitian Komunikasi*, 4(3), hlm. 37–52. doi:10.69957/relasi.v4i03.1617.
2. Ayudia, I. dan Ulfah, M. (2025) 'Evaluation of The Chemical Quality of Palm Cooking Oil Resulting from Repeated Use by Pecel Lele Vendors in Buduran District, Sidoarjo', *Food Scientia: Journal of Food Science and Technology*, 5(2), hlm. 111–122. doi:10.33830/fsj.v5i2.14535.2025.
3. Badan Standardisasi Nasional (2019) *SNI 7709:2019 Minyak Goreng Sawit*. Jakarta: Badan Standardisasi Nasional.
4. Dendi, D., Sugiarto, B. dan Wiharso, T.A. (2024) 'Prototype Alat Pendeteksi Kualitas Minyak Goreng Kelapa Sawit Menggunakan Sensor TCS3200 dan Metode Fuzzy Logic', *Jurnal FUSE-Teknik Elektro*, 3(2), hlm. 79–84. doi:10.52434/jft.v3i2.3391.
5. Fanani, N. dan Ningsih, E. (2018) 'Analisis Kualitas Minyak Goreng Habis Pakai yang Digunakan oleh Pedagang Penyetan di Daerah Rungkut Surabaya Ditinjau dari Kadar Air dan Kadar Asam Lemak Bebas (ALB)', *Jurnal IPTEK*, 22(2), hlm. 59–66. doi:10.31284/j.iptek.2018.v22i2.436.
6. Ganesan, K., Sukalingam, K. dan Xu, B. (2019) 'Impact of consumption of repeatedly heated cooking oils on the incidence of various cancers—A critical review', *Critical Reviews in Food Science and Nutrition*, 59(3), hlm. 488–505. doi:10.1080/10408398.2017.1379470.
7. Ganesan, K. dan Xu, B. (2020) 'Deep frying cooking oils promote the high risk of metastases in the breast—A critical review', *Food and Chemical Toxicology*, 144, 111648. doi:10.1016/j.fct.2020.111648.
8. Hikmah (2024) *Identifikasi Asam Lemak Bebas dalam Minyak Jelantah dari Pedagang di Kawasan Surabaya Timur*. Karya Tulis Ilmiah. Surabaya: Akademi Farmasi Surabaya.
9. Hutajulu, E.C., Nurjazuli, N. dan Wahyuningsih, N.E. (2020) 'Hubungan Jenis Minyak Goreng, Suhu, dan pH terhadap Kadar Asam Lemak Bebas pada Minyak Goreng Pedagang Penyetan', *Media Kesehatan Masyarakat Indonesia (MKMI)*, 19(5), hlm. 375–378. doi:10.14710/mkmi.19.5.375-378.
10. Jia, P.L., Zhang, C., Yu, J.J., Xu, C., Tang, L. dan Sun, X. (2018) 'The risk of lung cancer among cooking adults: a meta-analysis of 23 observational studies', *Journal of Cancer Research and Clinical Oncology*, 144(2), hlm. 229–240. doi:10.1007/s00432-017-2547-7.
11. Kementerian Kesehatan Republik Indonesia (2024) *Survei Kesehatan Indonesia (SKI) 2023 dalam Angka*. Jakarta: Badan Kebijakan Pembangunan Kesehatan Kementerian Kesehatan Republik Indonesia.
12. Khaled, A.Y., Aziz, S.A. dan Rokhani, F.Z. (2015) 'Capacitive sensor probe to assess frying oil degradation', *Information Processing in Agriculture*, 2(3–4), hlm. 142–148. doi:10.1016/j.inpa.2015.07.002.
13. Liu, M., Qin, X., Chen, Z., Tang, L., Borom, B., Cao, N., Barnes, D., Cheng, K., Chen, J., Wang, T. dan Rao, J. (2019) 'Frying Oil Evaluation by a Portable Sensor Based on Dielectric Constant Measurement', *Sensors*, 19(24), 5375, hlm. 1–11. doi:10.3390/s19245375.
14. Misto, Muhtarom, Y.A. dan Supriyadi (2019) 'Pengukuran Karakteristik Dielektrik Minyak Goreng Berdasarkan Lama Pemanasan Menggunakan Rangkaian Sederhana Multivibrator IC 555', *Jurnal Teknik Elektro dan Komputasi (ELKOM)*, 1(1), hlm. 1–9. doi:10.32528/elkom.v1i1.2177.
15. Ng, C.Y., Leong, X.F., Masbah, N., Adam, S.K., Kamisah, Y. dan Jaarin, K. (2014) 'Heated vegetable oils and cardiovascular disease risk factors', *Vascular Pharmacology*, 61(1), hlm. 1–9. doi:10.1016/j.vph.2014.02.004.
16. Patil, A.C., Mugilvannan, A.K., Liang, J., Jiang, Y.-R. dan Elejalde, U. (2023) 'Machine learning-based predictive analysis of total polar compounds (TPC) content in frying oils: A comprehensive electrochemical study of 6 types of frying oils with various frying timepoints', *Food Chemistry*, 419, 136053. doi:10.1016/j.foodchem.2023.136053.
17. Qin, P., Zhang, M., Han, M., Liu, D., Luo, X., Xu, L., Zeng, Y., Chen, Q., Wang, T., Chen, X., Zhou, Q., Li, Q., Qie, R., Wu, X., Li, Y., Zhang, Y., Wu, Y., Hu, D. dan Hu, F. (2021) 'Fried-food consumption and risk of cardiovascular disease and all-cause mortality: a meta-analysis of observational studies', *Heart*, 107(19), hlm. 1567–1575. doi:10.1136/heartjnl-2020-317883.
18. Santoso, N.I., Sugiarti, T. dan Arisandi, A. (2022) 'Strategi Pemberdayaan Masyarakat dalam Pemanfaatan Limbah Minyak Jelantah di Kelurahan Sambikerep Kecamatan Sambikerep Kota Surabaya', *Amalee: Indonesian Journal of Community Research and Engagement*, 3(2), hlm. 377–391. doi:10.37680/amalee.v3i2.2035.
19. Schrepp, M., Hinderks, A. dan Thomaschewski, J. (2017) 'Design and Evaluation of a Short Version of the User Experience Questionnaire (UEQ-S)', *International Journal of Interactive Multimedia and Artificial Intelligence (IJIMAI)*, 4(6), hlm. 103–108. doi:10.9781/ijimai.2017.09.001.
20. Šegatin, N., Žontar, T.P. dan Ulrih, N.P. (2020) 'Dielectric Properties and Dipole Moment of Edible Oils Subjected to "Frying" Thermal Treatment', *Foods*, 9(7), 900, hlm. 1–17. doi:10.3390/foods9070900.
21. Sudaryadi, Panghegar, F., Kristiastomo, T., Radhiansyah, T. dan Widyarini, P. (2022) *Identifikasi Potensi Ketersediaan dan Model Pengumpulan Minyak Jelantah dari Rumah Tangga dan Usaha Mikro untuk Bahan Baku Biodiesel: Studi Lima Kota di Pulau Jawa dan Bali*. Jakarta: Traction Energy Asia.
22. Testo SE & Co. KGaA (2024) *Cooking oil tester testo 270: Technical Data Sheet*. Titisee-Neustadt: Testo SE & Co. KGaA.
23. Usman, Y., Rahman, R. dan Papilaya, E. (2023) 'Analisis Perbandingan Nilai Konstanta Dielektrik dari Minyak Goreng Kemasan, Minyak Goreng Curah dan Minyak Jelantah', *Jurnal Fisika Papua*, 2(2), hlm. 114–119. doi:10.31957/jfp.v2i2.81.
24. World Health Organization (2022) *Invisible numbers: the true extent of noncommunicable diseases and what to do about them*. Geneva: World Health Organization.
25. World Health Organization (2025) *Cardiovascular diseases (CVDs) Fact Sheet*. Geneva: World Health Organization. Tersedia di: https://www.who.int/news-room/fact-sheets/detail/cardiovascular-diseases-(cvds).

