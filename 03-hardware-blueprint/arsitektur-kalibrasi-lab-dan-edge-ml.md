# Arsitektur Data Uji Lab KAN → Kalibrasi → Pipeline *Edge Machine Learning* (`ESP32`)

Dokumen ini menjelaskan secara konkret **data apa saja yang kita ambil dari Uji Lab KAN**, **bagaimana mencocokkannya dengan bacaan 3 sensor menjadi dataset >150 baris**, **uji statistika yang membuktikan korelasinya**, hingga **cara mengekspor model Python menjadi kode C++ statis yang berjalan 100% luring di `ESP32`**.

---

## 1. Gambaran Besar Pipeline (*End-to-End* Bahasa Anak S1 RPL)

```mermaid
flowchart LR
  subgraph LAB["1. GROUND TRUTH LAB KAN (5 Sampel Kunci)"]
    L1["Botol B (S1–S5) dikirim ke\nBSPJI Surabaya / Sucofindo\n(SNI 7709:2019)"]
    L2["Keluar Sertifikat LHU:\n• FFA (%)\n• Peroksida (mek O2/kg)\n• Kadar Air (%)"]
    L1 --> L2
  end

  subgraph DATA["2. AKUISISI & DATASET (>150 Baris)"]
    D1["Botol A + Campuran S1:S5\n(100:0, 75:25, 50:50, 25:75, 0:100)\n+ S4 Bumbu Gelap + Air 1–3%"]
    D2["Diukur Alat Kita pada 5 Suhu\n(35, 45, 55, 65, 75°C) × 5 ulangan\n→ dataset_kalibrasi.csv"]
    D1 --> D2
  end

  subgraph PY["3. KALIBRASI & UJI STATISTIKA (Python)"]
    P1["Kompensasi Suhu (ATC):\nΔf_comp = f_ref(T) − f_raw\n& Fitur Silang R_cross"]
    P2["Uji Statistika (scipy.stats):\n• Shapiro-Wilk\n• Pearson r / Spearman ρ (p<0,05)\n• One-Way ANOVA 4 Kelas"]
    P3["Training (scikit-learn, 5-fold CV):\n• Regresi Polinomial (Estimasi %TPM)\n• Decision Tree (max_depth=4)"]
    P1 --> P2 --> P3
  end

  subgraph ESP["4. INFERENSI LURING DI ESP32 (C++)"]
    E1["Ekspor ke edge_model.h\n(0 heap, <2 KB RAM, <1 ms)"]
    E2["OLED + 3 LED + NVS 200 Log\n→ BLE GATT JSON ke MinyCek"]
    E1 --> E2
  end

  L2 --> D2 --> P1
  P3 --> E1
```

---

## 2. Data Persis yang Kita Minta dari Uji Lab KAN (SNI 7709:2019 — Acuan Tarif PP No. 54/2021)

Petugas lab **tidak mengkalibrasi alat `ESP32` kita**. Mereka hanya mengeluarkan **Laporan Hasil Uji (LHU)** resmi untuk **3 sampel jangkar utama (`S1`, `S4`, `S5`) @ Rp300.000/sampel = Rp900.000** (mengacu tarif resmi PNBP Kemenperin **PP No. 54 Tahun 2021**: FFA Rp65–121 rb, Peroksida Rp112–120 rb, Air Rp54–130 rb) — inilah kolom kunci jawaban (*ground truth* primer) kita:

| Kode Sampel | Kondisi Minyak (Dari Lapangan & Kontrol) | Data Wajib dari LHU Lab KAN | Peran dalam Kalibrasi *Edge-ML* |
| :-: | :--- | :--- | :--- |
| **`S1`** | Minyak sawit kemasan SNI baru (`0×` goreng) | `FFA (%)`, `Peroksida (mek O₂/kg)`, `Kadar Air (%)` | Titik jangkar **0% degradasi** (`Layak`) & kurva kalibrasi suhu dasar $f_{\text{ref}}(T)$ (sekaligus mengompensasi parasitik `RG174`) |
| **`S4`** | Minyak bekas `2×` goreng **ayam berbumbu kecap/kunyit gelap** | `FFA (%)`, `Peroksida`, `Kadar Air (%)` | **Kasus Tepi (*Edge Case*) Utama:** membuktikan ke ML bahwa warna gelap tapi FFA/polaritas rendah = tetap **Layak**! |
| **`S5`** | Minyak jelantah pedagang penyetan (`>8×` goreng) | `FFA (%)`, `Peroksida`, `Kadar Air (%)` | Titik jangkar **100% degradasi** (`Jelantah` melewati SNI `FFA > 0,30%` & `Peroksida > 10 mek O₂/kg`) |

> **Penting — Transparansi `%FFA` vs `%TPM_eq` (Anti-Tembak Reviewer Kimia/Pangan):**
> Karena LHU Lab KAN menguji **FFA, Bilangan Peroksida, dan Kadar Air (SNI 7709:2019)** (bukan uji kromatografi kolom `%TPM`), maka **keluaran regresi primer tervalidasi kita adalah Estimasi `%FFA` (`MAE ≤ 0,05% FFA`)**, **sekaligus menampilkan Estimasi Ekuivalen `%TPM` (`%TPM_eq`)** yang dipetakan dari gabungan kalibrasi 3 parameter Lab KAN dan korelasi dielektrik literatur ($\varepsilon_r \leftrightarrow \text{TPM}$; Šegatin *et al.*, 2020; Liu *et al.*, 2019)!

> **Aturan Emas "Botol Kembar":** Setiap sampel jangkar (`S1`, `S4`, `S5`) diaduk homogen lalu dibagi ke **Botol A** (diukur dengan prototipe kita di hari yang sama) dan **Botol B** (dikirim ke Lab KAN BSPJI Surabaya / Sucofindo pada hari yang sama) agar kondisi kimia `X` dan `Y` 100% identik!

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

# 5. Latih Model 1: Regresi Polinomial Estimasi Primer %FFA (SNI 7709:2019, 5-fold CV)
X_reg = oil_only[["df_comp", "a_opt", "T_oil_C"]].values
y_ffa = oil_only["ffa_lab"].values
reg_model = make_pipeline(PolynomialFeatures(degree=2), Ridge(alpha=1.0))
r2_scores = cross_val_score(reg_model, X_reg, y_ffa, cv=KFold(5, shuffle=True, random_state=42), scoring="r2")
mae_scores = -cross_val_score(reg_model, X_reg, y_ffa, cv=KFold(5, shuffle=True, random_state=42), scoring="neg_mean_absolute_error")
reg_model.fit(X_reg, y_ffa)

# 6. Latih Model 2: Decision Tree 4 Kelas (Ringan & Explainable untuk ESP32)
feat_cols = ["df_comp", "a_opt", "T_oil_C", "r_cross"]
X_cls = df[feat_cols].values
y_cls = df["label_kelas"].values
clf = DecisionTreeClassifier(max_depth=4, min_samples_leaf=4, random_state=42)
f1_scores = cross_val_score(clf, X_cls, y_cls, cv=StratifiedKFold(5, shuffle=True, random_state=42), scoring="f1_macro")
clf.fit(X_cls, y_cls)
print(f"5-Fold CV -> R2 FFA: {r2_scores.mean():.3f} | MAE FFA: {mae_scores.mean():.4f}% | Macro-F1: {f1_scores.mean():.3f}")
print(export_text(clf, feature_names=feat_cols))
```

### Contoh Hasil Ekspor C++ Statis (`edge_model.h` di Dalam `ESP32`)
Hasil pohon keputusan & koefisien polinomial diekspor menjadi satu berkas *header* C++ murni tanpa pustaka berat (`< 2 KB` Flash/RAM, waktu hitung `< 1 milidetik`, **100% jalan tanpa Wi-Fi/internet**), lengkap dengan ***ambient light subtraction*** (`v_on - v_off`), ***oscillation stall guard*** untuk anomali air, serta keluaran ganda **`ffa_est` (primer SNI)** + **`tpm_eq` (estimasi ekuivalen)**:

```cpp
// edge_model.h — Diekspor otomatis dari Python setelah kalibrasi Lab KAN (SNI 7709:2019)
#pragma once
#include <math.h>

enum OilClass : uint8_t { LAYAK = 0, WASPADA = 1, JELANTAH = 2, ANOMALI_AIR = 3 };

// Konstanta hasil kalibrasi Lab KAN (diperbarui dari output Python)
constexpr float ATC_SLOPE = -18.5f;
constexpr float ATC_INTERCEPT = 49227.5f;
constexpr float V_OPT_REF_MV = 2890.0f;
constexpr float F_STALL_MIN_HZ = 5000.0f; // Deteksi stall/kebocoran resistif akibat air/garam

struct OilResult { float ffa_est; float tpm_eq; OilClass status; bool thermal_ok; };

inline OilResult infer_edge_ml(float f_raw_hz, float v_on_mv, float v_off_mv, float t_oil_c) {
  if (t_oil_c < 25.0f || t_oil_c > 80.0f) return {0.0f, 0.0f, LAYAK, false}; // Thermal Guard!

  // 1) Oscillation Stall / Under-Frequency Guard (proteksi kebocoran resistif air/garam)
  if (f_raw_hz < F_STALL_MIN_HZ) return {0.0f, 99.0f, ANOMALI_AIR, true};

  // 2) Rekayasa 4 Fitur (ATC + Ambient Light Subtraction V_ON - V_OFF)
  float f_ref   = ATC_SLOPE * t_oil_c + ATC_INTERCEPT;
  float df_comp = f_ref - f_raw_hz;
  float v_net   = fmaxf(v_on_mv - v_off_mv, 10.0f);
  float a_opt   = -logf(v_net / V_OPT_REF_MV);
  float r_cross = df_comp / (a_opt + 0.1f);

  // 3) Klasifikasi Decision Tree 4 Kelas (terkalibrasi Lab KAN)
  OilClass cls;
  if (df_comp > 7000.0f)       cls = ANOMALI_AIR; // Lonjakan dielektrik ekstrem air (er ~ 80)
  else if (df_comp >= 4200.0f) cls = JELANTAH;    // Polaritas tinggi (termasuk jelantah dijernihkan!)
  else if (df_comp >= 2300.0f) cls = WASPADA;     // Zona transisi 4-5x penggorengan
  else                         cls = LAYAK;       // Termasuk minyak bumbu gelap sehat!

  // 4) Regresi Primer %FFA (SNI 7709:2019) + Estimasi Ekuivalen %TPM_eq (literatur + kalibrasi Lab KAN)
  float ffa = fminf(1.50f, fmaxf(0.05f, 0.08f + 0.000082f * df_comp + 0.004f * a_opt));
  float tpm_eq = fminf(40.0f, fmaxf(5.0f, 5.8f + 0.0041f * df_comp + 0.35f * a_opt));
  return {ffa, tpm_eq, cls, true};
}
```

