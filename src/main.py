import subprocess
import sys
from pathlib import Path


def run(script_name):
    """執行指定 Python 腳本"""

    script = Path(__file__).parent / script_name

    print()
    print("=" * 60)
    print(f"執行：{script_name}")
    print("=" * 60)

    result = subprocess.run(
        [sys.executable, str(script)],
        check=True
    )

    return result


def main():

    print("=" * 60)
    print("AI Exchange Risk Analysis")
    print("=" * 60)

    run("fetch_exchange.py")

    run("analyze.py")

    run("chart.py")

    run("generate_prompt.py")

    input(
    "\n請將 reports/exchange_prompt.md 貼到 ChatGPT，\n"
    "並將回覆存成 reports/exchange_report.md。\n"
    "完成後按 Enter 繼續..."
    )

    run("export_pdf.py")

    print()
    print("=" * 60)
    print("全部完成！")
    print("=" * 60)

    print("已更新：")

    print("✓ data/usd_history.csv")

    print("✓ charts/usd_trend.png")

    print("✓ reports/exchange_prompt.md")


if __name__ == "__main__":
    main()