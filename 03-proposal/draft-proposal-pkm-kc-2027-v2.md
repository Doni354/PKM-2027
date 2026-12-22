<!-- CATATAN REVIEW INTERNAL (HAPUS KOTAK INI SEBELUM EKSPOR KE PDF SIMBELMAWA) -->
> **Ringkasan Versi Revisi (v2) — Siap Bimbingan & Finalisasi Simbelmawa:**
> - **Skema:** **PKM-KC 2027**
> - **Penyelarasan Tema Prioritas PKM:** Mengunci **Tema 2 (Kesehatan dan Gizi Masyarakat)** dan **Tema 9 (Pemerataan Ekonomi, Penguatan UMKM, dan Pembangunan IKN)**. *(Catatan Bimbingan Bu Arni: saat unggah Simbelmawa wajib memilih 1 dropdown Tema Utama — diskusikan apakah Tema Utama dikunci pada Tema 2 atau Tema 9).*
> - **Judul Usulan (19 kata, HURUF KAPITAL, Bahasa Indonesia + istilah baku teknologi):**
>   **PROTOTIPE ALAT UJI KELAYAKAN MINYAK GORENG BERBASIS FUSI MULTISENSOR DAN EDGE MACHINE LEARNING TERINTEGRASI APLIKASI UNTUK KEAMANAN PANGAN UMKM**
> - **Pengingat Tim (Panduan PKM-KC Hal. 7 Poin 6):** Susunan 4 mahasiswa S1 Rekayasa Perangkat Lunak disarankan mencakup **minimal 2 angkatan berbeda** agar terjadi pembinaan dan kesinambungan pengusulan PKM.
> - **Aturan Format Wajib ([PKM-KC-2026_fix.pdf](file:///d:/Project/PKM-2027/01-context/PKM-KC-2026_fix.pdf) Hal. 8–9):** Kertas A4, 1 kolom, margin kiri 4 cm, kanan/atas/bawah 3 cm, Times New Roman 12 pt, spasi 1,15, rata kiri–kanan (*justify*), tanpa sampul/pengesahan/ringkasan/abstrak, Bagian Inti (Bab 1 s.d. Daftar Pustaka) maks. **10 halaman**.

---

# DAFTAR ISI

*(Halaman `i` — sudut kanan bawah; disinkronkan otomatis dengan hasil PDF final)*

- **DAFTAR ISI** .................................................................................................................. i
- **DAFTAR GAMBAR** ....................................................................................................... ii
- **DAFTAR TABEL** ........................................................................................................... ii
- **DAFTAR LAMPIRAN** ..................................................................................................... ii
- **BAB 1. PENDAHULUAN** ................................................................................................. 1
  - 1.1 Latar Belakang ........................................................................................................... 1
  - 1.2 Rumusan Masalah ...................................................................................................... 2
  - 1.3 Tujuan ......................................................................................................................... 2
  - 1.4 Manfaat ....................................................................................................................... 2
  - 1.5 Target Luaran ............................................................................................................. 3
- **BAB 2. TINJAUAN PUSTAKA** ......................................................................................... 3
  - 2.1 Degradasi Termal Minyak Goreng dan Konteks UMKM Surabaya ............................. 3
  - 2.2 Prinsip Fusi Multisensor 3-in-1 (Dielektrik, Optik, dan Suhu) .................................. 3
  - 2.3 Arsitektur Edge Machine Learning dan Aplikasi Pendamping UMKM ........................ 4
- **BAB 3. TAHAP PELAKSANAAN** ...................................................................................... 5
  - 3.1 Pengumpulan Data Sekunder, Pemetaan Kebutuhan, dan Alur Program ..................... 5
  - 3.2 Arsitektur Sistem Terpadu: Hardware 3-in-1, Edge-ML, dan Aplikasi ....................... 5
  - 3.3 Protokol Kalibrasi Laboratorium Terakreditasi KAN (SNI 7709:2019) ...................... 7
  - 3.4 Pengujian Keandalan Sistem Terpadu dan Evaluasi Penerimaan UMKM .................... 7
- **BAB 4. BIAYA DAN JADWAL KEGIATAN** ...................................................................... 8
  - 4.1 Anggaran Biaya ........................................................................................................... 8
  - 4.2 Jadwal Kegiatan .......................................................................................................... 8
- **DAFTAR PUSTAKA** ........................................................................................................ 9
- **LAMPIRAN** .................................................................................................................... 11

## DAFTAR GAMBAR

- Gambar 1. Bagan Alir Empat Tahap Konstruksi dan Validasi Prototipe PKM-KC ................. 5
- Gambar 2. Diagram Blok Arsitektur Sistem Terpadu ........................................................... 6
- Gambar L5.1. Wujud Luar Prototipe Tongkat Celup 3-in-1 (Genggam Portabel) .................. 19
- Gambar L5.2. Desain Cutaway Internal Gagang dan Ujung Sensor 3-in-1 ............................ 20

## DAFTAR TABEL

- Tabel 1. Perbandingan Spesifikasi Produk Eksisting dan Prototipe yang Dikembangkan ...... 4
- Tabel 2. Indikator dan Ambang Batas Pengujian Keandalan Sistem Terpadu ....................... 7
- Tabel 3. Rekapitulasi Rencana Anggaran Biaya .................................................................. 8
- Tabel 4. Jadwal Kegiatan Pelaksanaan Program (4 Bulan) .................................................. 8
- Tabel L5.1. Pemetaan Pin ESP32 dan Antarmuka Perangkat Keras ..................................... 20

## DAFTAR LAMPIRAN

- Lampiran 1. Biodata Ketua dan Anggota, serta Dosen Pendamping ..................................... 11
- Lampiran 2. Justifikasi Anggaran Kegiatan ......................................................................... 16
- Lampiran 3. Susunan Tim Pengusul dan Pembagian Tugas ................................................. 17
- Lampiran 4. Surat Pernyataan Ketua Tim Pengusul ............................................................ 18
- Lampiran 5. Gambaran Teknologi yang akan Dikembangkan ............................................... 19
- Lampiran 6. Hasil Uji Periksa Similaritas Proposal ............................................................. 21

---

# BAB 1. PENDAHULUAN

## 1.1 Latar Belakang

Jajanan gorengan, penyetan, dan lauk penggorengan celup (*deep-frying*) merupakan bagian tak terpisahkan dari pola konsumsi pangan harian masyarakat Indonesia. Data Survei Kesehatan Indonesia (SKI) 2023 menunjukkan bahwa 37,4% penduduk usia tiga tahun ke atas mengonsumsi makanan berlemak atau gorengan setiap hari, sedangkan 51,7% lainnya mengonsumsinya 1–6 kali per minggu (Kementerian Kesehatan Republik Indonesia, 2024). Tingginya konsumsi ini menyimpan ancaman kesehatan serius karena banyak pelaku usaha mikro, kecil, dan menengah (UMKM) kuliner masih memakai minyak goreng secara berulang demi menekan biaya operasional. Di Surabaya dan sekitarnya, uji laboratorium terhadap sampel minyak bekas lima pedagang penyetan di kawasan Rungkut membuktikan seluruh sampel melampaui batas mutu SNI ditinjau dari kadar air dan asam lemak bebas (Fanani dan Ningsih, 2018), sedangkan penelitian pada pedagang pecel lele di Sidoarjo mengonfirmasi kadar asam lemak bebas telah melampaui SNI 7709:2019 sejak penggorengan keempat dan keenam (Ayudia dan Ulfah, 2025). Secara toksikologis, pemanasan berulang di atas $180^\circ\text{C}$ memicu hidrolisis, oksidasi, dan polimerisasi termal yang menghasilkan asam lemak bebas (*free fatty acids*, FFA), peroksida, dan senyawa polar total (*total polar materials*, TPM) pemicu stres oksidatif, gangguan kardiovaskular, hingga risiko karsinogenik (Ganesan, Sukalingam dan Xu, 2019).

Di lapangan, pelaku UMKM kuliner juga menghadapi dilema ekonomi dan pengelolaan limbah. Tanpa alat uji cepat yang terjangkau, pedagang menilai kelayakan minyak secara visual dari warna gelap, kekentalan, atau buih. Cara subjektif ini merugikan dari dua sisi: minyak baru yang dipakai menggoreng ayam berbumbu kecap atau rempah gelap kerap dibuang terlalu dini padahal secara kimiawi masih layak, sementara jelantah yang dijernihkan secara fisik tetap mengandung senyawa polar berbahaya. Kajian Traction Energy Asia mencatat potensi limbah jelantah rumah tangga dan usaha mikro nasional mencapai 1,2 juta kiloliter/tahun, dengan Kota Surabaya menempati peringkat ketiga terbesar di Jawa–Bali (hampir 14.000 kiloliter/tahun; rasio usaha mikro 0,32 liter/liter minyak) (Sudaryadi *et al.*, 2022). Meski Surabaya sudah memiliki kanal penyaluran bernilai ekonomi seperti Bank Sampah Induk Surabaya (BSIS) (Santoso, Sugiarti dan Arisandi, 2022; Amadea, Syifa dan Kusumaningrum, 2024), UMKM belum memiliki penanda objektif untuk memutuskan kapan minyak wajib diganti dan disalurkan ke jalur ekonomi sirkular.

Alat ukur standar industri sebenarnya telah tersedia di pasar, yaitu ***testo 270*** buatan **Testo SE & Co. KGaA** (rentang $0{,}0\%\text{–}40{,}0\%\text{ TPM}$, akurasi $\pm 2{,}0\%\text{ TPM}$ berbasis sensor dielektrik) (Testo SE & Co. KGaA, 2024), tetapi harganya Rp16.000.000–Rp19.000.000/unit dan bekerja mandiri (*stand-alone*) tanpa aplikasi riwayat maupun panduan penyaluran jelantah. Di sisi lain, prototipe ekonomis terdahulu umumnya hanya memakai sensor warna atau optik tunggal seperti RGB `TCS3200` (Dendi, Sugiarto dan Wiharso, 2024) yang rawan tertipu warna bumbu gelap dan kontaminasi air. Menjawab celah tersebut, program PKM-KC ini mengembangkan prototipe alat uji kelayakan minyak goreng celup 3-in-1 ekonomis ($\pm\text{Rp410.000/unit}$) berbasis fusi multisensor (dielektrik koaksial, optik transmisi, dan suhu) yang diproses luring oleh *Edge Machine Learning* pada `ESP32` dan terintegrasi Aplikasi Pendamping UMKM via BLE/Wi-Fi. Karya ini mendukung **10 Tema Prioritas PKM 2026**, khususnya **Tema 2 (Kesehatan dan Gizi Masyarakat)** sekaligus **Tema 9 (Pemerataan Ekonomi, Penguatan UMKM, dan Pembangunan IKN)**, serta diposisikan sebagai perangkat skrining cepat lapangan (*rapid screening*), bukan pengganti uji sertifikasi resmi laboratorium pangan.

## 1.2 Rumusan Masalah

1. Bagaimana merancang ujung sensor celup 3-in-1 tahan panas yang memadukan kanal dielektrik koaksial, optik transmisi, dan suhu secara ekonomis agar tahan terhadap bias minyak berbumbu gelap maupun kontaminasi air?
2. Bagaimana membangun *pipeline Edge Machine Learning* luring pada mikrokontroler `ESP32` terkalibrasi laboratorium terakreditasi KAN (SNI 7709:2019) beserta integrasi komunikasi BLE/Wi-Fi ke Aplikasi Pendamping UMKM?
3. Bagaimana memvalidasi keandalan teknis sistem serta mengevaluasi kemudahan penerimaan prototipe secara langsung pada pelaku UMKM kuliner di Surabaya?

## 1.3 Tujuan

1. Mewujudkan prototipe tongkat celup 3-in-1 tahan panas ($25^\circ\text{C–}80^\circ\text{C}$) tanpa komponen PCB tercelup yang mampu membedakan empat kondisi minyak: layak pakai (termasuk bumbu gelap sehat), waspada, jelantah, dan anomali air.
2. Menghasilkan *firmware Edge Machine Learning* luring ($<10$ detik) terkalibrasi Lab KAN yang terintegrasi dengan Aplikasi Pendamping UMKM untuk pencatatan riwayat uji, edukasi ambang batas, dan rekomendasi penyaluran jelantah ke BSIS/pengepul.
3. Menuntaskan tahapan konstruksi hingga uji coba fungsional terbatas pada 5–10 pelaku UMKM kuliner di Surabaya guna mengukur kinerja teknis dan penerimaan pengguna (UEQ-S).

## 1.4 Manfaat

1. **Bagi Pelaku UMKM Kuliner:** Mencegah kerugian akibat pembuangan dini minyak berbumbu gelap yang masih layak, menjaga cita rasa gorengan, serta mempermudah penyaluran minyak rusak ke BSIS/pengepul bernilai ekonomi.
2. **Bagi Masyarakat Konsumen:** Mengurangi risiko paparan pangan yang digoreng memakai minyak jelantah terdegradasi tinggi.
3. **Bagi Pengembangan IPTEK:** Menyediakan model referensi rekayasa fusi multisensor ekonomis dan *Edge Machine Learning* di bidang keamanan pangan.

## 1.5 Target Luaran

Luaran wajib PKM-KC yang ditargetkan meliputi: (1) Laporan Kemajuan; (2) Laporan Akhir; (3) Prototipe fungsional siap uji coba beserta video prototipe; dan (4) Akun media sosial edukasi publik aktif beriklan (*ads*). Selain itu, karya ini memiliki potensi luaran tambahan berupa artikel ilmiah serta Hak Kekayaan Intelektual (Hak Cipta kode sumber tertanam, model *Edge-ML*, dan aplikasi pendamping UMKM, serta potensi Paten Sederhana desain ujung sensor 3-in-1).

---

# BAB 2. TINJAUAN PUSTAKA

## 2.1 Degradasi Termal Minyak Goreng, Standar SNI 7709:2019, dan Konteks UMKM Surabaya

Selama penggorengan celup berulang pada suhu tinggi bersama bahan pangan yang mengandung air dan oksigen, trigliserida minyak nabati mengalami tiga reaksi kerusakan simultan: hidrolisis, oksidasi termal, dan polimerisasi (Ganesan, Sukalingam dan Xu, 2019). Hidrolisis memecah ikatan ester trigliserida menjadi asam lemak bebas (FFA), sedangkan oksidasi dan polimerisasi menghasilkan hidroperoksida, aldehida, keton, serta dimer/polimer trigliserida yang jauh lebih polar daripada minyak segar (Šegatin, Žontar dan Ulrih, 2020). Akumulasi seluruh produk degradasi tersebut secara internasional diukur sebagai *Total Polar Materials* (TPM) dengan ambang penolakan keamanan pangan pada kisaran $24\%\text{–}25\%$ (Šegatin, Žontar dan Ulrih, 2020).

Di Indonesia, baku mutu kimia minyak goreng sawit ditetapkan dalam **SNI 7709:2019** dengan syarat kadar FFA (sebagai asam palmitat) maksimum $0{,}3\%$, bilangan peroksida maksimum $10\text{ mek O}_2/\text{kg}$, serta kadar air dan bahan menguap maksimum $0{,}1\%$ (Badan Standardisasi Nasional, 2019). Pengujian lapangan di kawasan Rungkut Surabaya (Fanani dan Ningsih, 2018) dan Buduran Sidoarjo (Ayudia dan Ulfah, 2025) membuktikan bahwa praktik penggorengan berulang pada UMKM penyetan dan pecel lele menyebabkan nilai FFA serta kadar air cepat melampaui ambang SNI 7709:2019. Di sisi lain, potensi jelantah UMKM Surabaya yang mendekati 14.000 kiloliter per tahun (Sudaryadi *et al.*, 2022) sebenarnya dapat diserap menjadi nilai tambah ekonomi sirkular melalui Bank Sampah Induk Surabaya (BSIS) dan pengepul bahan baku biodiesel apabila pelaku usaha dibekali panduan batas kelayakan yang objektif (Santoso, Sugiarti dan Arisandi, 2022; Amadea, Syifa dan Kusumaningrum, 2024).

## 2.2 Prinsip Fusi Multisensor 3-in-1 (Dielektrik, Optik, dan Suhu)

Secara fisis, minyak goreng baru bersifat non-polar dengan konstanta dielektrik relatif ($\varepsilon_r$) sekitar $2{,}8\text{–}3{,}2$ (Šegatin, Žontar dan Ulrih, 2020; Usman, Rahman dan Papilaya, 2023). Akumulasi senyawa polar akibat degradasi termal meningkatkan momen dipol molekul sehingga nilai $\varepsilon_r$ melonjak nyata hingga $3{,}5\text{–}4{,}67$ pada kondisi jelantah (Usman, Rahman dan Papilaya, 2023). Khaled, Aziz dan Rokhani (2015) serta Liu *et al.* (2019) membuktikan bahwa sensor kapasitif portabel mampu memprediksi nilai `%TPM` dengan koefisien determinasi kuat ($R^2 \approx 0{,}83\text{–}0{,}95$) terhadap alat standar industri *testo 270*. Untuk menekan biaya fabrikasi tanpa chip konverter kapasitansi impor, perubahan kapasitansi celah elektroda koaksial dapat dikonversi menjadi perubahan frekuensi gelombang kotak melalui rangkaian multivibrator astabil `IC 555`/`TLC555` (Misto, Muhtarom dan Supriyadi, 2019) lalu dicacah presisi oleh periferal *Pulse Counter* (`PCNT`) pada `ESP32`.

Meski demikian, sensor tunggal memiliki titik buta kritis di lapangan UMKM. Sensor dielektrik tunggal sangat sensitif terhadap suhu minyak dan akan melonjak drastis apabila minyak terkontaminasi tetesan air karena air memiliki konstanta dielektrik sangat tinggi ($\varepsilon_r \approx 80$). Sebaliknya, sensor optik atau warna tunggal seperti `TCS3200` (Dendi, Sugiarto dan Wiharso, 2024) yang bekerja berbasis serapan cahaya (hukum Beer–Lambert) tidak dapat membedakan antara minyak baru berbumbu gelap (kekeruhan tinggi, polaritas rendah) dan minyak jelantah yang dijernihkan secara fisik (warna bening, polaritas tetap berbahaya). Oleh sebab itu, fusi serentak tiga kanal—dielektrik koaksial, transmitansi optik LED–fotodioda, dan suhu `DS18B20`—menjadi fondasi fisis agar kelemahan masing-masing sensor saling dikoreksi.

## 2.3 Arsitektur *Edge Machine Learning* dan Aplikasi Pendamping UMKM

Pemetaan hubungan non-linear antara sinyal kelistrikan, suhu, dan tingkat degradasi berbagai jenis minyak tidak memadai jika hanya memakai ambang batas statis (*hard threshold*). Patil *et al.* (2023) membuktikan bahwa penerapan algoritma *supervised machine learning* pada sinyal elektrokimia mampu memprediksi kadar TPC/TPM secara presisi ($R^2 = 0{,}93\text{–}0{,}97$) melintasi enam jenis minyak dan 52 titik durasi penggorengan. Pada rancangan ini, pendekatan pembelajaran mesin diadaptasi menjadi ***Edge Machine Learning*** yang dieksekusi 100% secara luring (*offline*) di dalam `ESP32` tanpa memerlukan koneksi internet saat pengukuran di gerobak pedagang.

Untuk memastikan inferensi tetap deterministik pada memori SRAM/Flash mikrokontroler yang terbatas, arsitektur perangkat lunak menerapkan rekayasa fitur koreksi silang (*cross-sensor feature engineering*): frekuensi dielektrik dinormalisasi terhadap fungsi suhu `DS18B20` ($\Delta f_{\text{comp}}$), kemudian dipasangkan dengan transmitansi optik ($V_{\text{opt}}$) dan rasio polaritas-terhadap-kekeruhan. Kombinasi fitur tersebut diumpankan ke dua model ringan yang ditranspilasi dari Python (`scikit-learn`) menjadi kode C++ statis: (1) **regresi polinomial** untuk mengestimasi indeks degradasi `%TPM` yang dikorelasikan terhadap hasil uji laboratorium KAN (SNI 7709:2019), dan (2) **klasifikasi *Decision Tree*** untuk memisahkan empat kelas keputusan secara tegas (*Layak*, *Waspada*, *Jelantah*, dan *Anomali Air*). Selanjutnya, hasil uji tersimpan secara lokal (*local-first*) lalu disinkronkan melalui *Bluetooth Low Energy* (BLE) atau Wi-Fi ke **Aplikasi Pendamping UMKM** (*Progressive Web App/Mobile*) yang menyajikan riwayat pemakaian minyak per hari, peringatan ambang batas dalam bahasa non-teknis, edukasi keamanan pangan, serta modul rekomendasi penyaluran jelantah ke BSIS atau pengepul terverifikasi. Untuk mengukur keterterimaan sistem perangkat keras dan perangkat lunak secara objektif oleh pelaku UMKM, evaluasi pengalaman pengguna mengacu pada instrumen standar ***Short User Experience Questionnaire* (UEQ-S)** delapan butir yang mengukur kualitas pragmatis dan hedonis secara ringkas (Schrepp, Hinderks dan Thomaschewski, 2017). Posisi kebaruan karya dibandingkan solusi eksisting dirangkum pada Tabel 1.

**Tabel 1.** Perbandingan Spesifikasi Produk Eksisting dan Prototipe yang Dikembangkan

| Aspek Pembanding | *testo 270* (Testo SE & Co. KGaA, 2024) | Sensor Warna Tunggal `TCS3200` (Dendi *et al.*, 2024) | Prototipe PKM-KC yang Dikembangkan |
| :--- | :--- | :--- | :--- |
| **Prinsip Sensor** | Kapasitif dielektrik + suhu PTC | Sensor warna RGB optik tunggal | **Fusi 3-in-1** (Dielektrik Koaksial + Optik Transmisi + Suhu `DS18B20`) |
| **Kecerdasan Perangkat Lunak** | Kurva kalibrasi internal pabrikan | *Fuzzy logic* berbasis RGB tunggal | ***Edge Machine Learning* C++ luring** (`ESP32`) dengan koreksi silang 3 sensor |
| **Ketahanan Minyak Bumbu & Air** | Baik terhadap bumbu; ada peringatan suhu/air | Rendah (bias warna bumbu gelap, tanpa deteksi air) | **Tinggi** (memisahkan *bumbu gelap sehat* vs *jelantah* vs *anomali air*) |
| **Keluaran Analitis** | `%TPM` + lampu alarm 3 warna | Kategori warna/kejernihan | **Estimasi `%TPM`**, korelasi mutu SNI, & **4 kelas status operasional** |
| **Aplikasi & Ekonomi Sirkular** | *Stand-alone* (tanpa aplikasi & log digital) | *Stand-alone* (LCD lokal, tanpa aplikasi) | **BLE/Wi-Fi ke Aplikasi UMKM**: log uji, edukasi, & **rekomendasi setor BSIS/pengepul** |
| **Estimasi Biaya** | Rp16.000.000 – Rp19.000.000 | Ekonomis (belum tongkat celup tahan panas) | **$\pm$Rp410.000/unit** (tongkat celup `SS316`–`PTFE`–epoksi) |

---

# BAB 3. TAHAP PELAKSANAAN

## 3.1 Pengumpulan Data Sekunder, Pemetaan Kebutuhan Lapangan, dan Alur Program

Sesuai alur konstruksi PKM-KC, pelaksanaan diawali dengan **tahap pengumpulan data sekunder dan pemetaan kebutuhan pengguna** sebagai fondasi desain teknis:
1. **Kajian Standar, Literatur, dan Spesifikasi Komponen:** Menghimpun syarat mutu kimia minyak goreng sawit (SNI 7709:2019), batas penolakan TPM ($24\%\text{–}25\%$), lembar data (*datasheet*) *testo 270*, `ESP32`, `TLC555`, dan `DS18B20`, serta literatur kalibrasi dielektrik dan *machine learning* pangan.
2. **Pemetaan Ekosistem UMKM dan Penyaluran Jelantah Surabaya:** Menghimpun profil penggunaan minyak harian pada pelaku usaha gorengan dan penyetan di Surabaya (frekuensi penggorengan, menu berbumbu gelap, rentang suhu minyak pasca-angkat $25^\circ\text{C–}80^\circ\text{C}$) serta data direktori titik setor minyak jelantah di Surabaya seperti Bank Sampah Induk Surabaya (BSIS) dan pengepul mitra biodiesel untuk dimasukkan ke basis data aplikasi pendamping.
3. **Konstruksi Empat Tahap:** Seluruh pelaksanaan program berlangsung selama empat bulan secara luring di laboratorium Telkom University Surabaya dan mitra uji eksternal mengikuti bagan alir pada Gambar 1.

```mermaid
flowchart LR
  T1["Tahap 1: Data Sekunder,\nSurvei UMKM & Desain Sistem"] --> T2["Tahap 2: Integrasi Probe 3-in-1,\nFirmware ESP32 & Protokol BLE"]
  T2 --> T3["Tahap 3: Sampel UMKM &\nKalibrasi Lab KAN (SNI 7709:2019)"]
  T3 --> T4["Tahap 4: Edge-ML, Aplikasi UMKM,\nUji Keandalan & Evaluasi UEQ-S"]
```

**Gambar 1.** Bagan Alir Empat Tahap Konstruksi dan Validasi Prototipe PKM-KC

## 3.2 Arsitektur Sistem Terpadu: Perangkat Keras 3-in-1, *Edge Machine Learning*, dan Aplikasi Pendamping

Untuk mencerminkan kompetensi rekayasa perangkat lunak tim secara menyeluruh, prototipe dirancang dalam arsitektur berlapis (*end-to-end*) yang menghubungkan akuisisi sensor fisik, pemrosesan cerdas di perangkat tepi (*edge*), protokol komunikasi nirkabel hemat daya, hingga layanan digital bagi pelaku UMKM sebagaimana ditunjukkan pada Gambar 2.

**Gambar 2.** Diagram Blok Arsitektur Sistem Terpadu (Perangkat Keras 3-in-1, *Pipeline Edge-ML*, Komunikasi BLE/Wi-Fi, dan Aplikasi Pendamping UMKM)

### a) Modul Ujung Sensor Celup 3-in-1 dan Gagang Akuisisi Sinyal
Ujung celup dirancang menyerupai tongkat *testo 270* agar dapat langsung dicelupkan ke minyak hangat ($25^\circ\text{C–}80^\circ\text{C}$) tanpa wadah cuvette terpisah dan **tanpa komponen PCB yang menyentuh minyak**. Elemen dielektrik memakai pipa luar *stainless steel* 316 ($\varnothing 12\text{ mm}$, enam lubang sirkulasi) dan as inti ($\varnothing 6\text{ mm}$) berpenyekat dua cincin PTFE (tahan hingga $260^\circ\text{C}$) yang terhubung melalui kabel koaksial `RG174` ke osilator `IC TLC555` (`GPIO 4 PCNT`). Celah optik $5\text{ mm}$ di bawah elektroda menempatkan LED dan fotodioda $5\text{ mm}$ berhadapan dengan seluruh kaki sambungan disegel resin epoksi tahan panas ($>120^\circ\text{C}$; `GPIO 25` & `ADC1 GPIO 34`), sementara suhu dibaca sensor kedap air `DS18B20` (`GPIO 5`). Seluruh rangkaian elektronika (`ESP32 DevKit V1`, `OLED 0,96"`, 3 LED indikator, *buzzer*, serta baterai `18650` + `USB-C TP4056`) dikemas dalam gagang cetak 3D berbahan PETG tahan hangat. Rincian dimensi mekanik, visualisasi 3D, dan pemetaan pin `ESP32` disajikan lengkap pada Lampiran 5.

### b) *Pipeline Edge Machine Learning* dan *Firmware* `ESP32`
Seluruh kecerdasan analitis dijalankan langsung di dalam mikrokontroler `ESP32` (100% luring) melalui lima tahap *pipeline* perangkat lunak:
1. **Akuisisi dan Penapisan Derau (*Signal Conditioning*):** Saat tombol ukur ditekan, *firmware* membaca 20 sampel serentak dari `PCNT` (frekuensi dielektrik $f_{\text{raw}}$), `ADC1` (tegangan optik $V_{\text{opt}}$), dan `OneWire` (suhu $T_{\text{oil}}$) menggunakan *trimmed moving average* untuk menghilangkan gejolak gelembung sesaat.
2. ***Thermal Guard* Otomatis:** Sistem memvalidasi suhu celup pada rentang kerja terkalibrasi ($25^\circ\text{C} \le T_{\text{oil}} \le 80^\circ\text{C}$). Apabila minyak terlalu panas ($>80^\circ\text{C}$) atau membeku ($<25^\circ\text{C}$), sistem menolak inferensi dan menampilkan peringatan suhu di layar OLED agar akurasi terjaga dan sensor terlindungi.
3. **Ekstraksi Fitur & Koreksi Silang (*Feature Engineering*):** *Firmware* menghitung empat fitur terstandardisasi: (i) frekuensi dielektrik terkompensasi suhu $\Delta f_{\text{comp}}(T_{\text{oil}})$, (ii) rasio atenuasi transmitansi optik ternormalisasi $A_{\text{opt}}$, (iii) suhu minyak $T_{\text{oil}}$, serta (iv) **fitur interaksi silang** $R_{\text{cross}} = \Delta f_{\text{comp}} / (A_{\text{opt}} + \epsilon)$ untuk membedakan secara matematis antara minyak gelap berbumbu (nilai $A_{\text{opt}}$ tinggi, $\Delta f_{\text{comp}}$ rendah → tetap *Layak*) dan jelantah terdegradasi atau minyak dijernihkan ($\Delta f_{\text{comp}}$ tinggi → *Jelantah*).
4. **Inferensi Dual-Model Luring:** Model dilatih pada Python (`scikit-learn`) dengan validasi silang *5-fold*, kemudian ditranspilasi menjadi fungsi C++ statis (*zero dynamic allocation* agar bebas fragmentasi memori) di `ESP32`. Model terdiri atas **Regresi Polinomial** untuk estimasi indeks `%TPM` (terkorelasikan ke ambang SNI) dan ***Decision Tree Classifier*** (kedalaman terbatas agar ringan dan dapat dijelaskan/*explainable*) untuk menetapkan 4 kelas keluaran: **Layak** (LED Hijau), **Waspada** (LED Kuning), **Jelantah** (LED Merah + alarm), serta **Anomali Air** (pola lonjakan $\Delta f_{\text{comp}}$ ekstrem di atas kurva jelantah murni). Total waktu komputasi hingga tampilan hasil di OLED ditargetkan kurang dari 10 detik.
5. **Penyimpanan *Offline-First* (*Ring Buffer*):** Hingga 200 rekaman hasil uji terakhir disimpan lokal pada memori *Non-Volatile Storage* (NVS/SPIFFS) `ESP32` lengkap dengan penanda waktu relatif agar data tidak hilang bila ponsel pedagang sedang tidak terhubung.

### c) Arsitektur Komunikasi BLE/Wi-Fi dan Aplikasi Pendamping UMKM
Prototipe mengimplementasikan arsitektur komunikasi hibrida dengan ***Bluetooth Low Energy* (BLE GATT)** sebagai jalur sinkronisasi utama berdaya rendah—memanfaatkan satu layanan kustom berisi karakteristik pembacaan *real-time* dan transfer tumpukan log dalam muatan JSON ringkas (`{id, tpm, cls, temp, opt}`)—serta mode *fallback* **Wi-Fi SoftAP/HTTP lokal** saat sinkronisasi massal atau pembaruan parameter ambang batas.

Aplikasi pendamping dirancang sebagai ***Progressive Web App* (PWA) / aplikasi seluler ringan** berprinsip *offline-first* yang dapat dijalankan di ponsel Android kelas ekonomis milik pelaku UMKM dengan empat modul fitur inti:
1. **Dasbor Status & Ambang Batas Non-Teknis:** Menerjemahkan hasil `%TPM` dan kelas keputusan ke indikator warna sederhana beserta pesan tindakan langsung (mis. *"Minyak bumbu gelap ini masih aman dipakai"* atau *"Wajib diganti, kadar kerusakan melewati ambang"*).
2. **Riwayat Uji & Tren Degradasi Harian:** Menampilkan grafik penurunan mutu per wajan/hari agar pedagang dapat memperkirakan siklus ganti minyak secara terencana dan menghindari kerugian akibat salah buang.
3. **Modul Edukasi Keamanan Pangan Ringkas:** Menyajikan panduan praktis penyaringan remahan, batas suhu goreng optimal, serta larangan mencampur minyak baru dengan jelantah.
4. **Rekomendasi Penyaluran Minyak Rusak (Ekonomi Sirkular):** Muncul secara kontekstual setiap kali status **Jelantah** terdeteksi, berisi panduan penampungan wadah tertutup (tidak dibuang ke selokan) serta daftar lokasi dan kontak titik setor minyak jelantah di Surabaya (seperti Bank Sampah Induk Surabaya/BSIS dan pengepul biodiesel lokal) beserta estimasi nilai ekonominya.

## 3.3 Protokol Kalibrasi Laboratorium Terakreditasi KAN (SNI 7709:2019)

Secara regulatif di Indonesia, laboratorium pangan terakreditasi KAN (SNI ISO/IEC 17025) seperti **BSPJI Surabaya (Kemenperin)** dan **PT Sucofindo Cabang Surabaya** menyediakan paket pengujian baku mengacu **SNI 7709:2019** (kadar FFA, bilangan peroksida, dan kadar air/bahan menguap) dengan tarif terjangkau sesuai batas RAB sewa lab (maks. Rp1.000.000), sedangkan uji kromatografi kolom TPM murni (ISO 8420) belum tersedia rutin pada rentang biaya tersebut. Karena peningkatan kadar FFA dan peroksida berkorelasi erat dengan akumulasi gugus polar (`%TPM`) yang dibaca sensor dielektrik, sementara kadar air ($\varepsilon_r \approx 80$) merupakan faktor pengganggu utama sinyal dielektrik, pengujian lab KAN dijadikan jangkar *ground truth* kimiawi resmi untuk mengkalibrasi kurva indeks degradasi dan batas klasifikasi 4 kelas pada model *Edge-ML*.

Lima sampel kunci disiapkan dari pengujian terkendali dan lapangan UMKM Surabaya: **`S1`** minyak sawit kemasan baru SNI ($0\times$ penggorengan), **`S2`** pakai ringan ($2\times$), **`S3`** zona transisi ($4\text{–}5\times$), **`S4`** minyak pakai ringan ($2\times$) untuk gorengan berbumbu gelap sebagai kasus tepi (*edge case*), dan **`S5`** minyak jelantah pedagang gorengan ($>8\times$). Setelah sertifikat uji lab KAN untuk `S1`–`S5` diperoleh, sampel tersertifikasi `S1` dan `S5` dicampur secara proporsional pada rasio volume `100:0`, `75:25`, `50:50`, `25:75`, dan `0:100`, lalu diukur berulang 5 kali pada 5 tingkat suhu ($35^\circ\text{C}, 45^\circ\text{C}, 55^\circ\text{C}, 65^\circ\text{C}, 75^\circ\text{C}$), serta dilengkapi sampel kontrol kontaminasi air $1\%\text{–}3\%$ sehingga menghasilkan **lebih dari 150 titik data tervalidasi** untuk pelatihan dan validasi silang *Edge-ML* tanpa melampaui pagu biaya laboratorium Rp1.000.000.

## 3.4 Pengujian Keandalan Sistem Terpadu dan Evaluasi Penerimaan UMKM

Validasi akhir dilakukan secara berjenjang pada aspek perangkat keras, akurasi *Edge-ML*, keandalan sinkronisasi BLE/aplikasi, serta uji coba terbatas pada **5–10 pelaku UMKM kuliner gorengan dan penyetan di Surabaya** menggunakan pengukuran *task completion* dan kuesioner UEQ-S (Schrepp, Hinderks dan Thomaschewski, 2017) sesuai indikator terukur pada Tabel 2.

**Tabel 2.** Indikator dan Ambang Batas Pengujian Keandalan Sistem Terpadu

| Kategori Pengujian | Parameter Ukur | Ambang Batas Target | Metode Pengujian |
| :--- | :--- | :---: | :--- |
| **Akurasi Regresi *Edge-ML*** | Koefisien determinasi ($R^2$) & MAE | $R^2 \ge 0{,}85$; MAE $\le 2{,}0\%$ | Validasi silang *5-fold* terhadap dataset terkalibrasi Lab KAN |
| **Klasifikasi 4 Kelas** | Akurasi & *F1-score* (*Layak, Waspada, Jelantah, Air*) | Akurasi $\ge 85\%$; bias bumbu $< 10\%$ | Uji buta 30 sampel acak termasuk kasus tepi bumbu gelap & air |
| **Kinerja & Stabilitas Ukur** | Waktu respons & *Relative Standard Deviation* (RSD) | $< 10\text{ detik}$; $\text{RSD} < 3\%$ | 10 pengukuran berulang pada suhu stabil $55^\circ\text{C}$ |
| **Ketahanan Ujung Celup** | Kedap cairan & bebas hubung singkat | Tahanan antar-elektroda `OL` ($\infty$) | Uji celup minyak hangat $75^\circ\text{C}$ selama 15 menit |
| **Sinkronisasi BLE & App** | Keberhasilan transfer log & latensi sinkronisasi | $\ge 95\%$ paket sukses; $< 3\text{ detik}$ | Pengujian 50 siklus kirim data BLE GATT & *fallback* Wi-Fi |
| **Penerimaan Pengguna UMKM** | *Task completion* & skor UEQ-S | $\ge 90\%$ sukses; UEQ-S kategori *Good* | Uji coba fungsional langsung 5–10 pelaku UMKM Surabaya |

---

# BAB 4. BIAYA DAN JADWAL KEGIATAN

## 4.1 Anggaran Biaya

Sumber dana kegiatan terdiri atas dana usulan Direktorat Pembelajaran dan Kemahasiswaan (Belmawa) sebesar **Rp7.500.000,00** dan dana pendamping Perguruan Tinggi sebesar **Rp1.000.000,00** sehingga total anggaran sebesar **Rp8.500.000,00**. Penyusunan anggaran mematuhi seluruh ketentuan Panduan PKM-KC: proporsi operasional sebesar **92,35%** ($\ge 80\%$), administrasi **7,65%** ($\le 20\%$), batas setiap pos sesuai Lampiran 4, seluruh harga satuan alat/bahan di bawah Rp1.000.000/item, serta **bebas dari item terlarang** (nol honorarium, nol konsumsi, dan nol biaya komunikasi/kuota pribadi tim). Rekapitulasi anggaran disajikan pada Tabel 3.

**Tabel 3.** Rekapitulasi Rencana Anggaran Biaya

| No | Jenis Pengeluaran | Sumber Dana | Besaran Dana (Rp) | Persentase |
| :-: | :--- | :--- | :---: | :---: |
| **1** | **Bahan habis pakai** (komponen elektronik `ESP32`, `TLC555`, optik, `DS18B20`, catu daya, material `SS316`/`PTFE`/epoksi, filamen PETG, PCB lokal, sampel minyak uji & pembersih, peralatan bantu perakitan, kertas maks. 2 rim & ATK; maks. 60%) | Belmawa | 4.450.000 | 58,24% |
| | | Perguruan Tinggi | 500.000 | |
| | | Instansi Lain (jika ada) | 0 | |
| **2** | **Sewa dan jasa** (uji laboratorium terakreditasi KAN 5 sampel SNI 7709:2019 senilai Rp1.000.000; sewa *server/hosting/domain* sinkronisasi aplikasi 4 bulan; maks. 15%) | Belmawa | 1.000.000 | 14,71% |
| | | Perguruan Tinggi | 250.000 | |
| | | Instansi Lain (jika ada) | 0 | |
| **3** | **Transportasi lokal** (observasi, pengambilan sampel minyak, & uji coba UMKM Surabaya; pengantaran sampel Lab KAN & bengkel bubut/cetak 3D; maks. 30%) | Belmawa | 800.000 | 12,35% |
| | | Perguruan Tinggi | 250.000 | |
| | | Instansi Lain (jika ada) | 0 | |
| **4** | **Lain-lain** (jasa bengkel bubut presisi `SS316`/`PTFE`, jasa cetak 3D *casing* PETG & PCB lokal, serta biaya *ads* iklan berbayar 3 unggahan wajib media sosial Rp450.000; maks. 15%) | Belmawa | 1.250.000 | 14,71% |
| | | Perguruan Tinggi | 0 | |
| | | Instansi Lain (jika ada) | 0 | |
| **Jumlah** | | | **8.500.000** | **100,00%** |
| **Rekap Sumber Dana** | | Belmawa | **7.500.000** | |
| | | Perguruan Tinggi | **1.000.000** | |
| | | Instansi Lain (jika ada) | **0** | |
| | | **Jumlah** | **8.500.000** | |

## 4.2 Jadwal Kegiatan

Pelaksanaan kegiatan PKM-KC direncanakan selama **4 (empat) bulan** dalam format *bar chart* pada Tabel 4.

**Tabel 4.** Jadwal Kegiatan Pelaksanaan Program (4 Bulan)

| No | Jenis Kegiatan | Bln 1 | Bln 2 | Bln 3 | Bln 4 | Penanggung Jawab |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | Pengumpulan data sekunder, observasi UMKM, desain sistem, & pengadaan bahan | █ | | | | `[Anggota 2]` |
| 2 | Pemesinan ujung 3-in-1 `SS316`–`PTFE`, *epoxy potting*, & cetak 3D *casing* PETG | █ | █ | | | `[Anggota 2]` |
| 3 | Perakitan `TLC555`/PCB lokal, *firmware* `ESP32`, & protokol BLE GATT/Wi-Fi | | █ | | | `[Anggota 1]` |
| 4 | Pengambilan sampel minyak UMKM Surabaya & uji resmi Lab KAN (SNI 7709:2019) | | █ | █ | | `[Ketua]` |
| 5 | Pelatihan model *Edge-ML* Python, transpilasi C++ ke `ESP32`, & uji keandalan | | | █ | | `[Ketua]` |
| 6 | Pengembangan Aplikasi Pendamping UMKM (PWA/Mobile) & uji coba UEQ-S UMKM | | | █ | █ | `[Anggota 3]` |
| 7 | Publikasi medsos ber-*ads*, produksi video prototipe, & penyusunan laporan akhir | █ | █ | █ | █ | `[Anggota 3 / Tim]` |

---

# DAFTAR PUSTAKA

Amadea, A., Syifa, N.R. dan Kusumaningrum, H. (2024) 'Strategi Komunikasi Pemasaran BSIS untuk Meningkatkan Penjualan Minyak Jelantah Selama Bulan Ramadhan Melalui Media Sosial', *RELASI: Jurnal Penelitian Komunikasi*, 4(3), hlm. 37–52. doi:10.69957/relasi.v4i03.1617.

Ayudia, I. dan Ulfah, M. (2025) 'Evaluation of The Chemical Quality of Palm Cooking Oil Resulting from Repeated Use by Pecel Lele Vendors in Buduran District, Sidoarjo', *Food Scientia: Journal of Food Science and Technology*, 5(2), hlm. 111–122. doi:10.33830/fsj.v5i2.14535.2025.

Badan Standardisasi Nasional (2019) *SNI 7709:2019 Minyak Goreng Sawit*. Jakarta: Badan Standardisasi Nasional.

Dendi, D., Sugiarto, B. dan Wiharso, T.A. (2024) 'Prototype Alat Pendeteksi Kualitas Minyak Goreng Kelapa Sawit Menggunakan Sensor TCS3200 dan Metode Fuzzy Logic', *Jurnal FUSE-Teknik Elektro*, 3(2), hlm. 79–84. doi:10.52434/jft.v3i2.3391.

Fanani, N. dan Ningsih, E. (2018) 'Analisis Kualitas Minyak Goreng Habis Pakai yang Digunakan oleh Pedagang Penyetan di Daerah Rungkut Surabaya Ditinjau dari Kadar Air dan Kadar Asam Lemak Bebas (ALB)', *Jurnal IPTEK*, 22(2), hlm. 59–66. doi:10.31284/j.iptek.2018.v22i2.436.

Ganesan, K., Sukalingam, K. dan Xu, B. (2019) 'Impact of consumption of repeatedly heated cooking oils on the incidence of various cancers—A critical review', *Critical Reviews in Food Science and Nutrition*, 59(3), hlm. 488–505. doi:10.1080/10408398.2017.1379470.

Kementerian Kesehatan Republik Indonesia (2024) *Survei Kesehatan Indonesia (SKI) 2023 dalam Angka*. Jakarta: Badan Kebijakan Pembangunan Kesehatan Kementerian Kesehatan Republik Indonesia.

Khaled, A.Y., Aziz, S.A. dan Rokhani, F.Z. (2015) 'Capacitive sensor probe to assess frying oil degradation', *Information Processing in Agriculture*, 2(3–4), hlm. 142–148. doi:10.1016/j.inpa.2015.07.002.

Liu, M., Qin, X., Chen, Z., Tang, L., Borom, B., Cao, N., Barnes, D., Cheng, K., Chen, J., Wang, T. dan Rao, J. (2019) 'Frying Oil Evaluation by a Portable Sensor Based on Dielectric Constant Measurement', *Sensors*, 19(24), 5375, hlm. 1–11. doi:10.3390/s19245375.

Misto, Muhtarom, Y.A. dan Supriyadi (2019) 'Pengukuran Karakteristik Dielektrik Minyak Goreng Berdasarkan Lama Pemanasan Menggunakan Rangkaian Sederhana Multivibrator IC 555', *Jurnal Teknik Elektro dan Komputasi (ELKOM)*, 1(1), hlm. 1–9. doi:10.32528/elkom.v1i1.2177.

Patil, A.C., Mugilvannan, A.K., Liang, J., Jiang, Y.-R. dan Elejalde, U. (2023) 'Machine learning-based predictive analysis of total polar compounds (TPC) content in frying oils: A comprehensive electrochemical study of 6 types of frying oils with various frying timepoints', *Food Chemistry*, 419, 136053. doi:10.1016/j.foodchem.2023.136053.

Santoso, N.I., Sugiarti, T. dan Arisandi, A. (2022) 'Strategi Pemberdayaan Masyarakat dalam Pemanfaatan Limbah Minyak Jelantah di Kelurahan Sambikerep Kecamatan Sambikerep Kota Surabaya', *Amalee: Indonesian Journal of Community Research and Engagement*, 3(2), hlm. 377–391. doi:10.37680/amalee.v3i2.2035.

Schrepp, M., Hinderks, A. dan Thomaschewski, J. (2017) 'Design and Evaluation of a Short Version of the User Experience Questionnaire (UEQ-S)', *International Journal of Interactive Multimedia and Artificial Intelligence (IJIMAI)*, 4(6), hlm. 103–108. doi:10.9781/ijimai.2017.09.001.

Šegatin, N., Žontar, T.P. dan Ulrih, N.P. (2020) 'Dielectric Properties and Dipole Moment of Edible Oils Subjected to "Frying" Thermal Treatment', *Foods*, 9(7), 900, hlm. 1–17. doi:10.3390/foods9070900.

Sudaryadi, Panghegar, F., Kristiastomo, T., Radhiansyah, T. dan Widyarini, P. (2022) *Identifikasi Potensi Ketersediaan dan Model Pengumpulan Minyak Jelantah dari Rumah Tangga dan Usaha Mikro untuk Bahan Baku Biodiesel: Studi Lima Kota di Pulau Jawa dan Bali*. Jakarta: Traction Energy Asia.

Testo SE & Co. KGaA (2024) *Cooking oil tester testo 270: Technical Data Sheet*. Titisee-Neustadt: Testo SE & Co. KGaA.

Usman, Y., Rahman, R. dan Papilaya, E. (2023) 'Analisis Perbandingan Nilai Konstanta Dielektrik dari Minyak Goreng Kemasan, Minyak Goreng Curah dan Minyak Jelantah', *Jurnal Fisika Papua*, 2(2), hlm. 114–119. doi:10.31957/jfp.v2i2.81.

---

# LAMPIRAN

## Lampiran 1. Biodata Ketua dan Anggota, serta Dosen Pendamping

*(Pada berkas `.docx`, Lampiran 1 terdiri atas **5 lembar terpisah**: Biodata Ketua, Biodata Anggota 1, Biodata Anggota 2, Biodata Anggota 3, dan Biodata Dosen Pendamping dengan kolom **`NIP/NUPTK`** sesuai Panduan PKM-KC Hal. 18–19. Setiap lembar wajib dilengkapi blok `Surabaya, tanggal-bulan-tahun`, jabatan, ruang tanda tangan basah asli, nama lengkap, dan NIM/NUPTK lalu dipindai 1 halaman penuh secara utuh. Catatan Tim: pastikan 4 mahasiswa berasal dari **minimal 2 angkatan berbeda** sesuai Panduan Hal. 7 Poin 6.)*

## Lampiran 2. Justifikasi Anggaran Kegiatan

| No | Jenis Pengeluaran | Volume | Harga Satuan (Rp) | Total (Rp) |
| :-: | :--- | :---: | :---: | :---: |
| **1** | **Belanja Bahan (maks. 60%)** | | | |
| | Modul mikrokontroler `ESP32 DevKit V1`, soket pin, & kabel *jumper/header* | 6 unit | 120.000 | 720.000 |
| | Komponen sensor, osilator, & antarmuka (`IC TLC555 DIP-8`, soket, `DS18B20 waterproof`, LED & fotodioda $5\text{ mm}$, `OLED 0,96"`, LED status, *buzzer*, resistor/kapasitor presisi) | 6 set | 135.000 | 810.000 |
| | Modul catu daya portabel (baterai Li-Ion `18650`, dudukan baterai, modul pengisi `USB-C TP4056`, sakelar & tombol ukur) | 6 set | 65.000 | 390.000 |
| | Material ujung sensor tahan panas (pipa & as *Stainless Steel 316*, batang PTFE/Teflon, resin epoksi $>120^\circ\text{C}$, kabel koaksial `RG174`) | 6 set | 110.000 | 660.000 |
| | Filamen cetak 3D *PETG* tahan panas (untuk gagang & pelindung probe) | 3 rol | 180.000 | 540.000 |
| | Papan PCB tembaga/*perfboard*, timah solder bebas timbal, *heatshrink*, & mur-baut *stainless* | 3 set | 100.000 | 300.000 |
| | Sampel minyak goreng uji (minyak sawit kemasan SNI, curah, dan sampel minyak gorengan/penyetan berbumbu dari UMKM Surabaya) | 30 liter | 20.000 | 600.000 |
| | Botol sampel kaca bertutup kedap & alkohol teknis 96% pembersih ujung probe | 5 set | 50.000 | 250.000 |
| | Peralatan bantu perakitan & kalibrasi dasar (solder temperatur terkontrol, multimeter digital, tang potong/pinset; seluruh item $< \text{Rp300.000}$) | 3 buah | 160.000 | 480.000 |
| | Kertas HVS A4 (2 rim) dan alat tulis kantor (spidol label anti-minyak, map, buku log uji) | 2 paket | 100.000 | 200.000 |
| | **SUB TOTAL 1** | | | **4.950.000** |
| **2** | **Belanja Sewa (maks. 15%)** | | | |
| | Sewa/Uji Laboratorium Terakreditasi KAN (BSPJI Surabaya / PT Sucofindo Surabaya: FFA, Bilangan Peroksida, Kadar Air SNI 7709:2019; maks. Rp1.000.000) | 5 sampel | 200.000 | 1.000.000 |
| | Sewa *server/hosting/domain* sinkronisasi aplikasi pendamping UMKM ($\le 6$ bulan) | 4 bulan | 62.500 | 250.000 |
| | **SUB TOTAL 2** | | | **1.250.000** |
| **3** | **Perjalanan / Transportasi Lokal (maks. 30%)** | | | |
| | Transportasi observasi, pengambilan sampel minyak, & uji coba terbatas di UMKM kuliner Surabaya | 10 perjalanan | 45.000 | 450.000 |
| | Transportasi pengantaran/pengambilan sampel uji Lab KAN (BSPJI Surabaya) & bengkel bubut/3D print lokal | 12 perjalanan | 50.000 | 600.000 |
| | **SUB TOTAL 3** | | | **1.050.000** |
| **4** | **Lain-lain (maks. 15%)** | | | |
| | Jasa bengkel bubut presisi pipa *Stainless Steel 316* & cincin penyekat PTFE | 6 set | 70.000 | 420.000 |
| | Jasa percetakan 3D *casing* gagang PETG & fabrikasi PCB lokal | 4 batch | 95.000 | 380.000 |
| | Biaya *ads* (iklan berbayar) 3 unggahan wajib media sosial PKM (batas maks. Rp500.000) | 3 kali | 150.000 | 450.000 |
| | **SUB TOTAL 4** | | | **1.250.000** |
| | **GRAND TOTAL** | | | **8.500.000** |
| | **GRAND TOTAL (Terbilang)** | **Delapan Juta Lima Ratus Ribu Rupiah** | | |

## Lampiran 3. Susunan Tim Pengusul dan Pembagian Tugas

| No | Nama / NIM | Program Studi | Bidang Ilmu | Alokasi Waktu (jam/minggu) | Uraian Tugas |
| :-: | :--- | :--- | :--- | :---: | :--- |
| 1 | `[Nama Ketua / NIM]` | S1 Rekayasa Perangkat Lunak | Rekayasa Perangkat Lunak & *Machine Learning* | 12 | Koordinasi tim & *logbook*, arsitektur sistem terpadu, pelatihan *Edge-ML* Python & transpilasi C++ `ESP32`, kalibrasi Lab KAN, serta pelaporan. |
| 2 | `[Nama Anggota 1 / NIM]` | S1 Rekayasa Perangkat Lunak | Rekayasa Perangkat Lunak & Sistem Tertanam | 10 | Perakitan rangkaian `TLC555` & PCB lokal, pemrograman *firmware* `ESP32` (`PCNT`, `ADC1`, `OneWire`, `I2C`, *thermal guard*, NVS), serta protokol BLE GATT/Wi-Fi. |
| 3 | `[Nama Anggota 2 / NIM]` | S1 Rekayasa Perangkat Lunak | Rekayasa Perangkat Lunak & Penjaminan Mutu | 10 | Pengumpulan data sekunder & koordinasi pemesinan bengkel `SS316`–`PTFE`, *epoxy potting*, cetak 3D PETG, sampel Lab KAN, serta pengujian keandalan sistem. |
| 4 | `[Nama Anggota 3 / NIM]` | S1 Rekayasa Perangkat Lunak | Rekayasa Perangkat Lunak & UI/UX | 10 | Pengembangan Aplikasi Pendamping UMKM (*PWA/Mobile*, log uji, edukasi, direktori penyaluran BSIS), evaluasi UEQ-S UMKM, video prototipe, dan medsos ber-*ads*. |

*(Pengingat Administrasi: Pastikan keempat mahasiswa berasal dari **minimal 2 angkatan berbeda** sesuai rekomendasi Panduan PKM-KC Hal. 7 Poin 6.)*

## Lampiran 4. Surat Pernyataan Ketua Tim Pengusul

*(Format utuh 1 halaman di berkas `.docx`: berjudul **SURAT PERNYATAAN KETUA TIM PENGUSUL**, tahun anggaran **2027**, memuat tautan resmi `(https://s.id/PanduanGenAI)` pada poin 2, bebas duplikasi catatan, bermaterai Rp10.000, dan ditandatangani basah asli lalu dipindai 1 halaman penuh.)*

## Lampiran 5. Gambaran Teknologi yang akan Dikembangkan

*(Pada berkas `.docx`, memuat deskripsi teknis terpadu, **Gambar L5.1** wujud luar tongkat celup 3-in-1, **Gambar L5.2** cutaway internal gagang & ujung 3-in-1 dengan caption terkunci rapi tidak terpotong tabel, serta Tabel Pemetaan Pin `ESP32`.)*

## Lampiran 6. Hasil Uji Periksa Similaritas Proposal

*(Lampirkan bukti hasil pemeriksaan Turnitin/iThenticate Bagian Inti — Bab 1 s.d. Daftar Pustaka — dengan indeks similaritas **maksimum 25%**.)*
