"""离线生成六组模拟资料，验证样本可读性。无网络、无真实资料、无 RAGFlow 调用。
依赖 PyMuPDF, python-docx, openpyxl, Pillow, reportlab 和 tesseract (eng)。
用 python3 acceptance.py 运行。输出保留在新建的临时目录内。
"""
import hashlib
import secrets
import subprocess
import tempfile
from pathlib import Path

import fitz
from docx import Document
from openpyxl import Workbook, load_workbook
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont

NAMES = "01_长期投资研究中心 02_家庭资产管理 03_日本生活与签证 04_个人健康管理 05_子女教育管理 06_AI开发与技术".split()


def check(ok, label):
    if not ok:
        raise RuntimeError(label)
    print("PASS", label)


def pending(paths, indexed):
    seen = set(indexed)
    for path in paths:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest not in seen:
            seen.add(digest)
            yield path, digest


def main():
    root = Path(tempfile.mkdtemp(prefix="ragflow-synthetic-"))
    print(root)
    folders = [root / name for name in NAMES]
    codes = [secrets.token_hex(5) for _ in folders]
    for folder, code in zip(folders, codes):
        folder.mkdir(mode=0o700)
        (folder / "probe.txt").write_text("模拟项目编号 " + code, encoding="utf8")
    a, b, c, d, e, f = folders
    pdf = a / "alpha.pdf"
    pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
    page = Canvas(str(pdf))
    page.setFont("STSong-Light", 16)
    page.drawString(50, 720, "星河计划 上期销量 120")
    page.save()
    with fitz.open(pdf) as doc:
        first = doc[0].get_text().strip()
    check("星河计划" in first and "120" in first, "alpha.pdf p1 " + first)

    word = a / "beta.docx"
    doc = Document()
    doc.add_paragraph("星河计划 本期销量 148")
    doc.add_paragraph("さくら計画の納期は六月です")
    doc.save(word)
    second, jp = [p.text for p in Document(word).paragraphs]
    check("六月" in jp, "beta.docx #2 " + jp)
    delta = int(second.split()[-1]) - int(first.split()[-1])
    check(delta == 28, f"beta.docx #1 minus alpha.pdf p1 = {delta}")

    sheet = b / "budget.xlsx"
    book = Workbook()
    book.active.append(["Orchid budget", 731])
    book.save(sheet)
    row = next(load_workbook(sheet).active.values)
    check(row == ("Orchid budget", 731), f"budget.xlsx A1:B1 {row}")

    png = c / "scan.png"
    im = Image.new("RGB", (800, 160), "white")
    ImageDraw.Draw(im).text((35, 30), "LOTUS 5827", fill="black",
                            font=ImageFont.load_default(size=75))
    im.save(png)
    result = subprocess.check_output(["tesseract", str(png), "stdout", "--psm", "7"], text=True)
    check("LOTUS 5827" in result, "scan.png " + result.strip())

    duplicate = a / "copy.pdf"
    duplicate.write_bytes(pdf.read_bytes())
    batch = list(pending([pdf, duplicate, word], set()))
    check(len(batch) == 2, "3 inputs -> 2 distinct")
    done = {batch[0][1]}
    check([p for p, _ in pending([pdf, duplicate, word], done)] == [word],
          "retry uncommitted Word only")
    check(len(set(codes)) == 6, "six distinct isolation probes")
    print("仅离线样本测试完成，尚需在独立测试库验证 RAGFlow。")


if __name__ == "__main__":
    main()
