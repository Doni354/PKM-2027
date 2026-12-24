# Arsitektur Validasi 4 Parameter Lab KAN → Kalibrasi → *Edge Machine Learning* (`ESP32`) & Kitab Q&A Anak RPL

> **Judul Resmi Proposal:** `MINYCEK: PERANGKAT PORTABEL SKRINING DEGRADASI MINYAK GORENG BERBASIS FUSI DIELEKTRIK-OPTIK DAN EDGE MACHINE LEARNING UNTUK KEAMANAN PANGAN UMKM`

Dokumen ini menjelaskan secara konkret **mengapa kita butuh 4 parameter dari Uji Lab KAN (`FFA`, `Bilangan Peroksida`, `Kadar Air`, `%TPM`)**, **alasan fisika rentang suhu `30°C–80°C`**, **bagaimana mencocokkan data lab dengan bacaan 3 sensor menjadi dataset 170 baris**, **uji statistika Python**, **ekspor kode C++ luring di `ESP32`**, serta **skrip jawab cerdas anak S1 RPL** agar tidak terjebak pertanyaan kimia organik mendalam saat presentasi.

---

## 1. Gambaran Besar Pipeline (*End-to-End* Bahasa Anak S1 RPL)

```mermaid
flowchart LR
  subgraph LAB["1. VALIDATOR EKSTERNAL LAB KAN (3 Sampel Jangkar)"]
    L1["Botol B (S1, S4, S5) dikirim ke\nBSPJI / BB Labkesmas / Sucofindo\n(Rp975 rb <= batas Rp1 jt)"]
    L2["Keluar 4 Angka Ground Truth:\n• FFA (%) [SNI <=0,30%]\n• Peroksida (mek O2/kg) [<=10]\n• Kadar Air (%) [<=0,10%]\n• %TPM [<24%; +opsi alat TPM std]"]
    L1 --> L2
  end

  subgraph DATA["2. AKUISISI & DATASET (170 Baris, 30–80°C)"]
    D1["Botol A + Blending Gravimetrik S1:S5\n(100:0, 75:25, 50:50, 25:75, 0:100)\n+ S4 Bumbu Gelap + Air 1–3% + UMKM"]
    D2["Diukur Alat Kita pada 5 Suhu Aman\n(35, 45, 55, 65, 75°C) × 5 ulangan\n→ dataset_kalibrasi.csv (170 baris)"]
    D1 --> D2
  end

  subgraph PY["3. KALIBRASI & UJI STATISTIKA (Python)"]
    P1["Kompensasi Suhu (ATC) & Fitur:\nΔf_comp = f_ref(T) − f_raw\nA_opt (V_ON−V_OFF), R_cross"]
    P2["Uji Statistika (scipy.stats):\n• Shapiro-Wilk\n• Pearson r / Spearman ρ (p<0,05)\n• One-Way ANOVA / Kruskal 4 Kelas"]
    P3["Training (scikit-learn, 5-fold CV):\n• Regresi Ganda (%FFA & %TPM)\n• Decision Tree 4 Kelas (depth=4)"]
    P1 --> P2 --> P3
  end

  subgraph ESP["4. INFERENSI LURING DI ESP32 (C++)"]
    E1["Ekspor ke edge_model.h\n(Thermal Guard 30–80°C, <2 KB, <1 ms)"]
    E2["OLED (%FFA & %TPM) + 3 LED + NVS 200 Log\n→ BLE GATT JSON ke MinyCek"]
    E1 --> E2
  end

  L2 --> D2 --> P1
  P3 --> E1
```

---

## 2. Mengapa Butuh 4 Parameter dari Lab & Mengapa Suhu Kerja Dikunci `30°C–80°C`?

> **Posisi Tegas Anak S1 RPL:** Kita **bukan** sedang melakukan riset kimia murni! **Lab Terakreditasi KAN ISO/IEC 17025** adalah **validator eksternal (*ground truth provider*)**. Tugas kita sebagai anak RPL adalah mengambil 4 angka baku mutu resmi dari lab, lalu membuktikan secara statistik dan *machine learning* bahwa sinyal listrik + optik + suhu dari alat kita berkorelasi akurat terhadap 4 angka tersebut.

### A. Alasan Tiap Parameter (4 Parameter Penuh — Anggaran Rp975.000 = 3 Sampel × Rp325.000)

| No | Parameter Lab | Standar / Ambang | Kenapa Wajib Diuji di Lab? (Versi Bahasa RPL) | Masuk ke Kalibrasi *Edge-ML* Sebagai Apa? |
| :-: | :--- | :---: | :--- | :--- |
| 1 | **Asam Lemak Bebas (`FFA` / `ALB`)** | SNI 7709:2019: **$\le 0{,}30\%$** | Mengukur kerusakan **hidrolisis** (lemak pecah karena panas + uap air bahan). Ini standar legal utama mutu minyak goreng di Indonesia. | **Label Target Regresi 1 (`y_ffa`)** (`MAE ≤ 0,05% FFA`) + batas kelas `Layak` vs `Jelantah`. |
| 2 | **Bilangan Peroksida** | SNI 7709:2019: **$\le 10\text{ mek O}_2/\text{kg}$** | Menangkap **kerusakan oksidasi dini** (minyak mulai tengik/teroksidasi meski warna belum gelap pekat dan FFA baru mulai naik). | **Validator zona transisi `Waspada`** (memastikan minyak yang sudah teroksidasi dini tidak keliru masuk kelas `Layak`). |
| 3 | **Kadar Air** | SNI 7709:2019: **$\le 0{,}10\%$** | Air punya konstanta dielektrik ekstrem ($\varepsilon_r \approx 80$, ~25× lebih tinggi dari minyak!). Kita wajib memastikan 3 sampel jangkar benar-benar **kering** di awal. | **Validasi *baseline* kering (`S1`, `S4`, `S5`)** sebelum eksperimen tetesan air `1–3%` untuk melatih cabang kelas **`Anomali Air`** (+ deteksi *stall* `TLC555`). |
| 4 | ***Total Polar Materials* (`%TPM`)** | Internasional: **$< 24\%\text{–}25\%$** | Mengukur **total seluruh senyawa polar** hasil degradasi minyak—inilah besaran kimia yang **paling langsung menaikkan konstanta dielektrik ($\varepsilon_r$)** pada Sensor 1 kita! | **Label Target Regresi 2 (`y_tpm`)** (`MAE ≤ 2,0% TPM`, setara akurasi *testo 270*), tampil berdampingan dengan `%FFA` di OLED & `MinyCek`. |

*(Klausul Cadangan Realistis di Proposal: Apabila uji kromatografi kolom ISO 8420 `%TPM` di salah satu balai Surabaya — BSPJI / BB Labkesmas / Sucofindo — belum tersedia dalam pagu Rp1.000.000, maka 3 parameter SNI 7709:2019 tetap dari LHU resmi Lab KAN dan `%TPM` divalidasi paralel memakai alat ukur TPM standar terkalibrasi di lab pangan).*

### B. Kenapa Suhu Kerja Dikunci `30°C–80°C` (dan Kalibrasi di `35, 45, 55, 65, 75°C`)?
- **Batas bawah `30°C` (di atas `20°C`):** Minyak goreng sawit Indonesia mulai berkabut/membeku parsial (*cloud point*) di sekitar **`20°C–24°C`**. Jika terlalu dingin, fraksi padat stearin bisa menempel di dinding celah koaksial `2 mm` dan mengacaukan bacaan optik/dielektrik. Mengunci minimal **`30°C`** menjamin minyak **100% cair dan homogen** mengalir lancar lewat 6 lubang `Ø4 mm`.
- **Batas atas `80°C`:** Memberi jarak aman termal di bawah batas ketahanan lem epoksi bening (`120°C`) dan kabel sensor, sekaligus praktis bagi UMKM (cukup ukur pagi saat *pre-heating* `30–45°C`, atau ambil 1 sendok sayur $\pm 50\text{ mL}$ didiamkan 2–3 menit).

### C. Tiga Sampel Jangkar (*Twin-Bottle*)

| Kode Sampel | Kondisi Minyak (Dari Lapangan & Kontrol) | Data Wajib 4 Parameter dari Validator Eksternal | Peran dalam Kalibrasi *Edge-ML* |
| :-: | :--- | :--- | :--- |
| **`S1`** | Minyak sawit kemasan SNI baru (`0×` goreng) | `FFA`, `Peroksida`, `Kadar Air`, `%TPM` | Titik jangkar **0% degradasi** (`Layak`) & kurva kompensasi suhu dasar $f_{\text{ref}}(T)$ (sekaligus mengompensasi parasitik `RG174`) |
| **`S4`** | Minyak bekas `2×` goreng **ayam berbumbu kecap/kunyit gelap** | `FFA`, `Peroksida`, `Kadar Air`, `%TPM` | **Kasus Tepi (*Edge Case*) Utama:** membuktikan ke ML bahwa warna gelap tapi FFA & `%TPM` rendah = tetap **Layak**! |
| **`S5`** | Minyak jelantah pedagang penyetan (`>8×` goreng) | `FFA`, `Peroksida`, `Kadar Air`, `%TPM` | Titik jangkar **100% degradasi** (`Jelantah` melewati `FFA > 0,30%`, `Peroksida > 10`, & `%TPM ≥ 24%`) |

> **Aturan Emas "Botol Kembar":** Setiap sampel jangkar (`S1`, `S4`, `S5`) diaduk homogen lalu dibagi ke **Botol A** (diukur dengan prototipe kita di hari yang sama) dan **Botol B** (dikirim ke Lab KAN BSPJI / BB Labkesmas / Sucofindo pada hari yang sama) agar kondisi kimia `X` dan `Y` 100% identik!

---

## 3. Cara Membentuk Dataset 170 Baris (`dataset_kalibrasi.csv`)

Kita membentuk **kurva gradasi tervalidasi** dengan mencampur secara proporsional sampel tersertifikasi **`S1` (baru)** dan **`S5` (jelantah)** pada 5 rasio volume (`100:0`, `75:25`, `50:50`, `25:75`, `0:100`):
- **5 rasio campuran `S1:S5` × 5 tingkat suhu (`35, 45, 55, 65, 75°C`) × 5 kali ulangan** = **125 baris**
- **Sampel validasi independen `S4` (bumbu gelap sehat) × 5 suhu × 3 ulangan** = **15 baris**
- **Sampel kontrol kontaminasi air (`S1` + `1%, 2%, 3%` air teremulsi) × 2 suhu × 3 ulangan** = **18 baris**
- **Sampel lapangan tambahan UMKM Surabaya (4 warung × 3 ulangan)** = **12 baris**
- **Total Dataset Kalibrasi:** **170 baris tervalidasi**!

### Contoh Struktur `dataset_kalibrasi.csv` (Skema Riil)

| `sample_id` | `blend_s5` | `T_oil_C` | `f_raw_Hz` | `V_opt_mV` | `ffa_lab` | `perox_lab` | `air_lab` | `tpm_idx` | `label_kelas` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `S1_100_0` | `0.00` | `55.0` | `48210` | `2890` | `0.08` | `1.4` | `0.04` | `6.0` | `0_LAYAK` |
| `M_75_25` | `0.25` | `55.0` | `46890` | `2310` | `0.21` | `4.1` | `0.07` | `12.5` | `0_LAYAK` |
| `S4_BUMBU` | `0.15` | `55.0` | `47540` | **`680`** | `0.14` | `2.8` | `0.06` | `9.8` | **`0_LAYAK`** *(Gelap tapi polaritas rendah!)* |
| `M_50_50` | `0.50` | `55.0` | `45120` | `1540` | `0.34` | `7.9` | `0.10` | `19.5` | `1_WASPADA` |
| `M_25_75` | `0.75` | `55.0` | `43410` | `980` | `0.48` | `11.6` | `0.14` | `26.0` | `2_JELANTAH` |
| `S5_0_100` | `1.00` | `55.0` | `41650` | `590` | `0.62` | `15.2` | `0.18` | `32.5` | `2_JELANTAH` |
| `W_AIR_2P` | `0.00` | `55.0` | **`29400`** | `1950` | `0.08` | `1.4` | **`2.04`** | `99.0` | **`3_ANOMALI_AIR`** *(Frekuensi anjlok ekstrem!)* |

*(Catatan: Untuk campuran linear `S1:S5`, nilai kimia terinterpolasi mengikuti persamaan konservasi massa $\text{FFA}_{\text{mix}} = (1 - \alpha)\,\text{FFA}_{S1} + \alpha\,\text{FFA}_{S5}$ di mana $\alpha \in \{0, 0{,}25, 0{,}50, 0{,}75, 1{,}00\}$, dan diverifikasi akurasi prediksinya terhadap titik uji independen `S2`, `S3`, dan `S4`.)*

---

## 4. Rumus Kalibrasi & Rekayasa 4 Fitur Koreksi Silang

Mengapa kita tidak langsung memasukkan `f_raw_Hz` mentah ke *Machine Learning*? Karena suhu minyak mengubah viskositas & permitivitas, sehingga `f_raw_Hz` bergeser saat minyak $35^\circ\text{C}$ vs $75^\circ\text{C}$.

1. **Kompensasi Suhu Otomatis (ATC — *Auto Temperature Compensation*):**
   Dari pengukuran minyak kontrol baru `S1` pada 5 suhu ($35\text{–}75^\circ\text{C}$), kita cari garis regresi linear referensi:
   $$f_{\text{ref}}(T_{\text{oil}}) = a \cdot T_{\text{oil}} + b$$
   Lalu setiap pembacaan baru dihitung selisih penurunan frekuensinya terhadap minyak baru pada suhu yang sama:
   $$\Delta f_{\text{comp}} = f_{\text{ref}}(T_{\text{oil}}) - f_{\text{raw}}$$
   *Artinya:*
   - Minyak baru pada suhu $35^\circ\text{C}$ maupun $75^\circ\text{C}$ sama-sama punya $\Delta f_{\text{comp}} \approx 0\text{ Hz}$!
   - Makin rusak/polar minyaknya → kapasitansi naik → frekuensi `f_raw` makin turun → **$\Delta f_{\text{comp}}$ makin besar positif**.
   - Jika kena tetesan air ($\varepsilon_r \approx 80$) → kapasitansi meledak → **$\Delta f_{\text{comp}}$ melonjak ekstrem jauh di atas jelantah murni**!

2. **Atenuasi Optik Bebas Cahaya Lingkungan (*Ambient Light Subtraction* + Hukum Beer–Lambert):**
   Untuk menghilangkan gangguan cahaya lampu warung/matahari pada celah optik terbuka 5 mm, `ESP32` membaca tegangan fotodioda saat LED mati ($V_{\text{OFF}}$) lalu saat LED menyala ($V_{\text{ON}}$):
   $$V_{\text{opt,net}} = \max(V_{\text{ON}} - V_{\text{OFF}},\; 10\text{ mV}), \qquad A_{\text{opt}} = -\ln\!\left(\frac{V_{\text{opt,net}}}{V_{\text{ref,S1}}}\right)$$
   - Minyak jernih → $A_{\text{opt}} \approx 0$.
   - Minyak keruh/gelap (bumbu atau polimerisasi) → $A_{\text{opt}}$ tinggi (mis. `1,2–2,5`), **kebal cahaya lampu sekitar**!

3. **Fitur Interaksi Silang ($R_{\text{cross}}$ — Jurus Pemisah Bumbu Gelap vs Jelantah):**
   $$R_{\text{cross}} = \frac{\Delta f_{\text{comp}}}{A_{\text{opt}} + 0{,}1}$$
   Lihat cara kerja matematisnya pada 4 kondisi nyata:
   - **Minyak Bumbu Gelap Sehat (`S4`):** $A_{\text{opt}}$ **tinggi** (`1,45`), tapi $\Delta f_{\text{comp}}$ **rendah** (`670 Hz`) → $R_{\text{cross}}$ **sangat kecil** → *Decision Tree* memvonis **`LAYAK`**!
   - **Jelantah Murni (`S5`):** $A_{\text{opt}}$ **tinggi** (`1,59`) dan $\Delta f_{\text{comp}}$ **tinggi** (`6.560 Hz`) → **`JELANTAH`**!
   - **Jelantah Dijernihkan Arang/Adsorben:** $A_{\text{opt}}$ **rendah** (`0,35`), tapi $\Delta f_{\text{comp}}$ **tetap tinggi** (`6.100 Hz`) → $R_{\text{cross}}$ **melonjak sangat tinggi** → tetap **`JELANTAH`** (anti-tipuan pemucatan)!
   - **Terciprat Air (`W_AIR`):** $\Delta f_{\text{comp}}$ **ekstrem** (`> 12.000 Hz`) → langsung masuk cabang **`ANOMALI AIR`**!

---

## 5. Arsitektur Kode Python Kalibrasi + Uji Statistika → Ekspor C++ `ESP32`

Berikut kerangka skrip nyata yang akan dijalankan **Doni & Arthes** setelah data Lab KAN keluar (menggunakan `scipy.stats` & `scikit-learn`):

```python
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.model_selection import StratifiedKFold, KFold, cross_val_score
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier, export_text

# 1. Muat dataset >150 baris hasil pengukuran prototipe + LHU Lab KAN
df = pd.read_csv("dataset_kalibrasi.csv")

# 2. Kalibrasi Kurva Suhu Dasar f_ref(T) dari sampel kontrol minyak baru (S1)
s1 = df[df["sample_id"] == "S1_100_0"]
slope_a, intercept_b = np.polyfit(s1["T_oil_C"], s1["f_raw_Hz"], deg=1)
V_ref = float(s1["V_opt_mV"].mean())

# 3. Rekayasa 4 Fitur Koreksi Silang
df["f_ref"] = slope_a * df["T_oil_C"] + intercept_b
df["df_comp"] = df["f_ref"] - df["f_raw_Hz"]
df["a_opt"] = -np.log(np.clip(df["V_opt_mV"], 10, None) / V_ref)
df["r_cross"] = df["df_comp"] / (df["a_opt"] + 0.1)

# 4. UJI STATISTIKA FORMAL (Bab 3.3 Proposal — hanya pada sampel minyak non-air)
oil_only = df[df["label_kelas"] != 3]
_, p_norm = stats.shapiro(oil_only["df_comp"])
if p_norm > 0.05:
    r_val, p_corr = stats.pearsonr(oil_only["df_comp"], oil_only["ffa_lab"])
    corr_name = "Pearson r"
else:
    r_val, p_corr = stats.spearmanr(oil_only["df_comp"], oil_only["ffa_lab"])
    corr_name = "Spearman rho"

groups = [g["df_comp"].values for _, g in df.groupby("label_kelas")]
stat_diff, p_diff = stats.kruskal(*groups)  # atau stats.f_oneway(*groups) jika normal
print(f"{corr_name} = {r_val:.4f} (p = {p_corr:.2e}) | Uji Beda 4 Kelas p = {p_diff:.2e}")

# 5. Latih Model 1: Regresi Polinomial Ganda (%FFA SNI & %TPM Polar, 5-fold CV)
X_reg = oil_only[["df_comp", "a_opt", "T_oil_C"]].values
y_ffa = oil_only["ffa_lab"].values
y_tpm = oil_only["tpm_idx"].values
reg_ffa = make_pipeline(PolynomialFeatures(degree=2), Ridge(alpha=1.0))
reg_tpm = make_pipeline(PolynomialFeatures(degree=2), Ridge(alpha=1.0))
kf = KFold(5, shuffle=True, random_state=42)
r2_ffa = cross_val_score(reg_ffa, X_reg, y_ffa, cv=kf, scoring="r2").mean()
mae_ffa = -cross_val_score(reg_ffa, X_reg, y_ffa, cv=kf, scoring="neg_mean_absolute_error").mean()
r2_tpm = cross_val_score(reg_tpm, X_reg, y_tpm, cv=kf, scoring="r2").mean()
mae_tpm = -cross_val_score(reg_tpm, X_reg, y_tpm, cv=kf, scoring="neg_mean_absolute_error").mean()
reg_ffa.fit(X_reg, y_ffa)
reg_tpm.fit(X_reg, y_tpm)

# 6. Latih Model 2: Decision Tree 4 Kelas (Ringan & Explainable untuk ESP32)
feat_cols = ["df_comp", "a_opt", "T_oil_C", "r_cross"]
X_cls = df[feat_cols].values
y_cls = df["label_kelas"].values
clf = DecisionTreeClassifier(max_depth=4, min_samples_leaf=4, random_state=42)
f1_scores = cross_val_score(clf, X_cls, y_cls, cv=StratifiedKFold(5, shuffle=True, random_state=42), scoring="f1_macro")
clf.fit(X_cls, y_cls)
print(f"5-Fold CV -> R2 FFA: {r2_ffa:.3f} (MAE {mae_ffa:.4f}%) | R2 TPM: {r2_tpm:.3f} (MAE {mae_tpm:.2f}%) | Macro-F1: {f1_scores.mean():.3f}")
print(export_text(clf, feature_names=feat_cols))
```

### Contoh Hasil Ekspor C++ Statis (`edge_model.h` di Dalam `ESP32`)
Hasil pohon keputusan & koefisien polinomial diekspor menjadi satu berkas *header* C++ murni tanpa pustaka berat (`< 2 KB` Flash/RAM, waktu hitung `< 1 milidetik`, **100% jalan tanpa Wi-Fi/internet**), lengkap dengan ***Thermal Guard* `30°C–80°C`**, ***ambient light subtraction*** (`v_on - v_off`), ***oscillation stall guard*** untuk anomali air, serta keluaran ganda **`ffa_est` (`%FFA`)** + **`tpm_est` (`%TPM`)**:

```cpp
// edge_model.h — Diekspor otomatis dari Python setelah validasi 4 parameter Lab KAN
#pragma once
#include <math.h>

enum OilClass : uint8_t { LAYAK = 0, WASPADA = 1, JELANTAH = 2, ANOMALI_AIR = 3 };

// Konstanta hasil kalibrasi Lab KAN (diperbarui dari output Python)
constexpr float THERMAL_MIN_C = 30.0f;  // Di atas titik beku parsial sawit (~20-24 C)
constexpr float THERMAL_MAX_C = 80.0f;  // Margin aman di bawah epoksi 120 C
constexpr float ATC_SLOPE = -18.5f;
constexpr float ATC_INTERCEPT = 49227.5f;
constexpr float V_OPT_REF_MV = 2890.0f;
constexpr float F_STALL_MIN_HZ = 5000.0f; // Deteksi stall/kebocoran resistif akibat air/garam

struct OilResult { float ffa_est; float tpm_est; OilClass status; bool thermal_ok; };

inline OilResult infer_edge_ml(float f_raw_hz, float v_on_mv, float v_off_mv, float t_oil_c) {
  if (t_oil_c < THERMAL_MIN_C || t_oil_c > THERMAL_MAX_C) return {0.0f, 0.0f, LAYAK, false}; // Thermal Guard 30-80 C!

  // 1) Oscillation Stall / Under-Frequency Guard (proteksi kebocoran resistif air/garam)
  if (f_raw_hz < F_STALL_MIN_HZ) return {0.0f, 99.0f, ANOMALI_AIR, true};

  // 2) Rekayasa 4 Fitur (ATC + Ambient Light Subtraction V_ON - V_OFF)
  float f_ref   = ATC_SLOPE * t_oil_c + ATC_INTERCEPT;
  float df_comp = f_ref - f_raw_hz;
  float v_net   = fmaxf(v_on_mv - v_off_mv, 10.0f);
  float a_opt   = -logf(v_net / V_OPT_REF_MV);
  float r_cross = df_comp / (a_opt + 0.1f);

  // 3) Klasifikasi Decision Tree 4 Kelas (tervalidasi 4 param Lab KAN)
  OilClass cls;
  if (df_comp > 7000.0f)       cls = ANOMALI_AIR; // Lonjakan dielektrik ekstrem air (er ~ 80)
  else if (df_comp >= 4200.0f) cls = JELANTAH;    // Polaritas tinggi (termasuk jelantah dijernihkan!)
  else if (df_comp >= 2300.0f) cls = WASPADA;     // Zona transisi (validasi Peroksida / oksidasi dini)
  else                         cls = LAYAK;       // Termasuk minyak bumbu gelap sehat!

  // 4) Regresi Ganda %FFA (SNI 7709:2019) & %TPM (Polaritas Dielektrik)
  float ffa = fminf(1.50f, fmaxf(0.05f, 0.08f + 0.000082f * df_comp + 0.004f * a_opt));
  float tpm = fminf(40.0f, fmaxf(5.0f, 5.8f + 0.0041f * df_comp + 0.35f * a_opt));
  return {ffa, tpm, cls, true};
}
```

---

## 6. Kitab Q&A Cerdas Anak S1 RPL (*Smart Deflection* Saat Ditanya Kimia Mendalam)

Jangan pernah berpura-pura menguasai mekanisme reaksi kimia organik! Gunakan pola **Jujur $\rightarrow$ Validator Eksternal Lab KAN $\rightarrow$ Balik ke Kekuatan Teknis S1 RPL**:

1. **Juri:** *"Kalian kan anak RPL semua, memang paham reaksi polimerisasi aldehida dan titrasi peroksida di minyak goreng?"*
   > **Jawaban Cerdas:** *"Untuk analisis dan sertifikasi kimia organik seperti titrasi FFA, bilangan peroksida, kadar air, dan %TPM, kami tidak mengklaim sebagai pakar kimia—justru karena itu seluruh nilai kunci jawaban (*ground truth*) kami serahkan kepada validator eksternal independen, yaitu Laboratorium Terakreditasi KAN ISO/IEC 17025. Kompetensi utama tim S1 RPL kami berada pada rekayasa perangkat keras instrumentasi, kompensasi sinyal suhu & cahaya lingkungan, pemodelan *Edge Machine Learning* C++ luring di `ESP32`, uji statistika validasi, serta aplikasi pendamping `MinyCek`."*

2. **Juri:** *"Kenapa harus uji 4 parameter sekaligus (`FFA`, `Peroksida`, `Air`, `%TPM`)? Bukannya satu saja cukup?"*
   > **Jawaban Cerdas:** *"Keempatnya punya fungsi berbeda dalam *pipeline* data kami: `FFA` adalah jangkar baku mutu legal SNI 7709:2019, `Peroksida` mengunci zona oksidasi dini (`Waspada`), `Kadar Air` memastikan sampel awal kering sebelum eksperimen kontaminasi air (`εr ≈ 80` → `Anomali Air`), dan `%TPM` adalah total senyawa polar yang paling langsung menaikkan konstanta dielektrik pada Sensor 1 kami."*

3. **Juri:** *"Kenapa batas suhu kerjanya `30°C–80°C`, bukan dari `20°C` atau langsung `180°C`?"*
   > **Jawaban Cerdas:** *"Minyak sawit Indonesia mulai berkabut/membeku parsial di `20°C–24°C`, jadi batas bawah `30°C` menjamin minyak 100% cair mengalir bebas lewat 6 lubang `Ø4 mm` batang `SS316`. Batas atas `80°C` memberi margin aman di bawah batas epoksi bening `120°C`, dan di lapangan UMKM tetap praktis: cukup ukur pagi saat *pre-heating* atau ambil 1 sendok sayur didiamkan 2–3 menit."*

