# Peta Baca Per Paragraf: Proposal PKM-KC 2027 (Versi Anti-Pusing)

> **Kenapa file ini dibuat?**  
> Biar kamu **tidak perlu membaca teks akademik panjang sekaligus**. Setiap paragraf dari [draft-proposal-pkm-kc-2027-v1.docx](file:///d:/Project/PKM-2027/03-proposal/draft-proposal-pkm-kc-2027-v1.docx) / [draft-proposal-pkm-kc-2027-v1.md](file:///d:/Project/PKM-2027/03-proposal/draft-proposal-pkm-kc-2027-v1.md) dipecah jadi kartu ringkas: **intinya apa**, **angka wajibnya apa**, **fungsinya buat nilai PKM-KC**, dan **cara jawabnya kalau ditanya Bu Arni / juri**.  
> *(Versi interaktif klik-per-paragrafnya ada di [bedah-proposal-interaktif.html](file:///d:/Project/PKM-2027/03-proposal/bedah-proposal-interaktif.html)).*

---

## BAB 1. PENDAHULUAN *(Membangun Masalah, Kesenjangan Alat, & Solusi Kita)*

### Bab 1 • Paragraf 1 — Masalah Kesehatan dari Minyak Goreng Berulang
- **Intinya (1 kalimat):** Pedagang gorengan sering memakai minyak berulang-ulang sampai gelap demi hemat biaya, padahal secara kimia minyak itu berubah jadi racun pemicu kanker dan penyakit jantung.
- **3 Poin & Angka Wajib Tahu:**
  1. Suhu penggorengan `> 180°C` memicu reaksi oksidasi, hidrolisis, dan polimerisasi.
  2. Terbentuk 3 zat perusak: **FFA** (*free fatty acids*), **peroksida**, dan **TPM** (*total polar materials*).
  3. Rujukan ilmiahnya jelas: **Ganesan, Sukalingam and Xu (2019)**.
- **Fungsi buat Nilai PKM-KC:** Membuka pintu **Tema 2 (Kesehatan & Gizi Masyarakat)** secara *Problem-First* (bukan langsung pamer teknologi).
- **Kalau Ditanya Dospem/Juri, Jawab Gini:** *"Masalah utamanya bukan cuma minyak kelihatan hitam, Bu/Pak, tapi di suhu >180°C terbentuk senyawa polar TPM yang terbukti di jurnal kesehatan memicu kanker dan penyakit jantung."*

### Bab 1 • Paragraf 2 — Standar Resmi vs Kondisi Kacau di Lapangan
- **Intinya (1 kalimat):** Indonesia punya standar mutu minyak goreng (**SNI 7709:2019**), tapi pedagang di lapangan cuma menebak pakai mata sehingga sering salah menilai minyak berbumbu gelap atau malah menjernihkannya secara salah.
- **3 Poin & Angka Wajib Tahu:**
  1. Batas **SNI 7709:2019**: **FFA maks. `0,3%`**, **Peroksida maks. `10 mek O₂/kg`**, **Air maks. `0,1%`**.
  2. Batas internasional **TPM**: ditolak jika **`≥ 24%–25%`** (Šegatin *et al.*, 2020).
  3. Pemucatan/penjernihan minyak pakai adsorben **hanya memutihkan warna**, tidak membuang racun polarnya.
- **Fungsi buat Nilai PKM-KC:** Menunjukkan **Aspek Teori (Regulasi SNI)** dan membuktikan celah solusi lama (alat penjernih minyak biasa).
- **Kalau Ditanya Dospem/Juri, Jawab Gini:** *"Pedagang tidak punya alat ukur murah, jadi cuma mengira-ngira dari warna. Padahal minyak ayam bumbu baru bisa terlihat keruh walau masih sehat, sementara jelantah yang dijernihkan tampak bening tapi racun TPM-nya tetap tinggi."*

### Bab 1 • Paragraf 3 — Kenapa Alat yang Sudah Ada Belum Cukup?
- **Intinya (1 kalimat):** Alat pabrik resmi (**testo 270**) terlalu mahal (**Rp16–19 juta**) buat UMKM, sedangkan alat murah dari penelitian lain cuma pakai sensor cahaya/warna yang gampang tertipu bumbu gelap.
- **3 Poin & Angka Wajib Tahu:**
  1. **testo 270** (*Testo SE & Co. KGaA*): akurasi `±2,0% TPM`, suhu `40–190°C`, harga **Rp16–19 juta**.
  2. Prototipe murah terdahulu (*LED–LDR*, Thye *et al.*, 2026) cuma pakai sensor optik tunggal → **gagal di minyak bumbu gelap & kontaminasi air**.
- **Fungsi buat Nilai PKM-KC:** Memenuhi syarat wajib Panduan PKM-KC Hal. 9: **wajib menyebut produsen produk pembanding yang disempurnakan**.
- **Kalau Ditanya Dospem/Juri, Jawab Gini:** *"Alat standarnya memang sudah ada yaitu testo 270 Jerman, tapi harganya belasan juta. Kalau alat murah di jurnal sebelumnya cuma pakai sensor warna, gampang tertipu kalau minyaknya kena bumbu gelap."*

### Bab 1 • Paragraf 4 — Solusi & Kebaruan Alat Kita (Panggung Anak RPL!)
- **Intinya (1 kalimat):** Kita bikin tongkat celup 3-in-1 mirip *testo 270* seharga **±Rp410 ribu/unit** yang menggabungkan **3 sensor sekaligus + AI offline (*Edge-ML*) di `ESP32`** untuk membedakan 4 kondisi minyak.
- **3 Poin & Angka Wajib Tahu:**
  1. **3 Sensor dalam 1 Ujung Celup:** Dielektrik (`SS316–PTFE` + `TLC555`), Optik cahaya (`LED–fotodioda` dicor epoksi `>120°C`), Suhu (`DS18B20`).
  2. **Otaknya:** *Edge Machine Learning* **luring (*offline*)** di `ESP32` yang dikalibrasi ke **Lab KAN (SNI 7709:2019)**.
  3. **4 Hasil Status:** *Layak (termasuk bumbu gelap sehat)*, *Waspada*, *Jelantah*, *Anomali Air*.
- **Fungsi buat Nilai PKM-KC:** Menjual bobot **Kreativitas Gagasan (20%)** + **Kemutakhiran IPTEK (20%)** = **40% total nilai!**
- **Kalau Ditanya Dospem/Juri, Jawab Gini:** *"Kebaruan kami bukan sekadar bikin sensor murah, tapi menggabungkan 3 sinyal fisik dan melatih Edge-ML di ESP32 agar tetap akurat membedakan minyak bumbu gelap yang sehat vs jelantah vs oplosan air."*

### Bab 1 • Paragraf 5 — Posisi Hukum Alat, Manfaat ke UMKM, & Luaran PKM-KC
- **Intinya (1 kalimat):** Alat kita diposisikan sebagai **skrining cepat** (bukan pengganti izin BPOM/lab), membantu UMKM tidak salah buang minyak bumbu yang masih sehat, dan menargetkan artikel ilmiah + HKI.
- **3 Poin & Angka Wajib Tahu:**
  1. Peran alat = **skrining cepat lapangan** (*early-warning*).
  2. Manfaat nyata ke UMKM: cegah salah buang minyak sehat + riwayat uji di aplikasi + saran penyaluran aman bila rusak.
  3. Target luaran tambahan (**bobot 10%**): **Artikel Ilmiah**, **Hak Cipta** (kode/model), & **Paten Sederhana** (ujung sensor 3-in-1).
- **Fungsi buat Nilai PKM-KC:** Menutup jebakan pertanyaan Bu Arni soal lisensi uji kelayakan sekaligus mengunci **bobot Potensi Artikel/HKI (10%)**.
- **Kalau Ditanya Dospem/Juri, Jawab Gini:** *"Alat kami skrining cepat di gerobak, bukan pengganti uji lab resmi. Justru untungnya buat pedagang, mereka tidak rugi membuang minyak bumbu gelap yang sebenarnya masih layak pakai."*

---

## BAB 2. TINJAUAN PUSTAKA *(Bukti Ilmiah Bahwa Alat Ini Masuk Akal & Ada Jurnalknya)*

### Sub-bab 2.1 — Kenapa Minyak Berubah Sifat Saat Dipanaskan?
- **Intinya (1 kalimat):** Secara kimia, minyak rusak memecah trigliserida menjadi senyawa asam lemak bebas (`FFA`) dan molekul polar (`TPM`) yang menjadi dasar ukur alat.
- **3 Poin & Angka Wajib Tahu:** 3 reaksi utama (hidrolisis, oksidasi, polimerisasi); standar **SNI 7709:2019** (`FFA ≤ 0,3%`, `Peroksida ≤ 10 mek O₂/kg`); batas `TPM 24–25%`.
- **Kalau Ditanya:** *"Apakah FFA dan TPM itu sama?"* → *"Tidak sama persis, Pak/Bu. TPM mengukur total senyawa polar keseluruhan, sedangkan FFA bagian dari hidrolisis. Tapi keduanya naik beriringan saat minyak rusak, jadi bisa dikalibrasi."*

### Sub-bab 2.2 — Bukti Jurnal bahwa Pipa Stainless + `TLC555` Bisa Baca `%TPM`
- **Intinya (1 kalimat):** Jurnal fisika & pertanian membuktikan konstanta dielektrik minyak naik saat jadi jelantah (`3,0` → `4,6`), dan perubahan itu bisa dibaca murah pakai rangkaian `IC 555/TLC555` ke `ESP32`.
- **3 Poin & Angka Wajib Tahu:**
  1. $\varepsilon_r$ naik dari `3,0–3,2` ke `3,5–4,6` (Šegatin *et al.*, 2020; Usman *et al.*, 2023).
  2. Korelasi sensor kapasitif vs *testo 270* mencapai $R^2 \approx 0{,}83\text{–}0{,}95$ (Alkhaled *et al.*, 2015; Liu *et al.*, 2019).
  3. Rangkaian `IC 555` mengubah kapasitansi jadi frekuensi digital yang dibaca pin `PCNT` `ESP32` (Misto *et al.*, 2019).
- **Kalau Ditanya:** *"Emang anak RPL nggak ngarang teori alatnya?"* → *"Tidak Bu, ada 4 jurnal pendukung langsung mulai dari jurnal internasional MDPI/Elsevier sampai jurnal lokal ELKOM yang memakai IC 555."*

### Sub-bab 2.3 & Tabel 1 — Kenapa Harus Gabung 3 Sensor + `Edge-ML`?
- **Intinya (1 kalimat):** Sensor dielektrik sendirian gampang error kena suhu & air ($\varepsilon_r \approx 80$), sensor cahaya sendirian ketipu bumbu gelap, maka jurnal *Food Chemistry* 2023 menyarankan digabung pakai *Machine Learning*.
- **3 Poin & Angka Wajib Tahu:** Air punya konstanta dielektrik `~80`; hukum Beer–Lambert untuk optik; **Patil *et al.* (2023)** di *Food Chemistry* membuktikan *supervised ML* sukses memprediksi `TPC/TPM`. **Tabel 1** merangkum posisi unggul alat kita vs *testo 270* vs optik tunggal.
- **Kalau Ditanya:** *"Kenapa tidak cukup sensor dielektrik saja seperti testo 270?"* → *"Karena di UMKM Indonesia banyak air penggorengan dan bumbu gelap; fusi 3 sensor + Edge-ML membuat alat bisa menandai anomali air sekaligus tidak tertipu warna gelap."*

---

## BAB 3. TAHAP PELAKSANAAN *(Cara Bikin, Cara Kalibrasi Lab, & Cara Uji)*

### Sub-bab 3.1 & Gambar 1 — Peta Jalan 4 Bulan
- **Intinya (1 kalimat):** Pengerjaan selama 4 bulan dibagi rapi jadi 4 tahap: **Desain → Fabrikasi & Coding → Uji Lab KAN → Pelatihan AI & Uji Coba UMKM**.
- **Fungsi buat Nilai:** Menjawab kriteria **Kesesuaian Tahap Pelaksanaan (15%)**.

### Sub-bab 3.2 Poin 1 — Desain Fisik Ujung Celup Anti-Panas (Supaya Elektronik Tidak Gosong)
- **Intinya (1 kalimat):** Tidak ada papan elektronik yang masuk ke minyak panas; yang dicelup hanya pipa *stainless steel 316* berpenyekat Teflon (`260°C`), LED+fotodioda tercor epoksi `>120°C`, dan probe `DS18B20`.
- **Angka Wajib Tahu:** Suhu kerja `25°C–80°C`, pipa luar `12 mm` (6 lubang sirkulasi), as dalam `6 mm`, celah optik `5 mm`, cek wajib `OL` (anti-korslet) pakai multimeter.

### Sub-bab 3.2 Poin 2 — Otak di Gagang (`ESP32`), *Edge-ML*, & Aplikasi Pendamping
- **Intinya (1 kalimat):** Semua komponen (`ESP32`, `TLC555`, OLED, 3 LED, baterai `18650`, `USB-C TP4056`) masuk rapi di gagang 3D print PETG, memproses model ML Python→C++ dalam `<10 detik`, lalu sinkron via BLE/Wi-Fi ke aplikasi.
- **Angka Wajib Tahu:** Pin penting: `GPIO 4` (frekuensi dielektrik), `GPIO 34` (`ADC1` fotodioda), `GPIO 5` (`DS18B20`), `GPIO 21/22` (OLED), `GPIO 25` (LED optik). *Thermal guard* menolak ukur jika `<25°C` atau `>80°C`.

### Sub-bab 3.3 — Cara Kalibrasi Resmi ke Lab KAN (Tanpa Bikin RAB Jebol!)
- **Intinya (1 kalimat):** Kita uji **5 sampel kunci** ke Lab terakreditasi KAN (**BSPJI Surabaya / Sucofindo**) untuk dapat angka sah **SNI 7709:2019**, lalu diperbanyak secara ilmiah lewat pencampuran proporsional & variasi suhu jadi **>150 data latih AI**.
- **5 Sampel Kunci:** `S1` (baru `0×`), `S2` (`2×`), `S3` (kritis `4–5×`), `S4` (**minyak bumbu gelap `2×` = *edge case***), `S5` (jelantah `>8×`).
- **Trik >150 Data:** Campur `S1:S5` (`100:0` s.d. `0:100`) × 5 suhu (`35°C–75°C`) × 5 ulangan + kontrol air `1–3%`.
- **Kalau Ditanya:** *"Lima sampel lab apa cukup buat melatih Machine Learning?"* → *"Lima sampel lab adalah jangkar kimia resminya (ground truth). Dari situ kami interpolasi pakai kurva pencampuran proporsional dan variasi suhu 35–75°C hingga terkumpul >150 titik data valid untuk model ringan Decision Tree/regresi."*

### Sub-bab 3.4 & Tabel 2 — Target Angka Keberhasilan (Biar Tidak Subjektif!)
- **Intinya (1 kalimat):** Semua klaim "akurat dan cepat" dibuktikan pakai 5 target angka yang jelas plus uji coba langsung ke `5–10` UMKM kuliner Surabaya.
- **5 Target Wajib Hafal (Tabel 2):**
  1. Akurasi Regresi: **$R^2 \ge 0{,}85$**, **MAE $\le 2{,}0\%$**.
  2. Akurasi Klasifikasi 4 Kelas: **$\ge 85\%$**.
  3. Kecepatan & Stabilitas: **$< 10$ detik**, **RSD $< 3\%$**.
  4. Ketahanan Fisik: **tahan `75°C` selama `15 menit`**, tahanan antar-elektroda **`OL`**.
  5. Uji Pengguna: **`≥ 90%` sukses pakai**, skor **UEQ-S minimal *Good***.

---

## BAB 4 & LAMPIRAN *(Uang, Jadwal, & Syarat Administrasi Anti-Gugur Tahap 1)*

- **Tabel 3 & Lampiran 2 (RAB Rp8.500.000):**
  - Sumber dana: Belmawa **`Rp7.500.000`** + PT **`Rp1.000.000`**.
  - Rincian Pos: **Bahan `Rp4.950.000` (`58,24%` ≤ 60%)** | **Sewa `Rp1.250.000` (`14,71%` ≤ 15%; Uji Lab KAN pas `Rp1.000.000`)** | **Transport `Rp1.050.000` (`12,35%` ≤ 30%)** | **Lain-lain `Rp1.250.000` (`14,71%` ≤ 15%; termasuk *Ads* medsos `Rp450.000` ≤ Rp500rb & Jasa Bubut/3D Print)**.
- **Tabel 4 (Jadwal 4 Bulan):** Membentang 4 bulan (maks. batas panduan), sudah dibagi per penanggung jawab (`[Ketua]`, `[Anggota 1–3]`).
- **6 Lampiran Wajib (Hal. 12 Panduan):**
  - **Lampiran 1:** Biodata Ketua, Anggota, & Dospem (**wajib tanda tangan basah asli + scan 1 halaman penuh!**).
  - **Lampiran 2:** Justifikasi Anggaran detail (`Rp8.500.000`).
  - **Lampiran 3:** Susunan Tim & Pembagian Tugas (4 peran fungsional S1 RPL).
  - **Lampiran 4:** Surat Pernyataan Ketua (**materai Rp10.000 + tanda tangan basah + komitmen GenAI**).
  - **Lampiran 5:** Gambaran Teknologi + **2 Gambar Render 3D** + **Pinout `ESP32`**.
  - **Lampiran 6:** Hasil Uji Similaritas Turnitin/iThenticate (**maks. `25%`**).

