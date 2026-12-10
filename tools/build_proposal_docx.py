"""
Generate official PKM-KC 2027 Word proposal (.docx) directly from
01-context/Template PKM KC - Copy.docx while keeping official styles,
sections (Roman TOC + Arabic body), and official appendix tables intact.
"""

from pathlib import Path
import docx
from docx.shared import Cm, Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(r"d:\Project\PKM-2027")
TEMPLATE_PATH = ROOT / "01-context" / "Template PKM KC - Copy.docx"
OUT_DOCX = ROOT / "03-proposal" / "draft-proposal-pkm-kc-2027-v1.docx"
FLOWCHART_PNG = ROOT / "03-proposal" / "alur-pelaksanaan-pkm-kc.png"
IMG_PRODUCT = ROOT / "02-ideasi" / "assets" / "probe-kc-produk-jadi-3d.jpg"
IMG_CUTAWAY = ROOT / "02-ideasi" / "assets" / "probe-kc-ujung-sensor-3in1-3d.jpg"

JUDUL_FINAL = (
    "PROTOTIPE ALAT UJI KELAYAKAN MINYAK GORENG BERBASIS FUSI MULTISENSOR "
    "DAN PEMBELAJARAN MESIN TEPI UNTUK KEAMANAN PANGAN USAHA MIKRO"
)


def create_flowchart_png(out_path: Path) -> None:
    """Create a clean 4-stage horizontal workflow diagram for Bab 3.1."""
    w, h = 1600, 320
    img = Image.new("RGB", (w, h), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    font_paths = [
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\calibrib.ttf",
        r"C:\Windows\Fonts\timesbd.ttf",
    ]
    reg_paths = [
        r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\calibri.ttf",
        r"C:\Windows\Fonts\times.ttf",
    ]
    f_bold = next((ImageFont.truetype(p, 24) for p in font_paths if Path(p).exists()), ImageFont.load_default())
    f_reg = next((ImageFont.truetype(p, 20) for p in reg_paths if Path(p).exists()), ImageFont.load_default())

    stages = [
        ("TAHAP 1", "Kajian Literatur &\nDesain 3-in-1", "#E8F1FA", "#1F4E79"),
        ("TAHAP 2", "Fabrikasi Probe,\nPCB, & Firmware", "#E8F6EF", "#1E6B47"),
        ("TAHAP 3", "Sampel UMKM &\nUji Lab KAN (SNI)", "#FEF5E7", "#8E570E"),
        ("TAHAP 4", "Edge-ML, App,\n& Uji Keandalan", "#F4ECF7", "#5B2C6F"),
    ]

    box_w, box_h = 330, 210
    gap = 60
    start_x = (w - (4 * box_w + 3 * gap)) // 2
    top_y = (h - box_h) // 2

    for i, (tag, label, bg, border) in enumerate(stages):
        x0 = start_x + i * (box_w + gap)
        y0 = top_y
        x1 = x0 + box_w
        y1 = y0 + box_h
        draw.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=bg, outline=border, width=4)
        # Header band
        draw.rounded_rectangle([x0, y0, x1, y0 + 52], radius=18, fill=border)
        draw.rectangle([x0, y0 + 30, x1, y0 + 52], fill=border)
        draw.text((x0 + box_w // 2, y0 + 26), tag, fill="#FFFFFF", font=f_bold, anchor="mm")
        draw.multiline_text(
            (x0 + box_w // 2, y0 + 130),
            label,
            fill="#1A1A1A",
            font=f_reg,
            anchor="mm",
            align="center",
            spacing=8,
        )

        if i < 3:
            ax0 = x1 + 8
            ax1 = x1 + gap - 10
            ay = y0 + box_h // 2
            draw.line([ax0, ay, ax1 - 10, ay], fill="#34495E", width=5)
            draw.polygon([(ax1, ay), (ax1 - 16, ay - 10), (ax1 - 16, ay + 10)], fill="#34495E")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG", dpi=(300, 300))


def remove_paragraph(p) -> None:
    el = p._element
    parent = el.getparent()
    if parent is not None:
        parent.remove(el)


def remove_table_row(table, row_idx: int) -> None:
    tr = table.rows[row_idx]._tr
    tr.getparent().remove(tr)


def format_run(run, bold=False, italic=False, size=12, color=None) -> None:
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color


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
):
    p = ref_p.insert_paragraph_before()
    p.alignment = align
    pf = p.paragraph_format
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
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
    for txt, b, it in segments:
        r = p.add_run(txt)
        format_run(r, bold=b, italic=it, size=size)


def set_cell_shading(cell, fill_hex: str) -> None:
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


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


def set_table_borders(table, color="595959", sz="4") -> None:
    tblPr = table._tbl.tblPr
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


def set_cell_margins(cell, top=50, bottom=50, left=80, right=80) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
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
):
    cell.vertical_alignment = v_align
    set_cell_margins(cell, top=45, bottom=45, left=80, right=80)
    if shading:
        set_cell_shading(cell, shading)
    p = cell.paragraphs[0]
    p.clear()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.08
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    for txt, b, it in segments:
        r = p.add_run(txt)
        format_run(r, bold=b, italic=it, size=size)


def insert_table_before(doc, ref_p, headers, rows_data, col_widths_cm, col_aligns=None, font_size=10):
    tbl = doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_table_borders(tbl)
    ref_p._p.addprevious(tbl._tbl)

    for ci, h_text in enumerate(headers):
        cell = tbl.rows[0].cells[ci]
        cell.width = Cm(col_widths_cm[ci])
        set_cell_rich(cell, [(h_text, True, False)], size=font_size, align=WD_ALIGN_PARAGRAPH.CENTER, shading="D9E2F3")

    for ri, row_vals in enumerate(rows_data):
        set_row_cant_split(tbl.rows[ri + 1])
        for ci, val in enumerate(row_vals):
            cell = tbl.rows[ri + 1].cells[ci]
            set_cell_width_cm(cell, col_widths_cm[ci])
            al = col_aligns[ci] if col_aligns else WD_ALIGN_PARAGRAPH.LEFT
            segs = val if isinstance(val, list) else [(str(val), False, False)]
            set_cell_rich(cell, segs, size=font_size, align=al)
    return tbl


def build_docx() -> None:
    create_flowchart_png(FLOWCHART_PNG)
    doc = docx.Document(str(TEMPLATE_PATH))
    ps = doc.paragraphs
    # Grab existing template table references BEFORE inserting new tables in the body!
    t00 = doc.tables[0]
    t01 = doc.tables[1]
    t04 = doc.tables[4]
    t07 = doc.tables[7]
    t12 = doc.tables[12]
    t13 = doc.tables[13]
    t14 = doc.tables[14]

    # Keep direct references to key anchor paragraphs before removing anything
    p_daftar_isi = ps[0]
    p_isi_empty1 = ps[1]
    p_isi_empty2 = ps[2]
    p_daftar_gambar = ps[3]
    p_gambar_empty = ps[4]
    p_daftar_tabel = ps[5]
    p_tabel_empty = ps[6]
    p_daftar_lampiran = ps[7]  # HAS SECTION BREAK (sectPr) -> MUST STAY AS LAST PARAGRAPH OF SEC 0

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

    p_lampiran = ps[43]
    p_l1_head = ps[44]
    p_dup_notes = [ps[56], ps[67], ps[79]]
    p_l3_old = ps[69]
    p_l4_old = ps[80]
    p_l5_old = ps[84]
    p_l6_old = ps[86]
    p_surat_judul_para = ps[95]
    p_l7_old = ps[103]
    p_l8_old = ps[104]

    # ------------------------------------------------------------------
    # SECTION 0: DAFTAR ISI, GAMBAR, TABEL, LAMPIRAN (Roman footer)
    # ------------------------------------------------------------------
    # Remove template's stale automatic TOC <w:sdt> element
    for sdt in list(doc.element.body.findall(qn("w:sdt"))):
        doc.element.body.remove(sdt)

    set_paragraph_rich(p_daftar_isi, [("DAFTAR ISI", True, False)], align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=0, space_after=6)
    remove_paragraph(p_isi_empty1)
    remove_paragraph(p_isi_empty2)

    toc_entries = [
        ("DAFTAR ISI", "i", True),
        ("DAFTAR GAMBAR", "i", True),
        ("DAFTAR TABEL", "i", True),
        ("DAFTAR LAMPIRAN", "i", True),
        ("BAB 1. PENDAHULUAN", "1", True),
        ("BAB 2. TINJAUAN PUSTAKA", "2", True),
        ("BAB 3. TAHAP PELAKSANAAN", "3", True),
        ("BAB 4. BIAYA DAN JADWAL KEGIATAN", "5", True),
        ("   4.1 Anggaran Biaya", "5", False),
        ("   4.2 Jadwal Kegiatan", "5", False),
        ("DAFTAR PUSTAKA", "6", True),
        ("LAMPIRAN", "8", True),
    ]
    for title_txt, pg, is_b in toc_entries:
        add_toc_line_before(p_daftar_gambar, title_txt, pg, bold=is_b, space_after=2)

    set_paragraph_rich(p_daftar_gambar, [("DAFTAR GAMBAR", True, False)], align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=8, space_after=4)
    remove_paragraph(p_gambar_empty)
    add_toc_line_before(p_daftar_tabel, "Gambar 1. Bagan Alir Empat Tahap Konstruksi dan Validasi Prototipe", "3", bold=False, space_after=2)
    add_toc_line_before(p_daftar_tabel, "Gambar L5.1 & L5.2 Wujud Luar dan Desain Internal Prototipe", "16", bold=False, space_after=6)

    set_paragraph_rich(p_daftar_tabel, [("DAFTAR TABEL", True, False)], align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=4, space_after=4)
    remove_paragraph(p_tabel_empty)
    for t_label, t_pg in [
        ("Tabel 1. Perbandingan Spesifikasi Produk Eksisting dan Prototipe", "3"),
        ("Tabel 2. Indikator dan Ambang Batas Pengujian Keandalan Prototipe", "4"),
        ("Tabel 3. Rekapitulasi Rencana Anggaran Biaya", "5"),
        ("Tabel 4. Jadwal Kegiatan Pelaksanaan Program (4 Bulan)", "5"),
    ]:
        add_toc_line_before(p_daftar_lampiran, t_label, t_pg, bold=False, space_after=2)

    # Insert DAFTAR LAMPIRAN heading & items BEFORE p_daftar_lampiran, and put the last item inside p_daftar_lampiran
    # so the sectPr on p_daftar_lampiran closes Section 0 cleanly!
    add_rich_paragraph_before(
        p_daftar_lampiran,
        [("DAFTAR LAMPIRAN", True, False)],
        align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_before=8, space_after=4,
    )
    lamp_entries = [
        ("Lampiran 1. Biodata Ketua dan Anggota, serta Dosen Pendamping", "8"),
        ("Lampiran 2. Justifikasi Anggaran Kegiatan", "11"),
        ("Lampiran 3. Susunan Tim Pengusul dan Pembagian Tugas", "13"),
        ("Lampiran 4. Surat Pernyataan Ketua Tim Pengusul", "14"),
        ("Lampiran 5. Gambaran Teknologi yang akan Dikembangkan", "16"),
    ]
    for le, lpg in lamp_entries:
        add_toc_line_before(p_daftar_lampiran, le, lpg, bold=False, space_after=2)

    # Put final item in p_daftar_lampiran (preserving its pPr -> sectPr!)
    p_daftar_lampiran.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_daftar_lampiran.paragraph_format.line_spacing = 1.15
    p_daftar_lampiran.paragraph_format.space_before = Pt(0)
    p_daftar_lampiran.paragraph_format.space_after = Pt(0)
    p_daftar_lampiran.paragraph_format.tab_stops.add_tab_stop(Cm(14.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    for r in list(p_daftar_lampiran.runs):
        r._element.getparent().remove(r._element)
    r_last = p_daftar_lampiran.add_run("Lampiran 6. Hasil Uji Periksa Similaritas Proposal\t17")
    format_run(r_last, bold=False, italic=False, size=12, color=RGBColor(0, 0, 0))

    # ------------------------------------------------------------------
    # BAB 1. PENDAHULUAN
    # ------------------------------------------------------------------
    set_paragraph_rich(p_bab1, [("BAB 1. PENDAHULUAN", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=6)
    for p in p_bab1_inst:
        remove_paragraph(p)

    bab1_paras = [
        [
            ("Keamanan pangan pada jajanan berbasis penggorengan celup (", False, False),
            ("deep-frying", False, True),
            (") masih menjadi persoalan kesehatan masyarakat yang serius di Indonesia. Pelaku usaha mikro kuliner seperti pedagang gorengan kaki lima, ayam goreng tepi jalan, dan katering skala mikro kerap menggunakan minyak goreng secara berulang hingga berwarna gelap pekat demi menekan biaya operasional harian. Pada suhu penggorengan tinggi di atas 180°C, trigliserida minyak mengalami reaksi oksidasi, hidrolisis, dan polimerisasi termal yang menghasilkan asam lemak bebas (", False, False),
            ("free fatty acids", False, True),
            (", FFA), senyawa peroksida, serta gugus senyawa polar total (", False, False),
            ("total polar materials", False, True),
            (", TPM) (Ganesan, Sukalingam and Xu, 2019). Konsumsi pangan yang digoreng menggunakan minyak terdegradasi berulang memicu stres oksidatif, gangguan profil lipid kardiovaskular, serta paparan senyawa sitotoksik dan karsinogenik (Ganesan, Sukalingam and Xu, 2019).", False, False),
        ],
        [
            ("Secara regulatif, mutu minyak goreng sawit di Indonesia diatur dalam Standar Nasional Indonesia (SNI) 7709:2019 dengan batas maksimum kadar asam lemak bebas sebesar 0,3%, bilangan peroksida maksimum 10 mek O\u2082/kg, serta kadar air dan bahan menguap maksimum 0,1% (Badan Standardisasi Nasional, 2019). Sementara itu, ambang batas penolakan internasional untuk keamanan minyak goreng ditetapkan pada nilai TPM ≥ 24%–25% (Šegatin, Žontar and Ulrih, 2020). Di lapangan, pelaku usaha mikro tidak memiliki alat uji cepat yang terjangkau sehingga penentuan kelayakan minyak masih bergantung pada pengamatan visual subjektif, padahal minyak baru yang dipakai menggoreng bahan berbumbu gelap dapat tampak keruh meskipun secara kimiawi masih layak, sedangkan penjernihan visual memakai adsorben hanya memperbaiki warna tanpa menghilangkan senyawa polar berbahaya.", False, False),
        ],
        [
            ("Di pasar komersial telah tersedia alat ukur kelayakan minyak goreng portabel standar industri, yaitu ", False, False),
            ("testo 270", True, True),
            (" yang diproduksi oleh ", False, False),
            ("Testo SE & Co. KGaA", True, False),
            (". Alat tersebut mengukur persentase TPM pada rentang 0,0%–40,0% dengan akurasi ±2,0% TPM pada suhu kerja 40–190°C berbasis sensor kapasitif dielektrik (Testo SE & Co. KGaA, 2024), namun berharga Rp16.000.000 hingga Rp19.000.000 per unit sehingga tidak terjangkau oleh usaha mikro. Di sisi lain, penelitian prototipe ekonomis terdahulu umumnya hanya mengandalkan sensor optik tunggal berbasis ", False, False),
            ("light-emitting diode", False, True),
            (" (LED) dan fotodetektor (Thye ", False, False),
            ("et al.", False, True),
            (", 2026), yang rentan mengalami kesalahan klasifikasi ketika menguji minyak berbumbu gelap maupun minyak yang terkontaminasi tetesan air.", False, False),
        ],
        [
            ("Gagasan PKM-KC ini merupakan ", False, False),
            ("pengembangan dan penyempurnaan prototipe alat uji kelayakan minyak goreng", True, False),
            (" yang memadukan kepraktisan tongkat celup ala ", False, False),
            ("testo 270", False, True),
            (" dengan biaya komponen ekonomis (±Rp410.000 per unit) serta kecerdasan perangkat lunak (", False, False),
            ("edge machine learning", False, True),
            ("). Kebaruan utama karya ini terletak pada ", False, False),
            ("fusi tiga sensor dalam satu ujung celup tahan panas 3-in-1", True, False),
            ("—elektroda koaksial ", False, False),
            ("stainless steel", False, True),
            (" 316 berpenyekat PTFE untuk pembacaan dielektrik berbasis osilator TLC555, celah optik LED–fotodioda bersegel epoksi tahan panas (>120°C), dan sensor suhu kedap air DS18B20—yang diproses secara luring (", False, False),
            ("offline", False, True),
            (") oleh mikrokontroler ESP32. Melalui kalibrasi terhadap hasil uji kimia di laboratorium terakreditasi Komite Akreditasi Nasional (KAN) mengacu SNI 7709:2019, sistem mampu membedakan empat kondisi nyata minyak: layak pakai (termasuk minyak berbumbu gelap yang masih sehat), waspada, jelantah tidak layak konsumsi, dan anomali kontaminasi air.", False, False),
        ],
        [
            ("Alat ini diposisikan sebagai perangkat ", False, False),
            ("skrining cepat lapangan", True, False),
            (" dan bukan pengganti sertifikasi resmi laboratorium pangan. Bagi pelaku usaha mikro kuliner, manfaat langsungnya adalah mencegah pembuangan dini minyak berbumbu yang masih layak, menjaga mutu gorengan, serta menyediakan riwayat uji digital melalui aplikasi pendamping ringan dan rekomendasi penyaluran aman saat minyak telah rusak. Program ini ditargetkan menuntaskan fase konstruksi hingga implementasi uji coba terbatas berupa prototipe fungsional siap uji, video prototipe, akun media sosial edukasi, serta potensi artikel ilmiah dan Hak Kekayaan Intelektual (Hak Cipta kode sumber tertanam dan model klasifikasi, serta potensi Paten Sederhana desain ujung sensor 3-in-1).", False, False),
        ],
    ]
    for segs in bab1_paras:
        add_rich_paragraph_before(p_bab2, segs, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=4)

    # ------------------------------------------------------------------
    # BAB 2. TINJAUAN PUSTAKA
    # ------------------------------------------------------------------
    set_paragraph_rich(p_bab2, [("BAB 2. TINJAUAN PUSTAKA", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4)
    for p in p_bab2_inst:
        remove_paragraph(p)

    bab2_blocks = [
        ("heading", [("2.1 Degradasi Termal Minyak Goreng dan Standar Keamanan Pangan", True, False)]),
        ("para", [
            ("Pemanasan minyak nabati secara berulang bersama bahan pangan yang mengandung air dan oksigen memicu tiga reaksi kerusakan utama, yaitu hidrolisis, oksidasi termal, dan polimerisasi (Ganesan, Sukalingam and Xu, 2019). Reaksi hidrolisis memecah ikatan ester trigliserida menghasilkan asam lemak bebas (FFA), sedangkan oksidasi dan polimerisasi membentuk hidroperoksida, aldehida, keton, serta polimer trigliserida yang lebih polar (Šegatin, Žontar and Ulrih, 2020). Akumulasi fraksi non-trigliserida tersebut diukur sebagai ", False, False),
            ("Total Polar Materials", False, True),
            (" (TPM) dengan batas penolakan pangan 24%–25%, sementara parameter lokal mengacu pada SNI 7709:2019 dengan syarat FFA maksimum 0,3% dan bilangan peroksida maksimum 10 mek O\u2082/kg (Badan Standardisasi Nasional, 2019).", False, False),
        ]),
        ("heading", [("2.2 Sensor Dielektrik Koaksial dan Rangkaian Multivibrator TLC555", True, False)]),
        ("para", [
            ("Minyak goreng baru bersifat non-polar dengan konstanta dielektrik relatif (ε\u1d63) berkisar 3,0–3,2 (Šegatin, Žontar and Ulrih, 2020), dan melonjak hingga di atas 3,5–4,6 pada kondisi jelantah (Usman, Rahman dan Papilaya, 2023). Perubahan ε\u1d63 tersebut berbanding lurus dengan perubahan kapasitansi minyak di antara dua silinder koaksial. Alkhaled, Aziz and Rokhani (2015) serta Liu ", False, False),
            ("et al.", False, True),
            (" (2019) membuktikan sensor kapasitif portabel mampu memprediksi nilai %TPM dengan koefisien determinasi kuat (R² ≈ 0,83–0,95) terhadap ", False, False),
            ("testo 270", False, True),
            (". Agar ekonomis tanpa chip konverter impor, perubahan kapasitansi diubah menjadi frekuensi gelombang kotak menggunakan osilator multivibrator astabil IC 555/TLC555 (Misto, Muhtarom dan Supriyadi, 2019) dan dihitung presisi oleh ", False, False),
            ("Pulse Counter", False, True),
            (" (PCNT) pada ESP32.", False, False),
        ]),
        ("heading", [("2.3 Fusi Sensor Optik, Kompensasi Suhu, dan Pembelajaran Mesin Tepi", True, False)]),
        ("para", [
            ("Pengukuran dielektrik tunggal sensitif terhadap fluktuasi suhu dan kontaminasi air (ε\u1d63 ≈ 80), sedangkan sensor optik berbasis hukum Beer–Lambert gagal membedakan minyak gelap berbumbu dari minyak rusak (Thye ", False, False),
            ("et al.", False, True),
            (", 2026). Patil ", False, False),
            ("et al.", False, True),
            (" (2023) menunjukkan bahwa algoritma ", False, False),
            ("supervised machine learning", False, True),
            (" mampu memprediksi kadar TPC/TPM secara akurat melintasi berbagai jenis minyak dan durasi goreng. Oleh sebab itu, prototipe ini menggabungkan frekuensi dielektrik (TLC555), transmitansi cahaya (LED–fotodioda), dan suhu (DS18B20) ke model ", False, False),
            ("Edge Machine Learning", False, True),
            (" luring pada ESP32. Perbandingan spesifikasi disajikan pada Tabel 1.", False, False),
        ]),
    ]
    for kind, segs in bab2_blocks:
        if kind == "heading":
            add_rich_paragraph_before(p_bab3, segs, align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=4, space_after=2)
        else:
            add_rich_paragraph_before(p_bab3, segs, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=3)

    add_rich_paragraph_before(
        p_bab3,
        [("Tabel 1. ", True, False), ("Perbandingan Spesifikasi Produk Eksisting dan Prototipe yang Dikembangkan", False, False)],
        align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=3, space_after=2,
    )
    t1_headers = ["Aspek", "testo 270 (Testo SE & Co. KGaA, 2024)", "Sensor Optik Tunggal (Thye et al., 2026)", "Prototipe PKM-KC yang Dikembangkan"]
    t1_rows = [
        ["Prinsip Deteksi", "Kapasitif dielektrik + suhu PTC", "Optik LED–LDR (wadah cuvette)", [("Fusi 3-in-1", True, False), (" (Dielektrik Koaksial + Optik + DS18B20)", False, False)]],
        ["Tahan Bumbu Gelap", "Baik (berbasis polaritas)", "Rendah (bias warna bumbu)", [("Tinggi", True, False), (" (koreksi silang Edge-ML)", False, False)]],
        ["Deteksi Air", "Peringatan gangguan suhu/air", "Tidak tersedia", [("Tersedia", True, False), (" (kelas Anomali Air)", False, False)]],
        ["Keluaran Analitis", "%TPM + alarm 3 warna", "Serapan cahaya relatif", [("Estimasi %TPM, kategori FFA, & 4 kelas status", True, False)]],
        ["Konektivitas & Biaya", "Tanpa app | Rp16–19 juta", "Tanpa app | Belum celup langsung", [("BLE/Wi-Fi ke Aplikasi UMKM | ±Rp410.000/unit", True, False)]],
    ]
    insert_table_before(doc, p_bab3, t1_headers, t1_rows, [2.7, 3.6, 3.6, 4.1], font_size=9.5)

    # ------------------------------------------------------------------
    # BAB 3. TAHAP PELAKSANAAN
    # ------------------------------------------------------------------
    set_paragraph_rich(p_bab3, [("BAB 3. TAHAP PELAKSANAAN", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4)
    for p in p_bab3_inst:
        remove_paragraph(p)

    add_rich_paragraph_before(p_bab4, [("3.1 Alur Konstruksi dan Pelaksanaan Program", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=2, space_after=2)
    add_rich_paragraph_before(
        p_bab4,
        [("Pelaksanaan program dirancang selama empat bulan di laboratorium Telkom University Surabaya dan mitra pengujian eksternal sesuai tahapan pada Gambar 1.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=3,
    )
    p_img = p_bab4.insert_paragraph_before()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(2)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.add_run().add_picture(str(FLOWCHART_PNG), width=Cm(13.8))
    add_rich_paragraph_before(
        p_bab4,
        [("Gambar 1. ", True, False), ("Bagan Alir Empat Tahap Konstruksi dan Validasi Prototipe", False, False)],
        align=WD_ALIGN_PARAGRAPH.CENTER, size=11, space_before=0, space_after=4,
    )

    bab3_blocks = [
        ("heading", [("3.2 Perancangan Perangkat Keras dan Perangkat Lunak", True, False)]),
        ("para", [
            ("1. Ujung Sensor Celup 3-in-1 Tahan Panas: ", True, False),
            ("Ujung celup berbentuk tongkat probe (suhu kerja 25°C–80°C) tanpa komponen PCB yang tercelup ke minyak. Bagian dielektrik terdiri atas pipa luar ", False, False),
            ("stainless steel", False, True),
            (" 316 (diameter luar 12 mm, enam lubang sirkulasi) dan as inti 6 mm yang dipisahkan dua cincin PTFE (tahan hingga 260°C). Di bawahnya terdapat celah optik 5 mm dengan LED 5 mm dan fotodioda 5 mm berhadapan yang seluruh kakinya disegel resin epoksi tahan panas (>120°C) serta diuji bebas hubung singkat memakai multimeter. Probe suhu DS18B20 kedap air dipasang sejajar pada sisi luar ujung sensor.", False, False),
        ]),
        ("para", [
            ("2. Gagang Utama, Edge-ML, dan Aplikasi Pendamping: ", True, False),
            ("Modul ESP32 DevKit V1, osilator TLC555 (DIP-8 pada PCB lokal), layar OLED 0,96\" (I2C GPIO 21/22), tiga LED indikator, ", False, False),
            ("buzzer", False, True),
            (", serta baterai 18650 dengan pengisi daya USB-C TP4056 ditempatkan dalam gagang cetak 3D berbahan filamen PETG. Sinyal frekuensi dielektrik masuk ke pin PCNT GPIO 4, pembagi tegangan fotodioda ke ADC1 GPIO 34, dan suhu DS18B20 ke GPIO 5 (", False, False),
            ("OneWire", False, True),
            (" + resistor ", False, False),
            ("pull-up", False, True),
            (" 4,7 kΩ). Model regresi polinomial dan ", False, False),
            ("Decision Tree", False, True),
            (" yang dilatih di Python (", False, False),
            ("scikit-learn", False, True),
            (") diekspor menjadi kode C++ statis pada ESP32 untuk klasifikasi luring (<10 detik) dan disinkronkan via BLE/Wi-Fi ke aplikasi pendamping ringan UMKM guna mencatat riwayat uji harian serta rekomendasi penyaluran aman minyak rusak.", False, False),
        ]),
        ("heading", [("3.3 Protokol Kalibrasi Laboratorium Terakreditasi KAN", True, False)]),
        ("para", [
            ("Karena sensor dielektrik mengukur polaritas total (%TPM) secara langsung sedangkan kadar FFA merupakan parameter kimia berkorelasi, validasi ", False, False),
            ("ground truth", False, True),
            (" dilakukan di ", False, False),
            ("Laboratorium Terakreditasi KAN (SNI ISO/IEC 17025)", True, False),
            (", yakni ", False, False),
            ("BSPJI Surabaya (Kemenperin)", True, False),
            (" atau PT Sucofindo Cabang Surabaya, mengacu parameter SNI 7709:2019 (FFA, bilangan peroksida, kadar air/kotoran). Lima sampel kunci diuji resmi: S1 minyak sawit kemasan baru (0× goreng), S2 pakai ringan (2×), S3 zona transisi (4–5×), S4 minyak berbumbu gelap pakai ringan (2×) sebagai kasus tepi (", False, False),
            ("edge case", False, True),
            ("), dan S5 jelantah (>8×). Sampel tersertifikasi S1 dan S5 kemudian dicampur proporsional (100:0, 75:25, 50:50, 25:75, 0:100), diukur lima kali pada lima tingkat suhu (35°C–75°C), dan ditambah kontrol kontaminasi air 1%–3% hingga membentuk >150 titik data valid.", False, False),
        ]),
        ("heading", [("3.4 Pengujian Keandalan dan Evaluasi Penerimaan Pengguna", True, False)]),
        ("para", [
            ("Pengujian mencakup validasi teknis laboratorium (Tabel 2) dan uji coba fungsional terbatas pada 5–10 pelaku usaha mikro gorengan di Surabaya menggunakan instrumen ", False, False),
            ("Short User Experience Questionnaire", False, True),
            (" (UEQ-S) serta pengukuran ", False, False),
            ("task completion", False, True),
            (".", False, False),
        ]),
    ]
    for kind, segs in bab3_blocks:
        if kind == "heading":
            add_rich_paragraph_before(p_bab4, segs, align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=4, space_after=2)
        else:
            add_rich_paragraph_before(p_bab4, segs, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=3)

    add_rich_paragraph_before(
        p_bab4,
        [("Tabel 2. ", True, False), ("Indikator dan Ambang Batas Pengujian Keandalan Prototipe", False, False)],
        align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=3, space_after=2,
    )
    t2_headers = ["Kategori Pengujian", "Parameter Ukur", "Ambang Batas Target", "Metode Pengujian"]
    t2_rows = [
        ["Akurasi Kalibrasi", "Koefisien determinasi (R²) & MAE", "R² ≥ 0,85; MAE ≤ 2,0%", "Validasi silang terhadap data terkalibrasi KAN"],
        ["Klasifikasi 4 Kelas", "Akurasi (Layak, Waspada, Jelantah, Air)", "≥ 85%", "30 sampel acak termasuk minyak bumbu gelap"],
        ["Kinerja & Stabilitas", "Waktu respons & RSD", "< 10 detik; RSD < 3%", "10 pengukuran berulang pada suhu 55°C"],
        ["Ketahanan Ujung Celup", "Kedap cairan & anti hubung singkat", "Resistansi antar-elektroda OL", "Uji celup minyak 75°C selama 15 menit"],
        ["Penerimaan Pengguna", "Task completion & skor UEQ-S", "≥ 90% sukses; UEQ-S Good", "Uji coba terbatas 5–10 UMKM Surabaya"],
    ]
    insert_table_before(doc, p_bab4, t2_headers, t2_rows, [3.3, 3.8, 3.2, 3.7], font_size=9.5)

    # ------------------------------------------------------------------
    # BAB 4. BIAYA DAN JADWAL KEGIATAN
    # ------------------------------------------------------------------
    set_paragraph_rich(p_bab4, [("BAB 4. BIAYA DAN JADWAL KEGIATAN", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4)
    set_paragraph_rich(p_41, [("4.1 Anggaran Biaya", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=2, space_after=2)
    for p in p_bab4_inst:
        remove_paragraph(p)

    add_rich_paragraph_before(
        p_tabel2_caption,
        [("Sumber dana terdiri atas dana usulan Belmawa sebesar Rp7.500.000,00 dan dana pendamping Perguruan Tinggi sebesar Rp1.000.000,00 (total Rp8.500.000,00), dengan komposisi operasional >80% dan memenuhi batas pos Lampiran 4 Panduan PKM-KC pada Tabel 3.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=3,
    )
    set_paragraph_rich(p_tabel2_caption, [("Tabel 3. ", True, False), ("Rekapitulasi Rencana Anggaran Biaya", False, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=2, space_after=2)

    # Populate T00 (existing 18x4 table)
    set_table_borders(t00)
    t00_amounts = {
        1: "4.450.000", 2: "500.000", 3: "0",
        4: "1.000.000", 5: "250.000", 6: "0",
        7: "800.000", 8: "250.000", 9: "0",
        10: "1.250.000", 11: "0", 12: "0",
        13: "8.500.000",
        14: "7.500.000", 15: "1.000.000", 16: "0", 17: "8.500.000",
    }
    for ri, row in enumerate(t00.rows):
        for ci, cell in enumerate(row.cells):
            set_cell_margins(cell, top=35, bottom=35, left=70, right=70)
            for p in cell.paragraphs:
                p.paragraph_format.line_spacing = 1.05
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                for r in p.runs:
                    format_run(r, bold=(ri in (0, 13, 17)), size=9.5)
        if ri in t00_amounts:
            c3 = row.cells[3]
            al = WD_ALIGN_PARAGRAPH.RIGHT
            set_cell_rich(c3, [(t00_amounts[ri], ri in (13, 17), False)], size=9.5, align=al)
        if ri == 0:
            for ci in range(4):
                set_cell_shading(row.cells[ci], "D9E2F3")
        elif ri == 10:
            # Ensure item 4 description mentions Ads medsos explicitly
            pass
    # Keep p_after_t00 concise
    set_paragraph_rich(
        p_after_t00,
        [("Persentase tiap pos: Bahan 58,24% (maks. 60%), Sewa & Jasa 14,71% (maks. 15%; Uji Lab KAN Rp1.000.000), Transportasi 12,35% (maks. 30%), dan Lain-lain 14,71% (maks. 15%; termasuk ", False, False), ("ads", False, True), (" medsos Rp450.000).", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=11, space_before=2, space_after=4,
    )

    set_paragraph_rich(p_42, [("4.2 Jadwal Kegiatan", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=4, space_after=2)
    remove_paragraph(p_42_inst)
    add_rich_paragraph_before(
        p_dapus,
        [("Pelaksanaan kegiatan PKM-KC dijadwalkan selama 4 (empat) bulan sesuai format ", False, False), ("bar chart", False, True), (" pada Tabel 4.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=2,
    )
    p_t4_cap = add_rich_paragraph_before(
        p_dapus,
        [("Tabel 4. ", True, False), ("Jadwal Kegiatan Pelaksanaan Program (4 Bulan)", False, False)],
        align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_before=2, space_after=2,
    )
    p_t4_cap.paragraph_format.keep_with_next = True

    t4_headers = ["No", "Jenis Kegiatan", "Bln 1", "Bln 2", "Bln 3", "Bln 4", "Penanggung\nJawab"]
    t4_rows_meta = [
        ("1", "Kajian literatur, desain mekanik 3-in-1, & pengadaan komponen", [True, False, False, False], "[Anggota 2]"),
        ("2", "Pemesinan SS316–PTFE, epoxy potting, & casing 3D PETG", [True, True, False, False], "[Anggota 2]"),
        ("3", "Perakitan TLC555, PCB lokal, & pemrograman firmware ESP32", [False, True, False, False], "[Anggota 1]"),
        ("4", "Pengambilan sampel UMKM & uji resmi Lab KAN (SNI 7709:2019)", [False, True, True, False], "[Ketua]"),
        ("5", "Pelatihan Edge-ML Python, ekspor C++, & uji keandalan teknis", [False, False, True, False], "[Ketua]"),
        ("6", "Aplikasi pendamping BLE/Wi-Fi & uji coba terbatas UMKM", [False, False, True, True], "[Anggota 3]"),
        ("7", "Publikasi medsos ber-ads, video prototipe, & pelaporan akhir", [True, True, True, True], "[Anggota 3 / Tim]"),
    ]
    tbl4 = doc.add_table(rows=len(t4_rows_meta) + 1, cols=7)
    tbl4.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl4.autofit = False
    set_table_borders(tbl4)
    p_dapus._p.addprevious(tbl4._tbl)
    t4_widths = [0.7, 6.4, 0.85, 0.85, 0.85, 0.85, 3.5]
    set_row_cant_split(tbl4.rows[0])
    for ci, h in enumerate(t4_headers):
        cell = tbl4.rows[0].cells[ci]
        set_cell_width_cm(cell, t4_widths[ci])
        set_cell_rich(cell, [(h, True, False)], size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER, shading="D9E2F3")
    for ri, (no, keg, months, pj) in enumerate(t4_rows_meta):
        set_row_cant_split(tbl4.rows[ri + 1])
        vals = [no, keg, "", "", "", "", pj]
        for ci, val in enumerate(vals):
            cell = tbl4.rows[ri + 1].cells[ci]
            set_cell_width_cm(cell, t4_widths[ci])
            al = WD_ALIGN_PARAGRAPH.CENTER if ci in (0, 2, 3, 4, 5) else WD_ALIGN_PARAGRAPH.LEFT
            sh = "2E74B5" if (2 <= ci <= 5 and months[ci - 2]) else None
            set_cell_rich(cell, [(val, False, False)], size=9.0, align=al, shading=sh)

    # ------------------------------------------------------------------
    # DAFTAR PUSTAKA (10 Verified Harvard Refs, Hanging Indent 1.27 cm)
    # ------------------------------------------------------------------
    set_paragraph_rich(p_dapus, [("DAFTAR PUSTAKA", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4)
    remove_paragraph(p_dapus_inst)

    refs = [
        [("Alkhaled, A.Y., Aziz, S.A. and Rokhani, F.Z. (2015) 'Capacitive sensor probe to assess frying oil degradation', ", False, False), ("Information Processing in Agriculture", False, True), (", 2(2), pp. 142–148. doi:10.1016/j.inpa.2015.07.002.", False, False)],
        [("Badan Standardisasi Nasional (2019) ", False, False), ("SNI 7709:2019 Minyak Goreng Sawit", False, True), (". Jakarta: Badan Standardisasi Nasional.", False, False)],
        [("Ganesan, K., Sukalingam, K. and Xu, B. (2019) 'Impact of consumption of repeatedly heated cooking oils on the incidence of various cancers—A critical review', ", False, False), ("Critical Reviews in Food Science and Nutrition", False, True), (", 59(3), pp. 488–505. doi:10.1080/10408398.2017.1379470.", False, False)],
        [("Liu, M., Qin, X., Chen, Z., Tang, L., Borom, B., Cao, N., Barnes, D., Cheng, K., Chen, J., Wang, T. and Rao, J. (2019) 'Frying Oil Evaluation by a Portable Sensor Based on Dielectric Constant Measurement', ", False, False), ("Sensors", False, True), (", 19(24), 5375, pp. 1–11.", False, False)],
        [("Misto, Muhtarom, Y.A. dan Supriyadi (2019) 'Pengukuran Karakteristik Dielektrik Minyak Goreng Berdasarkan Lama Pemanasan Menggunakan Rangkaian Sederhana Multivibrator IC 555', ", False, False), ("Jurnal Teknik Elektro dan Komputasi (ELKOM)", False, True), (", 1(1), hlm. 1–9. doi:10.32528/elkom.v1i1.2177.", False, False)],
        [("Patil, A.C., Mugilvannan, A.K., Liang, J., Jiang, Y.-R. and Elejalde, U. (2023) 'Machine learning-based predictive analysis of total polar compounds (TPC) content in frying oils: A comprehensive electrochemical study of 6 types of frying oils with various frying timepoints', ", False, False), ("Food Chemistry", False, True), (", 419, 136053. doi:10.1016/j.foodchem.2023.136053.", False, False)],
        [("Šegatin, N., Žontar, T.P. and Ulrih, N.P. (2020) 'Dielectric Properties and Dipole Moment of Edible Oils Subjected to \"Frying\" Thermal Treatment', ", False, False), ("Foods", False, True), (", 9(7), 900, pp. 1–17. doi:10.3390/foods9070900.", False, False)],
        [("Testo SE & Co. KGaA (2024) ", False, False), ("Cooking oil tester testo 270: Technical Data Sheet", False, True), (". Titisee-Neustadt: Testo SE & Co. KGaA.", False, False)],
        [("Thye, F.N.A., Ahmad, A., Johari, M.A.M., Gani, S.F.A., Harun, M.H. and Harun, S.W. (2026) 'A Low-Cost LED–LDR Optical Sensor for Screening Reused Cooking Oil: Towards Accessible Food Safety Monitoring for Small Food Businesses', ", False, False), ("International Journal of Research and Innovation in Social Science (IJRISS)", False, True), (", 10(9), pp. 9720–9732.", False, False)],
        [("Usman, Y., Rahman dan Papilaya, E. (2023) 'Analisis Perbandingan Nilai Konstanta Dielektrik Dari Minyak Goreng Kemasan, Minyak Goreng Curah dan Minyak Jelantah', ", False, False), ("Jurnal Fisika Papua", False, True), (", 2(2), hlm. 114–119. doi:10.31957/jfp.v2i2.81.", False, False)],
    ]
    for r_segs in refs:
        add_rich_paragraph_before(
            p_lampiran,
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
    # LAMPIRAN (Match 6 Official Appendices in PKM-KC-2026_fix.pdf Hal. 12)
    # ------------------------------------------------------------------
    # Insert page break before LAMPIRAN so Lampiran starts cleanly after Bagian Inti!
    p_lampiran.paragraph_format.page_break_before = True
    set_paragraph_rich(p_lampiran, [("LAMPIRAN", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=6)
    set_paragraph_rich(p_l1_head, [("Lampiran 1. Biodata Ketua dan Anggota, serta Dosen Pendamping", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=2, space_after=4)
    for p_dup in p_dup_notes:
        remove_paragraph(p_dup)

    # Pre-fill Prodi S1 RPL in T01, T04 and Dospem info in T07
    t01.rows[2].cells[2].text = "S1 Rekayasa Perangkat Lunak"
    t04.rows[2].cells[2].text = "S1 Rekayasa Perangkat Lunak"
    t07.rows[0].cells[2].text = "Arni Muarifah Amri, S.T., M.T."
    t07.rows[2].cells[2].text = "S1 Rekayasa Perangkat Lunak"
    for tbl_bio in (t01, t04, t07):
        for r in tbl_bio.rows:
            for c in r.cells:
                for p in c.paragraphs:
                    for run in p.runs:
                        format_run(run, size=11)

    set_paragraph_rich(p_l3_old, [("Biodata Dosen Pendamping", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4)

    # Lampiran 2. Justifikasi Anggaran Kegiatan (populate T12 & prune template junk rows)
    set_paragraph_rich(p_l4_old, [("Lampiran 2. Justifikasi Anggaran Kegiatan", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4)
    set_table_borders(t12)

    # Delete irrelevant placeholder rows in reverse index order
    rows_to_delete = [27, 26, 23, 22, 19, 14, 11, 8, 6, 5, 4]
    for ridx in rows_to_delete:
        remove_table_row(t12, ridx)

    from copy import deepcopy
    def clone_row_before(tbl, src_idx, target_idx):
        new_tr = deepcopy(tbl.rows[src_idx]._tr)
        tbl.rows[target_idx]._tr.addprevious(new_tr)

    # Add 2 rows to Lain-lain (before row 17) and 2 rows to Bahan (before row 5, then row 6)
    clone_row_before(t12, 15, 17)
    clone_row_before(t12, 15, 17)
    clone_row_before(t12, 4, 5)
    clone_row_before(t12, 5, 6)
    t12_full = {
        2: ("", "Paket komponen elektronik utama & cadangan (ESP32 DevKit, TLC555, DS18B20, LED & fotodioda, OLED, buzzer, 18650, TP4056)", "6 unit", "320.000", "1.920.000"),
        3: ("", "Material ujung sensor tahan panas (pipa & as SS316, batang PTFE, epoksi >120°C, kabel koaksial RG174)", "6 set", "110.000", "660.000"),
        4: ("", "Bahan mekanis & perakitan (filamen PETG, PCB lokal/perfboard, timah solder, heatshrink, mur-baut)", "3 paket", "280.000", "840.000"),
        5: ("", "Bahan sampel minyak uji & pembersih (sawit SNI, curah, bumbu gelap, botol kaca, alkohol teknis)", "1 paket", "850.000", "850.000"),
        6: ("", "Peralatan bantu perakitan (< Rp1.000.000/item), kertas A4 maks. 2 rim, & ATK", "1 paket", "680.000", "680.000"),
        7: ("SUB TOTAL", None, "", "", "4.950.000"),
        # Row 8 is Belanja Sewa header
        9: ("", "Sewa server/hosting/domain sinkronisasi & akses jurnal rujukan (<= 6 bulan)", "4 bulan", "62.500", "250.000"),
        10: ("", "Uji Lab Terakreditasi KAN (BSPJI Surabaya / Sucofindo: FFA, Peroksida, Air SNI 7709:2019)", "5 sampel", "200.000", "1.000.000"),
        11: ("SUB TOTAL", None, "", "", "1.250.000"),
        # Row 12 is Perjalanan header
        13: ("", "Transportasi pengambilan sampel minyak & uji coba terbatas di UMKM kuliner Surabaya", "10 trip", "45.000", "450.000"),
        14: ("", "Transportasi pengantaran sampel uji Lab KAN (BSPJI Surabaya) & bengkel bubut/3D print", "12 trip", "50.000", "600.000"),
        15: ("SUB TOTAL", None, "", "", "1.050.000"),
        # Row 16 is Lain-lain header
        17: ("", "Jasa bengkel bubut presisi pipa Stainless Steel 316 & cincin penyekat PTFE", "6 set", "50.000", "300.000"),
        18: ("", "Jasa percetakan 3D casing PETG & cetak PCB lokal 1-layer", "3 batch", "100.000", "300.000"),
        19: ("", "Biaya ads (iklan berbayar) 3 unggahan wajib media sosial PKM (maks. Rp500.000)", "3 kali", "150.000", "450.000"),
        20: ("", "Biaya komunikasi & paket data pengujian lapangan (<= Rp100.000/bulan/tim)", "4 bulan", "50.000", "200.000"),
        21: ("SUB TOTAL", None, "", "", "1.250.000"),
        22: ("GRAND TOTAL", None, "", "", "8.500.000"),
    }
    for ridx, (c0, c1, c2, c3, c4) in t12_full.items():
        row = t12.rows[ridx]
        is_tot = c0 in ("SUB TOTAL", "GRAND TOTAL")
        sh = "F2F2F2" if is_tot else None
        if c1 is not None:
            set_cell_rich(row.cells[0], [(c0, is_tot, False)], size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER, shading=sh)
            set_cell_rich(row.cells[1], [(c1, is_tot, False)], size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT, shading=sh)
        else:
            set_cell_rich(row.cells[0], [(c0, True, False)], size=9.5, align=WD_ALIGN_PARAGRAPH.RIGHT, shading=sh)
        set_cell_rich(row.cells[2], [(c2, is_tot, False)], size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER, shading=sh)
        set_cell_rich(row.cells[3], [(c3, is_tot, False)], size=9.5, align=WD_ALIGN_PARAGRAPH.RIGHT, shading=sh)
        set_cell_rich(row.cells[4], [(c4, is_tot, False)], size=9.5, align=WD_ALIGN_PARAGRAPH.RIGHT, shading=sh)

    # Ensure category numbers 2 and 4 appear cleanly and widths prevent wrapping in Total (Rp)
    set_cell_rich(t12.rows[8].cells[0], [("2", True, False)], size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_rich(t12.rows[16].cells[0], [("4", True, False)], size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER)
    t12_widths = [0.8, 7.2, 1.5, 2.0, 2.5]
    tblGrid = t12._tbl.find(qn("w:tblGrid"))
    if tblGrid is not None:
        for gc, w_cm in zip(tblGrid.findall(qn("w:gridCol")), t12_widths):
            gc.set(qn("w:w"), str(int(w_cm * 567)))
    for row in t12.rows:
        set_row_cant_split(row)
        seen_tc = set()
        for ci, cell in enumerate(row.cells):
            if id(cell._tc) in seen_tc:
                continue
            seen_tc.add(id(cell._tc))
            # Only set explicit width on single-span cells; merged spans adjust automatically
            if cell._tc.tcPr is None or cell._tc.tcPr.find(qn("w:gridSpan")) is None:
                set_cell_width_cm(cell, t12_widths[ci])

    set_cell_rich(t12.rows[23].cells[0], [("GRAND TOTAL (Terbilang: Delapan Juta Lima Ratus Ribu Rupiah)", True, True)], size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT)
    for ci in range(5):
        set_cell_shading(t12.rows[0].cells[ci], "D9E2F3")
        for r in t12.rows[0].cells[ci].paragraphs[0].runs:
            format_run(r, bold=True, size=9.5)

    # Lampiran 3. Susunan Tim Pengusul dan Pembagian Tugas (T13)
    set_paragraph_rich(p_l5_old, [("Lampiran 3. Susunan Tim Pengusul dan Pembagian Tugas", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4)
    set_table_borders(t13)
    clone_row_before(t13, 3, 3)  # make 4 member rows
    team_roles = [
        ("1", "[Nama Ketua / NIM]", "S1 RPL", "RPL & Machine Learning", "12", "Koordinasi tim & logbook, model Edge-ML Python ke C++ ESP32, analisis kalibrasi lab KAN, & pelaporan."),
        ("2", "[Nama Anggota 1 / NIM]", "S1 RPL", "RPL & Sistem Tertanam", "10", "Perakitan TLC555 & PCB lokal, pemrograman firmware ESP32 (PCNT, ADC1, OneWire, I2C), & BLE/Wi-Fi."),
        ("3", "[Nama Anggota 2 / NIM]", "S1 RPL", "RPL & Pengujian Kualitas", "10", "Koordinasi bengkel bubut SS316–PTFE, epoxy potting ujung 3-in-1, cetak 3D PETG, & sampel Lab KAN."),
        ("4", "[Nama Anggota 3 / NIM]", "S1 RPL", "RPL & UI/UX", "10", "Pengembangan aplikasi pendamping (Mobile/PWA), uji UEQ-S UMKM, video prototipe, & medsos ber-ads."),
    ]
    for idx, vals in enumerate(team_roles):
        row = t13.rows[idx + 1]
        for ci, v in enumerate(vals):
            al = WD_ALIGN_PARAGRAPH.CENTER if ci in (0, 4) else WD_ALIGN_PARAGRAPH.LEFT
            set_cell_rich(row.cells[ci], [(v, False, False)], size=9.5, align=al)

    # Lampiran 4. Surat Pernyataan Ketua Tim Pengusul (T14)
    set_paragraph_rich(p_l6_old, [("Lampiran 4. Surat Pernyataan Ketua Tim Pengusul", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4)
    set_paragraph_rich(
        p_surat_judul_para,
        [(f"Dengan ini menyatakan bahwa proposal PKM-KC saya dengan judul {JUDUL_FINAL} yang diusulkan untuk tahun anggaran 2027 adalah:", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=4,
    )
    t14.rows[2].cells[2].text = "S1 Rekayasa Perangkat Lunak"
    t14.rows[3].cells[2].text = "Arni Muarifah Amri, S.T., M.T."
    t14.rows[4].cells[2].text = "Telkom University Surabaya"
    t14.rows[5].cells[2].text = JUDUL_FINAL
    for r in t14.rows:
        for c in r.cells:
            for p in c.paragraphs:
                for run in p.runs:
                    format_run(run, size=11)

    # Lampiran 5. Gambaran Teknologi yang akan Dikembangkan
    p_l7_old.paragraph_format.page_break_before = True
    set_paragraph_rich(p_l7_old, [("Lampiran 5. Gambaran Teknologi yang akan Dikembangkan", True, False)], align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=0, space_after=4)
    add_rich_paragraph_before(
        p_l8_old,
        [("Prototipe alat uji kelayakan minyak goreng dirancang dalam wujud tongkat celup genggam 3-in-1 (25°C–80°C) tanpa komponen PCB yang tercelup ke minyak. Dalam satu pencelupan, sistem membaca konstanta dielektrik (pipa koaksial SS316 + cincin PTFE → TLC555), transmitansi optik (LED 5 mm + fotodioda 5 mm bersegel epoksi >120°C), dan suhu celup (DS18B20). Ketiga sinyal diolah secara luring oleh ESP32 menggunakan model Edge Machine Learning terkalibrasi laboratorium KAN (SNI 7709:2019) untuk menampilkan estimasi %TPM, kategori FFA, dan status 4 kelas dalam <10 detik, lalu disinkronkan ke aplikasi pendamping UMKM.", False, False)],
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=12, space_after=4,
    )
    p_l5_img1 = p_l8_old.insert_paragraph_before()
    p_l5_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_l5_img1.add_run().add_picture(str(IMG_PRODUCT), width=Cm(8.5))
    add_rich_paragraph_before(
        p_l8_old,
        [("Gambar L5.1 ", True, False), ("Wujud Luar Prototipe Tongkat Celup 3-in-1 (Genggam Portabel)", False, False)],
        align=WD_ALIGN_PARAGRAPH.CENTER, size=10.5, space_after=4,
    )
    p_l5_img2 = p_l8_old.insert_paragraph_before()
    p_l5_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_l5_img2.add_run().add_picture(str(IMG_CUTAWAY), width=Cm(13.0))
    add_rich_paragraph_before(
        p_l8_old,
        [("Gambar L5.2 ", True, False), ("Desain Cutaway Internal Gagang dan Ujung Sensor 3-in-1 (SS316–PTFE–Epoksi)", False, False)],
        align=WD_ALIGN_PARAGRAPH.CENTER, size=10.5, space_after=4,
    )

    pin_headers = ["Pin ESP32", "Koneksi Perangkat Keras", "Protokol / Keterangan Teknis"]
    pin_rows = [
        ["GPIO 4", "Pin 3 (OUT) IC TLC555 DIP-8", "Input pulsa frekuensi dielektrik (Hardware PCNT)"],
        ["GPIO 5", "Kabel Data DS18B20 Waterproof", "OneWire + resistor pull-up 4,7 kΩ ke 3,3V"],
        ["GPIO 34", "Pembagi tegangan Photodiode", "ADC1_CH6 (aman saat Wi-Fi aktif) + resistor 10 kΩ"],
        ["GPIO 25", "Anoda LED pemancar optik 5 mm", "Output digital/PWM melalui resistor 220 Ω"],
        ["GPIO 21 / 22", "OLED 0,96\" (SDA / SCL)", "Antarmuka I2C tampilan %TPM, suhu, & status"],
        ["GPIO 16–19 & 23", "3 LED Status, Buzzer, & Tombol Ukur", "Indikator lokal H/K/M, alarm, & pemicu ukur (INPUT_PULLUP)"],
    ]
    insert_table_before(doc, p_l8_old, pin_headers, pin_rows, [3.0, 5.2, 5.8], font_size=9.5)

    # Lampiran 6. Hasil Uji Periksa Similaritas Proposal
    set_paragraph_rich(
        p_l8_old,
        [("Lampiran 6. Hasil Uji Periksa Similaritas Proposal (Turnitin, iThenticate atau yang lainnya) dengan indeks similaritas maksimum 25%", True, False)],
        align=WD_ALIGN_PARAGRAPH.LEFT, size=12, space_before=6, space_after=4,
    )

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_DOCX))
    print(f"Saved: {OUT_DOCX}")


if __name__ == "__main__":
    build_docx()
