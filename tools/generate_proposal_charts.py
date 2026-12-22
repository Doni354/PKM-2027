r"""
Generate 4 domain-separated, publication-grade 300 DPI scientific charts
(Pie/Donut, Forest Plot 95% CI, Surabaya Bar + p-value Significance, Dielectric + R^2 Range Plot)
plus clean 3D prototype composite for PKM-KC 2027 Proposal v3 (Tema 2: Kesehatan).

Run with:
  uv run --with matplotlib --with pillow python d:\Project\PKM-2027\tools\generate_proposal_charts.py
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(r"d:\Project\PKM-2027")
CHARTS_DIR = ROOT / "03-proposal" / "charts"
RENDERS_DIR = ROOT / "02-ideasi" / "assets" / "renders"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#CBD5E1",
    "axes.linewidth": 0.9,
    "xtick.color": "#1E293B",
    "ytick.color": "#1E293B",
    "text.color": "#0F172A",
})


def build_fig1_pie_who_ski() -> Path:
    """
    Gambar 1 (Bab 1.1 — Epidemiologi Global/Nasional):
      Panel A: Donut Chart Proporsi Kematian Indonesia (WHO NCD Profile, data 2022)
      Panel B: Pie Chart Frekuensi Konsumsi Gorengan/Berlemak Nasional (SKI Kemenkes, data 2023)
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.1), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")

    # Panel A: WHO Indonesia Mortality Donut Chart
    who_vals = [35, 14, 25, 26]
    who_labels = [
        "Kardiovaskular\n(CVD: 35%)",
        "Kanker\n(14%)",
        "PTM Lainnya\n(25%)",
        "Non-PTM\n(26%)",
    ]
    who_cols = ["#B91C1C", "#EA580C", "#F59E0B", "#CBD5E1"]
    wedges1, texts1 = ax1.pie(
        who_vals,
        labels=who_labels,
        colors=who_cols,
        startangle=140,
        explode=(0.04, 0.03, 0.0, 0.0),
        wedgeprops=dict(width=0.46, edgecolor="#FFFFFF", linewidth=2.0),
        textprops=dict(fontsize=8.3, fontweight="bold", color="#0F172A"),
        labeldistance=1.14,
    )
    ax1.text(0, 0.05, "74%", ha="center", va="center", fontsize=17, fontweight="bold", color="#991B1B")
    ax1.text(0, -0.17, "Total Kematian\nAkibat PTM", ha="center", va="center", fontsize=8.0, fontweight="bold", color="#475569")
    ax1.set_title("A. Proporsi Penyebab Kematian Indonesia\n(WHO NCD Profile, data 2022)", fontsize=9.8, fontweight="bold", pad=8)

    # Panel B: SKI 2023 Fried Food Consumption Pie Chart
    ski_vals = [37.4, 51.7, 10.9]
    ski_labels = [
        "Setiap Hari\n(37,4%)",
        "1–6× / Minggu\n(51,7%)",
        "Jarang\n(10,9%)",
    ]
    ski_cols = ["#0F766E", "#14B8A6", "#CBD5E1"]
    wedges2, texts2 = ax2.pie(
        ski_vals,
        labels=ski_labels,
        colors=ski_cols,
        startangle=115,
        explode=(0.05, 0.02, 0.0),
        wedgeprops=dict(width=0.46, edgecolor="#FFFFFF", linewidth=2.0),
        textprops=dict(fontsize=8.4, fontweight="bold", color="#0F172A"),
        labeldistance=1.14,
    )
    ax2.text(0, 0.05, "89,1%", ha="center", va="center", fontsize=16, fontweight="bold", color="#115E59")
    ax2.text(0, -0.17, "Rutin Konsumsi\nGorengan", ha="center", va="center", fontsize=8.0, fontweight="bold", color="#475569")
    ax2.set_title("B. Konsumsi Gorengan/Berlemak Usia ≥3 Thn\n(SKI Kemenkes RI, data 2023)", fontsize=9.8, fontweight="bold", pad=8)

    fig.text(
        0.5, 0.015,
        "Sumber: World Health Organization (2022, data mortalitas RI); Kementerian Kesehatan RI (SKI 2023, terbit 2024; prevalensi hipertensi 30,8%).",
        ha="center", va="bottom", fontsize=7.6, style="italic", color="#475569",
    )
    plt.tight_layout(rect=[0, 0.05, 1, 1])
    out = CHARTS_DIR / "fig1_pie_who_ski.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def build_fig2_forest_plot() -> Path:
    """
    Gambar 2 (Bab 1.1 — Meta-Analisis Klinis PubMed):
      True Scientific Forest Plot showing pooled Relative Risk (RR) / Odds Ratio (OR)
      with exact 95% Confidence Intervals from PubMed meta-analyses.
    """
    fig, ax = plt.subplots(figsize=(11.6, 3.35), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")

    studies = [
        "Penyakit Jantung Koroner\n(Qin et al., 2021; Heart)",
        "Kardiovaskular Mayor\n(Qin et al., 2021; Heart)",
        "Gagal Jantung\n(Qin et al., 2021; Heart)",
        "Kanker Paru — Asap Minyak\n(Jia et al., 2018; 23 studi)",
    ]
    est = np.array([1.22, 1.28, 1.37, 1.98])
    lo = np.array([1.07, 1.15, 1.07, 1.54])
    hi = np.array([1.40, 1.43, 1.75, 2.54])
    labels = [
        "RR = 1,22 (95% CI: 1,07–1,40)  [+22%]",
        "RR = 1,28 (95% CI: 1,15–1,43)  [+28%]",
        "RR = 1,37 (95% CI: 1,07–1,75)  [+37%]",
        "OR = 1,98 (95% CI: 1,54–2,54)  [+98%]",
    ]
    colors = ["#2563EB", "#1D4ED8", "#DC2626", "#7C2D12"]
    y = np.arange(len(studies))

    # Shaded risk zone (RR/OR > 1.0)
    ax.axvspan(1.0, 3.45, color="#FEF2F2", alpha=0.45, zorder=0)
    ax.axvline(1.0, color="#64748B", linestyle="--", linewidth=1.6, zorder=1)
    ax.text(1.02, 3.42, "Garis Nol Efek (RR/OR = 1,0) → Zona Peningkatan Risiko Signifikan (p < 0,05)",
            fontsize=8.0, fontweight="bold", color="#991B1B", va="center")

    for i in range(len(studies)):
        ax.errorbar(
            est[i], y[i],
            xerr=[[est[i] - lo[i]], [hi[i] - est[i]]],
            fmt="D", color=colors[i], ecolor=colors[i],
            elinewidth=2.4, capsize=5, capthick=2.0, markersize=8.5, zorder=3,
        )
        ax.text(hi[i] + 0.05, y[i], labels[i], va="center", ha="left", fontsize=8.4, fontweight="bold", color="#0F172A")

    ax.set_yticks(y)
    ax.set_yticklabels(studies, fontsize=8.8, fontweight="bold")
    ax.set_xlim(0.85, 3.45)
    ax.set_ylim(-0.55, 3.65)
    ax.set_xlabel("Estimasi Risiko Relatif / Odds Ratio (Skala 95% Confidence Interval)", fontsize=9.0, fontweight="bold")
    ax.set_title("Forest Plot Meta-Analisis Risiko Penyakit Kardiovaskular & Kanker akibat Gorengan/Minyak Berulang", fontsize=10.2, fontweight="bold", pad=8)
    ax.grid(axis="x", linestyle=":", alpha=0.45, color="#94A3B8")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.text(
        0.5, 0.015,
        "Sumber Terverifikasi PubMed: Qin et al. (2021, PMID 33468573, Heart 107:1567–1575) & Jia et al. (2018, PMID 29164315, n = 9.411 kasus kanker paru).",
        ha="center", va="bottom", fontsize=7.6, style="italic", color="#475569",
    )
    plt.tight_layout(rect=[0, 0.06, 1, 1])
    out = CHARTS_DIR / "fig2_forest_plot_penyakit.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def build_fig3_surabaya_dan_pvalue() -> Path:
    """
    Gambar 3 (Bab 1.1 / 2.1 — Domain Kasus Surabaya–Sidoarjo & Uji Statistika Faktor Degradasi):
      Panel A: Bar Chart Kadar ALB Pedagang Jl. Gubeng Surabaya (Hikmah, 2024) vs Ambang SNI 0,30%
      Panel B: Statistical p-value Significance Chart Faktor Pemicu ALB Pedagang Penyetan (Hutajulu et al., 2020)
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 3.75), dpi=300, gridspec_kw={"width_ratios": [1.18, 0.92]})
    fig.patch.set_facecolor("#FFFFFF")

    # Panel A: Surabaya Gubeng ALB (%)
    vendors = ["Pdg 1", "Pdg 2", "Pdg 3", "Pdg 4", "Pdg 5"]
    alb_vals = [0.2107, 0.2109, 0.2108, 0.5119, 0.3915]
    cols = ["#0F766E" if v <= 0.30 else "#DC2626" for v in alb_vals]
    x1 = np.arange(len(vendors))

    bars = ax1.bar(x1, alb_vals, width=0.54, color=cols, edgecolor="#FFFFFF", linewidth=1.0)
    ax1.axhline(0.30, color="#991B1B", linestyle="--", linewidth=1.7, label="Ambang Maks. SNI 7709:2019 (0,30%)")
    for b, v in zip(bars, alb_vals):
        ax1.text(b.get_x() + b.get_width() / 2, v + 0.015, f"{v:.2f}%".replace(".", ","),
                 ha="center", va="bottom", fontsize=8.4, fontweight="bold",
                 color="#991B1B" if v > 0.30 else "#115E59")

    ax1.text(
        0.02, 0.96,
        "Surabaya Raya:\n• Rungkut (2018): 5/5 >0,30%\n• Sidoarjo (2025): >0,30% (4×)",
        transform=ax1.transAxes, ha="left", va="top", fontsize=7.3,
        bbox=dict(boxstyle="round,pad=0.28", fc="#FFF7ED", ec="#FDBA74"), color="#7C2D12",
    )
    ax1.set_xticks(x1)
    ax1.set_xticklabels(vendors, fontsize=8.6, fontweight="bold")
    ax1.set_ylim(0, 0.72)
    ax1.set_ylabel("Kadar Asam Lemak Bebas (%)", fontsize=8.8, fontweight="bold")
    ax1.set_title("A. Uji Laboratorium ALB Pedagang Surabaya vs SNI", fontsize=9.8, fontweight="bold", pad=8)
    ax1.legend(loc="upper right", fontsize=7.5, frameon=True, facecolor="#FFFFFF", edgecolor="#CBD5E1")
    ax1.grid(axis="y", linestyle="--", alpha=0.35, color="#94A3B8")
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: Statistical Significance (-log10 p-value) from Hutajulu et al. (2020)
    factors = ["pH Minyak\n(p = 0,038)", "Suhu Penggorengan\n(p = 0,006)"]
    pvals = [0.038, 0.006]
    neg_log_p = [-np.log10(p) for p in pvals]
    thresh = -np.log10(0.05)  # 1.301
    y2 = np.arange(len(factors))

    ax2.axvspan(thresh, 2.75, color="#ECFDF5", alpha=0.75, zorder=0)
    ax2.axvline(thresh, color="#B91C1C", linestyle="--", linewidth=1.7, zorder=1)
    ax2.text(thresh + 0.04, 1.44, "Batas Signifikansi α = 0,05\n(Zona Signifikan p < 0,05)",
             fontsize=7.7, fontweight="bold", color="#065F46", va="center")

    for i, (val, pv) in enumerate(zip(neg_log_p, pvals)):
        col = "#0F766E" if i == 1 else "#0284C7"
        ax2.hlines(y2[i], 0, val, color=col, linewidth=3.2, zorder=2)
        ax2.scatter([val], [y2[i]], color=col, s=110, zorder=3)
        ax2.text(val + 0.06, y2[i], f"−log₁₀(p) = {val:.2f}".replace(".", ","),
                 va="center", ha="left", fontsize=8.4, fontweight="bold", color="#0F172A")

    ax2.set_yticks(y2)
    ax2.set_yticklabels(factors, fontsize=8.6, fontweight="bold")
    ax2.set_xlim(0, 2.85)
    ax2.set_ylim(-0.45, 1.70)
    ax2.set_xlabel("Kekuatan Signifikansi Statistik (−log₁₀ p-value)", fontsize=8.6, fontweight="bold")
    ax2.set_title("B. Uji Statistika Faktor Pemicu ALB Penyetan", fontsize=9.8, fontweight="bold", pad=8)
    ax2.grid(axis="x", linestyle=":", alpha=0.45, color="#94A3B8")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.text(
        0.5, 0.015,
        "Sumber: Hikmah (2024, Jl. Gubeng Surabaya); Fanani & Ningsih (2018); Ayudia & Ulfah (2025); Uji statistika Hutajulu, Nurjazuli & Wahyuningsih (2020, MKMI).",
        ha="center", va="bottom", fontsize=7.5, style="italic", color="#475569",
    )
    plt.tight_layout(rect=[0, 0.05, 1, 1])
    out = CHARTS_DIR / "fig3_kasus_surabaya_sidoarjo.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def build_fig4_dielektrik_dan_r2() -> Path:
    """
    Gambar 4 (Bab 2.1 — Domain Fisika Dielektrik & Validasi Korelasi R^2 Literatur):
      Panel A: Lonjakan Konstanta Dielektrik (εr, 100 Hz) Baru vs Jelantah (Usman et al., 2023)
      Panel B: Range/Dot Plot Koefisien Determinasi (R^2) Sensor Dielektrik & ML dari 4 Jurnal vs Target Usulan
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 3.75), dpi=300, gridspec_kw={"width_ratios": [0.95, 1.15]})
    fig.patch.set_facecolor("#FFFFFF")

    # Panel A: Dielectric constant jump
    oils = ["Curah\nBaru", "Kemasan\nBaru", "Minyak\nJelantah"]
    er_vals = [2.806, 2.856, 4.669]
    cols_er = ["#3B82F6", "#0F766E", "#DC2626"]
    x1 = np.arange(len(oils))
    bars = ax1.bar(x1, er_vals, width=0.52, color=cols_er, edgecolor="#FFFFFF", linewidth=1.0)
    for b, v in zip(bars, er_vals):
        ax1.text(b.get_x() + b.get_width() / 2, v + 0.12, f"εr = {v:.2f}".replace(".", ","),
                 ha="center", va="bottom", fontsize=8.6, fontweight="bold")
    ax1.annotate(
        "+63,5% lonjakan polaritas\n(air εr ≈ 80 → kelas Anomali Air)",
        xy=(2, 4.67), xytext=(0.65, 4.85),
        ha="center", va="center", fontsize=7.7, fontweight="bold", color="#7F1D1D",
        bbox=dict(boxstyle="round,pad=0.3", fc="#FEF2F2", ec="#FCA5A5"),
        arrowprops=dict(arrowstyle="->", color="#B91C1C", lw=1.3),
    )
    ax1.set_xticks(x1)
    ax1.set_xticklabels(oils, fontsize=8.6, fontweight="bold")
    ax1.set_ylim(0, 5.75)
    ax1.set_ylabel("Konstanta Dielektrik Relatif (εr)", fontsize=8.8, fontweight="bold")
    ax1.set_title("A. Pergeseran εr Minyak (100 Hz)", fontsize=9.8, fontweight="bold", pad=8)
    ax1.grid(axis="y", linestyle="--", alpha=0.35, color="#94A3B8")
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: R^2 Literature Benchmark Plot
    studies = [
        "Khaled et al. (2015)\nKapasitif IDE vs TPC",
        "Liu et al. (2019)\nDielektrik vs %TPM",
        "Patil et al. (2023)\nImpedansi + ML vs TPC",
        "Šegatin et al. (2020)\nεr vs Polarisasi Dipol",
    ]
    r2_lo = [0.83, 0.90, 0.93, 0.971]
    r2_hi = [0.90, 0.95, 0.97, 0.971]
    lbls = ["R² = 0,83–0,90", "R² hingga 0,95", "R² = 0,93–0,97", "R² = 0,971"]
    cols_r2 = ["#0284C7", "#2563EB", "#7C3AED", "#0F766E"]
    y2 = np.arange(len(studies))

    ax2.axvline(0.85, color="#B91C1C", linestyle="--", linewidth=1.6, zorder=1)
    ax2.text(0.853, 3.42, "Target Usulan: R² ≥ 0,85", fontsize=8.0, fontweight="bold", color="#991B1B", va="center")

    for i in range(len(studies)):
        if r2_hi[i] > r2_lo[i]:
            ax2.hlines(y2[i], r2_lo[i], r2_hi[i], color=cols_r2[i], linewidth=4.0, zorder=2)
            ax2.scatter([r2_lo[i], r2_hi[i]], [y2[i], y2[i]], color=cols_r2[i], s=65, zorder=3)
        else:
            ax2.scatter([r2_hi[i]], [y2[i]], color=cols_r2[i], marker="D", s=85, zorder=3)
        ax2.text(r2_hi[i] + 0.008, y2[i], lbls[i], va="center", ha="left", fontsize=8.2, fontweight="bold", color="#0F172A")

    ax2.set_yticks(y2)
    ax2.set_yticklabels(studies, fontsize=8.2, fontweight="bold")
    ax2.set_xlim(0.78, 1.075)
    ax2.set_ylim(-0.5, 3.68)
    ax2.set_xlabel("Koefisien Determinasi (R²)", fontsize=8.8, fontweight="bold")
    ax2.set_title("B. Bukti Korelasi R² Dielektrik & ML (Literatur)", fontsize=9.8, fontweight="bold", pad=8)
    ax2.grid(axis="x", linestyle=":", alpha=0.45, color="#94A3B8")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.text(
        0.5, 0.015,
        "Sumber: Usman, Rahman & Papilaya (2023); Khaled et al. (2015); Liu et al. (2019); Patil et al. (2023, Food Chemistry); Šegatin, Žontar & Ulrih (2020, Foods).",
        ha="center", va="bottom", fontsize=7.5, style="italic", color="#475569",
    )
    plt.tight_layout(rect=[0, 0.05, 1, 1])
    out = CHARTS_DIR / "fig4_dielektrik_dan_r2.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def build_fig_prototype_composite() -> Path:
    """Keep crisp 2-panel composite of Blender Hero Render + 3-in-1 Breakdown Blueprint."""
    hero = Image.open(RENDERS_DIR / "01_hero_produk_utuh_L5_1.png").convert("RGB")
    bp = Image.open(RENDERS_DIR / "05_blueprint_breakdown_ujung_3in1.png").convert("RGB")
    hw, hh = hero.size
    hero_crop = hero.crop((int(hw * 0.36), int(hh * 0.01), int(hw * 0.64), int(hh * 0.99)))

    target_h = 960
    hero_w = int(hero_crop.width * (target_h / hero_crop.height))
    hero_res = hero_crop.resize((hero_w, target_h), Image.Resampling.LANCZOS)
    bp_w = int(bp.width * (target_h / bp.height))
    bp_res = bp.resize((bp_w, target_h), Image.Resampling.LANCZOS)

    pad, title_h = 22, 44
    canvas = Image.new("RGB", (hero_w + bp_w + pad * 3, target_h + title_h + pad * 2), "#FFFFFF")
    draw = ImageDraw.Draw(canvas)
    font_path = next((p for p in [r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\calibrib.ttf"] if Path(p).exists()), None)
    f_lbl = ImageFont.truetype(font_path, 23) if font_path else ImageFont.load_default()

    y_t = pad + title_h
    canvas.paste(hero_res, (pad, y_t))
    draw.rectangle([pad, y_t, pad + hero_w, y_t + target_h], outline="#CBD5E1", width=3)
    draw.text((pad + hero_w // 2, pad + 20), "(a) Wujud 3D Tongkat Celup", fill="#0F172A", font=f_lbl, anchor="mm")

    x_r = pad * 2 + hero_w
    canvas.paste(bp_res, (x_r, y_t))
    draw.rectangle([x_r, y_t, x_r + bp_w, y_t + target_h], outline="#CBD5E1", width=3)
    draw.text((x_r + bp_w // 2, pad + 20), "(b) Breakdown Ujung Sensor 3-in-1 (SS316–PTFE–Epoksi)", fill="#0F172A", font=f_lbl, anchor="mm")

    out = CHARTS_DIR / "fig3_komposit_prototipe_3in1.png"
    canvas.save(out, format="PNG", dpi=(300, 300))
    return out


if __name__ == "__main__":
    outs = [
        build_fig1_pie_who_ski(),
        build_fig2_forest_plot(),
        build_fig3_surabaya_dan_pvalue(),
        build_fig4_dielektrik_dan_r2(),
        build_fig_prototype_composite(),
    ]
    print("Generated:", ", ".join(p.name for p in outs))
