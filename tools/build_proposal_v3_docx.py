"""
Build PKM-KC 2027 Proposal v3 (Refined: 4 Diverse Scientific Charts + Statistical Validation + Exact 5-Member Roles):
  1) 03-proposal/draft-proposal-pkm-kc-2027-v3-inti.docx
     -> ONLY Daftar Isi/Gambar/Tabel (Roman i-ii) + BAB 1-4 + DAFTAR PUSTAKA (EXACTLY <= 10 Arabic pages, TNR 12 pt!)
     -> 4 distinct scientific charts by domain:
        * Gambar 1: Pie/Donut Chart (WHO Indonesia 2022 + SKI Kemenkes 2023)
        * Gambar 2: Forest Plot 95% CI (PubMed Meta-Analyses: Qin 2021, Jia 2018)
        * Gambar 3: Bar Chart Surabaya vs SNI + Statistical p-value Plot (Hikmah 2024, Fanani 2018, Ayudia 2025, Hutajulu 2020)
        * Gambar 4: Dielectric Shift + Literature R^2 Range Plot (Usman 2023, Khaled 2015, Liu 2019, Patil 2023, Segatin 2020)
     -> Plus Gambar 5 (Flowchart), Gambar 6 (3D Blender Composite), Gambar 7 (MinyCek UI)
     -> Explicit Statistical Testing Protocol in Bab 3.3 (Shapiro-Wilk, Pearson/Spearman, ANOVA/Kruskal-Wallis, Confusion Matrix)
  2) 03-proposal/lampiran-teknis-v3.docx
     -> Lampiran 2 (RAB Rinci), Lampiran 3 (Exact 5 roles: Doni Arsitektur, Syahril Latar Belakang, Daffa Prototype, Arthes RAB, Nathania Dokumenter), Lampiran 5 (Blender Blueprints)
"""

from pathlib import Path
import docx
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn


ROOT = Path(r"d:\Project\PKM-2027")
TEMPLATE_PATH = ROOT / "01-context" / "Template PKM KC - Copy.docx"
OUT_INTI = ROOT / "03-proposal" / "draft-proposal-pkm-kc-2027-v3-inti.docx"
OUT_LAMP = ROOT / "03-proposal" / "lampiran-teknis-v3.docx"

CHARTS_DIR = ROOT / "03-proposal" / "charts"
RENDERS_DIR = ROOT / "02-ideasi" / "assets" / "renders"

IMG_FIG1 = CHARTS_DIR / "fig1_pie_who_ski.png"
IMG_FIG2 = CHARTS_DIR / "fig2_forest_plot_penyakit.png"
IMG_FIG3 = CHARTS_DIR / "fig3_kasus_surabaya_sidoarjo.png"
IMG_FIG4 = CHARTS_DIR / "fig4_dielektrik_dan_r2.png"
IMG_FLOW = ROOT / "03-proposal" / "alur-pelaksanaan-pkm-kc.png"
IMG_3D = CHARTS_DIR / "fig3_komposit_prototipe_3in1.png"
IMG_UI = RENDERS_DIR / "12_mockup_aplikasi_minycek_umkm.png"

IMG_L5_MECH = RENDERS_DIR / "16_mekanisme_kerja_3_sensor_celup_L5.png"
IMG_L5_INFOG = RENDERS_DIR / "15_integrasi_sensor_dan_perangkat_iot_L5.png"
IMG_L5_WIRING = RENDERS_DIR / "06_blueprint_wiring_esp32_3d.png"
IMG_L5_BUBUT = RENDERS_DIR / "17_gambar_kerja_pemesinan_ss316_ptfe_L5.png"
IMG_L5_MASTER = RENDERS_DIR / "13_master_blueprint_full_utuh_end_to_end.png"

TOC_PAGES = {
    "bab1": "1",
    "sub11": "1",
    "sub12": "2",
    "sub13": "2",
    "sub14": "3",
    "sub15": "3",
    "bab2": "3",
    "sub21": "3",
    "sub22": "4",
    "bab3": "4",
    "sub31": "4",
    "sub32": "5",
    "sub33": "6",
    "bab4": "7",
    "sub41": "7",
    "sub42": "7",
    "dapus": "7",
    "g1": "1",
    "g2": "1",
    "g3": "2",
    "g4": "4",
    "g5": "5",
    "g6": "5",
    "g7": "6",
    "t1": "3",
    "t2": "3",
    "t3": "4",
    "t4": "6",
    "t5": "7",
    "t6": "7",
}


def remove_paragraph(p) -> None:
    el = p._element
    parent = el.getparent()
    if parent is not None:
        parent.remove(el)


def format_run(run, bold=False, italic=False, size=12, color=None, sub=False, sup=False) -> None:
    run.font.name = "Times New Roman"
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = parse_xml(
            f'<w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman" '
            f'w:cs="Times New Roman" w:eastAsia="Times New Roman"/>'
        )
        rPr.append(rFonts)
    else:
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rFonts.set(qn(attr), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if sub:
        run.font.subscript = True
    if sup:
        run.font.superscript = True
    run.font.color.rgb = color if color else RGBColor(0, 0, 0)


def add_formatted_runs(p, txt: str, bold=False, italic=False, size=12, color=None) -> None:
    """Split rare Unicode subscripts (\\u1d63, \\u2082) into native Word XML subscript runs so TNR/OneDrive/PDF never drops them."""
    buf = []
    for ch in txt:
        if ch in ("\u1d63", "\u2082"):
            if buf:
                format_run(p.add_run("".join(buf)), bold=bold, italic=italic, size=size, color=color)
                buf = []
            sub_ch = "r" if ch == "\u1d63" else "2"
            format_run(p.add_run(sub_ch), bold=bold, italic=italic, size=size, color=color, sub=True)
        else:
            buf.append(ch)
    if buf:
        format_run(p.add_run("".join(buf)), bold=bold, italic=italic, size=size, color=color)


def add_rich_paragraph_before(
    ref_p, segments, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, line_spacing=1.15,
    space_before=0, space_after=2.5, first_line_indent=None, left_indent=None,
    keep_with_next=False, page_break_before=False,
):
    p = ref_p.insert_paragraph_before()
    p.alignment = align
    pf = p.paragraph_format
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.keep_with_next = keep_with_next
    pf.page_break_before = page_break_before
    if first_line_indent is not None:
        pf.first_line_indent = Cm(first_line_indent)
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    for item in segments:
        txt, b, it = item if len(item) == 3 else (item[0], False, False)
        add_formatted_runs(p, txt, bold=b, italic=it, size=size)
    return p


def add_rich_paragraph_end(
    doc, segments, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, line_spacing=1.15,
    space_before=0, space_after=2.5, first_line_indent=None, left_indent=None,
    keep_with_next=False, page_break_before=False,
):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.keep_with_next = keep_with_next
    pf.page_break_before = page_break_before
    if first_line_indent is not None:
        pf.first_line_indent = Cm(first_line_indent)
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    for item in segments:
        txt, b, it = item if len(item) == 3 else (item[0], False, False)
        add_formatted_runs(p, txt, bold=b, italic=it, size=size)
    return p


def set_paragraph_rich(
    p, segments, align=None, size=12, line_spacing=1.15,
    space_before=None, space_after=None, keep_with_next=None,
):
    p.clear()
    if align is not None:
        p.alignment = align
    pf = p.paragraph_format
    if line_spacing is not None:
        pf.line_spacing = line_spacing
    if space_before is not None:
        pf.space_before = Pt(space_before)
    if space_after is not None:
        pf.space_after = Pt(space_after)
    if keep_with_next is not None:
        pf.keep_with_next = keep_with_next
    for txt, b, it in segments:
        add_formatted_runs(p, txt, bold=b, italic=it, size=size)


def set_cell_shading(cell, fill_hex: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:shd")):
        tcPr.remove(old)
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def set_cell_width_cm(cell, width_cm: float) -> None:
    cell.width = Cm(width_cm)
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:tcW")):
        tcPr.remove(old)
    tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{int(width_cm * 567)}" w:type="dxa"/>'))


def set_row_cant_split(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn("w:cantSplit")) is None:
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))


def set_repeat_table_header(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn("w:tblHeader")) is None:
        trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))


def set_table_borders(table, color="595959", sz="4") -> None:
    tblPr = table._tbl.tblPr
    for old in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(old)
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    ))


def set_cell_margins(cell, top=24, bottom=24, left=60, right=60) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:tcMar")):
        tcPr.remove(old)
    tcPr.append(parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    ))


def set_cell_rich(
    cell, segments, size=8.8, align=WD_ALIGN_PARAGRAPH.LEFT, shading=None,
    v_align=WD_ALIGN_VERTICAL.CENTER, pad_v=22, pad_h=60, line_spacing=1.04,
):
    cell.vertical_alignment = v_align
    set_cell_margins(cell, top=pad_v, bottom=pad_v, left=pad_h, right=pad_h)
    if shading:
        set_cell_shading(cell, shading)
    p = cell.paragraphs[0]
    p.clear()
    p.alignment = align
    p.paragraph_format.line_spacing = line_spacing
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    for item in segments:
        txt, b, it = item if len(item) == 3 else (item[0], False, False)
        add_formatted_runs(p, txt, bold=b, italic=it, size=size)


def add_toc_line_before(ref_p, label: str, page_str: str, bold=False, space_after=1.5):
    p = ref_p.insert_paragraph_before()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing = 1.15
    pf.space_before = Pt(0)
    pf.space_after = Pt(space_after)
    pf.tab_stops.add_tab_stop(Cm(14.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    format_run(p.add_run(f"{label}\t{page_str}"), bold=bold, italic=False, size=12)
    return p


def insert_table_before(
    doc, ref_p, headers, rows_data, col_widths_cm, col_aligns=None, font_size=8.4, pad_v=18
):
    tbl = doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_table_borders(tbl)
    ref_p._p.addprevious(tbl._tbl)

    set_repeat_table_header(tbl.rows[0])
    set_row_cant_split(tbl.rows[0])
    for ci, h_text in enumerate(headers):
        cell = tbl.rows[0].cells[ci]
        set_cell_width_cm(cell, col_widths_cm[ci])
        set_cell_rich(cell, [(h_text, True, False)], size=font_size, align=WD_ALIGN_PARAGRAPH.CENTER, shading="D9E2F3", pad_v=pad_v)

    for ri, row_vals in enumerate(rows_data):
        set_row_cant_split(tbl.rows[ri + 1])
        for ci, val in enumerate(row_vals):
            cell = tbl.rows[ri + 1].cells[ci]
            set_cell_width_cm(cell, col_widths_cm[ci])
            al = col_aligns[ci] if col_aligns else WD_ALIGN_PARAGRAPH.LEFT
            segs = val if isinstance(val, list) else [(str(val), False, False)]
            set_cell_rich(cell, segs, size=font_size, align=al, pad_v=pad_v)
    return tbl


def add_table_end(
    doc, headers, rows_data, col_widths_cm, col_aligns=None, font_size=9.0, pad_v=24, repeat_header=True
):
    tbl = doc.add_table(rows=len(rows_data) + (1 if headers else 0), cols=len(col_widths_cm))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_table_borders(tbl)

    offset = 0
    if headers:
        if repeat_header:
            set_repeat_table_header(tbl.rows[0])
        set_row_cant_split(tbl.rows[0])
        for ci, h_text in enumerate(headers):
            cell = tbl.rows[0].cells[ci]
            set_cell_width_cm(cell, col_widths_cm[ci])
            set_cell_rich(cell, [(h_text, True, False)], size=font_size, align=WD_ALIGN_PARAGRAPH.CENTER, shading="D9E2F3", pad_v=pad_v)
        offset = 1

    for ri, row_vals in enumerate(rows_data):
        set_row_cant_split(tbl.rows[ri + offset])
        for ci, val in enumerate(row_vals):
            cell = tbl.rows[ri + offset].cells[ci]
            set_cell_width_cm(cell, col_widths_cm[ci])
            al = col_aligns[ci] if col_aligns else WD_ALIGN_PARAGRAPH.LEFT
            segs = val if isinstance(val, list) else [(str(val), False, False)]
            set_cell_rich(cell, segs, size=font_size, align=al, pad_v=pad_v)
    return tbl


def insert_picture_before(ref_p, img_path: Path, width_cm: float, caption_segs: list):
    p_img = ref_p.insert_paragraph_before()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(2)
    p_img.paragraph_format.space_after = Pt(1)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(str(img_path), width=Cm(width_cm))
    add_rich_paragraph_before(
        ref_p, caption_segs, align=WD_ALIGN_PARAGRAPH.CENTER, size=9.5, line_spacing=1.08, space_before=0, space_after=3,
    )


def build_v3_inti(toc_override: dict | None = None) -> None:
    pg = dict(TOC_PAGES)
    if toc_override:
        pg.update(toc_override)

    doc = docx.Document(str(TEMPLATE_PATH))
    ps = doc.paragraphs
    t00 = doc.tables[0]

    p_daftar_isi = ps[0]
    p_isi_empty1, p_isi_empty2 = ps[1], ps[2]
    p_daftar_gambar, p_gambar_empty = ps[3], ps[4]
    p_daftar_tabel, p_tabel_empty = ps[5], ps[6]
    p_daftar_lampiran = ps[7]

    p_bab1 = ps[8]
    p_bab1_inst = [ps[9], ps[10], ps[11]]
    p_bab2 = ps[12]
    p_bab2_inst = [ps[13]]
    p_bab3 = ps[14]
    p_bab3_inst = [ps[15]]
    p_bab4 = ps[16]
    p_41 = ps[17]
    p_bab4_inst = [ps[i] for i in range(18, 37)]
    p_tabel2_caption = ps[37]
    p_after_t00 = ps[38]
    p_42 = ps[39]
    p_42_inst = ps[40]
    p_dapus = ps[41]
    p_dapus_inst = ps[42]
    p_lampiran_old = ps[43]

    body = doc.element.body
    children = list(body)
    start_rm = children.index(p_lampiran_old._element)
    for child in children[start_rm:]:
        if child.tag != qn("w:sectPr"):
            body.remove(child)
    for sdt in list(body.findall(qn("w:sdt"))):
        body.remove(sdt)

    # ------------------------------------------------------------------
    # SECTION 0: DAFTAR ISI, DAFTAR GAMBAR, DAFTAR TABEL (Roman i–ii)
    # ------------------------------------------------------------------
    set_paragraph_rich(p_daftar_isi, [("DAFTAR ISI", True, False)], align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=0, space_after=5)
    remove_paragraph(p_isi_empty1)
    remove_paragraph(p_isi_empty2)

    toc_entries = [
        ("DAFTAR ISI", "i", True),
        ("DAFTAR GAMBAR", "ii", True),
        ("DAFTAR TABEL", "ii", True),
        ("BAB 1. PENDAHULUAN", pg["bab1"], True),
        ("   1.1 Latar Belakang", pg["sub11"], False),
        ("   1.2 Rumusan Masalah", pg["sub12"], False),
        ("   1.3 Tujuan", pg["sub13"], False),
        ("   1.4 Manfaat", pg["sub14"], False),
        ("   1.5 Target Luaran", pg["sub15"], False),
        ("BAB 2. TINJAUAN PUSTAKA", pg["bab2"], True),
        ("   2.1 Baku Mutu Kimia–Fisis Minyak dan Korelasi Dielektrik", pg["sub21"], False),
        ("   2.2 State of the Art, Edge Machine Learning, dan Aplikasi MinyCek", pg["sub22"], False),
        ("BAB 3. TAHAP PELAKSANAAN", pg["bab3"], True),
        ("   3.1 Pengumpulan Data Sekunder dan Alur Konstruksi", pg["sub31"], False),
        ("   3.2 Desain Hardware 3-in-1, Edge-ML, dan Aplikasi MinyCek", pg["sub32"], False),
        ("   3.3 Validasi Eksternal Lab KAN, Uji Statistika, dan Evaluasi UMKM", pg["sub33"], False),
        ("BAB 4. BIAYA DAN JADWAL KEGIATAN", pg["bab4"], True),
        ("   4.1 Anggaran Biaya", pg["sub41"], False),
        ("   4.2 Jadwal Kegiatan", pg["sub42"], False),
        ("DAFTAR PUSTAKA", pg["dapus"], True),
    ]
    for title_txt, p_num, is_b in toc_entries:
        add_toc_line_before(p_daftar_gambar, title_txt, p_num, bold=is_b, space_after=2)

    p_daftar_gambar.paragraph_format.page_break_before = True
    set_paragraph_rich(p_daftar_gambar, [("DAFTAR GAMBAR", True, False)], align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=0, space_after=4)
    remove_paragraph(p_gambar_empty)
    for g_lbl, g_pg in [
        ("Gambar 1. Proporsi Kematian PTM dan Konsumsi Gorengan Nasional", pg["g1"]),
        ("Gambar 2. Forest Plot Meta-Analisis Risiko CVD dan Kanker (95% CI)", pg["g2"]),
        ("Gambar 3. Uji ALB Pedagang Surabaya vs SNI dan Signifikansi p-value", pg["g3"]),
        ("Gambar 4. Pergeseran Konstanta Dielektrik dan Korelasi R² Literatur", pg["g4"]),
        ("Gambar 5. Bagan Alir Empat Tahap Konstruksi dan Validasi Prototipe", pg["g5"]),
        ("Gambar 6. Wujud 3D Tongkat Celup dan Breakdown Ujung Sensor 3-in-1", pg["g6"]),
        ("Gambar 7. Blueprint Antarmuka 4 Modul Aplikasi Pendamping MinyCek", pg["g7"]),
    ]:
        add_toc_line_before(p_daftar_tabel, g_lbl, g_pg, bold=False, space_after=1.5)

    set_paragraph_rich(p_daftar_tabel, [("DAFTAR TABEL", True, False)], align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=6, space_after=4)
    remove_paragraph(p_tabel_empty)
    for t_lbl, t_pg in [
        ("Tabel 1. Jadwal Pengiklanan Wajib Media Sosial PKM-KC", pg["t1"]),
        ("Tabel 2. Parameter Mutu Kimia–Fisis Minyak Goreng dan Dasar Deteksi", pg["t2"]),
        ("Tabel 3. State of the Art Penelitian Terdahulu vs Prototipe Usulan", pg["t3"]),
        ("Tabel 4. Indikator Pengujian Keandalan dan Uji Statistika Sistem", pg["t4"]),
        ("Tabel 5. Rekapitulasi Rencana Anggaran Biaya", pg["t5"]),
    ]:
        add_toc_line_before(p_daftar_lampiran, t_lbl, t_pg, bold=False, space_after=1.5)

    p_daftar_lampiran.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_daftar_lampiran.paragraph_format.line_spacing = 1.15
    p_daftar_lampiran.paragraph_format.space_before = Pt(0)
    p_daftar_lampiran.paragraph_format.space_after = Pt(0)
    p_daftar_lampiran.paragraph_format.tab_stops.add_tab_stop(Cm(14.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    for r in list(p_daftar_lampiran.runs):
        r._element.getparent().remove(r._element)
    format_run(p_daftar_lampiran.add_run(f"Tabel 6. Jadwal Kegiatan Pelaksanaan Program (4 Bulan)\t{pg['t6']}"), size=12)

    # ------------------------------------------------------------------
    # BAB 1. PENDAHULUAN (3 Domain Charts: Pie/Donut, Forest Plot, Surabaya+p-val)
    # ------------------------------------------------------------------
    set_paragraph_rich(p_bab1, [("BAB 1. PENDAHULUAN", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=3, keep_with_next=True)
    for p in p_bab1_inst:
        remove_paragraph(p)

    add_rich_paragraph_before(p_bab2, [("1.1 Latar Belakang", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=1, space_after=1.5, keep_with_next=True)
    add_rich_paragraph_before(
        p_bab2,
        [
            ("Penyakit Tidak Menular (PTM) mendominasi mortalitas global dan nasional. Data ", False, False),
            ("World Health Organization", False, True),
            (" (WHO) tahun 2022 mencatat penyakit kardiovaskular (CVD) merenggut 19,8 juta jiwa/tahun (32% kematian global, naik dari 17,9 juta pada 2019; World Health Organization, 2025). Di Indonesia, PTM menyumbang 74% total kematian (CVD 35%, kanker 14%; World Health Organization, 2022), seiring Survei Kesehatan Indonesia (SKI) 2023 yang mencatat 89,1% penduduk usia ≥3 tahun rutin mengonsumsi gorengan (37,4% setiap hari; 51,7% 1–6×/minggu) dengan prevalensi hipertensi 30,8% (34,1% pada Riskesdas 2018; Kementerian Kesehatan Republik Indonesia, 2024) (Gambar 1).", False, False),
        ],
        size=12, space_after=2,
    )
    insert_picture_before(
        p_bab2, IMG_FIG1, width_cm=12.6,
        caption_segs=[("Gambar 1. ", True, False), ("(A) Proporsi Kematian PTM Indonesia (WHO, data 2022) dan (B) Pola Konsumsi Gorengan Nasional (SKI Kemenkes RI, data 2023)", False, False)],
    )
    add_rich_paragraph_before(
        p_bab2,
        [
            ("Pemanasan minyak berulang (>180°C) memicu hidrolisis, oksidasi, dan polimerisasi pembentuk asam lemak bebas (", False, False),
            ("free fatty acids", False, True),
            (", FFA/ALB), peroksida, senyawa polar total (", False, False),
            ("total polar materials", False, True),
            (", TPM), aldehida polar, serta ", False, False),
            ("polycyclic aromatic hydrocarbons", False, True),
            (" (PAHs). Meta-analisis ", False, False),
            ("Heart", False, True),
            (" (Qin ", False, False), ("et al.", False, True),
            (", 2021) membuktikan konsumsi tinggi gorengan menaikkan risiko jantung koroner +22% (RR 1,22), CVD mayor +28% (RR 1,28), dan gagal jantung +37% (RR 1,37); paparan asap minyak menaikkan risiko kanker paru hampir 2× (OR 1,98; 23 studi, Jia ", False, False),
            ("et al.", False, True),
            (", 2018) (Gambar 2). Secara patofisiologis, minyak teroksidasi memicu hipertensi dan aterosklerosis (Ng ", False, False),
            ("et al.", False, True),
            (", 2014) serta genotoksisitas hingga metastasis kanker (Ganesan, Sukalingam dan Xu, 2019; Ganesan dan Xu, 2020).", False, False),
        ],
        size=12, space_after=2,
    )
    insert_picture_before(
        p_bab2, IMG_FIG2, width_cm=12.8,
        caption_segs=[("Gambar 2. ", True, False), ("Forest Plot Meta-Analisis Risiko Penyakit Kardiovaskular & Kanker pada 95% CI (Qin ", False, False), ("et al.", False, True), (", 2021; Jia ", False, False), ("et al.", False, True), (", 2018)", False, False)],
    )
    add_rich_paragraph_before(
        p_bab2,
        [
            ("Di Surabaya Raya, uji lab membuktikan minyak pedagang melampaui Standar Nasional Indonesia (SNI) 7709:2019 (FFA ≤0,30%, peroksida ≤10 mek O\u2082/kg, air ≤0,10%; Badan Standardisasi Nasional, 2019): di Rungkut Surabaya 100% (5/5 sampel) penyetan melewati batas FFA (Fanani dan Ningsih, 2018); di Jl. Gubeng Surabaya Timur 40% (2/5 pedagang) mencapai FFA 0,39%–0,51% (Hikmah, 2024); dan di Buduran Sidoarjo FFA pecel lele melewati SNI sejak penggorengan ke-4 (Ayudia dan Ulfah, 2025). Uji statistika Hutajulu, Nurjazuli dan Wahyuningsih (2020) mengonfirmasi suhu tinggi (p = 0,006) dan pH (p = 0,038) berpengaruh signifikan menaikkan FFA (Gambar 3). Tanpa alat ukur terjangkau, UMKM menebak visual sehingga rawan salah buang minyak bumbu sehat atau tetap memakai jelantah, padahal Surabaya menghasilkan hampir 14.000 KL/tahun jelantah (Sudaryadi ", False, False),
            ("et al.", False, True),
            (", 2022) dan memiliki kanal Bank Sampah Induk Surabaya (BSIS) (Santoso, Sugiarti dan Arisandi, 2022; Amadea, Syifa dan Kusumaningrum, 2024).", False, False),
        ],
        size=12, space_after=2,
    )
    insert_picture_before(
        p_bab2, IMG_FIG3, width_cm=12.6,
        caption_segs=[("Gambar 3. ", True, False), ("(A) Kadar ALB Pedagang Surabaya vs SNI 7709:2019 dan (B) Signifikansi Statistika Suhu & pH (Hikmah, 2024; Fanani dan Ningsih, 2018; Ayudia dan Ulfah, 2025; Hutajulu ", False, False), ("et al.", False, True), (", 2020)", False, False)],
    )
    add_rich_paragraph_before(
        p_bab2,
        [
            ("Alat standar ", False, False), ("testo 270", True, True),
            (" buatan ", False, False), ("Testo SE & Co. KGaA", True, False),
            (" (±2,0% TPM) berharga Rp16–19 juta dan ", False, False), ("stand-alone", False, True),
            (" (Testo SE & Co. KGaA, 2024), sedangkan prototipe sensor warna tunggal TCS3200 (Dendi, Sugiarto dan Wiharso, 2024) bias bumbu gelap serta air. Mendukung ", False, False),
            ("Tema 2: Kesehatan dan Gizi Masyarakat", True, False),
            (", program PKM-KC ini mengembangkan ", False, False), ("MINYCEK", True, False),
            (", ", False, False), ("portable hybrid soft-sensor", False, True),
            (" 3-in-1 ekonomis (±Rp650.000/unit) berbasis fusi dielektrik–optik–suhu dan ", False, False),
            ("Multi-Output Edge Machine Learning", False, True),
            (" luring ESP32 untuk skrining profil mutu 4 parameter utuh dari minyak baru (SNI) hingga jelantah (%TPM), terintegrasi aplikasi ", False, False), ("MinyCek", True, False),
            (" sebagai perangkat skrining cepat (", False, False), ("rapid screening", False, True), ("), bukan pengganti uji sertifikasi lab pangan.", False, False),
        ],
        size=12, space_after=2,
    )

    bab1_rest = [
        ("heading", [("1.2 Rumusan Masalah", True, False)]),
        ("list", [("1. ", True, False), ("Bagaimana merancang ujung celup 3-in-1 tahan panas (30°C–80°C) berbasis fusi dielektrik–optik–suhu yang tahan bias bumbu gelap dan kontaminasi air?", False, False)]),
        ("list", [("2. ", True, False), ("Bagaimana membangun pipeline ", False, False), ("Edge Machine Learning", False, True), (" luring ESP32 terkalibrasi 4 parameter Lab KAN (FFA, peroksida, air, %TPM) terintegrasi aplikasi ", False, False), ("MinyCek", True, False), (" via BLE/Wi-Fi?", False, False)]),
        ("list", [("3. ", True, False), ("Bagaimana membuktikan korelasi statistik sensor terhadap hasil kimia lab serta mengevaluasi penerimaan UMKM Surabaya (UEQ-S)?", False, False)]),
        ("heading", [("1.3 Tujuan", True, False)]),
        ("list", [("1. ", True, False), ("Mewujudkan tongkat celup 3-in-1 tanpa papan PCB tercelup yang membedakan 4 kelas minyak: Layak (termasuk bumbu gelap sehat), Waspada, Jelantah, dan Anomali Air.", False, False)]),
        ("list", [("2. ", True, False), ("Menghasilkan firmware ", False, False), ("Edge-ML", False, True), (" luring (<10 dtk) terkalibrasi KAN yang tersinkronisasi dengan ", False, False), ("MinyCek", True, False), (" (log uji, edukasi kesehatan, rekomendasi setor BSIS).", False, False)]),
        ("list", [("3. ", True, False), ("Memvalidasi signifikansi korelasi statistik (p < 0,05; R² ≥ 0,85) dan uji coba 5–10 UMKM kuliner Surabaya.", False, False)]),
        ("heading", [("1.4 Manfaat", True, False)]),
        ("list", [("1. ", True, False), ("Kesehatan Masyarakat: ", True, False), ("Menekan paparan pangan tergoreng jelantah pemicu CVD, hipertensi, dan kanker.", False, False)]),
        ("list", [("2. ", True, False), ("UMKM Kuliner & IPTEK: ", True, False), ("Mencegah rugi salah buang minyak bumbu sehat, mengarahkan jelantah ke BSIS, serta menghasilkan referensi fusi sensor + ", False, False), ("Edge-ML", False, True), (" pangan.", False, False)]),
        ("heading", [("1.5 Target Luaran", True, False)]),
        ("para", [
            ("Luaran wajib: Laporan Kemajuan, Laporan Akhir, Prototipe fungsional siap uji beserta video prototipe, dan Akun media sosial ber-ads (Tabel 1); potensi tambahan: artikel ilmiah, Hak Cipta firmware/", False, False),
            ("Edge-ML", False, True), ("/", False, False), ("MinyCek", True, False),
            (", serta Paten Sederhana ujung celup 3-in-1.", False, False),
        ]),
    ]
    for kind, segs in bab1_rest:
        if kind == "heading":
            add_rich_paragraph_before(p_bab2, segs, align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=2.5, space_after=1, keep_with_next=True)
        elif kind == "list":
            add_rich_paragraph_before(p_bab2, segs, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=1, left_indent=0.55, first_line_indent=-0.55)
        else:
            add_rich_paragraph_before(p_bab2, segs, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=2)

    add_rich_paragraph_before(p_bab2, [("Tabel 1. ", True, False), ("Jadwal Pengiklanan Wajib Media Sosial PKM-KC", False, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10, space_before=1.5, space_after=1.5, keep_with_next=True)
    insert_table_before(
        doc, p_bab2,
        ["Tahap Unggahan", "Jadwal Target", "Fokus Konten Publikasi (Anggaran Ads Rp450.000)"],
        [
            ["Unggahan Ber-Ads 1", "Bulan 1 (Minggu 3)", "Edukasi bahaya klinis minyak jelantah & konsep prototipe"],
            ["Unggahan Ber-Ads 2", "Bulan 3 (Minggu 1)", "Progres probe 3-in-1, uji Lab KAN, & uji statistika Edge-ML"],
            ["Unggahan Ber-Ads 3", "Bulan 4 (Minggu 2)", "Demo prototipe, aplikasi MinyCek, & evaluasi UMKM Surabaya"],
        ],
        [3.3, 3.0, 7.7], font_size=8.4, pad_v=18,
    )

    # ------------------------------------------------------------------
    # BAB 2. TINJAUAN PUSTAKA (Domain Fisika Dielektrik + R^2 Benchmark + SOTA)
    # ------------------------------------------------------------------
    set_paragraph_rich(p_bab2, [("BAB 2. TINJAUAN PUSTAKA", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=4, space_after=2.5, keep_with_next=True)
    for p in p_bab2_inst:
        remove_paragraph(p)

    add_rich_paragraph_before(p_bab3, [("2.1 Baku Mutu Kimia–Fisis Minyak dan Korelasi Dielektrik", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=1, space_after=1.5, keep_with_next=True)
    add_rich_paragraph_before(
        p_bab3,
        [("Degradasi termal mengubah trigliserida non-polar (ε\u1d63 ≈ 2,81–3,20) menjadi gugus polar (ε\u1d63 melonjak hingga 4,67, +63,5%; Usman, Rahman dan Papilaya, 2023) dengan ketergantungan linear sangat kuat terhadap momen dipol (R² = 0,971; Šegatin, Žontar dan Ulrih, 2020). Ambang penolakan internasional ditetapkan pada TPM ≥24%–25%, sedangkan baku mutu domestik mengikuti SNI 7709:2019 (Tabel 2). Korelasi kuat sensor kapasitif terhadap %TPM (R² = 0,83–0,95; Khaled, Aziz dan Rokhani, 2015; Liu ", False, False), ("et al.", False, True), (", 2019) dan impedansi-ML (R² = 0,93–0,97; Patil ", False, False), ("et al.", False, True), (", 2023) ditunjukkan pada Gambar 4, sedangkan konversi kapasitansi ekonomis divalidasi memakai IC 555 (Misto, Muhtarom dan Supriyadi, 2019).", False, False)],
        size=12, space_after=2,
    )
    add_rich_paragraph_before(p_bab3, [("Tabel 2. ", True, False), ("Parameter Mutu Kimia–Fisis Minyak Goreng dan Dasar Deteksi Multisensor", False, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10, space_before=1.5, space_after=1.5, keep_with_next=True)
    insert_table_before(
        doc, p_bab3,
        ["Parameter", "Minyak Baru (SNI)", "Ambang Rusak / Anomali", "Kanal Sensor & Peran dalam Sistem"],
        [
            ["FFA / ALB (SNI 7709)", "≤ 0,30%", "> 0,30%", "Regresi kuantitatif Edge-ML (%FFA) berjangkar Lab KAN"],
            ["Peroksida & Kadar Air", "≤ 10 mek/kg; Air ≤ 0,1%", "> 10 mek/kg; Air > 0,1%", "Zona oksidasi dini (PV non-monotonik) & deteksi ambang air (ε\u1d63≈80)"],
            ["%TPM & Dielektrik (ε\u1d63)", "< 24%; ε\u1d63 2,8–3,2", "≥ 24–25%; ε\u1d63 > 3,5–4,67", "Elektroda SS316–PTFE + TLC555 → regresi kuantitatif %TPM"],
            ["Transmitansi Optik", "Jernih (tinggi)", "Keruh/gelap (bumbu/polimer)", "LED–fotodioda 5 mm (koreksi silang bias bumbu)"],
            ["Suhu Minyak (T_oil)", "30°C–80°C (kerja)", "< 30°C atau > 80°C", "DS18B20 (ATC & thermal guard > titik beku sawit)"],
        ],
        [3.1, 2.7, 3.0, 5.2], font_size=8.3, pad_v=17,
    )
    insert_picture_before(
        p_bab3, IMG_FIG4, width_cm=12.6,
        caption_segs=[("Gambar 4. ", True, False), ("(A) Pergeseran ε\u1d63 Minyak Baru vs Jelantah dan (B) Bukti Koefisien Determinasi R² Literatur vs Target Usulan (Usman ", False, False), ("et al.", False, True), (", 2023; Khaled ", False, False), ("et al.", False, True), (", 2015; Liu ", False, False), ("et al.", False, True), (", 2019; Patil ", False, False), ("et al.", False, True), (", 2023; Šegatin ", False, False), ("et al.", False, True), (", 2020)", False, False)],
    )

    add_rich_paragraph_before(p_bab3, [("2.2 State of the Art, Edge Machine Learning, dan Aplikasi MinyCek", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=1.5, space_after=1.5, keep_with_next=True)
    add_rich_paragraph_before(
        p_bab3,
        [("Sensor tunggal memiliki titik buta: dielektrik tunggal terdistorsi suhu dan air (ε\u1d63 ≈ 80), sedangkan sensor warna TCS3200 (Dendi, Sugiarto dan Wiharso, 2024) keliru memvonis minyak bumbu gelap sehat. Prototipe ini mengadopsi ", False, False), ("Edge Machine Learning", False, True), (" luring di ESP32 (regresi polinomial + ", False, False), ("Decision Tree", False, True), (" 4 kelas C++ statis) dengan fitur koreksi silang suhu–optik–dielektrik, tersinkronisasi ke aplikasi ", False, False), ("MinyCek", True, False), (", dan dievaluasi memakai UEQ-S 8 butir (Schrepp, Hinderks dan Thomaschewski, 2017) (Tabel 3).", False, False)],
        size=12, space_after=1.5,
    )
    add_rich_paragraph_before(p_bab3, [("Tabel 3. ", True, False), ("State of the Art Penelitian Terdahulu dan Produk Eksisting vs Prototipe Usulan", False, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10, space_before=1.5, space_after=1.5, keep_with_next=True)
    insert_table_before(
        doc, p_bab3,
        ["Studi / Produk", "Sensor & Pemrosesan", "Capaian Utama", "Keterbatasan vs Prototipe Usulan"],
        [
            ["Khaled et al. (2015)", "Elektroda IDE + LCR meter", "R² = 0,83–0,90 thd TPC", "Butuh LCR lab; tanpa koreksi bumbu & app"],
            ["Liu et al. (2019)", "Dielektrik portabel", "Prediksi %TPM (R² ≤ 0,95)", "Tanpa fusi optik bumbu/air & tanpa app"],
            ["Misto et al. (2019)", "Kapasitif + IC 555", "Deteksi ε\u1d63 ekonomis", "Belum celup tahan panas, non-ML, non-suhu"],
            ["Patil et al. (2023)", "Impedansi + ML (lab)", "R² = 0,93–0,97 (6 minyak)", "Instrumen lab mahal; belum edge & non-UMKM"],
            ["Dendi et al. (2024)", "Warna TCS3200 + Fuzzy", "Klasifikasi warna murah", "Bias berat bumbu gelap; tak deteksi air/TPM"],
            ["testo 270 (Testo, 2024)", "Kapasitif + PTC", "Standar (±2,0% TPM)", "Rp16–19 juta; stand-alone tanpa app/BSIS"],
            [[("Usulan + MinyCek", True, False)], [("Hybrid Soft-Sensor 3-in-1 + Edge-ML ESP32", True, False)], [("4 param & 4 kelas <10 dtk; ±Rp650 rb", True, False)], [("Minyak baru s.d. jelantah, tahan bumbu/air, + App", True, False)]],
        ],
        [3.0, 3.2, 3.0, 4.8], font_size=8.2, pad_v=17,
    )

    # ------------------------------------------------------------------
    # BAB 3. TAHAP PELAKSANAAN (Visual 3D + UI + Explicit Statistical Testing!)
    # ------------------------------------------------------------------
    set_paragraph_rich(p_bab3, [("BAB 3. TAHAP PELAKSANAAN", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=4, space_after=2.5, keep_with_next=True)
    for p in p_bab3_inst:
        remove_paragraph(p)

    add_rich_paragraph_before(p_bab4, [("3.1 Pengumpulan Data Sekunder dan Alur Konstruksi", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=1, space_after=1.5, keep_with_next=True)
    add_rich_paragraph_before(
        p_bab4,
        [("Tahap awal menghimpun SNI 7709:2019, ", False, False), ("datasheet", False, True), (" (testo 270, ESP32, TLC555, DS18B20), literatur klinis/sensor, serta pemetaan titik setor jelantah Surabaya (BSIS, UCollect, pengepul). Konstruksi berjalan luring 4 bulan di Telkom University Surabaya dan mitra uji eksternal mengikuti Gambar 5.", False, False)],
        size=12, space_after=1.5,
    )
    insert_picture_before(
        p_bab4, IMG_FLOW, width_cm=13.2,
        caption_segs=[("Gambar 5. ", True, False), ("Bagan Alir Empat Tahap Konstruksi dan Validasi Prototipe PKM-KC", False, False)],
    )

    add_rich_paragraph_before(p_bab4, [("3.2 Desain Hardware 3-in-1, Edge Machine Learning, dan Aplikasi MinyCek", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=1.5, space_after=1.5, keep_with_next=True)
    add_rich_paragraph_before(
        p_bab4,
        [("1. Ujung Celup 3-in-1, Daya Stabil & SOP Lapangan (0% PCB Tercelup — Gambar 6): ", True, False), ("Pipa luar SS316 (Ø12 mm, 6 lubang sirkulasi Ø4 mm agar minyak bebas gelembung) dan as inti SS316 (Ø6 mm, potong 55 mm, zona aktif 45 mm) berpenyekat 2 cincin PTFE (260°C) dihubungkan RG174 pendek (≤12 cm) lewat kapasitor DC-blocking NP0/C0G 100 pF ke IC TLC555CP DIP-8 (GPIO 4 PCNT + deteksi ", False, False), ("stall", False, True), (" air). Celah optik 5 mm memuat LED putih 5 mm (PWM GPIO 25) dan fotodioda bening 5 mm (ADC1 GPIO 34, ", False, False), ("ambient subtraction", False, True), (" V_ON − V_OFF) bersegel epoksi 120°C, didampingi DS18B20 (GPIO 5). Casing gagang PETG kering memuat ESP32 WROOM-32, OLED 0,96\", 3 LED, ", False, False), ("buzzer", False, True), (", serta 18650 + TP4056 + ", False, False), ("boost converter", False, True), (" MT3608 5,0 V ke VIN (anti-", False, False), ("brownout", False, True), ("). Rentang kerja dikunci 30°C–80°C (di atas titik beku parsial sawit ~20–24°C dan aman bagi epoksi 120°C), dilaksanakan saat ", False, False), ("pre-heating", False, True), (" pagi atau sampling 1 sendok sayur (±50 mL) didiamkan 2–3 menit (Lampiran 5).", False, False)],
        size=12, space_after=1.5,
    )
    insert_picture_before(
        p_bab4, IMG_3D, width_cm=13.0,
        caption_segs=[("Gambar 6. ", True, False), ("(a) Wujud 3D Tongkat Celup dan (b) Breakdown Ujung Sensor 3-in-1 (SS316–PTFE–Epoksi)", False, False)],
    )
    add_rich_paragraph_before(
        p_bab4,
        [("2. Pipeline Multi-Output Edge-ML & Tampilan OLED/LED (ESP32, <10 dtk): ", True, False), ("(i) ", False, False), ("Trimmed moving average", False, True), (" 20 sampel; (ii) ", False, False), ("Thermal guard", False, True), (" 30°C–80°C; (iii) 4 fitur (Δf_comp(T_oil), A_opt bebas cahaya lingkungan, T_oil, dan R_cross = Δf_comp / (A_opt + ε)); (iv) ", False, False), ("Hybrid Soft-Sensor", False, True), (" C++ statis: Regresi Polinomial ganda (%FFA SNI & %TPM polar) + ", False, False), ("Decision Tree", False, True), (" 4 kelas sekaligus memetakan status Kadar Air (Normal vs Anomali Air ε\u1d63≈80) dan Zona Oksidasi/Peroksida (Rendah/Waspada Dini/Tinggi); (v) Layar OLED 2 halaman (H1: suhu, status, %FFA, %TPM; H2: 4 parameter) + 3 LED (Hijau/Kuning/Merah) + ", False, False), ("buzzer", False, True), (" & 200 log NVS.", False, False)],
        size=12, space_after=1.5,
    )
    add_rich_paragraph_before(
        p_bab4,
        [("3. BLE/Wi-Fi & Aplikasi Pendamping MinyCek (Gambar 7): ", True, False), ("Kirim JSON ({id, ffa, tpm, air, oks, cls, temp}) via BLE GATT (", False, False), ("fallback", False, True), (" Wi-Fi lokal) ke PWA ", False, False), ("offline-first", False, True), (" ", False, False), ("MinyCek", True, False), (" (tanpa biaya server) berisi 4 modul: dasbor 4 parameter non-teknis, tren 7 hari, direktori setor BSIS/UCollect/TUKR Surabaya, dan edukasi SNI/KAN.", False, False)],
        size=12, space_after=1.5,
    )
    insert_picture_before(
        p_bab4, IMG_UI, width_cm=12.6,
        caption_segs=[("Gambar 7. ", True, False), ("Blueprint Antarmuka 4 Modul Aplikasi Pendamping UMKM MinyCek (Offline-First BLE/Wi-Fi)", False, False)],
    )

    add_rich_paragraph_before(p_bab4, [("3.3 Validasi Eksternal Lab KAN, Uji Statistika, dan Evaluasi UMKM", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=1.5, space_after=1.5, keep_with_next=True)
    add_rich_paragraph_before(
        p_bab4,
        [
            ("Pengujian kimia diserahkan ke validator eksternal ", False, False), ("BB Labkesmas Surabaya (eks BBLK) dan/atau BSPJI / UPT PSMB-LT Surabaya (KAN ISO/IEC 17025)", True, False),
            (" pada 3 sampel jangkar (S1 baru 0×, S4 bumbu gelap 2×, S5 jelantah >8×) untuk 4 parameter mutu utuh: ", False, False),
            ("FFA", True, False), (" & ", False, False), ("%TPM", True, False), (" (jangkar regresi kuantitatif; bila kromatografi %TPM melebihi pagu di satu balai, %TPM divalidasi paralel memakai alat ukur TPM standar terkalibrasi), ", False, False),
            ("Bilangan Peroksida", True, False), (" (validasi zona oksidasi dini karena sifat peroksida non-monotonik pada pemanasan lanjut), dan ", False, False),
            ("Kadar Air", True, False), (" (", False, False), ("baseline", False, True), (" kering pemisah Anomali Air). Pencampuran gravimetrik S1:S5 (5 rasio) × 5 suhu (35–75°C) × 5 ulangan + S4 + kontrol air 1–3% + sampel UMKM membentuk 170 data, diuji pada ", False, False),
            ("Python (scipy.stats)", True, False),
            (": ", False, False), ("Shapiro–Wilk", False, True), (", ", False, False),
            ("Pearson (r) / Spearman (ρ) & regresi (R², p < 0,05)", True, False),
            (" terhadap FFA & %TPM, ", False, False),
            ("ANOVA / Kruskal–Wallis (α = 0,05)", True, False),
            (" antar-4 kelas, serta ", False, False),
            ("Confusion Matrix, Macro F1-Score, dan UEQ-S", True, False),
            (" pada 5–10 UMKM Surabaya (Tabel 4).", False, False),
        ],
        size=12, space_after=1.5,
    )
    add_rich_paragraph_before(p_bab4, [("Tabel 4. ", True, False), ("Indikator Pengujian Keandalan dan Uji Statistika Sistem Terpadu", False, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10, space_before=1.5, space_after=1.5, keep_with_next=True)
    insert_table_before(
        doc, p_bab4,
        ["Kategori Uji", "Parameter & Uji Statistika", "Ambang Batas Target", "Metode Validasi"],
        [
            ["Korelasi & Regresi", "Pearson r/Spearman ρ, R², MAE, p-value", "|r| ≥ 0,90; R² ≥ 0,85; p < 0,05; MAE ≤ 0,05% FFA & ≤ 2,0% TPM", "5-fold CV 170 data tervalidasi 4 param Lab KAN"],
            ["Beda Kelas & Klasifikasi", "ANOVA/Kruskal–Wallis, Akurasi, Macro F1", "p < 0,05; Akurasi ≥ 85%; bias bumbu < 10%", "Uji buta 30 sampel (termasuk bumbu & air)"],
            ["Kecepatan & Presisi", "Waktu respons & RSD", "< 10 dtk; RSD < 3%", "10 pengukuran berulang pada 55°C"],
            ["Ketahanan Ujung Celup", "Kedap cairan & stabilitas daya 5V", "Resistansi OL; 0 brownout MT3608", "Uji celup minyak 75°C selama 15 menit"],
            ["Sinkronisasi MinyCek", "Sukses kirim log & latensi", "≥ 95%; latensi < 3 dtk", "50 siklus BLE GATT & fallback Wi-Fi"],
            ["Penerimaan UMKM", "Task completion & skor UEQ-S", "≥ 90% sukses; UEQ-S Good", "Uji coba terbatas 5–10 UMKM Surabaya"],
        ],
        [3.0, 3.8, 3.6, 3.6], font_size=8.1, pad_v=16,
    )

    # ------------------------------------------------------------------
    # BAB 4. BIAYA DAN JADWAL KEGIATAN (100% Belmawa-Compliant Rp8.000.000: Belmawa Rp7,5 jt + PT Rp500 rb!)
    # ------------------------------------------------------------------
    set_paragraph_rich(p_bab4, [("BAB 4. BIAYA DAN JADWAL KEGIATAN", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=4, space_after=2.5, keep_with_next=True)
    set_paragraph_rich(p_41, [("4.1 Anggaran Biaya", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=1, space_after=1.5, keep_with_next=True)
    for p in p_bab4_inst:
        remove_paragraph(p)

    add_rich_paragraph_before(
        p_tabel2_caption,
        [("Total anggaran Rp8.000.000,00 (Belmawa Rp7.500.000 + PT Rp500.000), operasional 86,88% (≥80%), seluruh harga satuan <Rp400.000 untuk 3 unit mekanik SS316–PTFE (iterasi panas, final Lab KAN/UMKM, cadangan PKP2) + 1 set cadangan modul elektronika, cetak 3D via lab kampus, serta Rp0 alat permanen, server, honor, konsumsi, dan kuota pribadi (Tabel 5; Lampiran 2).", False, False)],
        size=12, space_after=1.5,
    )
    set_paragraph_rich(p_tabel2_caption, [("Tabel 5. ", True, False), ("Rekapitulasi Rencana Anggaran Biaya", False, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10, space_before=1, space_after=1.5, keep_with_next=True)

    set_table_borders(t00)
    set_repeat_table_header(t00.rows[0])
    # Keep VERBATIM official Belmawa Template row labels on Pos 1-4 (ZERO modifications to column 1 wording!)
    t00_amounts = {
        1: "4.060.000", 2: "500.000", 3: "0",
        4: "1.200.000", 5: "0", 6: "0",
        7: "1.400.000", 8: "0", 9: "0",
        10: "840.000", 11: "0", 12: "0",
        13: "8.000.000",
        14: "7.500.000", 15: "500.000", 16: "0", 17: "8.000.000",
    }
    for ri, row in enumerate(t00.rows):
        set_row_cant_split(row)
        for ci, cell in enumerate(row.cells):
            set_cell_margins(cell, top=16, bottom=16, left=55, right=55)
            for p in cell.paragraphs:
                p.paragraph_format.line_spacing = 1.03
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                for r in p.runs:
                    format_run(r, bold=(ri in (0, 13, 17)), size=8.4)
        if ri in t00_amounts:
            set_cell_rich(row.cells[3], [(t00_amounts[ri], ri in (13, 17), False)], size=8.4, align=WD_ALIGN_PARAGRAPH.RIGHT, pad_v=16)
        if ri == 0:
            for ci in range(4):
                set_cell_shading(row.cells[ci], "D9E2F3")

    set_paragraph_rich(
        p_after_t00,
        [("Proporsi pos: Bahan habis pakai 57,00% (≤60%), Sewa & jasa 15,00% (≤15%; Lab KAN 4 param Rp975.000 + bubut/PCB Rp225.000), Transportasi 17,50% (≤30%), Lain-lain 10,50% (≤15%; ads Rp450.000 + SNI/publikasi Rp390.000).", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=9.5, space_before=1.5, space_after=2.5,
    )

    set_paragraph_rich(p_42, [("4.2 Jadwal Kegiatan", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=2.5, space_after=1.5, keep_with_next=True)
    remove_paragraph(p_42_inst)
    add_rich_paragraph_before(p_dapus, [("Tabel 6. ", True, False), ("Jadwal Kegiatan Pelaksanaan Program", False, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10, space_before=1, space_after=1.5, keep_with_next=True)

    t6_headers = ["No", "Jenis Kegiatan", "Bln 1", "Bln 2", "Bln 3", "Bln 4", "Penanggung\nJawab"]
    t6_rows = [
        ("1", "Data sekunder, observasi UMKM, desain arsitektur, & pengadaan RAB", [True, False, False, False], "Syahril, Doni & Arthes"),
        ("2", "Pemesinan SS316–PTFE, epoxy potting, & cetak 3D casing PETG", [True, True, False, False], "Daffa & Doni"),
        ("3", "Perakitan TLC555/PCB, firmware ESP32, & protokol BLE/Wi-Fi", [False, True, False, False], "Daffa & Doni"),
        ("4", "Pengambilan sampel UMKM Surabaya & uji resmi Lab KAN (SNI)", [False, True, True, False], "Syahril & Daffa"),
        ("5", "Pelatihan Edge-ML, uji statistika (Pearson/ANOVA), & transpilasi C++", [False, False, True, False], "Doni & Arthes"),
        ("6", "Pengembangan UI/App MinyCek & uji coba UEQ-S 5–10 UMKM", [False, False, True, True], "Daffa & Nathania"),
        ("7", "Publikasi medsos ber-ads, video prototipe, & pelaporan akhir", [True, True, True, True], "Nathania & Syahril"),
    ]
    tbl6 = doc.add_table(rows=len(t6_rows) + 1, cols=7)
    tbl6.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl6.autofit = False
    set_table_borders(tbl6)
    p_dapus._p.addprevious(tbl6._tbl)
    t6_widths = [0.65, 6.55, 0.78, 0.78, 0.78, 0.78, 3.68]
    set_repeat_table_header(tbl6.rows[0])
    set_row_cant_split(tbl6.rows[0])
    for ci, h in enumerate(t6_headers):
        cell = tbl6.rows[0].cells[ci]
        set_cell_width_cm(cell, t6_widths[ci])
        set_cell_rich(cell, [(h, True, False)], size=8.4, align=WD_ALIGN_PARAGRAPH.CENTER, shading="D9E2F3", pad_v=18)
    for ri, (no, keg, months, pj) in enumerate(t6_rows):
        set_row_cant_split(tbl6.rows[ri + 1])
        for ci, val in enumerate([no, keg, "", "", "", "", pj]):
            cell = tbl6.rows[ri + 1].cells[ci]
            set_cell_width_cm(cell, t6_widths[ci])
            al = WD_ALIGN_PARAGRAPH.CENTER if ci in (0, 2, 3, 4, 5) else WD_ALIGN_PARAGRAPH.LEFT
            is_active = (2 <= ci <= 5 and months[ci - 2])
            if is_active:
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                set_cell_margins(cell, top=16, bottom=16, left=30, right=30)
                set_cell_shading(cell, "BDD7EE")
                p = cell.paragraphs[0]
                p.clear()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.line_spacing = 1.0
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                format_run(p.add_run("■"), bold=True, size=10.5, color=RGBColor(0x1F, 0x4E, 0x79))
            else:
                set_cell_rich(cell, [(val, False, False)], size=8.3, align=al, shading=None, pad_v=17)

    # ------------------------------------------------------------------
    # DAFTAR PUSTAKA (25 Verified Harvard Refs, TNR 12 pt, Hanging 1.27 cm)
    # ------------------------------------------------------------------
    set_paragraph_rich(p_dapus, [("DAFTAR PUSTAKA", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=4, space_after=2.5, keep_with_next=True)
    remove_paragraph(p_dapus_inst)

    refs = [
        [("Amadea, A., Syifa, N.R. dan Kusumaningrum, H. (2024) 'Strategi Komunikasi Pemasaran BSIS untuk Meningkatkan Penjualan Minyak Jelantah Selama Bulan Ramadhan Melalui Media Sosial', ", False, False), ("RELASI: Jurnal Penelitian Komunikasi", False, True), (", 4(3), hlm. 37–52. doi:10.69957/relasi.v4i03.1617.", False, False)],
        [("Ayudia, I. dan Ulfah, M. (2025) 'Evaluation of The Chemical Quality of Palm Cooking Oil Resulting from Repeated Use by Pecel Lele Vendors in Buduran District, Sidoarjo', ", False, False), ("Food Scientia: Journal of Food Science and Technology", False, True), (", 5(2), hlm. 111–122. doi:10.33830/fsj.v5i2.14535.2025.", False, False)],
        [("Badan Standardisasi Nasional (2019) ", False, False), ("SNI 7709:2019 Minyak Goreng Sawit", False, True), (". Jakarta: Badan Standardisasi Nasional.", False, False)],
        [("Dendi, D., Sugiarto, B. dan Wiharso, T.A. (2024) 'Prototype Alat Pendeteksi Kualitas Minyak Goreng Kelapa Sawit Menggunakan Sensor TCS3200 dan Metode Fuzzy Logic', ", False, False), ("Jurnal FUSE-Teknik Elektro", False, True), (", 3(2), hlm. 79–84. doi:10.52434/jft.v3i2.3391.", False, False)],
        [("Fanani, N. dan Ningsih, E. (2018) 'Analisis Kualitas Minyak Goreng Habis Pakai yang Digunakan oleh Pedagang Penyetan di Daerah Rungkut Surabaya Ditinjau dari Kadar Air dan Kadar Asam Lemak Bebas (ALB)', ", False, False), ("Jurnal IPTEK", False, True), (", 22(2), hlm. 59–66. doi:10.31284/j.iptek.2018.v22i2.436.", False, False)],
        [("Ganesan, K., Sukalingam, K. dan Xu, B. (2019) 'Impact of consumption of repeatedly heated cooking oils on the incidence of various cancers—A critical review', ", False, False), ("Critical Reviews in Food Science and Nutrition", False, True), (", 59(3), hlm. 488–505. doi:10.1080/10408398.2017.1379470.", False, False)],
        [("Ganesan, K. dan Xu, B. (2020) 'Deep frying cooking oils promote the high risk of metastases in the breast—A critical review', ", False, False), ("Food and Chemical Toxicology", False, True), (", 144, 111648. doi:10.1016/j.fct.2020.111648.", False, False)],
        [("Hikmah (2024) ", False, False), ("Identifikasi Asam Lemak Bebas dalam Minyak Jelantah dari Pedagang di Kawasan Surabaya Timur", False, True), (". Karya Tulis Ilmiah. Surabaya: Akademi Farmasi Surabaya.", False, False)],
        [("Hutajulu, E.C., Nurjazuli, N. dan Wahyuningsih, N.E. (2020) 'Hubungan Jenis Minyak Goreng, Suhu, dan pH terhadap Kadar Asam Lemak Bebas pada Minyak Goreng Pedagang Penyetan', ", False, False), ("Media Kesehatan Masyarakat Indonesia (MKMI)", False, True), (", 19(5), hlm. 375–378. doi:10.14710/mkmi.19.5.375-378.", False, False)],
        [("Jia, P.L., Zhang, C., Yu, J.J., Xu, C., Tang, L. dan Sun, X. (2018) 'The risk of lung cancer among cooking adults: a meta-analysis of 23 observational studies', ", False, False), ("Journal of Cancer Research and Clinical Oncology", False, True), (", 144(2), hlm. 229–240. doi:10.1007/s00432-017-2547-7.", False, False)],
        [("Kementerian Kesehatan Republik Indonesia (2024) ", False, False), ("Survei Kesehatan Indonesia (SKI) 2023 dalam Angka", False, True), (". Jakarta: Badan Kebijakan Pembangunan Kesehatan Kementerian Kesehatan Republik Indonesia.", False, False)],
        [("Khaled, A.Y., Aziz, S.A. dan Rokhani, F.Z. (2015) 'Capacitive sensor probe to assess frying oil degradation', ", False, False), ("Information Processing in Agriculture", False, True), (", 2(3–4), hlm. 142–148. doi:10.1016/j.inpa.2015.07.002.", False, False)],
        [("Liu, M., Qin, X., Chen, Z., Tang, L., Borom, B., Cao, N., Barnes, D., Cheng, K., Chen, J., Wang, T. dan Rao, J. (2019) 'Frying Oil Evaluation by a Portable Sensor Based on Dielectric Constant Measurement', ", False, False), ("Sensors", False, True), (", 19(24), 5375, hlm. 1–11. doi:10.3390/s19245375.", False, False)],
        [("Misto, Muhtarom, Y.A. dan Supriyadi (2019) 'Pengukuran Karakteristik Dielektrik Minyak Goreng Berdasarkan Lama Pemanasan Menggunakan Rangkaian Sederhana Multivibrator IC 555', ", False, False), ("Jurnal Teknik Elektro dan Komputasi (ELKOM)", False, True), (", 1(1), hlm. 1–9. doi:10.32528/elkom.v1i1.2177.", False, False)],
        [("Ng, C.Y., Leong, X.F., Masbah, N., Adam, S.K., Kamisah, Y. dan Jaarin, K. (2014) 'Heated vegetable oils and cardiovascular disease risk factors', ", False, False), ("Vascular Pharmacology", False, True), (", 61(1), hlm. 1–9. doi:10.1016/j.vph.2014.02.004.", False, False)],
        [("Patil, A.C., Mugilvannan, A.K., Liang, J., Jiang, Y.-R. dan Elejalde, U. (2023) 'Machine learning-based predictive analysis of total polar compounds (TPC) content in frying oils: A comprehensive electrochemical study of 6 types of frying oils with various frying timepoints', ", False, False), ("Food Chemistry", False, True), (", 419, 136053. doi:10.1016/j.foodchem.2023.136053.", False, False)],
        [("Qin, P., Zhang, M., Han, M., Liu, D., Luo, X., Xu, L., Zeng, Y., Chen, Q., Wang, T., Chen, X., Zhou, Q., Li, Q., Qie, R., Wu, X., Li, Y., Zhang, Y., Wu, Y., Hu, D. dan Hu, F. (2021) 'Fried-food consumption and risk of cardiovascular disease and all-cause mortality: a meta-analysis of observational studies', ", False, False), ("Heart", False, True), (", 107(19), hlm. 1567–1575. doi:10.1136/heartjnl-2020-317883.", False, False)],
        [("Santoso, N.I., Sugiarti, T. dan Arisandi, A. (2022) 'Strategi Pemberdayaan Masyarakat dalam Pemanfaatan Limbah Minyak Jelantah di Kelurahan Sambikerep Kecamatan Sambikerep Kota Surabaya', ", False, False), ("Amalee: Indonesian Journal of Community Research and Engagement", False, True), (", 3(2), hlm. 377–391. doi:10.37680/amalee.v3i2.2035.", False, False)],
        [("Schrepp, M., Hinderks, A. dan Thomaschewski, J. (2017) 'Design and Evaluation of a Short Version of the User Experience Questionnaire (UEQ-S)', ", False, False), ("International Journal of Interactive Multimedia and Artificial Intelligence (IJIMAI)", False, True), (", 4(6), hlm. 103–108. doi:10.9781/ijimai.2017.09.001.", False, False)],
        [("Šegatin, N., Žontar, T.P. dan Ulrih, N.P. (2020) 'Dielectric Properties and Dipole Moment of Edible Oils Subjected to \"Frying\" Thermal Treatment', ", False, False), ("Foods", False, True), (", 9(7), 900, hlm. 1–17. doi:10.3390/foods9070900.", False, False)],
        [("Sudaryadi, Panghegar, F., Kristiastomo, T., Radhiansyah, T. dan Widyarini, P. (2022) ", False, False), ("Identifikasi Potensi Ketersediaan dan Model Pengumpulan Minyak Jelantah dari Rumah Tangga dan Usaha Mikro untuk Bahan Baku Biodiesel: Studi Lima Kota di Pulau Jawa dan Bali", False, True), (". Jakarta: Traction Energy Asia.", False, False)],
        [("Testo SE & Co. KGaA (2024) ", False, False), ("Cooking oil tester testo 270: Technical Data Sheet", False, True), (". Titisee-Neustadt: Testo SE & Co. KGaA.", False, False)],
        [("Usman, Y., Rahman, R. dan Papilaya, E. (2023) 'Analisis Perbandingan Nilai Konstanta Dielektrik dari Minyak Goreng Kemasan, Minyak Goreng Curah dan Minyak Jelantah', ", False, False), ("Jurnal Fisika Papua", False, True), (", 2(2), hlm. 114–119. doi:10.31957/jfp.v2i2.81.", False, False)],
        [("World Health Organization (2022) ", False, False), ("Invisible numbers: the true extent of noncommunicable diseases and what to do about them", False, True), (". Geneva: World Health Organization.", False, False)],
        [("World Health Organization (2025) ", False, False), ("Cardiovascular diseases (CVDs) Fact Sheet", False, True), (". Geneva: World Health Organization. Tersedia di: https://www.who.int/\u200bnews-room/\u200bfact-sheets/\u200bdetail/\u200bcardiovascular-diseases-(cvds).", False, False)],
    ]
    for r_segs in refs:
        add_rich_paragraph_end(
            doc, r_segs, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, line_spacing=1.15,
            space_before=0, space_after=1.0, first_line_indent=-1.27, left_indent=1.27,
        )

    OUT_INTI.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_INTI))
    print(f"Saved INTI DOCX: {OUT_INTI}")


def build_lampiran_teknis() -> None:
    """Build formal academic Lampiran Teknis (Lampiran 2, Lampiran 3, Lampiran 5) — 0% internal team-guide text."""
    doc = docx.Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.left_margin = Cm(4.0)
    sec.right_margin = Cm(3.0)
    sec.top_margin = Cm(3.0)
    sec.bottom_margin = Cm(3.0)

    add_rich_paragraph_end(doc, [("Lampiran 2. Justifikasi Anggaran Kegiatan", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=4, keep_with_next=True)
    l2_headers = ["No", "Jenis Pengeluaran", "Volume", "Harga Satuan (Rp)", "Total (Rp)"]
    l2_rows = [
        [[("1", True, False)], [("Belanja Bahan (maks. 60%)", True, False)], "", "", ""],
        ["", "Modul mikrokontroler ESP32 DevKitC WROOM-32, soket pin, & kabel jumper/header", "4 unit", "110.000", "440.000"],
        ["", "Komponen sensor & pengondisi sinyal (IC CMOS TLC555CP DIP-8, soket, kapasitor NP0/C0G 100 pF & decoupling 100 µF/100 nF, DS18B20 waterproof Ø6 mm, LED putih 5 mm & fotodioda bening 5 mm, resistor presisi 1% & bleed MΩ)", "4 set", "145.000", "580.000"],
        ["", "Antarmuka & catu daya stabil (OLED 0,96\" I2C, 3 LED status, buzzer, baterai Li-Ion 18650, dudukan, modul TP4056 USB-C 3-IC, boost converter MT3608 5,0 V, sakelar & tombol)", "4 set", "145.000", "580.000"],
        ["", "Material ujung sensor tahan panas (pipa & as Stainless Steel 316, batang PTFE/Teflon, resin epoksi bening 120°C, kabel koaksial RG174, O-ring silikon — sinkron 3 set jasa bubut)", "3 set", "140.000", "420.000"],
        ["", "Filamen cetak 3D PETG tahan panas (dicetak pada fasilitas printer 3D laboratorium kampus)", "1 rol", "210.000", "210.000"],
        ["", "Bahan perakitan habis pakai (papan perfboard, timah solder bebas timbal, flux, heatshrink, kabel silikon 200°C, mur-baut stainless M3)", "4 set", "115.000", "460.000"],
        ["", "Sampel minyak goreng uji (sawit kemasan SNI, curah, bumbu gelap, & sampel UMKM Surabaya untuk 170 titik kalibrasi + 30 uji buta)", "40 liter", "20.000", "800.000"],
        ["", "Botol sampel kaca 100 mL bertutup kedap (arsip twin-bottle Lab KAN & campuran gravimetrik)", "50 buah", "8.000", "400.000"],
        ["", "Bahan pembersih & keselamatan uji (alkohol teknis 96%, gelas ukur borosilikat tahan panas, sarung tangan nitril, tisu bebas serat)", "4 set", "115.000", "460.000"],
        ["", "Kertas HVS A4 (2 rim) & alat tulis kantor (spidol permanen anti-minyak, label tahan panas, buku log uji)", "2 paket", "105.000", "210.000"],
        ["", [("SUB TOTAL 1", True, False)], "", "", [("4.560.000", True, False)]],
        [[("2", True, False)], [("Belanja Sewa dan Jasa (maks. 15%)", True, False)], "", "", ""],
        ["", "Uji Laboratorium Terakreditasi KAN (BB Labkesmas Surabaya [eks BBLK] dan/atau BSPJI / UPT PSMB-LT Surabaya — 4 parameter: FFA, Bilangan Peroksida, Kadar Air, & %TPM; maks. Rp1.000.000)", "3 sampel", "325.000", "975.000"],
        ["", "Jasa bengkel bubut presisi pipa Stainless Steel 316, as inti, & cincin penyekat PTFE", "3 set", "55.000", "165.000"],
        ["", "Jasa fabrikasi papan PCB lokal (pengondisi sinyal TLC555CP & konektor sensor)", "1 batch", "60.000", "60.000"],
        ["", [("SUB TOTAL 2", True, False)], "", "", [("1.200.000", True, False)]],
        [[("3", True, False)], [("Perjalanan / Transportasi Lokal (maks. 30%)", True, False)], "", "", ""],
        ["", "Transportasi observasi, pengambilan sampel minyak, & uji coba terbatas pada 5–10 UMKM kuliner Surabaya", "18 trip", "50.000", "900.000"],
        ["", "Transportasi pengantaran/pengambilan sampel uji Lab KAN & bengkel bubut lokal Surabaya", "10 trip", "50.000", "500.000"],
        ["", [("SUB TOTAL 3", True, False)], "", "", [("1.400.000", True, False)]],
        [[("4", True, False)], [("Lain-lain (maks. 15%)", True, False)], "", "", ""],
        ["", "Biaya ads (iklan berbayar) 3 unggahan wajib media sosial PKM (batas maks. Rp500.000)", "3 kali", "150.000", "450.000"],
        ["", "Biaya pembelian dokumen standar resmi SNI 7709:2019 & akses rujukan publikasi ilmiah berbayar", "1 paket", "390.000", "390.000"],
        ["", [("SUB TOTAL 4", True, False)], "", "", [("840.000", True, False)]],
        ["", [("GRAND TOTAL", True, False)], "", "", [("8.000.000", True, False)]],
    ]
    tbl_l2 = add_table_end(
        doc, l2_headers, l2_rows, [0.8, 7.2, 1.5, 2.2, 2.3],
        [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT],
        font_size=8.2, pad_v=13, repeat_header=True,
    )
    for idx in (1, 13, 18, 22):
        for c in tbl_l2.rows[idx].cells:
            set_cell_shading(c, "EEF3FA")
    for idx in (12, 17, 21, 25, 26):
        for c in tbl_l2.rows[idx].cells:
            set_cell_shading(c, "F2F2F2")
    terb_row = tbl_l2.add_row()
    set_row_cant_split(terb_row)
    merged = terb_row.cells[0].merge(terb_row.cells[4])
    set_cell_rich(merged, [("GRAND TOTAL (Terbilang): Delapan Juta Rupiah (Belmawa Rp7.500.000 + PT Rp500.000)", True, True)], size=8.6, shading="E8F1FA", pad_v=18)

    # Lampiran 3: Formal PKM-KC engineering role descriptions (no internal jargon)
    add_rich_paragraph_end(doc, [("Lampiran 3. Susunan Tim Pengusul dan Pembagian Tugas", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=4, keep_with_next=True, page_break_before=True)
    l3_headers = ["No", "Nama / NIM", "Program Studi", "Bidang Ilmu", "Alokasi\n(jam/\nminggu)", "Uraian Tugas"]
    l3_rows = [
        ["1", "Doni / [NIM Ketua]", "S1 Rekayasa Perangkat Lunak", "Rekayasa Perangkat Lunak & Arsitektur Sistem", "12", "Koordinator kegiatan & logbook; perancangan arsitektur fusi multisensor, pengembangan model Edge Machine Learning C++ pada ESP32, serta pengujian statistika korelasi dan klasifikasi."],
        ["2", "Syahril / [NIM]", "S1 Rekayasa Perangkat Lunak", "Rekayasa Perangkat Lunak & Analisis Kebutuhan", "10", "Kajian literatur kesehatan dan studi lokal, analisis kebutuhan pengguna, observasi lapangan UMKM kuliner Surabaya, serta pengumpulan dan pelabelan sampel uji Lab KAN."],
        ["3", "Daffa / [NIM]", "S1 Rekayasa Perangkat Lunak", "Rekayasa Perangkat Lunak & Sistem Tertanam", "10", "Integrasi dan perakitan perangkat keras ujung sensor 3-in-1, pemrograman firmware ESP32 beserta protokol BLE GATT/Wi-Fi, serta pengembangan aplikasi pendamping MinyCek."],
        ["4", "Arthes / [NIM]", "S1 Rekayasa Perangkat Lunak", "Rekayasa Perangkat Lunak & Pengolahan Data", "10", "Pengelolaan anggaran, pengadaan komponen dan material uji, akuisisi dataset kalibrasi (>150 titik pengukuran), serta pengujian presisi dan akurasi prototipe."],
        ["5", "Nathania / [NIM]", "S1 Rekayasa Perangkat Lunak", "Rekayasa Perangkat Lunak & Desain UI/UX", "10", "Perancangan antarmuka aplikasi MinyCek, pelaksanaan evaluasi penerimaan pengguna (UEQ-S), produksi video prototipe, publikasi media sosial beriklan, serta penyusunan laporan."],
    ]
    add_table_end(
        doc, l3_headers, l3_rows, [0.7, 2.3, 2.1, 2.1, 1.7, 5.1],
        [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT],
        font_size=9.0, pad_v=28, repeat_header=True,
    )

    # Lampiran 5: Structured Formal Academic Technology Description (4 Sub-sections)
    add_rich_paragraph_end(doc, [("Lampiran 5. Gambaran Teknologi yang akan Dikembangkan", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=4, keep_with_next=True, page_break_before=True)

    def add_fig_end(img_p: Path, width_cm: float, cap_num: str, cap_txt: str, page_break: bool = False):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.page_break_before = page_break
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(str(img_p), width=Cm(width_cm))
        add_rich_paragraph_end(doc, [(cap_num + " ", True, False), (cap_txt, False, False)], align=WD_ALIGN_PARAGRAPH.CENTER, size=10, space_before=0, space_after=5)

    # 5.1 Mekanisme Pengambilan Sampel 3 Sensor
    add_rich_paragraph_end(doc, [("5.1 Prinsip Kerja dan Mekanisme Pengambilan Sampel Tiga Sensor", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=2, space_after=2, keep_with_next=True)
    add_rich_paragraph_end(
        doc,
        [("Perangkat portabel ", False, False), ("MINYCEK", True, False), (" dirancang dalam wujud tongkat celup 3-in-1 tahan panas dengan rentang kerja aman ", False, False), ("30°C–80°C", True, False), (" (batas bawah ≥30°C menjamin minyak sawit berada di atas titik beku parsial ~20°C–24°C sehingga cair homogen; batas atas ≤80°C menjaga margin termal di bawah batas epoksi 120°C) serta pemisahan fisik mutlak antara zona celup basah di ujung bawah (panjang 80 mm) dan zona elektronika kering di dalam casing gagang PETG atas (0% papan PCB tercelup minyak). Pada praktik UMKM (wajan 150°C–190°C), pengujian dilakukan saat ", False, False), ("pre-heating", False, True), (" pagi hari (30°C–45°C) atau dengan mengambil sampel 1 sendok sayur (±50 mL) ke gelas uji kaca selama 2–3 menit hingga ", False, False), ("thermal guard", False, True), (" DS18B20 mengonfirmasi suhu aman. Saat dicelupkan hingga cincin pengaman (", False, False), ("max-dip ring", False, True), ("), minyak mengalir alami melalui enam lubang sirkulasi Ø4 mm pada dinding batang luar SS316 mengisi celah koaksial 2 mm (Sensor 1), celah optik terbuka 5 mm (Sensor 2), serta membasahi kapsul DS18B20 (Sensor 3) tanpa gelembung udara terjebak (Gambar L5.1).", False, False)],
        size=10.3, space_after=4,
    )
    add_fig_end(IMG_L5_MECH, 13.8, "Gambar L5.1", "Mekanisme Integrasi Tiga Sensor dalam Satu Batang SS316 Berlubang dan Proses Pengambilan Sampel Minyak")

    # 5.2 Integrasi Sensor, Chip Pengolah, dan Perangkat IoT/Edge-ML (Gaya Infografis PROTECXA + Tabel Breakdown!)
    add_rich_paragraph_end(doc, [("5.2 Integrasi Mekanik Casing, Sensor, Chip Pengolah, dan Perangkat Edge-ML", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=0, space_after=2, keep_with_next=True, page_break_before=True)
    add_rich_paragraph_end(
        doc,
        [("Integrasi keseluruhan komponen mekanik/casing, tiga kanal penginderaan, chip pengondisi sinyal, mikrokontroler ", False, False), ("Edge Machine Learning", False, True), (", antarmuka pengguna, catu daya teregulasi 5 V, dan aplikasi pendamping ", False, False), ("MinyCek", True, False), (" divisualisasikan pada Gambar L5.2, sedangkan rincian wujud fisik, spesifikasi teknis, serta tanggung jawab fungsional masing-masing komponen dirangkum pada Tabel L5.1.", False, False)],
        size=10.3, space_after=3,
    )
    add_fig_end(IMG_L5_INFOG, 10.0, "Gambar L5.2", "Integrasi Casing, Tiga Sensor, Chip Pengolah, Antarmuka, Modul Daya, dan Aplikasi Pendamping MinyCek")

    add_rich_paragraph_end(doc, [("Tabel L5.1 ", True, False), ("Rincian Wujud Fisik, Spesifikasi, dan Tanggung Jawab Setiap Komponen Mekanik, Sensor, serta Chip", False, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=9.4, space_before=0, space_after=1.0, keep_with_next=True)
    comp_headers = ["Subsistem / Komponen", "Wujud Fisik & Spesifikasi Utama", "Tanggung Jawab Fungsional dalam Sistem"]
    comp_rows = [
        [[("Casing Gagang Atas (PETG)", True, False)],
         "Casing ergonomis cetak 3D filamen PETG tahan panas (zona kering atas) dengan dudukan layar OLED, tombol, LED, port USB-C, & konektor batang.",
         "Melindungi 100% rangkaian elektronika (ESP32, TLC555, baterai) dari cipratan minyak & panas uap wajan (0% PCB tercelup minyak)."],
        [[("Batang Celup Luar SS316", True, False)],
         "Pipa Stainless Steel 316 (OD 12/ID 10 mm, panjang 80 mm) dengan 6 lubang samping Ø4 mm, jendela celah optik 5 mm, & cincin batas celup oranye.",
         "Berperan ganda: pelindung mekanik food-grade + saluran masuk minyak bebas gelembung lewat 6 lubang Ø4 mm, sekaligus elektroda luar (GND) Sensor 1."],
        [[("Sensor 1: Inti SS316 & PTFE", True, False)],
         "As inti SS316 (Ø6 mm, potong 55 mm, zona aktif 45 mm), 2 cincin penyekat PTFE (tebal 5 mm, 260°C), & kabel koaksial RG174 pendek (≤12 cm).",
         "Membentuk kapasitor koaksial (celah minyak 2 mm) untuk mengukur kenaikan konstanta dielektrik (ε\u1d63) senyawa polar (%TPM/FFA) & lonjakan air (ε\u1d63 ≈ 80)."],
        [[("Sensor 2: Optik Transmisi 5 mm", True, False)],
         "LED putih 5 mm (spektrum visible, kontrol PWM) & fotodioda bening 5 mm berhadapan pada celah 5 mm, segel resin epoksi bening 120°C.",
         "Mengukur atenuasi Beer–Lambert bebas cahaya lingkungan (V_ON − V_OFF) untuk koreksi silang memisahkan minyak bumbu gelap sehat dari jelantah."],
        [[("Sensor 3: Suhu Minyak", True, False)],
         "Probe DS18B20 waterproof berkapsul stainless steel Ø6 × 50 mm (-55°C s.d. 125°C, ±0,5°C) disegel O-ring silikon pada tutup bawah SS316.",
         "Mengukur suhu aktual minyak (T_oil) untuk kompensasi suhu otomatis (ATC) pada frekuensi dielektrik dan sakelar pengaman thermal guard 30°C–80°C."],
        [[("Chip Osilator: IC TLC555CP", True, False)],
         "IC timer CMOS DIP-8 (stabil 3,3 V) dekat pangkal probe dengan C_block NP0/C0G 100 pF, decoupling 100 µF/100 nF, resistor 1%, & bleed MΩ.",
         "Mengonversi kapasitansi mikro (pF) minyak menjadi sinyal pulsa frekuensi digital (f_raw, Hz) ke ESP32 dan memicu deteksi stall saat terkena air."],
        [[("Mikrokontroler: ESP32 WROOM-32", True, False)],
         "ESP32 DevKitC dual-core 240 MHz, Flash 4 MB, Hardware PCNT, ADC1 12-bit, memori NVS/SPIFFS, serta radio BLE 4.2 & Wi-Fi 2,4 GHz.",
         "Otak komputasi: mencacah frekuensi, menjalankan Edge-ML C++ luring (<1 ms) menghasilkan %FFA, %TPM, & 4 kelas, simpan 200 log, serta kirim BLE ke MinyCek."],
        [[("Antarmuka & Indikator Lokal", True, False)],
         "Layar OLED 0,96\" I2C (2 halaman otomatis 3 dtk/tombol), 3 LED status (Hijau/Kuning/Merah), active buzzer 3,3 V, & tombol ukur.",
         "H1 OLED: suhu, status, %FFA, %TPM; H2: 4 param (FFA, TPM, status Air, Zona Oksidasi/PV). 3 LED+buzzer: Hijau (1× beep), Kuning (2×), Merah (3×), Kedip (Air/Termal)."],
        [[("Modul Daya Stabil 5,0 V", True, False)],
         "Baterai Li-Ion 18650 (3,7 V, 2600 mAh), charger TP4056 USB-C 3-IC, dan step-up boost converter MT3608 (terkalibrasi 5,0 V) ke pin VIN.",
         "Menjamin suplai 5,0 V stabil bagi regulator LDO ESP32 sehingga sistem bebas brownout/reset saat radio BLE/Wi-Fi aktif meski baterai menurun."],
    ]
    add_table_end(doc, comp_headers, comp_rows, [3.1, 5.1, 5.8], font_size=7.4, pad_v=6, repeat_header=True)

    # 5.3 Arsitektur Pengkabelan, Pemetaan Pin ESP32, dan Desain Pemesinan
    add_rich_paragraph_end(doc, [("5.3 Arsitektur Pengkabelan, Pemetaan Pin ESP32, dan Desain Pemesinan", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=0, space_after=2, keep_with_next=True, page_break_before=True)
    add_fig_end(IMG_L5_WIRING, 13.6, "Gambar L5.3", "Skema Pengkabelan 3D pada Gagang Kering (ESP32 WROOM-32, TLC555CP + C_block, OLED, & Daya MT3608 5 V)")

    add_rich_paragraph_end(doc, [("Tabel L5.2 ", True, False), ("Pemetaan Pin Mikrokontroler ESP32 dan Antarmuka Perangkat Keras", False, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10, space_before=2, space_after=2, keep_with_next=True)
    pin_headers = ["Pin ESP32", "Koneksi Perangkat Keras", "Protokol / Keterangan Teknis"]
    pin_rows = [
        ["5V / VIN & GND", "Keluaran Boost Converter MT3608 (5,0 V)", "Catu teregulasi 5,0 V dari 18650 + TP4056 (anti-brownout)"],
        ["GPIO 4", "Pin 3 (OUT) IC CMOS TLC555CP DIP-8", "Input pulsa frekuensi dielektrik (PCNT + deteksi stall air)"],
        ["GPIO 5", "Kabel Data DS18B20 Waterproof", "Protokol OneWire + resistor pull-up 4,7 kΩ ke 3,3 V"],
        ["GPIO 34", "Pembagi tegangan Fotodioda bening 5 mm", "ADC1_CH6 (ambient subtraction V_ON − V_OFF) + R 10 kΩ"],
        ["GPIO 25", "Anoda LED putih pemancar optik 5 mm", "Output PWM adaptif melalui resistor seri 220 Ω"],
        ["GPIO 21 / 22", "Layar OLED 0,96\" (SDA / SCL)", "Antarmuka I2C tampilan %FFA, %TPM, suhu, & 4 status"],
        ["GPIO 16–19 & 23", "3 LED Status, Buzzer, & Tombol Ukur", "Indikator H/K/M, alarm termal, & pemicu ukur (INPUT_PULLUP)"],
        ["BLE / Wi-Fi", "Antena Internal ESP32 WROOM-32", "Sinkronisasi JSON BLE GATT & fallback Wi-Fi ke MinyCek"],
    ]
    add_table_end(doc, pin_headers, pin_rows, [2.8, 5.2, 6.0], font_size=8.6, pad_v=18, repeat_header=True)

    add_fig_end(IMG_L5_BUBUT, 13.6, "Gambar L5.4", "Gambar Kerja Pemesinan Presisi Pipa Stainless Steel 316, As Inti, dan Cincin Penyekat PTFE", page_break=True)

    # 5.4 Arsitektur Kalibrasi Lab KAN dan Pipeline Edge Machine Learning
    add_rich_paragraph_end(doc, [("5.4 Validasi Eksternal Laboratorium KAN (4 Parameter) dan Pipeline Hybrid Soft-Sensor Edge-ML", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=0, space_after=2, keep_with_next=True, page_break_before=True)
    add_rich_paragraph_end(
        doc,
        [("Validasi ", False, False), ("ground truth", False, True), (" kimia diserahkan kepada validator eksternal terakreditasi KAN ISO/IEC 17025 (", False, False), ("BB Labkesmas Surabaya [eks BBLK] dan/atau BSPJI / UPT PSMB-LT Surabaya", True, False), (") memanfaatkan 3 sampel jangkar berpasangan (", False, False), ("twin-bottle", False, True), ("): S1 (sawit baru 0×), S4 (2× goreng bumbu gelap, ", False, False), ("edge case", False, True), ("), dan S5 (jelantah >8×). Botol B diuji untuk 4 parameter mutu utuh (minyak baru SNI s.d. jelantah): (1) ", False, False), ("FFA", True, False), (" (SNI ≤0,30%, jangkar regresi kuantitatif %FFA); (2) ", False, False), ("%TPM", True, False), (" (<24%, jangkar regresi dielektrik polar; bila kromatografi %TPM melebihi pagu Rp1 juta di satu balai, %TPM divalidasi paralel memakai alat ukur TPM standar terkalibrasi); (3) ", False, False), ("Kadar Air", True, False), (" (SNI ≤0,10%, ", False, False), ("baseline", False, True), (" kering untuk deteksi ambang Anomali Air ε\u1d63 ≈ 80); dan (4) ", False, False), ("Bilangan Peroksida", True, False), (" (SNI ≤10 mek O\u2082/kg, validasi zona oksidasi dini karena kurva peroksida bersifat non-monotonik pada pemanasan lanjut). Botol A + pencampuran gravimetrik S1:S5 (5 rasio) × 5 suhu (35–75°C dalam ", False, False), ("thermal guard", False, True), (" 30–80°C) + S4 + kontrol air 1–3% + sampel UMKM membentuk 170 baris dataset kalibrasi.", False, False)],
        size=9.7, space_after=2.5,
    )
    add_rich_paragraph_end(
        doc,
        [("Pada pemodelan Python (", False, False), ("scipy.stats", False, True), (" & ", False, False), ("scikit-learn", False, True), ("), 3 sinyal fisik diubah menjadi 4 fitur (Δf_comp = f_ref(T_oil) − f_raw, A_opt = −ln(max(V_ON − V_OFF, 10) / V_ref), T_oil, dan R_cross = Δf_comp / (A_opt + 0,1) + ", False, False), ("stall guard", False, True), (" air). Setelah tervalidasi statistik (Shapiro–Wilk, Pearson/Spearman, ANOVA/Kruskal–Wallis pada p < 0,05), arsitektur ", False, False), ("Multi-Output Hybrid Soft-Sensor", True, False), (" (Regresi Polinomial ganda %FFA [MAE ≤0,05%] & %TPM [MAE ≤2,0%] + ", False, False), ("Decision Tree", False, True), (" 4 kelas sekaligus keluaran status Air & Zona Oksidasi/PV) diekspor ke C++ statis (<2 KB RAM, <1 ms, luring) pada ESP32, tampil pada OLED 2 halaman + 3 LED/buzzer, dan tersinkronisasi BLE GATT ke ", False, False), ("MinyCek", True, False), (" (Gambar L5.5).", False, False)],
        size=9.7, space_after=3.5,
    )
    add_fig_end(IMG_L5_MASTER, 12.2, "Gambar L5.5", "Arsitektur End-to-End Hybrid Soft-Sensor 4-Parameter (Hardware 3-in-1, Validasi Lab KAN, Edge-ML ESP32, & MinyCek)")

    OUT_LAMP.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_LAMP))
    print(f"Saved LAMPIRAN DOCX: {OUT_LAMP}")


if __name__ == "__main__":
    build_v3_inti()
    build_lampiran_teknis()
