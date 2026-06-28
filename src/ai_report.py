from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

DATA_FILE = Path("data/usd_history.csv")

REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

REPORT_FILE = REPORT_DIR / "usd_ai_report.md"


def build_prompt(df):

    rate = df["SpotBuy"]

    highest = rate.max()
    lowest = rate.min()
    average = rate.mean()
    volatility = rate.std() / average * 100

    latest = rate.iloc[-1]

    prompt = f"""
你是一位銀行外匯分析師。

請依據以下美元匯率資料撰寫約500字分析報告。

資料：

最高價：{highest:.3f}

最低價：{lowest:.3f}

平均價：{average:.3f}

最新價格：{latest:.3f}

波動率：{volatility:.2f}%

請包含：

1. 近期趨勢
2. 市場可能因素
3. 匯率風險
4. 企業如何避險
5. 結論

使用正式銀行授信報告風格。
"""

    return prompt


def main():

    df = pd.read_csv(DATA_FILE)

    prompt = build_prompt(df)

    response = client.responses.create(
        model="gpt-5",
        input=prompt
    )

    report = response.output_text

    REPORT_FILE.write_text(
        report,
        encoding="utf-8"
    )

    print("=" * 50)
    print(report)
    print("=" * 50)
    print(f"已輸出：{REPORT_FILE}")


if __name__ == "__main__":
    main()