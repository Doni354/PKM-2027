<!-- CATATAN REVIEW INTERNAL (HAPUS KOTAK INI SEBELUM EKSPOR KE PDF SIMBELMAWA) -->
> **Panduan Singkat untuk Tim Sebelum Mengonversi ke Word (`.docx`) & PDF:**
> - **Skema & Tema:** **PKM-KC 2027** | **Tema 2: Kesehatan dan Gizi Masyarakat** *(sesuai hasil voting tim: Opsi 2)*.
> - **Judul Usulan (18 kata, huruf kapital, bebas akronim tidak baku):**
>   **PROTOTIPE ALAT UJI KELAYAKAN MINYAK GORENG BERBASIS FUSI MULTISENSOR DAN PEMBELAJARAN MESIN TEPI UNTUK KEAMANAN PANGAN USAHA MIKRO**
> - **Aturan Format Wajib ([PKM-KC-2026_fix.pdf](file:///d:/Project/PKM-2027/01-context/PKM-KC-2026_fix.pdf) Hal. 8–9):**
>   - Kertas **A4**, 1 kolom, margin **kiri 4 cm**, **kanan/atas/bawah 3 cm**.
>   - Font **Times New Roman ukuran 12**, spasi **1,15**, perataan **rata kiri–kanan (*justify*)**.
>   - **DILARANG** menyertakan halaman sampul, lembar pengesahan, ringkasan, atau abstrak di berkas PDF proposal.
>   - Nomor halaman: `i, ii, ...` (sudut kanan bawah) untuk Daftar Isi s.d. Daftar Lampiran; `1, 2, ...` (sudut kanan atas) mulai Bab 1 s.d. Lampiran terakhir.
>   - **Bagian Inti (Bab 1 s.d. Daftar Pustaka) MAKSIMUM 10 HALAMAN.**
>   - Nama berkas unggahan: `namaketua_TelkomUniversity_PKM-KC.pdf` *(sesuaikan konvensi PT saat pengumpulan)*.

---

# DAFTAR ISI

*(Halaman `i` — sudut kanan bawah; perbarui nomor halaman otomatis di Microsoft Word sebelum ekspor PDF)*

- **DAFTAR ISI** .................................................................................................................. i
- **DAFTAR GAMBAR** ....................................................................................................... ii
- **DAFTAR TABEL** ........................................................................................................... ii
- **DAFTAR LAMPIRAN** ..................................................................................................... ii
- **BAB 1. PENDAHULUAN** ................................................................................................. 1
- **BAB 2. TINJAUAN PUSTAKA** ......................................................................................... 3
- **BAB 3. TAHAP PELAKSANAAN** ...................................................................................... 5
- **BAB 4. BIAYA DAN JADWAL KEGIATAN** ...................................................................... 8
  - 4.1 Anggaran Biaya ........................................................................................................... 8
  - 4.2 Jadwal Kegiatan .......................................................................................................... 9
- **DAFTAR PUSTAKA** ........................................................................................................ 10
- **LAMPIRAN** .................................................................................................................... 11

## DAFTAR GAMBAR

- Gambar 1. Bagan Alir Empat Tahap Konstruksi dan Validasi Prototipe .............................. 5
- Gambar 2. Wujud Luar dan Arsitektur Internal Prototipe Probe 3-in-1 (pada Lampiran 5) ... 15

## DAFTAR TABEL

- Tabel 1. Perbandingan Spesifikasi Produk Eksisting dan Prototipe yang Dikembangkan ...... 4
- Tabel 2. Indikator dan Ambang Batas Pengujian Keandalan Prototipe ............................... 7
- Tabel 3. Rekapitulasi Rencana Anggaran Biaya .................................................................. 8
- Tabel 4. Jadwal Kegiatan Pelaksanaan Program (4 Bulan) .................................................. 9

## DAFTAR LAMPIRAN

- Lampiran 1. Biodata Ketua dan Anggota, serta Dosen Pendamping ..................................... 11
- Lampiran 2. Justifikasi Anggaran Kegiatan ......................................................................... 12
- Lampiran 3. Susunan Tim Pengusul dan Pembagian Tugas ................................................. 13
- Lampiran 4. Surat Pernyataan Ketua Tim Pengusul ............................................................ 14
- Lampiran 5. Gambaran Teknologi yang akan Dikembangkan ............................................... 15
- Lampiran 6. Hasil Uji Periksa Similaritas Proposal ............................................................. 17

---

# BAB 1. PENDAHULUAN

Keamanan pangan pada jajanan berbasis penggorengan celup (*deep-frying*) masih menjadi persoalan kesehatan masyarakat yang serius di Indonesia. Pelaku usaha mikro kuliner seperti pedagang gorengan kaki lima, ayam goreng tepi jalan, dan katering skala mikro kerap menggunakan minyak goreng secara berulang hingga berwarna gelap pekat demi menekan biaya operasional harian. Pada suhu penggorengan tinggi di atas $180^\circ\text{C}$, trigliserida minyak mengalami reaksi oksidasi, hidrolisis, dan polimerisasi termal yang menghasilkan asam lemak bebas (*free fatty acids*, FFA), senyawa peroksida, serta gugus senyawa polar total (*total polar materials*, TPM) (Ganesan, Sukalingam and Xu, 2019). Konsumsi pangan yang digoreng menggunakan minyak terdegradasi berulang memicu stres oksidatif, gangguan profil lipid kardiovaskular, serta paparan senyawa sitotoksik dan karsinogenik seperti aldehida polar dan hidrokarbon aromatik polisiklik (Ganesan, Sukalingam and Xu, 2019).

Secara regulatif, mutu minyak goreng sawit di Indonesia diatur dalam Standar Nasional Indonesia (SNI) 7709:2019 dengan batas maksimum kadar asam lemak bebas sebesar $0{,}3\%$, bilangan peroksida maksimum $10\text{ mek O}_2/\text{kg}$, serta kadar air dan bahan menguap maksimum $0{,}1\%$ (Badan Standardisasi Nasional, 2019). Sementara itu, ambang batas penolakan internasional untuk keamanan minyak goreng ditetapkan pada nilai $\text{TPM} \ge 24\%\text{–}25\%$ (Šegatin, Žontar and Ulrih, 2020). Di lapangan, pelaku usaha mikro tidak memiliki alat uji cepat yang terjangkau sehingga penentuan kelayakan minyak masih bergantung pada pengamatan visual subjektif, seperti warna gelap, kekentalan, buih, dan bau tengik. Pendekatan visual tersebut rawan keliru karena minyak baru yang dipakai menggoreng bahan berbumbu gelap atau bertepung dapat tampak keruh meskipun secara kimiawi masih layak, sedangkan praktik penjernihan fisik sederhana memakai adsorben hanya memperbaiki tampilan warna tanpa menghilangkan senyawa polar berbahaya.

Di pasar komersial telah tersedia alat ukur kelayakan minyak goreng portabel standar industri, yaitu **testo 270** yang diproduksi oleh **Testo SE & Co. KGaA**. Alat tersebut mengukur persentase TPM pada rentang $0{,}0\text{–}40{,}0\%$ dengan akurasi $\pm 2{,}0\%\text{ TPM}$ pada suhu kerja $40\text{–}190^\circ\text{C}$ berbasis sensor kapasitif dielektrik (Testo SE & Co. KGaA, 2024). Namun, harga perangkat komersial tersebut berkisar Rp16.000.000 hingga Rp19.000.000 per unit sehingga tidak terjangkau oleh pelaku usaha mikro. Di sisi lain, penelitian dan prototipe ekonomis terdahulu umumnya hanya mengandalkan sensor optik tunggal berbasis *light-emitting diode* (LED) dan fotodetektor untuk membaca kekeruhan atau warna minyak (Thye *et al.*, 2026), yang rentan mengalami kesalahan klasifikasi ketika menguji minyak berbumbu rempah gelap maupun minyak yang terkontaminasi tetesan air.

Gagasan PKM-KC ini merupakan **pengembangan dan penyempurnaan prototipe alat uji kelayakan minyak goreng** yang menggabungkan kepraktisan bentuk tongkat celup ala *testo 270* dengan biaya komponen ekonomis (estimasi di bawah Rp450.000 per unit) serta kecerdasan komputasi perangkat lunak (*edge machine learning*). Kebaruan utama karya ini terletak pada **fusi tiga sensor dalam satu ujung celup tahan panas 3-in-1**—terdiri atas elektroda koaksial *stainless steel* 316 berpenyekat *polytetrafluoroethylene* (PTFE) untuk pembacaan dielektrik berbasis osilator `TLC555`, celah optik LED–fotodioda bersegel resin epoksi tahan panas ($>120^\circ\text{C}$) untuk pembacaan transmitansi cahaya, dan sensor suhu kedap air `DS18B20` untuk kompensasi suhu otomatis—yang diproses langsung secara luring (*offline*) oleh mikrokontroler `ESP32`. Melalui kalibrasi terhadap hasil uji kimia di laboratorium terakreditasi Komite Akreditasi Nasional (KAN) mengacu SNI 7709:2019, sistem mampu membedakan empat kondisi nyata minyak: **layak pakai** (termasuk minyak berbumbu gelap yang masih sehat), **waspada**, **jelantah tidak layak konsumsi**, dan **anomali kontaminasi air**.

Alat ini diposisikan sebagai perangkat **skrining cepat lapangan (*rapid screening*)** dan bukan pengganti sertifikasi resmi laboratorium pangan. Bagi pelaku usaha mikro kuliner, manfaat langsungnya adalah mencegah pembuangan dini minyak berbumbu yang masih layak sehingga biaya bahan baku lebih efisien, menjaga cita rasa gorengan, serta menyediakan riwayat uji kelayakan digital melalui aplikasi pendamping ringan dan rekomendasi penyaluran aman apabila minyak telah berstatus jelantah. Program PKM-KC ini ditargetkan menuntaskan **fase konstruksi hingga implementasi uji coba terbatas** berupa prototipe fungsional siap uji beserta video prototipe, akun media sosial edukasi publik, serta potensi luaran tambahan berupa **artikel ilmiah** dan **Hak Kekayaan Intelektual (Hak Cipta kode sumber perangkat lunak tertanam dan model klasifikasi, serta potensi Paten Sederhana desain ujung sensor 3-in-1)**.

---

# BAB 2. TINJAUAN PUSTAKA

## 2.1 Degradasi Termal Minyak Goreng dan Standar Keamanan Pangan

Pemanasan minyak nabati secara berulang bersama bahan pangan yang mengandung air dan oksigen memicu tiga reaksi kerusakan utama, yaitu hidrolisis, oksidasi termal, dan polimerisasi (Ganesan, Sukalingam and Xu, 2019). Reaksi hidrolisis memecah ikatan ester trigliserida menghasilkan asam lemak bebas (FFA), sedangkan oksidasi dan polimerisasi membentuk senyawa hidroperoksida, aldehida, keton, serta dimer dan polimer trigliserida yang bersifat lebih polar dibandingkan trigliserida murni (Šegatin, Žontar and Ulrih, 2020). Akumulasi seluruh fraksi non-trigliserida tersebut diukur secara agregat sebagai *Total Polar Materials* (TPM) dengan ambang batas penolakan pangan sebesar $24\%\text{–}25\%$, sementara parameter kimia lokal mengacu pada SNI 7709:2019 yang mensyaratkan kadar FFA maksimum $0{,}3\%$ dan bilangan peroksida maksimum $10\text{ mek O}_2/\text{kg}$ (Badan Standardisasi Nasional, 2019).

## 2.2 Sensor Dielektrik Koaksial dan Rangkaian Multivibrator `TLC555`

Secara kelistrikan, minyak goreng baru bersifat non-polar dengan konstanta dielektrik relatif ($\varepsilon_r$) berkisar $3{,}0\text{–}3{,}2$ (Šegatin, Žontar and Ulrih, 2020). Seiring meningkatnya kadar TPM akibat pemanasan berulang, momen dipol dan polarisabilitas molekul meningkat sehingga konstanta dielektrik minyak melonjak nyata hingga di atas $3{,}5\text{–}4{,}6$ pada kondisi jelantah (Usman, Rahman dan Papilaya, 2023). Perubahan nilai $\varepsilon_r$ tersebut berbanding lurus dengan perubahan kapasitansi ($C$) apabila minyak mengisi ruang celah di antara dua konduktor silinder koaksial.

Alkhaled, Aziz and Rokhani (2015) serta Liu *et al.* (2019) membuktikan bahwa sensor kapasitif portabel mampu memprediksi nilai `%TPM` dengan koefisien determinasi kuat ($R^2 \approx 0{,}83\text{–}0{,}95$) ketika dibandingkan terhadap alat standar industri *testo 270*. Untuk menekan biaya fabrikasi dan menghindari kebutuhan chip konverter kapasitansi impor berpaket mikro, perubahan kapasitansi celah koaksial dapat dikonversi menjadi perubahan frekuensi gelombang kotak ($f$) menggunakan rangkaian osilator multivibrator astabil `IC 555` / `TLC555` (Misto, Muhtarom dan Supriyadi, 2019). Frekuensi keluaran rangkaian tersebut selanjutnya dihitung secara presisi oleh periferal *Pulse Counter* (`PCNT`) pada mikrokontroler `ESP32` sehingga biaya rangkaian tetap ekonomis dan mudah direplikasi.

## 2.3 Fusi Sensor Optik, Kompensasi Suhu, dan Pembelajaran Mesin Tepi

Pengukuran kapasitansi tunggal sangat sensitif terhadap perubahan suhu minyak serta rentan melonjak drastis apabila minyak terkontaminasi air ($\varepsilon_r \approx 80$). Sementara itu, sensor optik transmisi cahaya berbasis LED dan fotodetektor bekerja mengikuti hukum Beer–Lambert ($I = I_0 e^{-\alpha c d}$), di mana penurunan intensitas cahaya menunjukkan peningkatan kekeruhan dan polimerisasi (Thye *et al.*, 2026), tetapi gagal membedakan minyak gelap akibat pigmen bumbu yang sebenarnya masih rendah senyawa polarnya.

Untuk mengatasi keterbatasan sensor tunggal tersebut, Patil *et al.* (2023) menunjukkan bahwa penerapan algoritma *supervised machine learning* pada sinyal kelistrikan minyak goreng mampu mengklasifikasikan serta memprediksi kadar TPC/TPM secara akurat melintasi berbagai jenis minyak dan siklus pemanasan. Pada prototipe PKM-KC ini, fusi tiga dimensi masukan—frekuensi dielektrik (`TLC555`), tegangan transmitansi optik (`LED–Photodiode`), dan suhu (`DS18B20`)—diproses oleh model *Edge Machine Learning* ringan (*Decision Tree* dan regresi polinomial terkuantisasi) yang dijalankan secara luring di dalam `ESP32`. Perbandingan posisi teknologi yang dikembangkan disajikan pada Tabel 1.

**Tabel 1.** Perbandingan Spesifikasi Produk Eksisting dan Prototipe yang Dikembangkan

| Aspek Pembanding | *testo 270* (Testo SE & Co. KGaA, 2024) | Sensor Optik Tunggal (Thye *et al.*, 2026) | Prototipe PKM-KC yang Dikembangkan |
| :--- | :--- | :--- | :--- |
| **Prinsip Deteksi** | Kapasitif dielektrik + suhu PTC | Optik LED–LDR pada wadah cuvette | **Fusi 3-in-1** (Dielektrik Koaksial + Optik Transmisi + Suhu `DS18B20`) |
| **Ketahanan Minyak Bumbu Gelap** | Baik (berbasis polaritas dielektrik) | Rendah (bias warna gelap/bumbu) | **Tinggi** (koreksi silang dielektrik, optik, dan *Edge-ML*) |
| **Deteksi Kontaminasi Air** | Ada peringatan gangguan suhu/air | Tidak tersedia | **Tersedia** (kelas khusus *Anomali Air* lewat fusi $\varepsilon_r$) |
| **Keluaran Analitis** | `%TPM` + lampu alarm 3 warna | Tingkat serapan cahaya relatif | Estimasi **`%TPM`**, prediksi kategori **`FFA`**, & status 4 kelas |
| **Konektivitas Digital** | Tidak tersedia (*stand-alone*) | Tidak tersedia | **Bluetooth BLE / Wi-Fi** ke aplikasi pendamping UMKM |
| **Estimasi Biaya** | Rp16.000.000 – Rp19.000.000 | Sangat rendah (belum celup langsung) | **±Rp410.000/unit** (ujung celup `SS316`–`PTFE`–epoksi) |

---

# BAB 3. TAHAP PELAKSANAAN

## 3.1 Alur Konstruksi dan Pelaksanaan Program

Pelaksanaan PKM-KC dirancang selama **empat bulan** secara luring di laboratorium bengkel/komputasi Telkom University Surabaya dan mitra pengujian eksternal. Alur konstruksi sistem mengikuti tahapan pada Gambar 1.

```mermaid
flowchart LR
  T1["Tahap 1: Kajian Data Sekunder &\nDesain Mekanik-Elektronik"] --> T2["Tahap 2: Fabrikasi Ujung 3-in-1,\nPCB/Gagang PETG, & Firmware ESP32"]
  T2 --> T3["Tahap 3: Pengambilan Sampel &\nKalibrasi Lab KAN (SNI 7709:2019)"]
  T3 --> T4["Tahap 4: Pelatihan Edge-ML, Integrasi App,\nUji Keandalan & Evaluasi UMKM"]
```

**Gambar 1.** Bagan Alir Empat Tahap Konstruksi dan Validasi Prototipe

## 3.2 Perancangan Perangkat Keras dan Perangkat Lunak

1. **Perancangan Ujung Sensor Celup 3-in-1 Tahan Panas:** Ujung celup dirancang menyerupai tongkat probe *testo 270* agar langsung dapat dicelupkan ke minyak hangat ($25^\circ\text{C–}80^\circ\text{C}$) tanpa wadah sampel terpisah dan tanpa komponen papan sirkuit tercetak (*printed circuit board*, PCB) yang menyentuh minyak. Bagian dielektrik berupa pipa luar *stainless steel* 316 berdiameter luar $12\text{ mm}$ dengan enam lubang sirkulasi dan as inti *stainless steel* 316 berdiameter $6\text{ mm}$ yang dipisahkan dua cincin penyekat PTFE tahan suhu hingga $260^\circ\text{C}$. Di bawah selongsong koaksial dibuat celah optik selebar $5\text{ mm}$ tempat LED $5\text{ mm}$ dan fotodioda $5\text{ mm}$ dipasang saling berhadapan; seluruh kaki sambungan kabel disegel kedap cairan menggunakan resin epoksi tahan panas ($>120^\circ\text{C}$) dan diaudit bebas hubung singkat menggunakan multimeter sebelum dirangkai. Probe suhu `DS18B20` berselubung *stainless* dipasang sejajar di sisi luar ujung sensor.
2. **Perancangan Gagang Utama dan Rangkaian Pengkondisi Sinyal:** Seluruh modul elektronik disatukan di dalam gagang cetak tiga dimensi (*3D printing*) berbahan filamen *polyethylene terephthalate glycol* (PETG) yang lebih tahan suhu hangat dibandingkan PLA. Sinyal kapasitansi dikirim melalui kabel koaksial terlindung `RG174` menuju `IC TLC555` (kemasan DIP-8 pada PCB lokal) dan dibaca oleh `ESP32 DevKit V1` pada pin `GPIO 4` (*Pulse Counter*). Tegangan pembagi fotodioda dibaca melalui `GPIO 34` (`ADC1`), LED optik dikendalikan lewat `GPIO 25`, dan suhu `DS18B20` dibaca melalui `GPIO 5` (*OneWire* dengan resistor *pull-up* $4{,}7\text{ k}\Omega$). Hasil pengukuran ditampilkan dalam waktu kurang dari $10$ detik pada layar `OLED 0,96"` (`I2C GPIO 21/22`), tiga indikator LED (hijau/kuning/merah), serta *buzzer* aktif dengan catu daya baterai Li-Ion `18650` dan modul pengisi daya `USB-C TP4056`.
3. **Perancangan *Edge Machine Learning* dan Aplikasi Pendamping:** Model regresi polinomial dan klasifikasi *Decision Tree* dilatih menggunakan Python (`scikit-learn`), kemudian diekspor menjadi kode C++ statis agar inferensi berjalan 100% luring di dalam `ESP32`. Fitur *thermal guard* otomatis menolak pembacaan apabila suhu minyak berada di luar rentang kalibrasi ($<25^\circ\text{C}$ atau $>80^\circ\text{C}$). Data hasil uji disimpan di memori *flash* lokal dan disinkronkan secara berkala melalui *Bluetooth Low Energy* (BLE) atau Wi-Fi ke satu aplikasi pendamping ringan (*Mobile/Progressive Web App*) untuk mencatat histori kelayakan minyak harian usaha mikro serta menampilkan rekomendasi penyaluran aman apabila minyak telah masuk kategori jelantah.

## 3.3 Protokol Kalibrasi Laboratorium Terakreditasi KAN

Karena sensor dielektrik mengukur polaritas total (`%TPM`) secara langsung sedangkan kadar FFA merupakan parameter kimia hasil hidrolisis yang berkorelasi seiring degradasi minyak, model kalibrasi wajib mengacu pada pengujian kimia resmi di **Laboratorium Terakreditasi KAN (SNI ISO/IEC 17025)**, yakni **BSPJI Surabaya (Kemenperin)** atau **PT Sucofindo Cabang Surabaya**, dengan parameter uji **SNI 7709:2019** (kadar FFA, bilangan peroksida, serta kadar air dan bahan menguap).

Lima sampel minyak kunci disiapkan untuk uji laboratorium KAN: **`S1`** minyak sawit kemasan baru SNI ($0\times$ penggorengan), **`S2`** minyak pakai ringan ($2\times$ penggorengan), **`S3`** minyak zona transisi ($4\text{–}5\times$ penggorengan), **`S4`** minyak pakai ringan ($2\times$) untuk gorengan berbumbu gelap sebagai kasus tepi (*edge case*), dan **`S5`** minyak jelantah pedagang gorengan ($>8\times$ penggorengan). Untuk membangun dataset pelatihan *Edge-ML* yang memadai tanpa membengkakkan biaya uji laboratorium di luar batas Rp1.000.000, sampel tersertifikasi `S1` dan `S5` dicampur secara proporsional dengan rasio volume `100:0`, `75:25`, `50:50`, `25:75`, dan `0:100`, diuji berulang sebanyak $5$ kali pada $5$ tingkat suhu ($35^\circ\text{C}, 45^\circ\text{C}, 55^\circ\text{C}, 65^\circ\text{C}, 75^\circ\text{C}$), serta ditambah sampel kontrol kontaminasi air $1\%\text{–}3\%$ sehingga menghasilkan lebih dari $150$ titik data kalibrasi tervalidasi.

## 3.4 Pengujian Keandalan dan Evaluasi Penerimaan Pengguna

Pengujian dilakukan melalui dua lapisan: (1) uji keandalan teknis laboratorium dan kasus tepi (*edge case* minyak berbumbu gelap serta kontaminasi air) berbasis metrik kuantitatif pada Tabel 2; serta (2) uji coba fungsional terbatas pada $5\text{–}10$ pelaku usaha mikro kuliner gorengan di Surabaya menggunakan instrumen *Short User Experience Questionnaire* (UEQ-S) dan pencatatan tingkat keberhasilan penggunaan (*task completion*).

**Tabel 2.** Indikator dan Ambang Batas Pengujian Keandalan Prototipe

| Kategori Pengujian | Parameter Ukur | Ambang Batas Target | Metode Pengujian |
| :--- | :--- | :---: | :--- |
| **Akurasi Regresi Kalibrasi** | Koefisien determinasi ($R^2$) & MAE | $R^2 \ge 0{,}85$; MAE $\le 2{,}0\%$ | Validasi silang *k-fold* terhadap data terkalibrasi KAN |
| **Klasifikasi 4 Kelas Kelayakan** | Akurasi (*Layak, Waspada, Jelantah, Air*) | $\ge 85\%$ | Pengujian 30 sampel uji acak termasuk minyak bumbu gelap |
| **Kinerja & Pengulangan** | Waktu respons & *Relative Standard Deviation* | $< 10\text{ detik}$; $\text{RSD} < 3\%$ | Pengukuran 10 kali berulang pada suhu stabil $55^\circ\text{C}$ |
| **Ketahanan Fisik Ujung Sensor** | Kedap cairan & bebas hubung singkat | Tahanan antar-elektroda `OL` ($\infty$) | Uji celup minyak hangat $75^\circ\text{C}$ selama $15\text{ menit}$ |
| **Penerimaan Pengguna UMKM** | *Task completion* & skor UEQ-S | $\ge 90\%$ sukses; UEQ-S kategori *Good* | Uji coba langsung $5\text{–}10$ pelaku UMKM kuliner Surabaya |

---

# BAB 4. BIAYA DAN JADWAL KEGIATAN

## 4.1 Anggaran Biaya

Sumber dana kegiatan terdiri atas dana usulan Direktorat Pembelajaran dan Kemahasiswaan (Belmawa) sebesar **Rp7.500.000,00** dan dana pendamping Perguruan Tinggi sebesar **Rp1.000.000,00** sehingga total anggaran sebesar **Rp8.500.000,00**. Rekapitulasi anggaran disusun sesuai ketentuan komponen operasional minimum $80\%$ dan batas pos Lampiran 4 Panduan PKM-KC pada Tabel 3.

**Tabel 3.** Rekapitulasi Rencana Anggaran Biaya

| No | Jenis Pengeluaran | Sumber Dana | Besaran Dana (Rp) | Persentase |
| :-: | :--- | :--- | :---: | :---: |
| **1** | **Bahan habis pakai** (komponen elektronik `ESP32`, `TLC555`, optik, `DS18B20`, material `SS316`/`PTFE`/epoksi, filamen PETG, sampel minyak uji, peralatan bantu & ATK; maks. 60%) | Belmawa | 4.450.000 | 58,24% |
| | | Perguruan Tinggi | 500.000 | |
| **2** | **Sewa dan jasa** (uji laboratorium terakreditasi KAN untuk 5 sampel kunci SNI 7709:2019 senilai Rp1.000.000; sewa domain/hosting sinkronisasi & akses jurnal 4 bulan; maks. 15%) | Belmawa | 1.000.000 | 14,71% |
| | | Perguruan Tinggi | 250.000 | |
| **3** | **Transportasi lokal** (pengambilan sampel & uji coba UMKM kuliner Surabaya; pengantaran sampel Lab KAN & bengkel bubut/cetak 3D; maks. 30%) | Belmawa | 800.000 | 12,35% |
| | | Perguruan Tinggi | 250.000 | |
| **4** | **Lain-lain** (jasa bengkel bubut presisi `SS316`/`PTFE`, jasa cetak 3D PETG & PCB lokal, iklan berbayar/*ads* 3 unggahan wajib medsos Rp450.000, dan kuota pengujian 4 bulan; maks. 15%) | Belmawa | 1.250.000 | 14,71% |
| | | Perguruan Tinggi | 0 | |
| **Jumlah** | | | **8.500.000** | **100,00%** |
| **Rekap Sumber Dana** | | Belmawa | **7.500.000** | |
| | | Perguruan Tinggi | **1.000.000** | |
| | | **Jumlah** | **8.500.000** | |

## 4.2 Jadwal Kegiatan

Pelaksanaan program dijadwalkan selama **4 (empat) bulan** dalam format *bar chart* pada Tabel 4.

**Tabel 4.** Jadwal Kegiatan Pelaksanaan Program (4 Bulan)

| No | Jenis Kegiatan | Bulan 1 | Bulan 2 | Bulan 3 | Bulan 4 | Penanggung Jawab |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | Studi literatur lanjutan, finalisasi desain mekanik 3-in-1, & pengadaan komponen | █ | | | | `[Nama Anggota 3]` |
| 2 | Pemesinan ujung sensor `SS316`–`PTFE`, *epoxy potting*, & pencetakan casing PETG | █ | █ | | | `[Nama Anggota 3]` |
| 3 | Pembuatan rangkaian `TLC555`, perakitan PCB lokal, & pemrograman *firmware* `ESP32` | | █ | | | `[Nama Anggota 2]` |
| 4 | Pengambilan sampel minyak UMKM & pengujian resmi Lab KAN (SNI 7709:2019) | | █ | █ | | `[Nama Ketua]` |
| 5 | Pelatihan model *Edge-ML* Python, ekspor C++ ke `ESP32`, & uji keandalan teknis | | | █ | | `[Nama Ketua]` |
| 6 | Pengembangan aplikasi pendamping BLE/Wi-Fi & uji coba terbatas di UMKM Surabaya | | | █ | █ | `[Nama Anggota 4]` |
| 7 | Pengelolaan akun medsos, iklan wajib, dokumentasi video prototipe, & pelaporan | █ | █ | █ | █ | `[Semua Tim / Anggota 4]` |

---

# DAFTAR PUSTAKA

Alkhaled, A.Y., Aziz, S.A. and Rokhani, F.Z. (2015) 'Capacitive sensor probe to assess frying oil degradation', *Information Processing in Agriculture*, 2(2), pp. 142–148. doi:10.1016/j.inpa.2015.07.002.

Badan Standardisasi Nasional (2019) *SNI 7709:2019 Minyak Goreng Sawit*. Jakarta: Badan Standardisasi Nasional.

Ganesan, K., Sukalingam, K. and Xu, B. (2019) 'Impact of consumption of repeatedly heated cooking oils on the incidence of various cancers—A critical review', *Critical Reviews in Food Science and Nutrition*, 59(3), pp. 488–505. doi:10.1080/10408398.2017.1379470.

Liu, M., Qin, X., Chen, Z., Tang, L., Borom, B., Cao, N., Barnes, D., Cheng, K., Chen, J., Wang, T. and Rao, J. (2019) 'Frying Oil Evaluation by a Portable Sensor Based on Dielectric Constant Measurement', *Sensors*, 19(24), 5375, pp. 1–11.

Misto, Muhtarom, Y.A. dan Supriyadi (2019) 'Pengukuran Karakteristik Dielektrik Minyak Goreng Berdasarkan Lama Pemanasan Menggunakan Rangkaian Sederhana Multivibrator IC 555', *Jurnal Teknik Elektro dan Komputasi (ELKOM)*, 1(1), hlm. 1–9. doi:10.32528/elkom.v1i1.2177.

Patil, A.C., Mugilvannan, A.K., Liang, J., Jiang, Y.-R. and Elejalde, U. (2023) 'Machine learning-based predictive analysis of total polar compounds (TPC) content in frying oils: A comprehensive electrochemical study of 6 types of frying oils with various frying timepoints', *Food Chemistry*, 419, 136053. doi:10.1016/j.foodchem.2023.136053.

Šegatin, N., Žontar, T.P. and Ulrih, N.P. (2020) 'Dielectric Properties and Dipole Moment of Edible Oils Subjected to "Frying" Thermal Treatment', *Foods*, 9(7), 900, pp. 1–17. doi:10.3390/foods9070900.

Testo SE & Co. KGaA (2024) *Cooking oil tester testo 270: Technical Data Sheet*. Titisee-Neustadt: Testo SE & Co. KGaA.

Thye, F.N.A., Ahmad, A., Johari, M.A.M., Gani, S.F.A., Harun, M.H. and Harun, S.W. (2026) 'A Low-Cost LED–LDR Optical Sensor for Screening Reused Cooking Oil: Towards Accessible Food Safety Monitoring for Small Food Businesses', *International Journal of Research and Innovation in Social Science (IJRISS)*, 10(9), pp. 9720–9732.

Usman, Y., Rahman dan Papilaya, E. (2023) 'Analisis Perbandingan Nilai Konstanta Dielektrik Dari Minyak Goreng Kemasan, Minyak Goreng Curah dan Minyak Jelantah', *Jurnal Fisika Papua*, 2(2), hlm. 114–119. doi:10.31957/jfp.v2i2.81.

---

# LAMPIRAN

## Lampiran 1. Biodata Ketua dan Anggota, serta Dosen Pendamping

*(Gunakan formulir resmi pada halaman 18–19 [PKM-KC-2026_fix.pdf](file:///d:/Project/PKM-2027/01-context/PKM-KC-2026_fix.pdf). Wajib tanda tangan basah asli pada 1 halaman penuh kemudian dipindai/difoto utuh; dilarang menempel tanda tangan hasil pemotongan digital.)*

- **Ketua Tim:** `[Nama Lengkap Sesuai PDDikti]` — NIM `[...]` — Prodi `S1 Rekayasa Perangkat Lunak`
- **Anggota 1:** `[Nama Lengkap Sesuai PDDikti]` — NIM `[...]` — Prodi `S1 Rekayasa Perangkat Lunak`
- **Anggota 2:** `[Nama Lengkap Sesuai PDDikti]` — NIM `[...]` — Prodi `S1 Rekayasa Perangkat Lunak`
- **Anggota 3 *(jika 4–5 orang)*:** `[Nama Lengkap Sesuai PDDikti]` — NIM `[...]` — Prodi `S1 Rekayasa Perangkat Lunak`
- **Dosen Pendamping:** `Arni Muarifah Amri, S.T., M.T.` *(verifikasi NIP/NUPTK & rekam jejak Tri Dharma sesuai Lampiran 3 Panduan)*

---

## Lampiran 2. Justifikasi Anggaran Kegiatan

| No | Jenis Pengeluaran | Volume | Harga Satuan (Rp) | Total (Rp) |
| :-: | :--- | :---: | :---: | :---: |
| **1** | **Belanja Bahan (maks. 60%)** | | | |
| | Paket komponen elektronik utama & cadangan (`ESP32 DevKit V1`, `IC TLC555`, soket IC, `DS18B20`, LED & *photodiode* 5mm, `OLED 0,96"`, *buzzer*, resistor/kapasitor presisi, baterai `18650` + `TP4056`) | 6 unit | 320.000 | 1.920.000 |
| | Material ujung sensor tahan panas (pipa & as *Stainless Steel 316*, batang PTFE/Teflon, resin epoksi $>120^\circ\text{C}$, kabel koaksial `RG174`) | 6 set | 110.000 | 660.000 |
| | Bahan mekanis & perakitan (filamen PETG, PCB lokal/*perfboard*, timah solder bebas timbal, *heatshrink*, mur-baut presisi) | 3 paket | 280.000 | 840.000 |
| | Bahan sampel minyak uji & bahan kimia pembersih (minyak sawit SNI, curah, sampel minyak berbumbu gelap, botol sampel kaca, alkohol teknis) | 1 paket | 850.000 | 850.000 |
| | Peralatan bantu perakitan, alat ukur (< Rp1.000.000/item), kertas A4 (maks. 2 rim) & ATK | 1 paket | 680.000 | 680.000 |
| | **SUB TOTAL 1** | | | **4.950.000** |
| **2** | **Belanja Sewa (maks. 15%)** | | | |
| | Sewa/Uji Laboratorium Terakreditasi KAN (BSPJI Surabaya / Sucofindo: FFA, Bilangan Peroksida, Kadar Air/Kotoran mengacu SNI 7709:2019) *(batas maks. Rp1.000.000/kegiatan)* | 5 sampel | 200.000 | 1.000.000 |
| | Sewa *server/hosting/domain* sinkronisasi aplikasi & akses rujukan jurnal ilmiah berbayar ($\le 6$ bulan) | 4 bulan | 62.500 | 250.000 |
| | **SUB TOTAL 2** | | | **1.250.000** |
| **3** | **Perjalanan / Transportasi Lokal (maks. 30%)** | | | |
| | Transportasi pengambilan sampel minyak & uji coba terbatas di UMKM kuliner Surabaya | 10 trip | 45.000 | 450.000 |
| | Transportasi pengantaran/pengambilan sampel uji Lab KAN (BSPJI Surabaya) & bengkel bubut/3D print lokal | 12 trip | 50.000 | 600.000 |
| | **SUB TOTAL 3** | | | **1.050.000** |
| **4** | **Lain-lain (maks. 15%)** | | | |
| | Jasa bengkel bubut presisi pipa *Stainless Steel 316* & cincin penyekat PTFE | 6 set | 50.000 | 300.000 |
| | Jasa percetakan 3D *casing* PETG & cetak PCB lokal 1-*layer* | 3 batch | 100.000 | 300.000 |
| | Biaya *ads* (iklan berbayar) 3 unggahan wajib media sosial PKM (maks. Rp500.000) | 3 kali | 150.000 | 450.000 |
| | Biaya komunikasi & paket data pengujian lapangan ($\le \text{Rp100.000/bulan/tim}$) | 4 bulan | 50.000 | 200.000 |
| | **SUB TOTAL 4** | | | **1.250.000** |
| | **GRAND TOTAL** | | | **8.500.000** |
| | **GRAND TOTAL (Terbilang)** | **Delapan Juta Lima Ratus Ribu Rupiah** | | |

---

## Lampiran 3. Susunan Tim Pengusul dan Pembagian Tugas

*(Isi kolom Nama/NIM dan Alokasi Waktu sesuai anggota tim yang sudah ditetapkan ketua)*

| No | Nama / NIM | Program Studi | Bidang Ilmu | Alokasi Waktu (jam/minggu) | Uraian Tugas |
| :-: | :--- | :--- | :--- | :---: | :--- |
| 1 | `[Nama Ketua / NIM]` | S1 Rekayasa Perangkat Lunak | Rekayasa Perangkat Lunak & *Machine Learning* | 12 | Koordinasi tim & *logbook* Simbelmawa, arsitektur sistem, pemodelan *Edge-ML* Python ke C++ `ESP32`, integrasi analisis kalibrasi lab KAN, serta penyusunan laporan. |
| 2 | `[Nama Anggota 1 / NIM]` | S1 Rekayasa Perangkat Lunak | Rekayasa Perangkat Lunak & Sistem Tertanam | 10 | Perakitan rangkaian `TLC555` dan papan lokal, pemrograman *firmware* `ESP32` (`PCNT`, `ADC1`, `OneWire`, `I2C`), kompensasi suhu, serta komunikasi BLE/Wi-Fi. |
| 3 | `[Nama Anggota 2 / NIM]` | S1 Rekayasa Perangkat Lunak | Rekayasa Perangkat Lunak & Pengujian Kualitas | 10 | Koordinasi pemesinan bengkel bubut `SS316`–`PTFE`, *epoxy potting* ujung 3-in-1, cetak 3D *casing* PETG, pengurusan sampel Lab KAN, serta uji keandalan fisik. |
| 4 | `[Nama Anggota 3 / NIM]` *(sesuaikan jika 3/4/5 org)* | S1 Rekayasa Perangkat Lunak | Rekayasa Perangkat Lunak & UI/UX | 10 | Pengembangan aplikasi pendamping (*Mobile/PWA*) log kelayakan & rekomendasi penyaluran jelantah, evaluasi UEQ-S UMKM, video prototipe, dan pengelolaan medsos ber-*ads*. |

---

## Lampiran 4. Surat Pernyataan Ketua Tim Pengusul

*(Gunakan format resmi halaman 21 [PKM-KC-2026_fix.pdf](file:///d:/Project/PKM-2027/01-context/PKM-KC-2026_fix.pdf), lengkapi tautan komitmen Panduan GenAI `https://s.id/PanduanGenAI`, bubuhkan materai Rp10.000 dan tanda tangan basah asli di satu halaman penuh sebelum dipindai.)*

---

## Lampiran 5. Gambaran Teknologi yang akan Dikembangkan

### A. Deskripsi Singkat Teknologi
Prototipe alat uji kelayakan minyak goreng dirancang dalam wujud **tongkat celup genggam 3-in-1** tanpa wadah ukur terpisah. Dalam satu kali pencelupan pada minyak hangat ($25^\circ\text{C–}80^\circ\text{C}$), sistem mengakuisisi tiga parameter fisis secara serentak: perubahan konstanta dielektrik (pipa koaksial *stainless steel* 316 + cincin penyekat PTFE → `IC TLC555`), transmitansi cahaya optik (LED $5\text{ mm}$ + fotodioda $5\text{ mm}$ berjarak $5\text{ mm}$ yang disegel resin epoksi $>120^\circ\text{C}$), dan suhu celup (`DS18B20`). Ketiga sinyal diproses oleh `ESP32` menggunakan model *Edge Machine Learning* luring terkalibrasi laboratorium KAN (SNI 7709:2019) untuk menampilkan estimasi `%TPM`, prediksi kategori `FFA`, dan peringatan empat status (*Layak*, *Waspada*, *Jelantah*, *Anomali Air*) dalam waktu $<10$ detik, lalu disinkronkan ke aplikasi pendamping UMKM melalui BLE/Wi-Fi.

### B. Visualisasi Wujud Prototipe dan Desain Internal
*(Saat menyusun dokumen Word, masukkan langsung kedua gambar dari folder `02-ideasi/assets/` berikut sebagai Gambar L5.1 dan Gambar L5.2):*
1. **Wujud Luar Prototipe Tongkat Celup 3-in-1:** [probe-kc-produk-jadi-3d.jpg](file:///d:/Project/PKM-2027/02-ideasi/assets/probe-kc-produk-jadi-3d.jpg)
2. **Desain Cutaway Internal Gagang (`ESP32`, `TLC555 DIP-8`, OLED, `18650`, `TP4056`) dan Ujung Sensor 3-in-1 (`SS316`–`PTFE`–Epoksi):** [probe-kc-ujung-sensor-3in1-3d.jpg](file:///d:/Project/PKM-2027/02-ideasi/assets/probe-kc-ujung-sensor-3in1-3d.jpg)

### C. Diagram Blok Fungsional dan Pemetaan Pin `ESP32`

```mermaid
flowchart LR
  S1["Dielektrik Koaksial SS316 + PTFE"] -->|"C(eps_r)"| OSC["IC TLC555 DIP-8"] -->|"Frekuensi (GPIO 4 PCNT)"| ESP["ESP32 DevKit V1\n(Edge-ML Offline C++)"]
  S2["Optik LED 5mm (GPIO 25) + Photodiode"] -->|"Tegangan ADC (GPIO 34)"| ESP
  S3["Suhu DS18B20 Waterproof"] -->|"OneWire + 4,7k (GPIO 5)"| ESP
  ESP -->|"I2C (GPIO 21/22) + GPIO 16-19"| UI["OLED 0,96 Inci + 3 LED + Buzzer"]
  ESP -->|"BLE / Wi-Fi"| APP["Aplikasi Pendamping UMKM"]
  BAT["Baterai 18650 + TP4056 USB-C"] -->|"Regulator 3,3V/5V"| ESP
```

| Pin `ESP32` | Koneksi Perangkat Keras | Protokol / Keterangan Teknis |
| :--- | :--- | :--- |
| `GPIO 4` | Pin 3 (`OUT`) `IC TLC555` | Input pulsa frekuensi dielektrik (*Hardware PCNT*) |
| `GPIO 5` | Data `DS18B20` | *OneWire* + resistor *pull-up* $4{,}7\text{ k}\Omega$ ke `3,3V` |
| `GPIO 34` | Pembagi tegangan *Photodiode* | `ADC1_CH6` (aman saat Wi-Fi aktif) + resistor $10\text{ k}\Omega$ |
| `GPIO 25` | Anoda LED pemancar optik $5\text{ mm}$ | Output digital/PWM melalui resistor pembatas arus $220\text{ }\Omega$ |
| `GPIO 21 / 22` | `OLED 0,96"` (`SDA` / `SCL`) | Bus `I2C` |
| `GPIO 16, 17, 18` | LED Hijau, Kuning, Merah | Output digital melalui resistor $220\text{ }\Omega$ |
| `GPIO 19` | *Buzzer* aktif | Output sinyal suara status |
| `GPIO 23` | Tombol ukur tunggal | Input digital (`INPUT_PULLUP`) ke `GND` |

---

## Lampiran 6. Hasil Uji Periksa Similaritas Proposal

*(Lampirkan tangkapan layar/PDF hasil uji Turnitin atau iThenticate khusus bagian inti mulai `BAB 1. PENDAHULUAN` sampai `DAFTAR PUSTAKA` dengan indeks similaritas **maksimum 25%** sebelum pengumpulan final bulan Februari 2027.)*

---

<!-- CHECKLIST RINGAN UNTUK TIM (HAPUS SEBELUM EKSPOR PDF) -->
> ### Pembagian Tugas Ringan Tim untuk Finalisasi Review Minggu Depan (Biar Ketua Tidak *Burnout*)
> 1. **Semua Anggota (10 menit):** Baca Bab 1–4 lalu tandai kalimat yang masih terasa kaku atau perlu disesuaikan dengan gaya bahasa tim.
> 2. **Anggota Pengisi Administrasi (15 menit):** Lengkapi placeholder `[Nama/NIM]`, jam kerja di Lampiran 3, jadwal penanggung jawab di Tabel 4, serta kumpulkan NUPTK & rekam jejak Tri Dharma Bu Arni untuk Lampiran 1.
> 3. **Anggota Penyusun Format Word (30 menit):** Salin naskah Bab 1–4 + Lampiran ke Microsoft Word (`Times New Roman 12`, spasi `1,15`, margin `4-3-3-3`), masukkan 2 gambar 3D di Lampiran 5, dan pastikan **Bab 1 s.d. Daftar Pustaka tidak lewat dari 10 halaman**.
> 4. **Ketua:** Cukup review akhir 1x sebelum dikirim ke Bu Arni untuk bimbingan minggu depan!

