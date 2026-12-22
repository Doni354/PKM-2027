"""
Generate official PKM-KC 2027 Word proposal v2 (.docx) directly from
01-context/Template PKM KC - Copy.docx while keeping official styles,
A4 4-3-3-3 margins, and section numbering (Roman TOC + Arabic body/appendices).

Fixes & enhancements in v2:
- Final approved 19-word title (EDGE MACHINE LEARNING, UMKM, 2027)
- Problem-first PKM-KC framing (Fase Inspirasi -> Konstruksi -> Implementasi)
- Explicit alignment to 10 Tema Prioritas PKM (Tema 2 & Tema 9)
- Balanced S1 RPL focus: Edge-ML pipeline, BLE/Wi-Fi, UMKM Companion App + BSIS
- New Figure 2: End-to-End System Architecture Block Diagram
- 17 verified Harvard references (10 Indonesia/Surabaya + 7 International, unified style)
- Administrative & layout compliance:
  * Lampiran 1: 1 Ketua + 3 separate Anggota + 1 Dosen Pendamping (NIP/NUPTK),
    complete wet-signature blocks, 1 page per biodata
  * Lampiran 2: Itemized RAB (<Rp500k/item, zero internet quota/consumption/honor, Rp8.5M)
  * Lampiran 3: 4 S1 RPL roles + 2-angkatan reminder
  * Lampiran 4: SURAT PERNYATAAN KETUA TIM PENGUSUL, 2027, https://s.id/PanduanGenAI,
    no duplicate notes, guaranteed single-page layout
  * Lampiran 5: Gambar L5.1 & L5.2 never split from captions or cut by pin table
  * Repeat Header Rows (<w:tblHeader/>) on Tabel 4, Lampiran 2, and multi-row tables
"""

from pathlib import Path
import json
import sys
import docx
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(r"d:\Project\PKM-2027")
TEMPLATE_PATH = ROOT / "01-context" / "Template PKM KC - Copy.docx"
OUT_DOCX = ROOT / "03-proposal" / "draft-proposal-pkm-kc-2027-v2.docx"
FLOWCHART_PNG = ROOT / "03-proposal" / "alur-pelaksanaan-pkm-kc.png"
ARCH_PNG = ROOT / "03-proposal" / "arsitektur-sistem-terpadu.png"
IMG_PRODUCT = ROOT / "02-ideasi" / "assets" / "probe-kc-produk-jadi-3d.jpg"
IMG_CUTAWAY = ROOT / "02-ideasi" / "assets" / "probe-kc-ujung-sensor-3in1-3d.jpg"

JUDUL_FINAL = (
    "PROTOTIPE ALAT UJI KELAYAKAN MINYAK GORENG BERBASIS FUSI MULTISENSOR "
    "DAN EDGE MACHINE LEARNING TERINTEGRASI APLIKASI UNTUK KEAMANAN PANGAN UMKM"
)

DEFAULT_TOC_PAGES = {
    "bab1": "1",
    "sub11": "1",
    "sub12": "2",
    "sub13": "2",
    "sub14": "2",
    "sub15": "3",
    "bab2": "3",
    "sub21": "3",
    "sub22": "3",
    "sub23": "4",
    "bab3": "5",
    "sub31": "5",
    "sub32": "5",
    "sub33": "7",
    "sub34": "7",
    "bab4": "8",
    "sub41": "8",
    "sub42": "8",
    "dapus": "9",
    "lampiran": "11",
    "g1": "5",
    "g2": "6",
    "gl51": "19",
    "gl52": "20",
    "t1": "4",
    "t2": "7",
    "t3": "8",
    "t4": "8",
    "l1": "11",
    "l2": "16",
    "l3": "17",
    "l4": "18",
    "l5": "19",
    "l6": "21",
}


def load_fonts():
    bold_paths = [
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\calibrib.ttf",
        r"C:\Windows\Fonts\timesbd.ttf",
    ]
    reg_paths = [
        r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\calibri.ttf",
        r"C:\Windows\Fonts\times.ttf",
    ]
    bp = next((p for p in bold_paths if Path(p).exists()), None)
    rp = next((p for p in reg_paths if Path(p).exists()), None)
    return bp, rp


def create_flowchart_png(out_path: Path) -> None:
    """Create a clean 4-stage horizontal workflow diagram for Bab 3.1."""
    w, h = 1640, 320
    img = Image.new("RGB", (w, h), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    bp, rp = load_fonts()
    f_bold = ImageFont.truetype(bp, 23) if bp else ImageFont.load_default()
    f_reg = ImageFont.truetype(rp, 19) if rp else ImageFont.load_default()
    f_tag = ImageFont.truetype(bp, 16) if bp else ImageFont.load_default()

    stages = [
        ("TAHAP 1 • KAJIAN & DESAIN", "Data Sekunder, Survei\nUMKM & Desain Sistem", "#E8F1FA", "#1F4E79"),
        ("TAHAP 2 • FABRIKASI & KODE", "Probe 3-in-1, Firmware\nESP32 & Protokol BLE", "#E8F6EF", "#1E6B47"),
        ("TAHAP 3 • KALIBRASI LAB", "Sampel UMKM Surabaya &\nUji Lab KAN (SNI 7709)", "#FEF5E7", "#8E570E"),
        ("TAHAP 4 • EDGE-ML & UJI", "Edge-ML, Aplikasi UMKM,\nUji Keandalan & UEQ-S", "#F4ECF7", "#5B2C6F"),
    ]

    box_w, box_h = 345, 220
    gap = 56
    start_x = (w - (4 * box_w + 3 * gap)) // 2
    top_y = (h - box_h) // 2

    for i, (tag, label, bg, border) in enumerate(stages):
        x0 = start_x + i * (box_w + gap)
        y0 = top_y
        x1 = x0 + box_w
        y1 = y0 + box_h
        draw.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=bg, outline=border, width=4)
        draw.rounded_rectangle([x0, y0, x1, y0 + 54], radius=18, fill=border)
        draw.rectangle([x0, y0 + 30, x1, y0 + 54], fill=border)
        draw.text((x0 + box_w // 2, y0 + 27), tag, fill="#FFFFFF", font=f_tag, anchor="mm")
        draw.multiline_text(
            (x0 + box_w // 2, y0 + 135),
            label,
            fill="#1A1A1A",
            font=f_reg,
            anchor="mm",
            align="center",
            spacing=9,
        )
        if i < 3:
            ax0 = x1 + 6
            ax1 = x1 + gap - 8
            ay = y0 + box_h // 2
            draw.line([ax0, ay, ax1 - 12, ay], fill="#34495E", width=5)
            draw.polygon([(ax1, ay), (ax1 - 18, ay - 11), (ax1 - 18, ay + 11)], fill="#34495E")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG", dpi=(300, 300))


def create_architecture_png(out_path: Path) -> None:
    """Create a clear End-to-End System Architecture diagram (Hardware + Edge-ML + BLE + UMKM App)."""
    w, h = 1800, 740
    img = Image.new("RGB", (w, h), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    bp, rp = load_fonts()
    f_h = ImageFont.truetype(bp, 22) if bp else ImageFont.load_default()
    f_sub = ImageFont.truetype(bp, 19) if bp else ImageFont.load_default()
    f_txt = ImageFont.truetype(rp, 18) if rp else ImageFont.load_default()
    f_sm = ImageFont.truetype(rp, 16) if rp else ImageFont.load_default()

    def draw_arrow(x0, y0, x1, y1, color="#2C3E50", lw=4, label=None, lx=None, ly=None):
        draw.line([x0, y0, x1, y1], fill=color, width=lw)
        if x1 > x0 and abs(y1 - y0) < 10:
            draw.polygon([(x1, y1), (x1 - 15, y1 - 9), (x1 - 15, y1 + 9)], fill=color)
        elif y1 > y0 and abs(x1 - x0) < 10:
            draw.polygon([(x1, y1), (x1 - 9, y1 - 15), (x1 + 9, y1 - 15)], fill=color)
        if label:
            tx = lx if lx is not None else (x0 + x1) // 2
            ty = ly if ly is not None else (y0 + y1) // 2 - 18
            draw.text((tx, ty), label, fill=color, font=f_sm, anchor="mm")

    # Column 1: Hardware Probe 3-in-1 (x: 30..450)
    draw.rounded_rectangle([30, 30, 450, 700], radius=18, fill="#F4F8FC", outline="#1F4E79", width=4)
    draw.rounded_rectangle([30, 30, 450, 86], radius=18, fill="#1F4E79")
    draw.rectangle([30, 62, 450, 86], fill="#1F4E79")
    draw.text((240, 58), "1. PERANGKAT KERAS PROBE 3-IN-1", fill="#FFFFFF", font=f_h, anchor="mm")

    hw_boxes = [
        (110, 225, "Kanal Dielektrik Koaksial", "Pipa SS316 + Penyekat PTFE\n-> Osilator IC TLC555 (GPIO 4 PCNT)", "#E8F1FA", "#2E74B5"),
        (248, 363, "Kanal Optik Transmisi", "LED 5mm (GPIO 25) + Photodiode\n(GPIO 34 ADC1) Segel Epoksi >120°C", "#E8F1FA", "#2E74B5"),
        (386, 488, "Kanal Suhu & Proteksi", "Sensor DS18B20 Waterproof (GPIO 5)\nRentang Ukur Aman 25°C–80°C", "#E8F1FA", "#2E74B5"),
        (515, 675, "Antarmuka Lokal & Daya", "OLED 0,96\" (I2C) + 3 LED (H/K/M)\nBuzzer + Tombol Ukur + Baterai 18650\n(USB-C TP4056) dlm Gagang PETG", "#EDF2F7", "#4A5568"),
    ]
    for y0, y1, title, desc, bg, bd in hw_boxes:
        draw.rounded_rectangle([52, y0, 428, y1], radius=12, fill=bg, outline=bd, width=2)
        draw.text((240, y0 + 24), title, fill=bd, font=f_sub, anchor="mm")
        draw.multiline_text((240, y0 + (y1 - y0 + 26) // 2 + 4), desc, fill="#1A202C", font=f_sm, anchor="mm", align="center", spacing=5)

    # Column 2: Firmware & Edge-ML ESP32 (x: 525..1120)
    draw.rounded_rectangle([525, 30, 1120, 700], radius=18, fill="#F2FBF6", outline="#1E6B47", width=4)
    draw.rounded_rectangle([525, 30, 1120, 86], radius=18, fill="#1E6B47")
    draw.rectangle([525, 62, 1120, 86], fill="#1E6B47")
    draw.text((822, 58), "2. FIRMWARE & PIPELINE EDGE-ML (ESP32 LURING)", fill="#FFFFFF", font=f_h, anchor="mm")

    ml_boxes = [
        (110, 200, "Pra-Pemrosesan & Thermal Guard", "Trimmed Moving Avg (20 sampel) • Tolak jika T < 25°C atau T > 80°C"),
        (225, 325, "Rekayasa Fitur & Koreksi Silang", "Δf_comp(T), Atenuasi Optik A_opt, T_oil, & Rasio Silang R_cross\n(Memisahkan Minyak Bumbu Gelap Sehat vs Jelantah vs Air)"),
        (350, 480, "Inferensi Dual-Model C++ Statis (100% Offline, <10 dtk)", "Regresi Polinomial -> Estimasi %TPM (Terkalibrasi Lab KAN SNI 7709)\nDecision Tree 4 Kelas -> Layak | Waspada | Jelantah | Anomali Air"),
        (505, 592, "Penyimpanan Offline-First (NVS / SPIFFS)", "Ring Buffer 200 Log Uji Lokal {id, tpm, cls, temp, opt}"),
        (615, 680, "Antarmuka Nirkabel Terintegrasi", "BLE GATT JSON (Utama, Hemat Daya) • Wi-Fi SoftAP/HTTP (Fallback)"),
    ]
    for i, (y0, y1, title, desc) in enumerate(ml_boxes):
        bg = "#E6F6EE" if i < 3 else "#DEF4E8"
        draw.rounded_rectangle([550, y0, 1095, y1], radius=12, fill=bg, outline="#1E6B47", width=2)
        draw.text((822, y0 + 23), title, fill="#14532D", font=f_sub, anchor="mm")
        draw.multiline_text((822, y0 + (y1 - y0 + 24) // 2 + 5), desc, fill="#1A202C", font=f_sm, anchor="mm", align="center", spacing=5)
        if i < len(ml_boxes) - 1:
            draw_arrow(822, y1 + 2, 822, ml_boxes[i + 1][0] - 2, color="#1E6B47", lw=3)

    # Arrows from Col 1 to Col 2
    draw_arrow(452, 168, 523, 168, color="#1F4E79", lw=4, label="PCNT", ly=150)
    draw_arrow(452, 305, 523, 305, color="#1F4E79", lw=4, label="ADC1", ly=287)
    draw_arrow(452, 437, 523, 437, color="#1F4E79", lw=4, label="1-Wire", ly=419)
    # Feedback arrow Col 2 -> OLED/LED/Buzzer
    draw.line([523, 595, 452, 595], fill="#4A5568", width=4)
    draw.polygon([(452, 595), (467, 586), (467, 604)], fill="#4A5568")
    draw.text((488, 577), "Status", fill="#4A5568", font=f_sm, anchor="mm")

    # Column 3: Aplikasi Pendamping UMKM & Ekonomi Sirkular (x: 1215..1770)
    draw.rounded_rectangle([1215, 30, 1770, 700], radius=18, fill="#FDF8F2", outline="#9A3412", width=4)
    draw.rounded_rectangle([1215, 30, 1770, 86], radius=18, fill="#9A3412")
    draw.rectangle([1215, 62, 1770, 86], fill="#9A3412")
    draw.text((1492, 58), "3. APLIKASI PENDAMPING UMKM (PWA/MOBILE)", fill="#FFFFFF", font=f_h, anchor="mm")

    app_boxes = [
        (110, 222, "Dasbor Status & Ambang SNI/TPM", "Terjemahan bahasa non-teknis & peringatan\nlangsung cegah salah buang minyak bumbu"),
        (246, 358, "Riwayat Uji & Grafik Tren Harian", "Log per wajan/hari (offline-first) untuk\nperencanaan siklus ganti minyak efisien"),
        (382, 494, "Modul Edukasi Keamanan Pangan", "Tips penyaringan remahan, kontrol suhu,\n& larangan mencampur minyak lama–baru"),
        (518, 676, "Rekomendasi Penyaluran Jelantah (Sirkular)", "Otomatis aktif saat status JELANTAH:\nPanduan wadah tertutup + direktori titik setor\nBank Sampah Induk Surabaya (BSIS) & pengepul"),
    ]
    for i, (y0, y1, title, desc) in enumerate(app_boxes):
        bg = "#FFF3E0" if i < 3 else "#FCE8D5"
        bd = "#B45309" if i < 3 else "#9A3412"
        draw.rounded_rectangle([1240, y0, 1745, y1], radius=12, fill=bg, outline=bd, width=2)
        draw.text((1492, y0 + 25), title, fill=bd, font=f_sub, anchor="mm")
        draw.multiline_text((1492, y0 + (y1 - y0 + 26) // 2 + 6), desc, fill="#1A202C", font=f_sm, anchor="mm", align="center", spacing=6)

    # Arrow from Col 2 (Wireless) to Col 3
    draw_arrow(1122, 646, 1213, 646, color="#9A3412", lw=4, label="BLE/Wi-Fi", ly=624)
    draw_arrow(1122, 300, 1213, 300, color="#9A3412", lw=4, label="JSON Log", ly=278)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG", dpi=(300, 300))


def remove_paragraph(p) -> None:
    el = p._element
    parent = el.getparent()
    if parent is not None:
        parent.remove(el)


def format_run(run, bold=False, italic=False, size=12, color=None) -> None:
    run.font.name = "Times New Roman"
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>')
        rPr.append(rFonts)
    else:
        rFonts.set(qn("w:ascii"), "Times New Roman")
        rFonts.set(qn("w:hAnsi"), "Times New Roman")
        rFonts.set(qn("w:cs"), "Times New Roman")
        rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color
    else:
        run.font.color.rgb = RGBColor(0, 0, 0)


def add_rich_paragraph_before(
    ref_p,
    segments,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    size=12,
    line_spacing=1.15,
    space_before=0,
    space_after=4,
    first_line_indent=None,
    left_indent=None,
    keep_with_next=False,
    page_break_before=False,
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
        if len(item) == 3:
            txt, b, it = item
        else:
            txt, b, it = item[0], False, False
        r = p.add_run(txt)
        format_run(r, bold=b, italic=it, size=size)
    return p


def add_rich_paragraph_end(
    doc,
    segments,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    size=12,
    line_spacing=1.15,
    space_before=0,
    space_after=4,
    first_line_indent=None,
    left_indent=None,
    keep_with_next=False,
    page_break_before=False,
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
        if len(item) == 3:
            txt, b, it = item
        else:
            txt, b, it = item[0], False, False
        r = p.add_run(txt)
        format_run(r, bold=b, italic=it, size=size)
    return p


def set_paragraph_rich(
    p,
    segments,
    align=None,
    size=12,
    line_spacing=1.15,
    space_before=None,
    space_after=None,
    keep_with_next=None,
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
        r = p.add_run(txt)
        format_run(r, bold=b, italic=it, size=size)


def set_cell_shading(cell, fill_hex: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:shd")):
        tcPr.remove(old)
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shading)


def set_cell_width_cm(cell, width_cm: float) -> None:
    cell.width = Cm(width_cm)
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:tcW")):
        tcPr.remove(old)
    tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{int(width_cm * 567)}" w:type="dxa"/>')
    tcPr.append(tcW)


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
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def set_table_borderless(table) -> None:
    tblPr = table._tbl.tblPr
    for old in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(old)
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        f'<w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        f'<w:bottom w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        f'<w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        f'<w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        f'<w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def set_cell_margins(cell, top=42, bottom=42, left=75, right=75) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:tcMar")):
        tcPr.remove(old)
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)


def set_cell_rich(
    cell,
    segments,
    size=10,
    align=WD_ALIGN_PARAGRAPH.LEFT,
    shading=None,
    v_align=WD_ALIGN_VERTICAL.CENTER,
    pad_v=40,
    pad_h=75,
    line_spacing=1.08,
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
        r = p.add_run(txt)
        format_run(r, bold=b, italic=it, size=size)


def add_toc_line_before(ref_p, label: str, page_str: str, bold=False, space_after=2):
    p = ref_p.insert_paragraph_before()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing = 1.15
    pf.space_before = Pt(0)
    pf.space_after = Pt(space_after)
    pf.tab_stops.add_tab_stop(Cm(14.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    r = p.add_run(f"{label}\t{page_str}")
    format_run(r, bold=bold, italic=False, size=12)
    return p


def insert_table_before(
    doc, ref_p, headers, rows_data, col_widths_cm, col_aligns=None, font_size=9.5, pad_v=38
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
    doc, headers, rows_data, col_widths_cm, col_aligns=None, font_size=10, pad_v=36, repeat_header=True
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


def add_signature_block_end(doc, role_label: str, id_label: str, with_materai: bool = False, compact: bool = False):
    """Build a crisp right-aligned signature block using a borderless 2-column table (no floating textboxes)."""
    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_table_borderless(tbl)
    set_row_cant_split(tbl.rows[0])

    c_left, c_right = tbl.rows[0].cells[0], tbl.rows[0].cells[1]
    set_cell_width_cm(c_left, 7.2)
    set_cell_width_cm(c_right, 6.8)
    set_cell_margins(c_left, top=20, bottom=20, left=20, right=20)
    set_cell_margins(c_right, top=20, bottom=20, left=40, right=20)

    c_left.paragraphs[0].clear()

    def add_sig_line(text, bold=False, italic=False, size=11, space_before=0, space_after=0):
        p = c_right.paragraphs[0] if (len(c_right.paragraphs) == 1 and not c_right.paragraphs[0].text and not c_right.paragraphs[0].runs) else c_right.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.05
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        r = p.add_run(text)
        format_run(r, bold=bold, italic=italic, size=size)
        return p

    sz = 10.5 if compact else 11
    add_sig_line("Surabaya, tanggal-bulan-tahun", size=sz)
    add_sig_line(role_label, size=sz, space_after=4)
    if with_materai:
        add_sig_line("Materai senilai Rp10.000", italic=True, size=10, space_before=8, space_after=4)
        add_sig_line("Tanda tangan (asli TT basah)", italic=True, size=9.5, space_before=8, space_after=12)
    else:
        gap_b = 14 if compact else 24
        gap_a = 14 if compact else 20
        add_sig_line("Tanda tangan (asli TT basah)", italic=True, size=9.5, space_before=gap_b, space_after=gap_a)
    add_sig_line("(..................................................)", bold=False, size=sz)
    add_sig_line(id_label, size=sz)
    return tbl


def add_student_biodata(doc, title_heading: str, role_sig: str, first_sheet: bool = False):
    """Build 1 complete, single-page Student Biodata sheet strictly matching Lampiran 2 PKM-KC Hal. 18."""
    add_rich_paragraph_end(
        doc,
        [(title_heading, True, False)],
        align=WD_ALIGN_PARAGRAPH.LEFT,
        size=11.5,
        space_before=4 if first_sheet else 0,
        space_after=4,
        keep_with_next=True,
        page_break_before=not first_sheet,
    )
    add_rich_paragraph_end(doc, [("A. Identitas Diri", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=2, space_after=2, keep_with_next=True)
    id_rows = [
        ["1", "Nama Lengkap", ""],
        ["2", "Jenis Kelamin", "Laki-laki / Perempuan"],
        ["3", "Program Studi", "S1 Rekayasa Perangkat Lunak"],
        ["4", "NIM", ""],
        ["5", "Tempat dan Tanggal Lahir", ""],
        ["6", "Alamat E-mail", ""],
        ["7", "Nomor Telepon/HP", ""],
    ]
    add_table_end(
        doc,
        headers=None,
        rows_data=id_rows,
        col_widths_cm=[1.0, 5.2, 7.8],
        col_aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        font_size=10.5,
        pad_v=32,
        repeat_header=False,
    )

    add_rich_paragraph_end(doc, [("B. Kegiatan Kemahasiswaan yang Sedang/Pernah Diikuti", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=6, space_after=2, keep_with_next=True)
    add_table_end(
        doc,
        headers=["No", "Jenis Kegiatan", "Status dalam Kegiatan", "Waktu dan Tempat"],
        rows_data=[["1", "", "", ""], ["2", "", "", ""], ["3", "", "", ""]],
        col_widths_cm=[1.0, 4.6, 4.0, 4.4],
        col_aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        font_size=10.5,
        pad_v=32,
        repeat_header=False,
    )

    add_rich_paragraph_end(doc, [("C. Penghargaan yang Pernah Diterima", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=6, space_after=2, keep_with_next=True)
    add_table_end(
        doc,
        headers=["No", "Jenis Penghargaan", "Pihak Pemberi Penghargaan", "Tahun"],
        rows_data=[["1", "", "", ""], ["2", "", "", ""]],
        col_widths_cm=[1.0, 5.5, 5.5, 2.0],
        col_aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        font_size=10.5,
        pad_v=32,
        repeat_header=False,
    )

    add_rich_paragraph_end(
        doc,
        [("Semua data yang saya isikan dan tercantum dalam biodata ini adalah benar dan dapat dipertanggungjawabkan secara hukum. Apabila di kemudian hari ternyata dijumpai ketidaksesuaian dengan kenyataan, saya sanggup menerima sanksi.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        size=10.5,
        line_spacing=1.1,
        space_before=6,
        space_after=3,
    )
    add_rich_paragraph_end(
        doc,
        [("Demikian biodata ini saya buat dengan sebenarnya untuk memenuhi salah satu persyaratan dalam pengajuan PKM-KC.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        size=10.5,
        line_spacing=1.1,
        space_before=0,
        space_after=6,
    )
    add_signature_block_end(doc, role_label=role_sig, id_label="NIM.", with_materai=False, compact=False)
    add_rich_paragraph_end(
        doc,
        [("Catatan: ", True, True), ("Setelah diisi dan diberi tanda tangan basah, satu halaman penuh yang ada tanda tangannya dipindai atau difoto yang rapi. Jika ada tanda tangan hasil pemotongan lokal, maka proposal tersebut TIDAK LOLOS tahap 1.", False, True)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        size=9.5,
        line_spacing=1.08,
        space_before=6,
        space_after=0,
    )


def add_dospem_biodata(doc):
    """Build 1 complete, single-page Dosen Pendamping Biodata sheet strictly matching Lampiran 3 PKM-KC Hal. 19 (NIP/NUPTK)."""
    add_rich_paragraph_end(
        doc,
        [("Biodata Dosen Pendamping", True, False)],
        align=WD_ALIGN_PARAGRAPH.LEFT,
        size=11.5,
        space_before=0,
        space_after=3,
        keep_with_next=True,
        page_break_before=True,
    )
    add_rich_paragraph_end(doc, [("A. Identitas Diri", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10.5, space_before=1, space_after=1, keep_with_next=True)
    id_rows = [
        ["1", "Nama Lengkap (dengan gelar)", "Arni Muarifah Amri, S.T., M.T."],
        ["2", "Jenis Kelamin", "Perempuan"],
        ["3", "Program Studi", "S1 Rekayasa Perangkat Lunak"],
        ["4", "NIP/NUPTK", ""],
        ["5", "Tempat dan Tanggal Lahir", ""],
        ["6", "Alamat E-mail", ""],
        ["7", "Nomor Telepon/HP", ""],
    ]
    add_table_end(
        doc,
        headers=None,
        rows_data=id_rows,
        col_widths_cm=[0.9, 5.3, 7.8],
        col_aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT],
        font_size=9.5,
        pad_v=20,
        repeat_header=False,
    )

    add_rich_paragraph_end(doc, [("B. Riwayat Pendidikan", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10.5, space_before=4, space_after=1, keep_with_next=True)
    add_table_end(
        doc,
        headers=["No", "Jenjang", "Bidang Ilmu", "Institusi", "Tahun Lulus"],
        rows_data=[
            ["1", "Sarjana (S-1)", "", "", ""],
            ["2", "Magister (S-2)", "", "", ""],
            ["3", "Doktor (S-3)", "", "", ""],
        ],
        col_widths_cm=[0.9, 2.8, 3.8, 4.3, 2.2],
        col_aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        font_size=9.5,
        pad_v=20,
        repeat_header=False,
    )

    add_rich_paragraph_end(doc, [("C. Rekam Jejak Tri Dharma PT — Pendidikan/Pengajaran", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10.5, space_before=4, space_after=1, keep_with_next=True)
    add_table_end(
        doc,
        headers=["No", "Nama Mata Kuliah", "Wajib/Pilihan", "SKS"],
        rows_data=[["1", "", "", ""], ["2", "", "", ""]],
        col_widths_cm=[0.9, 7.7, 3.4, 2.0],
        col_aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER],
        font_size=9.5,
        pad_v=20,
        repeat_header=False,
    )

    add_rich_paragraph_end(doc, [("Penelitian", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10.5, space_before=3, space_after=1, keep_with_next=True)
    add_table_end(
        doc,
        headers=["No", "Judul Penelitian", "Penyandang Dana", "Tahun"],
        rows_data=[["1", "", "", ""], ["2", "", "", ""]],
        col_widths_cm=[0.9, 7.5, 3.8, 1.8],
        col_aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        font_size=9.5,
        pad_v=20,
        repeat_header=False,
    )

    add_rich_paragraph_end(doc, [("Pengabdian Kepada Masyarakat", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=10.5, space_before=3, space_after=1, keep_with_next=True)
    add_table_end(
        doc,
        headers=["No", "Judul Pengabdian kepada Masyarakat", "Penyandang Dana", "Tahun"],
        rows_data=[["1", "", "", ""], ["2", "", "", ""]],
        col_widths_cm=[0.9, 7.5, 3.8, 1.8],
        col_aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER],
        font_size=9.5,
        pad_v=20,
        repeat_header=False,
    )

    add_rich_paragraph_end(
        doc,
        [("Semua data yang saya isikan dan tercantum dalam biodata ini adalah benar dan dapat dipertanggungjawabkan secara hukum. Apabila di kemudian hari ternyata dijumpai ketidaksesuaian dengan kenyataan, saya sanggup menerima sanksi. Demikian biodata ini saya buat dengan sebenarnya untuk memenuhi salah satu persyaratan dalam pengajuan PKM-KC.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        size=9.5,
        line_spacing=1.08,
        space_before=4,
        space_after=4,
    )
    add_signature_block_end(doc, role_label="Dosen Pendamping", id_label="NUPTK.", with_materai=False, compact=True)
    add_rich_paragraph_end(
        doc,
        [("Catatan: ", True, True), ("Setelah diisi dan diberi tanda tangan basah, satu halaman penuh yang ada tanda tangannya dipindai atau difoto yang rapi. Jika ada tanda tangan hasil pemotongan lokal, maka proposal tersebut TIDAK LOLOS tahap 1.", False, True)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        size=9.0,
        line_spacing=1.05,
        space_before=4,
        space_after=0,
    )


def build_docx(toc_pages: dict | None = None) -> None:
    pg = dict(DEFAULT_TOC_PAGES)
    if toc_pages:
        pg.update(toc_pages)

    create_flowchart_png(FLOWCHART_PNG)
    create_architecture_png(ARCH_PNG)

    doc = docx.Document(str(TEMPLATE_PATH))
    ps = doc.paragraphs
    t00 = doc.tables[0]  # Official Rekapitulasi RAB table (18x4)

    # Anchor paragraphs in Section 0 & Section 1 (Bab 1 - Daftar Pustaka)
    p_daftar_isi = ps[0]
    p_isi_empty1 = ps[1]
    p_isi_empty2 = ps[2]
    p_daftar_gambar = ps[3]
    p_gambar_empty = ps[4]
    p_daftar_tabel = ps[5]
    p_tabel_empty = ps[6]
    p_daftar_lampiran = ps[7]  # Preserves sectPr separating Section 0 (Roman) & Section 1 (Arabic)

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

    # Cleanly remove ALL template body children from p_lampiran_old onward (except final sectPr!)
    # This eliminates broken floating textboxes, duplicate notes, and legacy NIP/NIDN tables.
    body = doc.element.body
    children = list(body)
    start_rm = children.index(p_lampiran_old._element)
    for child in children[start_rm:]:
        if child.tag != qn("w:sectPr"):
            body.remove(child)

    # ------------------------------------------------------------------
    # SECTION 0: DAFTAR ISI, GAMBAR, TABEL, LAMPIRAN (Roman footer)
    # ------------------------------------------------------------------
    for sdt in list(body.findall(qn("w:sdt"))):
        body.remove(sdt)

    set_paragraph_rich(p_daftar_isi, [("DAFTAR ISI", True, False)], align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=0, space_after=6)
    remove_paragraph(p_isi_empty1)
    remove_paragraph(p_isi_empty2)

    toc_entries = [
        ("DAFTAR ISI", "i", True),
        ("DAFTAR GAMBAR", "ii", True),
        ("DAFTAR TABEL", "ii", True),
        ("DAFTAR LAMPIRAN", "ii", True),
        ("BAB 1. PENDAHULUAN", pg["bab1"], True),
        ("   1.1 Latar Belakang", pg["sub11"], False),
        ("   1.2 Rumusan Masalah", pg["sub12"], False),
        ("   1.3 Tujuan", pg["sub13"], False),
        ("   1.4 Manfaat", pg["sub14"], False),
        ("   1.5 Target Luaran", pg["sub15"], False),
        ("BAB 2. TINJAUAN PUSTAKA", pg["bab2"], True),
        ("   2.1 Degradasi Termal Minyak Goreng dan Konteks UMKM Surabaya", pg["sub21"], False),
        ("   2.2 Prinsip Fusi Multisensor 3-in-1 (Dielektrik, Optik, dan Suhu)", pg["sub22"], False),
        ("   2.3 Arsitektur Edge Machine Learning dan Aplikasi Pendamping UMKM", pg["sub23"], False),
        ("BAB 3. TAHAP PELAKSANAAN", pg["bab3"], True),
        ("   3.1 Pengumpulan Data Sekunder, Pemetaan Kebutuhan, dan Alur Program", pg["sub31"], False),
        ("   3.2 Arsitektur Sistem Terpadu: Hardware 3-in-1, Edge-ML, dan Aplikasi", pg["sub32"], False),
        ("   3.3 Protokol Kalibrasi Laboratorium Terakreditasi KAN (SNI 7709:2019)", pg["sub33"], False),
        ("   3.4 Pengujian Keandalan Sistem Terpadu dan Evaluasi Penerimaan UMKM", pg["sub34"], False),
        ("BAB 4. BIAYA DAN JADWAL KEGIATAN", pg["bab4"], True),
        ("   4.1 Anggaran Biaya", pg["sub41"], False),
        ("   4.2 Jadwal Kegiatan", pg["sub42"], False),
        ("DAFTAR PUSTAKA", pg["dapus"], True),
        ("LAMPIRAN", pg["lampiran"], True),
    ]
    for title_txt, p_num, is_b in toc_entries:
        add_toc_line_before(p_daftar_gambar, title_txt, p_num, bold=is_b, space_after=2)

    p_daftar_gambar.paragraph_format.page_break_before = True
    set_paragraph_rich(p_daftar_gambar, [("DAFTAR GAMBAR", True, False)], align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=0, space_after=4)
    remove_paragraph(p_gambar_empty)
    add_toc_line_before(p_daftar_tabel, "Gambar 1. Bagan Alir Empat Tahap Konstruksi dan Validasi Prototipe", pg["g1"], bold=False, space_after=2)
    add_toc_line_before(p_daftar_tabel, "Gambar 2. Diagram Blok Arsitektur Sistem Terpadu", pg["g2"], bold=False, space_after=2)
    add_toc_line_before(p_daftar_tabel, "Gambar L5.1 Wujud Luar Prototipe Tongkat Celup 3-in-1", pg["gl51"], bold=False, space_after=2)
    add_toc_line_before(p_daftar_tabel, "Gambar L5.2 Desain Cutaway Internal Gagang dan Ujung Sensor 3-in-1", pg["gl52"], bold=False, space_after=6)

    set_paragraph_rich(p_daftar_tabel, [("DAFTAR TABEL", True, False)], align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=4, space_after=4)
    remove_paragraph(p_tabel_empty)
    for t_label, t_pg in [
        ("Tabel 1. Perbandingan Spesifikasi Produk Eksisting dan Prototipe", pg["t1"]),
        ("Tabel 2. Indikator dan Ambang Batas Pengujian Keandalan Sistem Terpadu", pg["t2"]),
        ("Tabel 3. Rekapitulasi Rencana Anggaran Biaya", pg["t3"]),
        ("Tabel 4. Jadwal Kegiatan Pelaksanaan Program (4 Bulan)", pg["t4"]),
        ("Tabel L5.1 Pemetaan Pin ESP32 dan Antarmuka Perangkat Keras", pg["gl52"]),
    ]:
        add_toc_line_before(p_daftar_lampiran, t_label, t_pg, bold=False, space_after=2)

    add_rich_paragraph_before(
        p_daftar_lampiran,
        [("DAFTAR LAMPIRAN", True, False)],
        align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=8, space_after=4,
    )
    lamp_entries = [
        ("Lampiran 1. Biodata Ketua dan Anggota, serta Dosen Pendamping", pg["l1"]),
        ("Lampiran 2. Justifikasi Anggaran Kegiatan", pg["l2"]),
        ("Lampiran 3. Susunan Tim Pengusul dan Pembagian Tugas", pg["l3"]),
        ("Lampiran 4. Surat Pernyataan Ketua Tim Pengusul", pg["l4"]),
        ("Lampiran 5. Gambaran Teknologi yang akan Dikembangkan", pg["l5"]),
    ]
    for le, lpg in lamp_entries:
        add_toc_line_before(p_daftar_lampiran, le, lpg, bold=False, space_after=2)

    # Put final TOC item inside p_daftar_lampiran so sectPr remains intact!
    p_daftar_lampiran.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_daftar_lampiran.paragraph_format.line_spacing = 1.15
    p_daftar_lampiran.paragraph_format.space_before = Pt(0)
    p_daftar_lampiran.paragraph_format.space_after = Pt(0)
    p_daftar_lampiran.paragraph_format.tab_stops.add_tab_stop(Cm(14.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    for r in list(p_daftar_lampiran.runs):
        r._element.getparent().remove(r._element)
    r_last = p_daftar_lampiran.add_run(f"Lampiran 6. Hasil Uji Periksa Similaritas Proposal\t{pg['l6']}")
    format_run(r_last, bold=False, italic=False, size=12, color=RGBColor(0, 0, 0))

    # ------------------------------------------------------------------
    # BAB 1. PENDAHULUAN (Terstruktur rapi dengan Sub-bab 1.1 – 1.5)
    # ------------------------------------------------------------------
    set_paragraph_rich(p_bab1, [("BAB 1. PENDAHULUAN", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=4, keep_with_next=True)
    for p in p_bab1_inst:
        remove_paragraph(p)

    bab1_blocks = [
        ("heading", [("1.1 Latar Belakang", True, False)]),
        ("para", [
            ("Jajanan gorengan, penyetan, dan lauk penggorengan celup (", False, False),
            ("deep-frying", False, True),
            (") merupakan bagian tak terpisahkan dari pola konsumsi pangan harian masyarakat Indonesia. Data Survei Kesehatan Indonesia (SKI) 2023 menunjukkan bahwa 37,4% penduduk usia tiga tahun ke atas mengonsumsi makanan berlemak atau gorengan setiap hari, sedangkan 51,7% lainnya mengonsumsinya 1–6 kali per minggu (Kementerian Kesehatan Republik Indonesia, 2024). Tingginya konsumsi ini menyimpan ancaman kesehatan serius karena banyak pelaku usaha mikro, kecil, dan menengah (UMKM) kuliner masih memakai minyak goreng secara berulang demi menekan biaya operasional. Di Surabaya dan sekitarnya, uji laboratorium terhadap sampel minyak bekas lima pedagang penyetan di kawasan Rungkut membuktikan seluruh sampel melampaui batas mutu SNI ditinjau dari kadar air dan asam lemak bebas (Fanani dan Ningsih, 2018), sedangkan penelitian pada pedagang pecel lele di Sidoarjo mengonfirmasi kadar asam lemak bebas telah melampaui SNI 7709:2019 sejak penggorengan keempat dan keenam (Ayudia dan Ulfah, 2025). Secara toksikologis, pemanasan berulang di atas 180°C memicu hidrolisis, oksidasi, dan polimerisasi termal yang menghasilkan asam lemak bebas (", False, False),
            ("free fatty acids", False, True),
            (", FFA), peroksida, dan senyawa polar total (", False, False),
            ("total polar materials", False, True),
            (", TPM) pemicu stres oksidatif, gangguan kardiovaskular, hingga risiko karsinogenik (Ganesan, Sukalingam dan Xu, 2019).", False, False),
        ]),
        ("para", [
            ("Di lapangan, pelaku UMKM kuliner juga menghadapi dilema ekonomi dan pengelolaan limbah. Tanpa alat uji cepat yang terjangkau, pedagang menilai kelayakan minyak secara visual dari warna gelap, kekentalan, atau buih. Cara subjektif ini merugikan dari dua sisi: minyak baru yang dipakai menggoreng ayam berbumbu kecap atau rempah gelap kerap dibuang terlalu dini padahal secara kimiawi masih layak, sementara jelantah yang dijernihkan secara fisik tetap mengandung senyawa polar berbahaya. Kajian Traction Energy Asia mencatat potensi limbah jelantah rumah tangga dan usaha mikro nasional mencapai 1,2 juta kiloliter/tahun, dengan Kota Surabaya menempati peringkat ketiga terbesar di Jawa–Bali (hampir 14.000 kiloliter/tahun; rasio usaha mikro 0,32 liter/liter minyak) (Sudaryadi ", False, False),
            ("et al.", False, True),
            (", 2022). Meski Surabaya sudah memiliki kanal penyaluran bernilai ekonomi seperti Bank Sampah Induk Surabaya (BSIS) (Santoso, Sugiarti dan Arisandi, 2022; Amadea, Syifa dan Kusumaningrum, 2024), UMKM belum memiliki penanda objektif untuk memutuskan kapan minyak wajib diganti dan disalurkan ke jalur ekonomi sirkular.", False, False),
        ]),
        ("para", [
            ("Alat ukur standar industri sebenarnya telah tersedia di pasar, yaitu ", False, False),
            ("testo 270", True, True),
            (" buatan ", False, False),
            ("Testo SE & Co. KGaA", True, False),
            (" (rentang 0,0%–40,0% TPM, akurasi ±2,0% TPM berbasis sensor dielektrik) (Testo SE & Co. KGaA, 2024), tetapi harganya Rp16.000.000–Rp19.000.000/unit dan bekerja mandiri (", False, False),
            ("stand-alone", False, True),
            (") tanpa aplikasi riwayat maupun panduan penyaluran jelantah. Di sisi lain, prototipe ekonomis terdahulu umumnya hanya memakai sensor warna atau optik tunggal seperti RGB TCS3200 (Dendi, Sugiarto dan Wiharso, 2024) yang rawan tertipu warna bumbu gelap dan kontaminasi air. Menjawab celah tersebut, program PKM-KC ini mengembangkan prototipe alat uji kelayakan minyak goreng celup 3-in-1 ekonomis (±Rp410.000/unit) berbasis fusi multisensor (dielektrik koaksial, optik transmisi, dan suhu) yang diproses luring oleh ", False, False),
            ("Edge Machine Learning", False, True),
            (" pada ESP32 dan terintegrasi Aplikasi Pendamping UMKM via BLE/Wi-Fi. Karya ini mendukung ", False, False),
            ("10 Tema Prioritas PKM 2026", True, False),
            (", khususnya ", False, False),
            ("Tema 2 (Kesehatan dan Gizi Masyarakat)", True, False),
            (" sekaligus ", False, False),
            ("Tema 9 (Pemerataan Ekonomi, Penguatan UMKM, dan Pembangunan IKN)", True, False),
            (", serta diposisikan sebagai perangkat skrining cepat lapangan (", False, False),
            ("rapid screening", False, True),
            ("), bukan pengganti uji sertifikasi resmi laboratorium pangan.", False, False),
        ]),
        ("heading", [("1.2 Rumusan Masalah", True, False)]),
        ("list", [("1. ", True, False), ("Bagaimana merancang ujung sensor celup 3-in-1 tahan panas yang memadukan kanal dielektrik koaksial, optik transmisi, dan suhu secara ekonomis agar tahan terhadap bias minyak berbumbu gelap maupun kontaminasi air?", False, False)]),
        ("list", [("2. ", True, False), ("Bagaimana membangun pipeline ", False, False), ("Edge Machine Learning", False, True), (" luring pada mikrokontroler ESP32 terkalibrasi laboratorium terakreditasi KAN (SNI 7709:2019) beserta integrasi komunikasi BLE/Wi-Fi ke Aplikasi Pendamping UMKM?", False, False)]),
        ("list", [("3. ", True, False), ("Bagaimana memvalidasi keandalan teknis sistem serta mengevaluasi kemudahan penerimaan prototipe secara langsung pada pelaku UMKM kuliner di Surabaya?", False, False)]),
        ("heading", [("1.3 Tujuan", True, False)]),
        ("list", [("1. ", True, False), ("Mewujudkan prototipe tongkat celup 3-in-1 tahan panas (25°C–80°C) tanpa komponen PCB tercelup yang mampu membedakan empat kondisi minyak: layak pakai (termasuk bumbu gelap sehat), waspada, jelantah, dan anomali air.", False, False)]),
        ("list", [("2. ", True, False), ("Menghasilkan firmware ", False, False), ("Edge Machine Learning", False, True), (" luring (<10 detik) terkalibrasi Lab KAN yang terintegrasi dengan Aplikasi Pendamping UMKM untuk pencatatan riwayat uji, edukasi ambang batas, dan rekomendasi penyaluran jelantah ke BSIS/pengepul.", False, False)]),
        ("list", [("3. ", True, False), ("Menuntaskan tahapan konstruksi hingga uji coba fungsional terbatas pada 5–10 pelaku UMKM kuliner di Surabaya guna mengukur kinerja teknis dan penerimaan pengguna (UEQ-S).", False, False)]),
        ("heading", [("1.4 Manfaat", True, False)]),
        ("list", [("1. ", True, False), ("Bagi Pelaku UMKM Kuliner: ", True, False), ("Mencegah kerugian akibat pembuangan dini minyak berbumbu gelap yang masih layak, menjaga cita rasa gorengan, serta mempermudah penyaluran minyak rusak ke BSIS/pengepul bernilai ekonomi.", False, False)]),
        ("list", [("2. ", True, False), ("Bagi Masyarakat Konsumen: ", True, False), ("Mengurangi risiko paparan pangan yang digoreng memakai minyak jelantah terdegradasi tinggi.", False, False)]),
        ("list", [("3. ", True, False), ("Bagi Pengembangan IPTEK: ", True, False), ("Menyediakan model referensi rekayasa fusi multisensor ekonomis dan ", False, False), ("Edge Machine Learning", False, True), (" di bidang keamanan pangan.", False, False)]),
        ("heading", [("1.5 Target Luaran", True, False)]),
        ("para", [
            ("Luaran wajib PKM-KC yang ditargetkan meliputi: (1) Laporan Kemajuan; (2) Laporan Akhir; (3) Prototipe fungsional siap uji coba beserta video prototipe; dan (4) Akun media sosial edukasi publik aktif beriklan (", False, False),
            ("ads", False, True),
            ("). Selain itu, karya ini memiliki potensi luaran tambahan berupa artikel ilmiah serta Hak Kekayaan Intelektual (Hak Cipta kode sumber tertanam, model ", False, False),
            ("Edge-ML", False, True),
            (", dan aplikasi pendamping UMKM, serta potensi Paten Sederhana desain ujung sensor 3-in-1).", False, False),
        ]),
    ]
    for kind, segs in bab1_blocks:
        if kind == "heading":
            add_rich_paragraph_before(p_bab2, segs, align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=4, space_after=2, keep_with_next=True)
        elif kind == "list":
            add_rich_paragraph_before(p_bab2, segs, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=2, left_indent=0.55, first_line_indent=-0.55)
        else:
            add_rich_paragraph_before(p_bab2, segs, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=3)

    # ------------------------------------------------------------------
    # BAB 2. TINJAUAN PUSTAKA
    # ------------------------------------------------------------------
    set_paragraph_rich(p_bab2, [("BAB 2. TINJAUAN PUSTAKA", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4, keep_with_next=True)
    for p in p_bab2_inst:
        remove_paragraph(p)

    bab2_blocks = [
        ("heading", [("2.1 Degradasi Termal Minyak Goreng, Standar SNI 7709:2019, dan Konteks UMKM Surabaya", True, False)]),
        ("para", [
            ("Selama penggorengan celup berulang pada suhu tinggi bersama bahan pangan yang mengandung air dan oksigen, trigliserida minyak nabati mengalami tiga reaksi kerusakan simultan: hidrolisis, oksidasi termal, dan polimerisasi (Ganesan, Sukalingam dan Xu, 2019). Hidrolisis memecah ikatan ester trigliserida menjadi asam lemak bebas (FFA), sedangkan oksidasi dan polimerisasi menghasilkan hidroperoksida, aldehida, keton, serta polimer trigliserida yang jauh lebih polar daripada minyak segar (Šegatin, Žontar dan Ulrih, 2020). Akumulasi seluruh fraksi non-trigliserida tersebut secara internasional diukur sebagai ", False, False),
            ("Total Polar Materials", False, True),
            (" (TPM) dengan ambang penolakan keamanan pangan pada kisaran 24%–25% (Šegatin, Žontar dan Ulrih, 2020).", False, False),
        ]),
        ("para", [
            ("Di Indonesia, baku mutu kimia minyak goreng sawit ditetapkan dalam SNI 7709:2019 dengan syarat kadar FFA (sebagai asam palmitat) maksimum 0,3%, bilangan peroksida maksimum 10 mek O\u2082/kg, serta kadar air dan bahan menguap maksimum 0,1% (Badan Standardisasi Nasional, 2019). Pengujian lapangan di Rungkut Surabaya (Fanani dan Ningsih, 2018) dan Buduran Sidoarjo (Ayudia dan Ulfah, 2025) membuktikan praktik penggorengan berulang pada UMKM penyetan dan pecel lele menyebabkan kadar FFA serta air cepat melampaui SNI 7709:2019. Di sisi lain, potensi jelantah UMKM Surabaya yang mendekati 14.000 kiloliter per tahun (Sudaryadi ", False, False),
            ("et al.", False, True),
            (", 2022) dapat diserap menjadi nilai ekonomi sirkular melalui Bank Sampah Induk Surabaya (BSIS) dan pengepul biodiesel apabila pelaku usaha dibekali batas kelayakan yang objektif (Santoso, Sugiarti dan Arisandi, 2022; Amadea, Syifa dan Kusumaningrum, 2024).", False, False),
        ]),
        ("heading", [("2.2 Prinsip Fusi Multisensor 3-in-1 (Dielektrik, Optik, dan Suhu)", True, False)]),
        ("para", [
            ("Secara fisis, minyak goreng baru bersifat non-polar dengan konstanta dielektrik relatif (ε\u1d63) sekitar 2,8–3,2 (Šegatin, Žontar dan Ulrih, 2020; Usman, Rahman dan Papilaya, 2023), lalu melonjak hingga 3,5–4,67 pada kondisi jelantah akibat kenaikan momen dipol senyawa polar (Usman, Rahman dan Papilaya, 2023). Khaled, Aziz dan Rokhani (2015) serta Liu ", False, False),
            ("et al.", False, True),
            (" (2019) membuktikan sensor kapasitif portabel mampu memprediksi nilai %TPM dengan koefisien determinasi kuat (R² ≈ 0,83–0,95) terhadap ", False, False),
            ("testo 270", False, True),
            (". Untuk menekan biaya tanpa chip konverter impor, perubahan kapasitansi celah elektroda koaksial diubah menjadi frekuensi gelombang kotak memakai rangkaian multivibrator astabil IC 555/TLC555 (Misto, Muhtarom dan Supriyadi, 2019) lalu dicacah presisi oleh periferal ", False, False),
            ("Pulse Counter", False, True),
            (" (PCNT) pada ESP32.", False, False),
        ]),
        ("para", [
            ("Meski demikian, sensor tunggal memiliki titik buta kritis di lapangan UMKM. Sensor dielektrik tunggal sangat sensitif terhadap suhu minyak dan akan melonjak drastis apabila minyak terkontaminasi tetesan air karena air memiliki konstanta dielektrik sangat tinggi (ε\u1d63 ≈ 80). Sebaliknya, sensor optik atau warna tunggal seperti TCS3200 (Dendi, Sugiarto dan Wiharso, 2024) yang bekerja berdasarkan serapan cahaya (hukum Beer–Lambert) gagal membedakan minyak baru berbumbu gelap (keruh, polaritas rendah) dari jelantah yang dijernihkan secara fisik (bening, polaritas tetap berbahaya). Oleh karena itu, fusi serentak tiga kanal—dielektrik koaksial, transmitansi optik LED–fotodioda, dan suhu DS18B20—menjadi fondasi fisis agar kelemahan tiap sensor saling dikoreksi.", False, False),
        ]),
        ("heading", [("2.3 Arsitektur Edge Machine Learning dan Aplikasi Pendamping UMKM", True, False)]),
        ("para", [
            ("Pemetaan hubungan non-linear antara sinyal kelistrikan, suhu, dan tingkat degradasi berbagai jenis minyak tidak memadai jika hanya memakai ambang batas statis. Patil ", False, False),
            ("et al.", False, True),
            (" (2023) membuktikan algoritma ", False, False),
            ("supervised machine learning", False, True),
            (" pada sinyal elektrokimia mampu memprediksi kadar TPC/TPM secara presisi (R² = 0,93–0,97) melintasi enam jenis minyak dan 52 titik waktu penggorengan. Pada karya ini, pendekatan tersebut diadaptasi menjadi ", False, False),
            ("Edge Machine Learning", False, True),
            (" yang dieksekusi 100% luring di dalam ESP32 tanpa bergantung pada sinyal internet di lapak pedagang. Rekayasa fitur koreksi silang memadukan frekuensi dielektrik terkompensasi suhu (Δf_comp) dan atenuasi optik (A_opt) untuk mengumpani model ganda C++ statis: regresi polinomial (estimasi %TPM terkorelasi SNI 7709:2019) dan klasifikasi ", False, False),
            ("Decision Tree", False, True),
            (" 4 kelas (Layak, Waspada, Jelantah, Anomali Air). Hasil uji tersimpan secara ", False, False),
            ("local-first", False, True),
            (" lalu disinkronkan via BLE/Wi-Fi ke Aplikasi Pendamping UMKM (riwayat harian, ambang batas non-teknis, edukasi, dan rekomendasi penyaluran BSIS). Evaluasi penerimaan pengguna mengacu pada instrumen standar ", False, False),
            ("Short User Experience Questionnaire", False, True),
            (" (UEQ-S) delapan butir yang mengukur kualitas pragmatis dan hedonis secara ringkas (Schrepp, Hinderks dan Thomaschewski, 2017). Posisi kebaruan karya dibandingkan solusi eksisting disajikan pada Tabel 1.", False, False),
        ]),
    ]
    for kind, segs in bab2_blocks:
        if kind == "heading":
            add_rich_paragraph_before(p_bab3, segs, align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=4, space_after=2, keep_with_next=True)
        else:
            add_rich_paragraph_before(p_bab3, segs, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=3)

    add_rich_paragraph_before(
        p_bab3,
        [("Tabel 1. ", True, False), ("Perbandingan Spesifikasi Produk Eksisting dan Prototipe yang Dikembangkan", False, False)],
        align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=3, space_after=2, keep_with_next=True,
    )
    t1_headers = ["Aspek Pembanding", "testo 270 (Testo SE & Co. KGaA, 2024)", "Sensor Warna TCS3200 (Dendi et al., 2024)", "Prototipe PKM-KC yang Dikembangkan"]
    t1_rows = [
        ["Prinsip Sensor", "Kapasitif dielektrik + suhu PTC", "Sensor warna RGB optik tunggal", [("Fusi 3-in-1", True, False), (" (Dielektrik Koaksial + Optik + DS18B20)", False, False)]],
        ["Kecerdasan Sistem", "Kurva kalibrasi internal pabrikan", "Fuzzy logic berbasis RGB tunggal", [("Edge Machine Learning C++ luring", True, False), (" (ESP32) koreksi silang 3 sensor", False, False)]],
        ["Tahan Bumbu & Air", "Baik thd bumbu; peringatan suhu/air", "Rendah (bias warna bumbu, tanpa deteksi air)", [("Tinggi", True, False), (" (pisah bumbu gelap sehat vs jelantah vs air)", False, False)]],
        ["Keluaran Analitis", "%TPM + alarm 3 warna", "Kategori kejernihan/warna", [("Estimasi %TPM, korelasi SNI, & 4 kelas status", True, False)]],
        ["Aplikasi & Sirkular", "Stand-alone (tanpa app & log)", "Stand-alone (LCD lokal, tanpa app)", [("BLE/Wi-Fi ke App UMKM:", True, False), (" log uji, edukasi, & rekomendasi setor BSIS", False, False)]],
        ["Estimasi Biaya", "Rp16.000.000 – Rp19.000.000", "Ekonomis (belum tongkat celup)", [("±Rp410.000/unit", True, False), (" (tongkat celup SS316–PTFE–epoksi)", False, False)]],
    ]
    insert_table_before(doc, p_bab3, t1_headers, t1_rows, [2.6, 3.5, 3.5, 4.4], font_size=9.0, pad_v=30)

    # ------------------------------------------------------------------
    # BAB 3. TAHAP PELAKSANAAN
    # ------------------------------------------------------------------
    set_paragraph_rich(p_bab3, [("BAB 3. TAHAP PELAKSANAAN", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4, keep_with_next=True)
    for p in p_bab3_inst:
        remove_paragraph(p)

    add_rich_paragraph_before(p_bab4, [("3.1 Pengumpulan Data Sekunder, Pemetaan Kebutuhan, dan Alur Program", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=2, space_after=2, keep_with_next=True)
    add_rich_paragraph_before(
        p_bab4,
        [
            ("Pelaksanaan diawali dengan ", False, False),
            ("pengumpulan data sekunder", True, False),
            (" meliputi regulasi SNI 7709:2019, batas penolakan TPM 24%–25%, ", False, False),
            ("datasheet", False, True),
            (" komponen (testo 270, ESP32, TLC555, DS18B20), literatur kalibrasi dielektrik dan ", False, False),
            ("machine learning", False, True),
            (" pangan, serta pemetaan kebutuhan praktis pelaku UMKM gorengan/penyetan dan direktori titik setor minyak jelantah Surabaya (Bank Sampah Induk Surabaya/BSIS dan pengepul biodiesel). Seluruh kegiatan berlangsung selama empat bulan secara luring di laboratorium Telkom University Surabaya dan mitra uji eksternal sesuai Gambar 1.", False, False),
        ],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=3,
    )
    p_img1 = p_bab4.insert_paragraph_before()
    p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img1.paragraph_format.space_before = Pt(2)
    p_img1.paragraph_format.space_after = Pt(1)
    p_img1.paragraph_format.keep_with_next = True
    p_img1.add_run().add_picture(str(FLOWCHART_PNG), width=Cm(13.8))
    add_rich_paragraph_before(
        p_bab4,
        [("Gambar 1. ", True, False), ("Bagan Alir Empat Tahap Konstruksi dan Validasi Prototipe PKM-KC", False, False)],
        align=WD_ALIGN_PARAGRAPH.CENTER, size=10.5, space_before=0, space_after=4,
    )

    add_rich_paragraph_before(p_bab4, [("3.2 Arsitektur Sistem Terpadu: Hardware 3-in-1, Edge-ML, dan Aplikasi UMKM", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=3, space_after=2, keep_with_next=True)
    add_rich_paragraph_before(
        p_bab4,
        [("Selaras dengan kompetensi S1 Rekayasa Perangkat Lunak tim, prototipe dirancang dalam arsitektur berlapis (", False, False), ("end-to-end", False, True), (") mulai dari akuisisi sensor celup, pemrosesan cerdas di perangkat tepi (", False, False), ("edge", False, True), ("), komunikasi nirkabel BLE/Wi-Fi, hingga aplikasi pendamping UMKM pada Gambar 2.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=3,
    )
    p_img2 = p_bab4.insert_paragraph_before()
    p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img2.paragraph_format.space_before = Pt(2)
    p_img2.paragraph_format.space_after = Pt(1)
    p_img2.paragraph_format.keep_with_next = True
    p_img2.add_run().add_picture(str(ARCH_PNG), width=Cm(13.9))
    add_rich_paragraph_before(
        p_bab4,
        [("Gambar 2. ", True, False), ("Diagram Blok Arsitektur Sistem Terpadu (Hardware 3-in-1, Pipeline Edge-ML, dan Aplikasi UMKM)", False, False)],
        align=WD_ALIGN_PARAGRAPH.CENTER, size=10.5, space_before=0, space_after=4,
    )

    bab3_detail = [
        ("para", [
            ("1. Modul Ujung Sensor Celup 3-in-1 dan Gagang Akuisisi: ", True, False),
            ("Ujung celup berbentuk tongkat probe (suhu kerja 25°C–80°C) tanpa komponen PCB menyentuh minyak. Elemen dielektrik berupa pipa luar ", False, False),
            ("stainless steel", False, True),
            (" 316 (Ø12 mm, enam lubang sirkulasi) dan as inti (Ø6 mm) berpenyekat dua cincin PTFE (tahan 260°C) yang dihubungkan kabel koaksial RG174 ke osilator IC TLC555 (GPIO 4 PCNT). Celah optik 5 mm di bawahnya memuat LED–fotodioda 5 mm bersegel resin epoksi tahan panas (>120°C; GPIO 25 & ADC1 GPIO 34), sementara probe suhu DS18B20 (GPIO 5) terpasang sejajar di sisi luar. Seluruh elektronika (ESP32 DevKit V1, OLED 0,96\", 3 LED, ", False, False),
            ("buzzer", False, True),
            (", baterai 18650 + USB-C TP4056) dikemas dalam gagang cetak 3D PETG (rincian visualisasi 3D dan pemetaan pin ESP32 pada Lampiran 5).", False, False),
        ]),
        ("para", [
            ("2. Pipeline Edge Machine Learning dan Firmware ESP32: ", True, False),
            ("Kecerdasan analitis berjalan 100% luring di ESP32 melalui lima tahap: (i) akuisisi 20 sampel serentak dengan penapisan ", False, False),
            ("trimmed moving average", False, True),
            ("; (ii) ", False, False),
            ("thermal guard", False, True),
            (" otomatis yang menolak pengukuran jika suhu di luar rentang kalibrasi 25°C–80°C; (iii) ekstraksi empat fitur terstandardisasi meliputi frekuensi dielektrik terkompensasi suhu (Δf_comp), atenuasi optik ternormalisasi (A_opt), suhu minyak (T_oil), serta fitur koreksi silang R_cross = Δf_comp / (A_opt + ε) untuk memisahkan minyak bumbu gelap sehat (A_opt tinggi, Δf_comp rendah) dari jelantah maupun minyak dijernihkan; (iv) inferensi dual-model Python (", False, False),
            ("scikit-learn", False, True),
            (") yang ditranspilasi ke kode C++ statis (", False, False),
            ("zero dynamic allocation", False, True),
            ("), yakni Regresi Polinomial (estimasi %TPM) dan ", False, False),
            ("Decision Tree", False, True),
            (" 4 kelas (Layak, Waspada, Jelantah, Anomali Air) dalam waktu <10 detik; serta (v) penyimpanan ", False, False),
            ("ring buffer", False, True),
            (" 200 log terakhir pada memori NVS/SPIFFS lokal.", False, False),
        ]),
        ("para", [
            ("3. Komunikasi BLE/Wi-Fi dan Aplikasi Pendamping UMKM: ", True, False),
            ("Data disinkronkan melalui ", False, False),
            ("Bluetooth Low Energy", False, True),
            (" (BLE GATT) dengan muatan JSON ringkas ({id, tpm, cls, temp, opt}) serta ", False, False),
            ("fallback", False, True),
            (" Wi-Fi SoftAP/HTTP lokal menuju Aplikasi Pendamping UMKM berbasis ", False, False),
            ("Progressive Web App", False, True),
            (" (PWA)/seluler ringan berprinsip ", False, False),
            ("offline-first", False, True),
            (". Aplikasi menyediakan empat fitur inti: (a) dasbor status dan ambang batas SNI/TPM dalam bahasa non-teknis; (b) riwayat uji dan grafik tren degradasi harian per wajan untuk mencegah rugi salah buang minyak bumbu; (c) modul edukasi penyaringan serta suhu aman; dan (d) fitur ", False, False),
            ("rekomendasi penyaluran minyak rusak", True, False),
            (" yang aktif otomatis saat status Jelantah, memuat panduan penampungan wadah tertutup serta direktori lokasi/kontak titik setor BSIS dan pengepul biodiesel Surabaya guna mendorong ekonomi sirkular.", False, False),
        ]),
        ("heading", [("3.3 Protokol Kalibrasi Laboratorium Terakreditasi KAN (SNI 7709:2019)", True, False)]),
        ("para", [
            ("Di Indonesia, laboratorium pangan terakreditasi KAN (SNI ISO/IEC 17025) seperti ", False, False),
            ("BSPJI Surabaya (Kemenperin)", True, False),
            (" dan PT Sucofindo Cabang Surabaya menyediakan layanan uji standar SNI 7709:2019 (kadar FFA, bilangan peroksida, dan kadar air/bahan menguap) dalam pagu biaya sewa lab PKM (maks. Rp1.000.000), sedangkan uji kromatografi kolom TPM murni (ISO 8420) jauh melampaui pagu tersebut. Karena FFA dan peroksida meningkat berkorelasi dengan akumulasi gugus polar (%TPM) pada sensor dielektrik sementara kadar air (ε\u1d63 ≈ 80) merupakan pengganggu utama sinyal dielektrik, pengujian lab KAN dijadikan ", False, False),
            ("ground truth", False, True),
            (" kimia resmi kalibrasi model ", False, False),
            ("Edge-ML", False, True),
            (". Lima sampel kunci diuji resmi: S1 baru (0× goreng), S2 pakai ringan (2×), S3 zona transisi (4–5×), S4 minyak berbumbu gelap (2×) sebagai ", False, False),
            ("edge case", False, True),
            (", dan S5 jelantah (>8×). Sampel tersertifikasi S1 dan S5 kemudian dicampur proporsional (100:0 s.d. 0:100), diukur lima kali pada lima suhu (35°C–75°C), dan dilengkapi kontrol air 1%–3% hingga menghasilkan >150 titik data valid.", False, False),
        ]),
        ("heading", [("3.4 Pengujian Keandalan Sistem Terpadu dan Evaluasi Penerimaan UMKM", True, False)]),
        ("para", [
            ("Pengujian mencakup validasi teknis perangkat keras, akurasi ", False, False),
            ("Edge-ML", False, True),
            (", keandalan sinkronisasi BLE/aplikasi, serta uji coba fungsional terbatas pada 5–10 pelaku UMKM gorengan dan penyetan di Surabaya memakai instrumen ", False, False),
            ("task completion", False, True),
            (" dan UEQ-S (Schrepp, Hinderks dan Thomaschewski, 2017) sesuai metrik terukur pada Tabel 2.", False, False),
        ]),
    ]
    for kind, segs in bab3_detail:
        if kind == "heading":
            add_rich_paragraph_before(p_bab4, segs, align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=4, space_after=2, keep_with_next=True)
        else:
            add_rich_paragraph_before(p_bab4, segs, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=3)

    add_rich_paragraph_before(
        p_bab4,
        [("Tabel 2. ", True, False), ("Indikator dan Ambang Batas Pengujian Keandalan Sistem Terpadu", False, False)],
        align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=3, space_after=2, keep_with_next=True,
    )
    t2_headers = ["Kategori Pengujian", "Parameter Ukur", "Ambang Batas Target", "Metode Pengujian"]
    t2_rows = [
        ["Akurasi Regresi Edge-ML", "Koefisien determinasi (R²) & MAE", "R² ≥ 0,85; MAE ≤ 2,0%", "Validasi silang 5-fold data terkalibrasi Lab KAN"],
        ["Klasifikasi 4 Kelas", "Akurasi (Layak, Waspada, Jelantah, Air)", "Akurasi ≥ 85%; bias bumbu < 10%", "Uji buta 30 sampel acak termasuk bumbu gelap & air"],
        ["Kinerja & Stabilitas", "Waktu respons & RSD", "< 10 detik; RSD < 3%", "10 pengukuran berulang pada suhu stabil 55°C"],
        ["Ketahanan Ujung Celup", "Kedap cairan & bebas hubung singkat", "Resistansi antar-elektroda OL", "Uji celup minyak hangat 75°C selama 15 menit"],
        ["Sinkronisasi BLE & App", "Keberhasilan kirim log & latensi", "≥ 95% sukses; latensi < 3 detik", "50 siklus kirim BLE GATT & fallback Wi-Fi lokal"],
        ["Penerimaan UMKM", "Task completion & skor UEQ-S", "≥ 90% sukses; UEQ-S Good", "Uji coba terbatas 5–10 pelaku UMKM Surabaya"],
    ]
    insert_table_before(doc, p_bab4, t2_headers, t2_rows, [3.2, 3.6, 3.4, 3.8], font_size=9.0, pad_v=30)

    # ------------------------------------------------------------------
    # BAB 4. BIAYA DAN JADWAL KEGIATAN
    # ------------------------------------------------------------------
    # Allow BAB 4 to flow naturally (keep Tabel 3 intact via keep_with_next on caption + compact rows)
    p_bab4.paragraph_format.page_break_before = False
    set_paragraph_rich(p_bab4, [("BAB 4. BIAYA DAN JADWAL KEGIATAN", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4, keep_with_next=True)
    set_paragraph_rich(p_41, [("4.1 Anggaran Biaya", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=2, space_after=2, keep_with_next=True)
    for p in p_bab4_inst:
        remove_paragraph(p)

    add_rich_paragraph_before(
        p_tabel2_caption,
        [("Sumber dana terdiri atas dana usulan Belmawa sebesar Rp7.500.000,00 dan dana pendamping Perguruan Tinggi sebesar Rp1.000.000,00 (total Rp8.500.000,00), dengan proporsi operasional 92,35% (≥80%), administrasi 7,65% (≤20%), seluruh harga satuan <Rp500.000/item, serta bebas item terlarang (nol honorarium, konsumsi, dan kuota pribadi tim) sebagaimana Tabel 3.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=3,
    )
    set_paragraph_rich(p_tabel2_caption, [("Tabel 3. ", True, False), ("Rekapitulasi Rencana Anggaran Biaya", False, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=2, space_after=2, keep_with_next=True)

    # Populate T00 (official 18x4 table) & fix template typo ("adsense" -> "ads (iklan berbayar)")
    set_table_borders(t00)
    set_repeat_table_header(t00.rows[0])
    t00_amounts = {
        1: "4.450.000", 2: "500.000", 3: "0",
        4: "1.000.000", 5: "250.000", 6: "0",
        7: "800.000", 8: "250.000", 9: "0",
        10: "1.250.000", 11: "0", 12: "0",
        13: "8.500.000",
        14: "7.500.000", 15: "1.000.000", 16: "0", 17: "8.500.000",
    }
    # Clean item 4 wording (remove any extra paragraphs inside merged cell!) to match PKM-KC-2026_fix.pdf Hal. 11
    c_item4 = t00.rows[10].cells[1]
    for extra_p in list(c_item4.paragraphs[1:]):
        remove_paragraph(extra_p)
    set_cell_rich(
        c_item4,
        [("Lain-lain (jasa bengkel bubut SS316/PTFE, jasa cetak 3D PETG & PCB lokal, dan biaya ads (iklan berbayar) media sosial) maksimum 15% dari jumlah dana yang diusulkan", False, False)],
        size=9.2, align=WD_ALIGN_PARAGRAPH.LEFT, pad_v=30,
    )
    for ri, row in enumerate(t00.rows):
        set_row_cant_split(row)
        for ci, cell in enumerate(row.cells):
            set_cell_margins(cell, top=30, bottom=30, left=65, right=65)
            for p in cell.paragraphs:
                p.paragraph_format.line_spacing = 1.05
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                for r in p.runs:
                    format_run(r, bold=(ri in (0, 13, 17)), size=9.2)
        if ri in t00_amounts:
            set_cell_rich(row.cells[3], [(t00_amounts[ri], ri in (13, 17), False)], size=9.2, align=WD_ALIGN_PARAGRAPH.RIGHT, pad_v=30)
        if ri == 0:
            for ci in range(4):
                set_cell_shading(row.cells[ci], "D9E2F3")

    set_paragraph_rich(
        p_after_t00,
        [("Proporsi pos: Bahan 58,24% (maks. 60%), Sewa & Jasa 14,71% (maks. 15%; Uji Lab KAN Rp1.000.000), Transportasi 12,35% (maks. 30%), dan Lain-lain 14,71% (maks. 15%; termasuk ", False, False), ("ads", False, True), (" medsos Rp450.000; tanpa pos kuota/konsumsi tim).", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=10.5, space_before=2, space_after=4,
    )

    set_paragraph_rich(p_42, [("4.2 Jadwal Kegiatan", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=4, space_after=2, keep_with_next=True)
    remove_paragraph(p_42_inst)
    add_rich_paragraph_before(
        p_dapus,
        [("Pelaksanaan kegiatan PKM-KC dijadwalkan selama 4 (empat) bulan sesuai format ", False, False), ("bar chart", False, True), (" pada Tabel 4.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=2, keep_with_next=True,
    )
    add_rich_paragraph_before(
        p_dapus,
        [("Tabel 4. ", True, False), ("Jadwal Kegiatan Pelaksanaan Program (4 Bulan)", False, False)],
        align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=2, space_after=2, keep_with_next=True,
    )

    t4_headers = ["No", "Jenis Kegiatan", "Bln 1", "Bln 2", "Bln 3", "Bln 4", "Penanggung\nJawab"]
    t4_rows_meta = [
        ("1", "Pengumpulan data sekunder, observasi UMKM, desain sistem, & pengadaan bahan", [True, False, False, False], "[Anggota 2]"),
        ("2", "Pemesinan ujung 3-in-1 SS316–PTFE, epoxy potting, & cetak 3D casing PETG", [True, True, False, False], "[Anggota 2]"),
        ("3", "Perakitan TLC555/PCB lokal, firmware ESP32, & protokol BLE GATT/Wi-Fi", [False, True, False, False], "[Anggota 1]"),
        ("4", "Pengambilan sampel minyak UMKM Surabaya & uji resmi Lab KAN (SNI 7709:2019)", [False, True, True, False], "[Ketua]"),
        ("5", "Pelatihan model Edge-ML Python, transpilasi C++ ke ESP32, & uji keandalan", [False, False, True, False], "[Ketua]"),
        ("6", "Pengembangan Aplikasi Pendamping UMKM (PWA/Mobile) & uji coba UEQ-S UMKM", [False, False, True, True], "[Anggota 3]"),
        ("7", "Publikasi medsos ber-ads, video prototipe, & penyusunan laporan akhir", [True, True, True, True], "[Anggota 3 / Tim]"),
    ]
    tbl4 = doc.add_table(rows=len(t4_rows_meta) + 1, cols=7)
    tbl4.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl4.autofit = False
    set_table_borders(tbl4)
    p_dapus._p.addprevious(tbl4._tbl)
    t4_widths = [0.7, 6.6, 0.85, 0.85, 0.85, 0.85, 3.3]
    # Enable Repeat Header Rows on Tabel 4!
    set_repeat_table_header(tbl4.rows[0])
    set_row_cant_split(tbl4.rows[0])
    for ci, h in enumerate(t4_headers):
        cell = tbl4.rows[0].cells[ci]
        set_cell_width_cm(cell, t4_widths[ci])
        set_cell_rich(cell, [(h, True, False)], size=9.2, align=WD_ALIGN_PARAGRAPH.CENTER, shading="D9E2F3", pad_v=30)
    for ri, (no, keg, months, pj) in enumerate(t4_rows_meta):
        set_row_cant_split(tbl4.rows[ri + 1])
        vals = [no, keg, "", "", "", "", pj]
        for ci, val in enumerate(vals):
            cell = tbl4.rows[ri + 1].cells[ci]
            set_cell_width_cm(cell, t4_widths[ci])
            al = WD_ALIGN_PARAGRAPH.CENTER if ci in (0, 2, 3, 4, 5) else WD_ALIGN_PARAGRAPH.LEFT
            sh = "2E74B5" if (2 <= ci <= 5 and months[ci - 2]) else None
            set_cell_rich(cell, [(val, False, False)], size=9.0, align=al, shading=sh, pad_v=28)

    # ------------------------------------------------------------------
    # DAFTAR PUSTAKA (17 Verified Harvard Refs, Unified Style, Hanging Indent 1.27 cm)
    # ------------------------------------------------------------------
    set_paragraph_rich(p_dapus, [("DAFTAR PUSTAKA", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4, keep_with_next=True)
    remove_paragraph(p_dapus_inst)

    refs = [
        [("Amadea, A., Syifa, N.R. dan Kusumaningrum, H. (2024) 'Strategi Komunikasi Pemasaran BSIS untuk Meningkatkan Penjualan Minyak Jelantah Selama Bulan Ramadhan Melalui Media Sosial', ", False, False), ("RELASI: Jurnal Penelitian Komunikasi", False, True), (", 4(3), hlm. 37–52. doi:10.69957/relasi.v4i03.1617.", False, False)],
        [("Ayudia, I. dan Ulfah, M. (2025) 'Evaluation of The Chemical Quality of Palm Cooking Oil Resulting from Repeated Use by Pecel Lele Vendors in Buduran District, Sidoarjo', ", False, False), ("Food Scientia: Journal of Food Science and Technology", False, True), (", 5(2), hlm. 111–122. doi:10.33830/fsj.v5i2.14535.2025.", False, False)],
        [("Badan Standardisasi Nasional (2019) ", False, False), ("SNI 7709:2019 Minyak Goreng Sawit", False, True), (". Jakarta: Badan Standardisasi Nasional.", False, False)],
        [("Dendi, D., Sugiarto, B. dan Wiharso, T.A. (2024) 'Prototype Alat Pendeteksi Kualitas Minyak Goreng Kelapa Sawit Menggunakan Sensor TCS3200 dan Metode Fuzzy Logic', ", False, False), ("Jurnal FUSE-Teknik Elektro", False, True), (", 3(2), hlm. 79–84. doi:10.52434/jft.v3i2.3391.", False, False)],
        [("Fanani, N. dan Ningsih, E. (2018) 'Analisis Kualitas Minyak Goreng Habis Pakai yang Digunakan oleh Pedagang Penyetan di Daerah Rungkut Surabaya Ditinjau dari Kadar Air dan Kadar Asam Lemak Bebas (ALB)', ", False, False), ("Jurnal IPTEK", False, True), (", 22(2), hlm. 59–66. doi:10.31284/j.iptek.2018.v22i2.436.", False, False)],
        [("Ganesan, K., Sukalingam, K. dan Xu, B. (2019) 'Impact of consumption of repeatedly heated cooking oils on the incidence of various cancers—A critical review', ", False, False), ("Critical Reviews in Food Science and Nutrition", False, True), (", 59(3), hlm. 488–505. doi:10.1080/10408398.2017.1379470.", False, False)],
        [("Kementerian Kesehatan Republik Indonesia (2024) ", False, False), ("Survei Kesehatan Indonesia (SKI) 2023 dalam Angka", False, True), (". Jakarta: Badan Kebijakan Pembangunan Kesehatan Kementerian Kesehatan Republik Indonesia.", False, False)],
        [("Khaled, A.Y., Aziz, S.A. dan Rokhani, F.Z. (2015) 'Capacitive sensor probe to assess frying oil degradation', ", False, False), ("Information Processing in Agriculture", False, True), (", 2(3–4), hlm. 142–148. doi:10.1016/j.inpa.2015.07.002.", False, False)],
        [("Liu, M., Qin, X., Chen, Z., Tang, L., Borom, B., Cao, N., Barnes, D., Cheng, K., Chen, J., Wang, T. dan Rao, J. (2019) 'Frying Oil Evaluation by a Portable Sensor Based on Dielectric Constant Measurement', ", False, False), ("Sensors", False, True), (", 19(24), 5375, hlm. 1–11. doi:10.3390/s19245375.", False, False)],
        [("Misto, Muhtarom, Y.A. dan Supriyadi (2019) 'Pengukuran Karakteristik Dielektrik Minyak Goreng Berdasarkan Lama Pemanasan Menggunakan Rangkaian Sederhana Multivibrator IC 555', ", False, False), ("Jurnal Teknik Elektro dan Komputasi (ELKOM)", False, True), (", 1(1), hlm. 1–9. doi:10.32528/elkom.v1i1.2177.", False, False)],
        [("Patil, A.C., Mugilvannan, A.K., Liang, J., Jiang, Y.-R. dan Elejalde, U. (2023) 'Machine learning-based predictive analysis of total polar compounds (TPC) content in frying oils: A comprehensive electrochemical study of 6 types of frying oils with various frying timepoints', ", False, False), ("Food Chemistry", False, True), (", 419, 136053. doi:10.1016/j.foodchem.2023.136053.", False, False)],
        [("Santoso, N.I., Sugiarti, T. dan Arisandi, A. (2022) 'Strategi Pemberdayaan Masyarakat dalam Pemanfaatan Limbah Minyak Jelantah di Kelurahan Sambikerep Kecamatan Sambikerep Kota Surabaya', ", False, False), ("Amalee: Indonesian Journal of Community Research and Engagement", False, True), (", 3(2), hlm. 377–391. doi:10.37680/amalee.v3i2.2035.", False, False)],
        [("Schrepp, M., Hinderks, A. dan Thomaschewski, J. (2017) 'Design and Evaluation of a Short Version of the User Experience Questionnaire (UEQ-S)', ", False, False), ("International Journal of Interactive Multimedia and Artificial Intelligence (IJIMAI)", False, True), (", 4(6), hlm. 103–108. doi:10.9781/ijimai.2017.09.001.", False, False)],
        [("Šegatin, N., Žontar, T.P. dan Ulrih, N.P. (2020) 'Dielectric Properties and Dipole Moment of Edible Oils Subjected to \"Frying\" Thermal Treatment', ", False, False), ("Foods", False, True), (", 9(7), 900, hlm. 1–17. doi:10.3390/foods9070900.", False, False)],
        [("Sudaryadi, Panghegar, F., Kristiastomo, T., Radhiansyah, T. dan Widyarini, P. (2022) ", False, False), ("Identifikasi Potensi Ketersediaan dan Model Pengumpulan Minyak Jelantah dari Rumah Tangga dan Usaha Mikro untuk Bahan Baku Biodiesel: Studi Lima Kota di Pulau Jawa dan Bali", False, True), (". Jakarta: Traction Energy Asia.", False, False)],
        [("Testo SE & Co. KGaA (2024) ", False, False), ("Cooking oil tester testo 270: Technical Data Sheet", False, True), (". Titisee-Neustadt: Testo SE & Co. KGaA.", False, False)],
        [("Usman, Y., Rahman, R. dan Papilaya, E. (2023) 'Analisis Perbandingan Nilai Konstanta Dielektrik dari Minyak Goreng Kemasan, Minyak Goreng Curah dan Minyak Jelantah', ", False, False), ("Jurnal Fisika Papua", False, True), (", 2(2), hlm. 114–119. doi:10.31957/jfp.v2i2.81.", False, False)],
    ]
    for r_segs in refs:
        add_rich_paragraph_end(
            doc,
            r_segs,
            align=WD_ALIGN_PARAGRAPH.JUSTIFY,
            size=12,
            line_spacing=1.15,
            space_before=0,
            space_after=2,
            first_line_indent=-1.27,
            left_indent=1.27,
        )

    # ------------------------------------------------------------------
    # LAMPIRAN (Clean Native Rebuild — Zero Broken Floating Textboxes)
    # ------------------------------------------------------------------
    add_rich_paragraph_end(doc, [("LAMPIRAN", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=4, keep_with_next=True, page_break_before=True)

    # Lampiran 1: 5 Separate Biodata Sheets (Ketua + Anggota 1, 2, 3 + Dosen Pendamping)
    add_rich_paragraph_end(doc, [("Lampiran 1. Biodata Ketua dan Anggota, serta Dosen Pendamping", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=2, keep_with_next=True)
    add_student_biodata(doc, "Biodata Ketua Tim", "Ketua Tim", first_sheet=True)
    add_student_biodata(doc, "Biodata Anggota 1", "Anggota Tim", first_sheet=False)
    add_student_biodata(doc, "Biodata Anggota 2", "Anggota Tim", first_sheet=False)
    add_student_biodata(doc, "Biodata Anggota 3", "Anggota Tim", first_sheet=False)
    add_dospem_biodata(doc)

    # Lampiran 2: Justifikasi Anggaran Kegiatan (Itemized, Repeat Header Rows, Zero Quota/Consumption)
    add_rich_paragraph_end(doc, [("Lampiran 2. Justifikasi Anggaran Kegiatan", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=4, keep_with_next=True, page_break_before=True)
    l2_headers = ["No", "Jenis Pengeluaran", "Volume", "Harga Satuan (Rp)", "Total (Rp)"]
    l2_rows = [
        [[("1", True, False)], [("Belanja Bahan (maks. 60%)", True, False)], "", "", ""],
        ["", "Modul mikrokontroler ESP32 DevKit V1, soket pin, & kabel jumper/header", "6 unit", "120.000", "720.000"],
        ["", "Komponen sensor, osilator, & antarmuka (IC TLC555 DIP-8, soket, DS18B20 waterproof, LED & fotodioda 5 mm, OLED 0,96\", LED status, buzzer, resistor/kapasitor presisi)", "6 set", "135.000", "810.000"],
        ["", "Modul catu daya portabel (baterai Li-Ion 18650, dudukan baterai, pengisi USB-C TP4056, sakelar & tombol ukur)", "6 set", "65.000", "390.000"],
        ["", "Material ujung sensor tahan panas (pipa & as Stainless Steel 316, batang PTFE/Teflon, resin epoksi >120°C, kabel koaksial RG174)", "6 set", "110.000", "660.000"],
        ["", "Filamen cetak 3D PETG tahan panas (untuk gagang & pelindung probe)", "3 rol", "180.000", "540.000"],
        ["", "Papan PCB tembaga/perfboard, timah solder bebas timbal, heatshrink, & mur-baut stainless", "3 set", "100.000", "300.000"],
        ["", "Sampel minyak goreng uji (sawit kemasan SNI, curah, & sampel minyak penyetan/gorengan berbumbu UMKM Surabaya)", "30 liter", "20.000", "600.000"],
        ["", "Botol sampel kaca bertutup kedap & alkohol teknis 96% pembersih ujung probe", "5 set", "50.000", "250.000"],
        ["", "Peralatan bantu perakitan & kalibrasi dasar (solder temperatur terkontrol, multimeter digital, tang potong/pinset; seluruh item <Rp300.000)", "3 buah", "160.000", "480.000"],
        ["", "Kertas HVS A4 (2 rim) & alat tulis kantor (spidol label anti-minyak, map, buku log uji)", "2 paket", "100.000", "200.000"],
        ["", [("SUB TOTAL 1", True, False)], "", "", [("4.950.000", True, False)]],
        [[("2", True, False)], [("Belanja Sewa (maks. 15%)", True, False)], "", "", ""],
        ["", "Sewa/Uji Laboratorium Terakreditasi KAN (BSPJI Surabaya / PT Sucofindo Surabaya: FFA, Bilangan Peroksida, Kadar Air SNI 7709:2019; maks. Rp1.000.000)", "5 sampel", "200.000", "1.000.000"],
        ["", "Sewa server/hosting/domain sinkronisasi aplikasi pendamping UMKM (≤ 6 bulan)", "4 bulan", "62.500", "250.000"],
        ["", [("SUB TOTAL 2", True, False)], "", "", [("1.250.000", True, False)]],
        [[("3", True, False)], [("Perjalanan / Transportasi Lokal (maks. 30%)", True, False)], "", "", ""],
        ["", "Transportasi observasi, pengambilan sampel minyak, & uji coba terbatas di UMKM kuliner Surabaya", "10 trip", "45.000", "450.000"],
        ["", "Transportasi pengantaran/pengambilan sampel uji Lab KAN (BSPJI Surabaya) & bengkel bubut/3D print lokal", "12 trip", "50.000", "600.000"],
        ["", [("SUB TOTAL 3", True, False)], "", "", [("1.050.000", True, False)]],
        [[("4", True, False)], [("Lain-lain (maks. 15%)", True, False)], "", "", ""],
        ["", "Jasa bengkel bubut presisi pipa Stainless Steel 316 & cincin penyekat PTFE", "6 set", "70.000", "420.000"],
        ["", "Jasa percetakan 3D casing gagang PETG & fabrikasi PCB lokal", "4 batch", "95.000", "380.000"],
        ["", "Biaya ads (iklan berbayar) 3 unggahan wajib media sosial PKM (batas maks. Rp500.000)", "3 kali", "150.000", "450.000"],
        ["", [("SUB TOTAL 4", True, False)], "", "", [("1.250.000", True, False)]],
        ["", [("GRAND TOTAL", True, False)], "", "", [("8.500.000", True, False)]],
    ]
    tbl_l2 = add_table_end(
        doc,
        headers=l2_headers,
        rows_data=l2_rows,
        col_widths_cm=[0.8, 7.2, 1.5, 2.2, 2.3],
        col_aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT],
        font_size=9.2,
        pad_v=28,
        repeat_header=True,
    )
    # Apply subtle shading to category/subtotal rows
    for idx in (1, 13, 17, 21):
        for c in tbl_l2.rows[idx].cells:
            set_cell_shading(c, "EEF3FA")
    for idx in (12, 16, 20, 25, 26):
        for c in tbl_l2.rows[idx].cells:
            set_cell_shading(c, "F2F2F2")
    # Add Grand Total Terbilang row
    terb_row = tbl_l2.add_row()
    set_row_cant_split(terb_row)
    merged = terb_row.cells[0].merge(terb_row.cells[4])
    set_cell_rich(merged, [("GRAND TOTAL (Terbilang): Delapan Juta Lima Ratus Ribu Rupiah", True, True)], size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT, shading="E8F1FA", pad_v=32)

    add_rich_paragraph_end(
        doc,
        [("Catatan: ", True, True), ("Seluruh hasil perkalian dan penjumlahan telah diperiksa (Bahan 58,24%, Sewa 14,71%, Perjalanan 12,35%, Lain-lain 14,71%; Operasional 92,35% ≥ 80%).", False, True)],
        align=WD_ALIGN_PARAGRAPH.LEFT, size=9.5, space_before=4, space_after=6,
    )

    # Lampiran 3: Susunan Tim Pengusul dan Pembagian Tugas
    add_rich_paragraph_end(doc, [("Lampiran 3. Susunan Tim Pengusul dan Pembagian Tugas", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=8, space_after=4, keep_with_next=True)
    l3_headers = ["No", "Nama / NIM", "Program Studi", "Bidang Ilmu", "Alokasi Waktu\n(jam/\nminggu)", "Uraian Tugas"]
    l3_rows = [
        ["1", "[Nama Ketua / NIM]", "S1 Rekayasa Perangkat Lunak", "RPL & Machine Learning", "12", "Koordinasi tim & logbook, arsitektur sistem terpadu, pelatihan Edge-ML Python & transpilasi C++ ESP32, kalibrasi Lab KAN, serta pelaporan."],
        ["2", "[Nama Anggota 1 / NIM]", "S1 Rekayasa Perangkat Lunak", "RPL & Sistem Tertanam", "10", "Perakitan rangkaian TLC555 & PCB lokal, pemrograman firmware ESP32 (PCNT, ADC1, OneWire, I2C, thermal guard, NVS), serta protokol BLE GATT/Wi-Fi."],
        ["3", "[Nama Anggota 2 / NIM]", "S1 Rekayasa Perangkat Lunak", "RPL & Penjaminan Mutu", "10", "Pengumpulan data sekunder, koordinasi bengkel bubut SS316–PTFE, epoxy potting ujung 3-in-1, cetak 3D PETG, sampel Lab KAN, & uji keandalan."],
        ["4", "[Nama Anggota 3 / NIM]", "S1 Rekayasa Perangkat Lunak", "RPL & UI/UX", "10", "Pengembangan Aplikasi Pendamping UMKM (PWA/Mobile, riwayat uji, edukasi, direktori penyaluran BSIS), evaluasi UEQ-S UMKM, video prototipe, & medsos ber-ads."],
    ]
    add_table_end(
        doc,
        headers=l3_headers,
        rows_data=l3_rows,
        col_widths_cm=[0.7, 2.3, 2.1, 2.0, 1.8, 5.1],
        col_aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT],
        font_size=9.2,
        pad_v=32,
        repeat_header=True,
    )
    add_rich_paragraph_end(
        doc,
        [("Catatan Tim (Panduan PKM-KC Hal. 7 Poin 6): ", True, True), ("Pastikan susunan 4 mahasiswa aktif mencakup minimal 2 (dua) angkatan berbeda agar terjadi pembinaan dan kesinambungan pengusulan program tahun berikutnya.", False, True)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=9.5, space_before=4, space_after=4,
    )

    # Lampiran 4: Surat Pernyataan Ketua Tim Pengusul (Guaranteed Single Page!)
    add_rich_paragraph_end(doc, [("Lampiran 4. Surat Pernyataan Ketua Tim Pengusul", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=6, keep_with_next=True, page_break_before=True)
    add_rich_paragraph_end(doc, [("SURAT PERNYATAAN KETUA TIM PENGUSUL", True, False)], align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=2, space_after=8, keep_with_next=True)
    add_rich_paragraph_end(doc, [("Yang bertanda tangan di bawah ini:", False, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=11.5, space_before=0, space_after=4, keep_with_next=True)

    tbl_l4 = doc.add_table(rows=6, cols=3)
    tbl_l4.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_l4.autofit = False
    set_table_borderless(tbl_l4)
    l4_fields = [
        ("Nama Ketua Tim", ":", "........................................................................"),
        ("Nomor Induk Mahasiswa", ":", "........................................................................"),
        ("Program Studi", ":", "S1 Rekayasa Perangkat Lunak"),
        ("Nama Dosen Pendamping", ":", "Arni Muarifah Amri, S.T., M.T."),
        ("Perguruan Tinggi", ":", "Telkom University Surabaya"),
        ("Judul Proposal PKM", ":", JUDUL_FINAL),
    ]
    for ri, (k, sep, v) in enumerate(l4_fields):
        set_row_cant_split(tbl_l4.rows[ri])
        set_cell_width_cm(tbl_l4.rows[ri].cells[0], 4.5)
        set_cell_width_cm(tbl_l4.rows[ri].cells[1], 0.4)
        set_cell_width_cm(tbl_l4.rows[ri].cells[2], 9.1)
        set_cell_rich(tbl_l4.rows[ri].cells[0], [(k, False, False)], size=11, pad_v=22, pad_h=20)
        set_cell_rich(tbl_l4.rows[ri].cells[1], [(sep, False, False)], size=11, align=WD_ALIGN_PARAGRAPH.CENTER, pad_v=22, pad_h=10)
        set_cell_rich(tbl_l4.rows[ri].cells[2], [(v, ri == 5, False)], size=11, pad_v=22, pad_h=20)

    add_rich_paragraph_end(
        doc,
        [("Dengan ini menyatakan bahwa proposal PKM-KC saya dengan judul yang diusulkan untuk tahun anggaran 2027 adalah:", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=11.5, line_spacing=1.15, space_before=8, space_after=4,
    )
    add_rich_paragraph_end(
        doc,
        [("1. Asli karya mahasiswa dan belum pernah dibiayai oleh lembaga atau sumber dana lain.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=11.5, line_spacing=1.15, space_before=0, space_after=3, left_indent=0.6, first_line_indent=-0.6,
    )
    add_rich_paragraph_end(
        doc,
        [("2. Penggunaan kecerdasan buatan/Artificial Intelligence (AI) mengikuti syarat dan ketentuan yang berlaku sesuai dengan Panduan GenAI Direktorat Pembelajaran dan Kemahasiswaan (", False, False), ("https://s.id/PanduanGenAI", False, True), (").", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=11.5, line_spacing=1.15, space_before=0, space_after=6, left_indent=0.6, first_line_indent=-0.6,
    )
    add_rich_paragraph_end(
        doc,
        [("Kami berkomitmen untuk menjalankan kegiatan PKM secara sungguh-sungguh hingga selesai. Bilamana di kemudian hari ditemukan ketidaksesuaian dengan pernyataan ini, maka saya bersedia dituntut dan diproses sesuai dengan ketentuan yang berlaku dan mengembalikan seluruh biaya yang sudah diterima ke kas negara.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=11.5, line_spacing=1.15, space_before=0, space_after=4,
    )
    add_rich_paragraph_end(
        doc,
        [("Demikian pernyataan ini dibuat dengan sesungguhnya dan dengan sebenar-benarnya.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=11.5, line_spacing=1.15, space_before=0, space_after=10,
    )
    add_signature_block_end(doc, role_label="Yang menyatakan,", id_label="NIM.", with_materai=True, compact=False)
    add_rich_paragraph_end(
        doc,
        [("Catatan: ", True, True), ("Setelah diisi dan diberi tanda tangan basah, satu halaman penuh yang ada tanda tangannya dipindai atau difoto dengan rapi. Jika ada tanda tangan hasil pemotongan lokal, maka proposal tersebut TIDAK LOLOS tahap 1.", False, True)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=9.5, line_spacing=1.08, space_before=10, space_after=0,
    )

    # Lampiran 5: Gambaran Teknologi yang akan Dikembangkan (Clean Image-Caption Binding!)
    add_rich_paragraph_end(doc, [("Lampiran 5. Gambaran Teknologi yang akan Dikembangkan", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=4, keep_with_next=True, page_break_before=True)
    add_rich_paragraph_end(
        doc,
        [("Prototipe alat uji kelayakan minyak goreng dirancang dalam wujud tongkat celup genggam 3-in-1 (rentang suhu kerja 25°C–80°C) tanpa komponen PCB yang tercelup ke minyak. Dalam satu pencelupan, ujung sensor mengakuisisi konstanta dielektrik (pipa koaksial SS316 + cincin PTFE → IC TLC555), transmitansi optik (LED 5 mm + fotodioda 5 mm bersegel epoksi >120°C), dan suhu celup (DS18B20). Ketiga sinyal diolah secara luring di ESP32 oleh model Edge Machine Learning terkalibrasi Lab KAN (SNI 7709:2019) untuk menampilkan estimasi %TPM dan status 4 kelas dalam <10 detik, lalu disinkronkan via BLE/Wi-Fi ke Aplikasi Pendamping UMKM (riwayat uji, edukasi, & rekomendasi penyaluran BSIS).", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=11.5, line_spacing=1.15, space_before=0, space_after=6,
    )
    p_l5_img1 = doc.add_paragraph()
    p_l5_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_l5_img1.paragraph_format.space_before = Pt(4)
    p_l5_img1.paragraph_format.space_after = Pt(2)
    p_l5_img1.paragraph_format.keep_with_next = True
    p_l5_img1.add_run().add_picture(str(IMG_PRODUCT), width=Cm(8.6))
    add_rich_paragraph_end(
        doc,
        [("Gambar L5.1 ", True, False), ("Wujud Luar Prototipe Tongkat Celup 3-in-1 (Genggam Portabel)", False, False)],
        align=WD_ALIGN_PARAGRAPH.CENTER, size=10.5, space_before=0, space_after=8,
    )

    # Start Gambar L5.2 + Pinout Table cleanly on next page so caption L5.2 is NEVER separated or cut!
    p_l5_img2 = doc.add_paragraph()
    p_l5_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_l5_img2.paragraph_format.page_break_before = True
    p_l5_img2.paragraph_format.space_before = Pt(0)
    p_l5_img2.paragraph_format.space_after = Pt(2)
    p_l5_img2.paragraph_format.keep_with_next = True
    p_l5_img2.add_run().add_picture(str(IMG_CUTAWAY), width=Cm(12.2))
    add_rich_paragraph_end(
        doc,
        [("Gambar L5.2 ", True, False), ("Desain Cutaway Internal Gagang dan Ujung Sensor 3-in-1 (SS316–PTFE–Epoksi)", False, False)],
        align=WD_ALIGN_PARAGRAPH.CENTER, size=10.5, space_before=0, space_after=8,
    )

    add_rich_paragraph_end(
        doc,
        [("Tabel L5.1 ", True, False), ("Pemetaan Pin Mikrokontroler ESP32 dan Antarmuka Perangkat Keras", False, False)],
        align=WD_ALIGN_PARAGRAPH.LEFT, size=10.5, space_before=2, space_after=3, keep_with_next=True,
    )
    pin_headers = ["Pin ESP32", "Koneksi Perangkat Keras", "Protokol / Keterangan Teknis"]
    pin_rows = [
        ["GPIO 4", "Pin 3 (OUT) IC TLC555 DIP-8", "Input pulsa frekuensi dielektrik (Hardware PCNT)"],
        ["GPIO 5", "Kabel Data DS18B20 Waterproof", "OneWire + resistor pull-up 4,7 kΩ ke 3,3V"],
        ["GPIO 34", "Pembagi tegangan Photodiode", "ADC1_CH6 (aman saat Wi-Fi aktif) + resistor 10 kΩ"],
        ["GPIO 25", "Anoda LED pemancar optik 5 mm", "Output digital/PWM melalui resistor 220 Ω"],
        ["GPIO 21 / 22", "OLED 0,96\" (SDA / SCL)", "Antarmuka I2C tampilan %TPM, suhu, & 4 status"],
        ["GPIO 16–19 & 23", "3 LED Status, Buzzer, & Tombol Ukur", "Indikator H/K/M, alarm, & pemicu ukur (INPUT_PULLUP)"],
        ["BLE / Wi-Fi", "Antena Internal ESP32", "Sinkronisasi log JSON BLE GATT & fallback HTTP lokal"],
    ]
    add_table_end(
        doc,
        headers=pin_headers,
        rows_data=pin_rows,
        col_widths_cm=[2.8, 5.2, 6.0],
        font_size=9.5,
        pad_v=30,
        repeat_header=True,
    )

    # Lampiran 6: Hasil Uji Periksa Similaritas Proposal
    add_rich_paragraph_end(
        doc,
        [("Lampiran 6. Hasil Uji Periksa Similaritas Proposal (Turnitin, iThenticate atau yang lainnya) dengan indeks similaritas maksimum 25%", True, False)],
        align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=6, keep_with_next=True, page_break_before=True,
    )
    add_rich_paragraph_end(
        doc,
        [("[Lampirkan bukti hasil pemeriksaan Turnitin/iThenticate khusus Bagian Inti proposal — mulai BAB 1. PENDAHULUAN sampai DAFTAR PUSTAKA — dengan indeks similaritas maksimum 25% sebelum unggah final ke Simbelmawa.]", False, True)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=11, space_before=4, space_after=4,
    )

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_DOCX))
    print(f"Saved DOCX: {OUT_DOCX}")


if __name__ == "__main__":
    toc_override = None
    if len(sys.argv) > 1:
        toc_override = json.loads(sys.argv[1])
    build_docx(toc_override)
