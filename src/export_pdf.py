from pathlib import Path
from datetime import datetime

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import Image

FONT_PATH = r"C:\Windows\Fonts\msjh.ttc"

pdfmetrics.registerFont(
    TTFont("MSJH", FONT_PATH)
)

style_title = ParagraphStyle(
    "Title",
    fontName="MSJH",
    fontSize=22,
    spaceAfter=20,
)

style_heading = ParagraphStyle(
    "Heading",
    fontName="MSJH",
    fontSize=16,
    spaceBefore=15,
    spaceAfter=10,
)

style_body = ParagraphStyle(
    "Body",
    fontName="MSJH",
    fontSize=11,
    leading=22,
)

REPORT_DIR = Path("reports")
CHART = Path("charts/usd_trend.png")

REPORT = REPORT_DIR / "exchange_report.md"

PDF = REPORT_DIR / "exchange_report.pdf"


def main():

    doc = SimpleDocTemplate(
        str(PDF)
    )

    story = []

    story.append(
        Paragraph(
            "美元匯率避險分析報告",
            style_title
        )
    )

    story.append(
        Paragraph(
            f"生成日期：{datetime.now():%Y-%m-%d}",
            style_body
        )
    )

    story.append(Spacer(1, 0.6 * cm))

    if CHART.exists():

        img = Image(str(CHART))

        img.drawWidth = 17 * cm
        img.drawHeight = 10 * cm

        story.append(img)

    story.append(Spacer(1, 0.6 * cm))

    story.append(
        Paragraph(
            "AI分析內容",
            style_heading
        )
    )

    text = REPORT.read_text(
    encoding="utf-8"

    )

    for line in text.split("\n"):

        if line.strip():

            story.append(
                Paragraph(
                    line,
                    style_body
                )
            )

    doc.build(story)

    print("PDF建立完成")


if __name__ == "__main__":
    main()