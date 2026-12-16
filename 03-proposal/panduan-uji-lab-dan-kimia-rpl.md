# Panduan Uji Lab & Kimia Minyak Goreng untuk Anak S1 RPL (PKM-KC 2027)

**Target Lab Utama:** **BB Labkesmas Surabaya** *(eks BBLK Surabaya — jalur informasi via Kakak PKL)*  
**Plan B *(jika minyak goreng tidak masuk layanan)*:** **BSPJI Surabaya** *(Kemenperin, Jl. Jagir Wonokromo)* atau **PT Sucofindo Cabang Surabaya**  
**Batas Anggaran Uji Lab (Panduan PKM-KC Hal. 10 Poin 7):** **Maksimum Rp1.000.000,00**

---

## 1. Jawaban Simpel: Ke Lab Ngapain? Minta Apa? Suruh Mereka Apa? Kita Butuh Apa?

Biar tidak bingung lagi—**kamu BUKAN menyuruh lab mengkalibrasi alat `ESP32`-mu.** Di dunia *software*, tugas lab cuma **memberikan kunci jawaban (`y_true` / *ground truth*)** untuk sampel minyak yang sama.

| Pertanyaan | Tahap 1: Bulan Ini (Desember — Alat Belum Jadi) | Tahap 2: Nanti (Jan–Feb — Alat Sudah Jadi) |
| :--- | :--- | :--- |
| **Ke lab ngapain?** | **Belum datang & belum bawa minyak.** Cukup tanya informasi layanan & tarif lewat Kakak biar angka Bab 3 & RAB proposal kita **nyata (bukan tebakan)**. | Mengantar **5 botol kecil minyak** (`S1–S5`) yang sebelumnya sudah kita celup & catat angka sensor alat kita. |
| **Minta apa ke lab?** | Minta info: apakah bisa uji **minyak goreng** parameter **FFA (Asam Lemak Bebas)**, **Bilangan Peroksida**, **Kadar Air**, (dan ada tidak **`%TPM`**)? Berapa biayanya & masuk ruang lingkup **KAN** atau tidak? | Minta **jasa uji kimia umum** untuk 5 sampel minyak goreng sesuai parameter yang tersedia *(minimal FFA + Bilangan Peroksida)*. |
| **Kita suruh mereka apa?** | Belum menyuruh apa-apa—hanya konfirmasi info layanan. | **Cukup uji kimia standar mereka** pada 5 botol berlabel `S1–S5`. Petugas lab **tidak perlu tahu** cara kerja sensor, `ESP32`, atau *Machine Learning* kita! |
| **Kita butuh apa dari lab?** | 1. Daftar parameter minyak goreng yang tersedia.<br>2. Status akreditasi **KAN**.<br>3. Tarif per parameter/sampel (cek apakah 5 sampel $\le\text{Rp1.000.000}$).<br>4. Syarat volume (ml), jenis botol, & lama hasil keluar. | **Laporan/Sertifikat Hasil Uji (LHU/SHU) resmi** berisi angka pasti `FFA (%)` & `Bilangan Peroksida (mek O₂/kg)` untuk tiap botol `S1–S5`. Angka itulah yang kita masukkan jadi kolom target di Python! |

---

## 2. Kimia Minyak Goreng Versi "Bahasa Anak RPL"

Kamu tidak perlu menghafal rumus kimia organik rumit. Cukup pakai analogi *software engineering* ini:

### A. Kenapa Minyak Goreng Rusak Bisa Kebaca Sensor Listrik?
- **Minyak Baru = *Clean Object* (`Non-Polar`):** Molekul trigliserida rapi dan simetris, tidak punya kutub listrik plus–minus → konstanta dielektriknya kecil (`~3,0–3,2`).
- **Dipanaskan Berulang `>180°C` = *Corrupted Data* karena 3 "Bug" Kimia:**
  1. **Hidrolisis (kena uap air dari gorengan):** Memecah molekul minyak menjadi **FFA (*Free Fatty Acid* / Asam Lemak Bebas)**.  
     *Batas aman **SNI 7709:2019**: maks. **`0,3%`**.*
  2. **Oksidasi (kena oksigen udara):** Membuat minyak tengik dan membentuk **Bilangan Peroksida**.  
     *Batas aman **SNI 7709:2019**: maks. **`10 mek O₂/kg`**.*
  3. **Polimerisasi:** Molekul rusak saling menempel jadi kental, gelap, dan beracun.
- **`%TPM` (*Total Polar Materials*) = Total Skor Semua Sampah Kimia di Atas:**  
  Batas aman internasional: **`< 24%–25%`**. Karena molekul rusak di atas bersifat **polar** (punya kutub listrik), makin banyak kerusakannya → **konstanta dielektrik naik (`3,0` → `>4,5`)** → kapasitansi di celah pipa stainless naik → **frekuensi `TLC555` berubah** dan kebaca `ESP32`!

### B. Analogi Kalibrasi = `model.fit(X, Y)` di *Machine Learning*
- **Input `X` (dari prototipe kita sebelum dikirim ke lab):** `[Frekuensi_TLC555_Hz, Tegangan_Optik_ADC, Suhu_DS18B20_C]`.
- **Target `Y` (dari lembar LHU resmi BB Labkesmas Surabaya):** `[FFA_lab_%, Peroksida_lab, Kadar_Air_%, Status_SNI]`.
- **Proses Kalibrasi:** Mencocokkan `X` dengan `Y` lewat Python (`scikit-learn`), lalu *export* model ke C++ di dalam `ESP32`.

> **Catatan Jujur Kalau BB Labkesmas Hanya Punya FFA & Peroksida (Tanpa `%TPM`):**  
> Itu **100% SAH secara ilmiah!** Kita tetap memakai BB Labkesmas Surabaya lewat jalur Kakak, lalu saat revisi proposal nanti kita rapikan kalimat di **Bab 3.3** agar tegas & jujur: **kalibrasi resmi mengacu parameter mutu kimia SNI 7709:2019 (FFA & Bilangan Peroksida)**, sehingga tidak mengklaim lab mengeluarkan kolom `%TPM` kalau di lembar hasil lab memang tidak ada kolom `%TPM`.

---

## 3. Chat Siap Kirim ke Kakak (PKL di BB Labkesmas Surabaya)

Tinggal copy-paste dan sesuaikan panggilan ke kakakmu:

> Kak, mumpung kakak lagi PKL di BB Labkesmas Surabaya, aku boleh minta tolong tanyain info ke bagian layanan pengujian pangan/kimia di sana nggak? Buat bahan nyusun RAB & metode proposal PKM-KC kampusku (belum kirim sampel sekarang kok, cuma cek info dulu).
>
> Mau nitip tanya 6 hal ini ya kak:
> 1. Di BB Labkesmas Surabaya **bisa uji sampel minyak goreng** nggak?
> 2. Parameter uji minyak goreng apa aja yang tersedia? Khususnya: **Asam Lemak Bebas (FFA)**, **Bilangan Peroksida**, **Kadar Air**, dan apakah ada uji **`%TPM` (*Total Polar Materials*)**?
> 3. Dari parameter minyak goreng yang ada itu, apakah sudah masuk **ruang lingkup akreditasi KAN** (nanti hasilnya berlogo KAN)?
> 4. **Tarif biayanya** berapa per parameter atau per sampel? (Soalanya pagu uji lab PKM kami maksimal Rp1 juta buat 5 sampel).
> 5. Syarat pengiriman sampelnya gimana? Minimal **berapa ml per botol**, harus pakai **botol kaca/plastik** apa, dan hasil keluar **berapa hari kerja**?
> 6. Kalau nanti daftar uji buat riset mahasiswa/PKM, cukup **daftar jalur umum/mandiri** atau perlu **surat pengantar dari kampus**?
>
> Makasih banyak ya kak, santai aja nanyanya pas kakak lagi longgar 🙏

---

## 4. Chat Siap Kirim ke Bapak (Konfirmasi Singkat Kebenaran Teori Kimia)

Sangat singkat agar tidak merepotkan Bapak—Bapak tinggal balas *"Bener"* atau mengoreksi kalau ada istilah yang kurang pas:

> Pak, aku lagi nyusun draf proposal PKM-KC bikin alat sensor uji kelayakan minyak goreng pakai sensor listrik (dielektrik), cahaya, sama suhu. Aku kan nggak punya basic kimia, boleh minta tolong cek sebentar nggak apakah 4 poin teori kimia yang aku tulis di proposal ini udah bener atau ada yang keliru?
>
> 1. Pemanasan minyak goreng berulang (`>180°C`) memicu hidrolisis (jadi **Asam Lemak Bebas / FFA**), oksidasi (jadi **Bilangan Peroksida**), dan polimerisasi; kumpulan senyawa rusaknya disebut **Total Polar Materials (TPM)** dengan batas aman pangan `<24%`.
> 2. Acuan standar Indonesia yang kami pakai **SNI 7709:2019** (FFA maks `0,3%`, Bilangan Peroksida maks `10 mek O₂/kg`, kadar air maks `0,1%`).
> 3. Penjernihan minyak jelantah pakai adsorben sederhana hanya memperbaiki warna/tampilan, tapi tidak menghilangkan seluruh senyawa polar/karsinogenik sehingga tetap tidak layak dipakai menggoreng lagi.
> 4. Karena biaya lab terbatas untuk 5 sampel resmi (dari minyak baru `S1` sampai jelantah `S5`), untuk memperbanyak titik kalibrasi alat kami berencana mencampurkan minyak baru `S1` dan jelantah `S5` dengan rasio proporsional (`100:0`, `75:25`, `50:50`, `25:75`, `0:100`) — secara kimia, apakah campuran itu sah buat estimasi kurva gradasi kerusakan?
>
> Makasih banyak Pak 🙏

---

## 5. SOP Singkat Saat Nanti Benar-Benar ke Lab (Jan–Feb 2027)

1. **Siapkan 5 Sampel Kunci (`S1–S5`):**
   - `S1`: Minyak sawit kemasan baru (`0×` goreng).
   - `S2`: Minyak bekas `2×` goreng (tahu/tempe).
   - `S3`: Minyak bekas `4–5×` goreng (zona transisi).
   - `S4`: Minyak bekas `2×` goreng **berbumbu gelap** (*edge case* — ayam ungkep/rempah).
   - `S5`: Jelantah pedagang gorengan (`>8×` goreng).
2. **Aturan Emas "Botol Kembar" (WAJIB!):**
   - Aduk tiap sampel minyak (`S1–S5`) sampai homogen (dingin/hangat `~40°C`).
   - Bagi 1 wadah yang sama menjadi **2 botol kembar berlabel identik**:
     - **Botol A (Untuk Alat Kita):** Dicelup prototipe kita di hari yang sama, dicatat `Frekuensi`, `Cahaya ADC`, dan `Suhu` di 5 variasi suhu (`35°C–75°C`).
     - **Botol B (Untuk BB Labkesmas Surabaya):** Ditutup rapat, disimpan terhindar dari sinar matahari, langsung diserahkan ke loket lab di hari yang sama (atau maksimal keesokan pagi) supaya kondisi kimia `Botol A` = `Botol B`!
3. **Terima LHU Resmi & Cocokkan di Python:** Begitu hasil lab keluar, masukkan angka `FFA` & `Peroksida` ke CSV dataset → jalankan `scikit-learn` → ekspor model ke `ESP32`.

---

## 6. Tabel Catatan Hasil Jawaban BB Labkesmas Surabaya *(Isi Setelah Kakak Balas)*

| Item Pertanyaan | Jawaban BB Labkesmas Surabaya | Catatan Tindak Lanjut Proposal |
| :--- | :--- | :--- |
| Bisa uji minyak goreng? | `[Ya / Tidak]` | *Jika Tidak → langsung kontak BSPJI Surabaya (Jl. Jagir Wonokromo)* |
| Parameter tersedia | `[ ] FFA  [ ] Peroksida  [ ] Kadar Air  [ ] %TPM` | *Minimal FFA + Peroksida = lanjut BB Labkesmas!* |
| Masuk akreditasi KAN? | `[Ya / Sebagian / Tidak]` | *Catat parameter mana yang berlogo KAN* |
| Tarif per sampel (Rp) | `Rp ... / sampel` → `× 5 = Rp ...` | *Pastikan total $\le \text{Rp1.000.000}$ (atau sesuaikan jumlah sampel jadi 3–5)* |
| Syarat botol & volume | `... ml / wadah ...` | *Masukkan ke SOP pengambilan sampel Jan–Feb* |
| Lama hasil & surat pengantar | `... hari kerja` / `[Perlu / Tidak perlu surat]` | *Siapkan surat pengantar prodi jika diminta* |

