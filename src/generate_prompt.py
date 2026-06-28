from pathlib import Path
import pandas as pd

DATA_FILE = Path("data/usd_history.csv")

REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = REPORT_DIR / "exchange_prompt.md"


def main():

    df = pd.read_csv(DATA_FILE)

    df["Date"] = pd.to_datetime(df["Date"])

    rate = df["SpotBuy"]

    highest = rate.max()
    lowest = rate.min()
    average = rate.mean()
    latest = rate.iloc[-1]
    volatility = rate.std() / average * 100

    latest_date = df["Date"].max().strftime("%Y-%m-%d")

    prompt = f"""
# 美元匯率分析任務

你是一位具有銀行授信及外匯避險經驗的財務分析師。

請根據以下資料，撰寫約500字的專業分析報告。

## 匯率資料

資料期間：近三個月

最新日期：{latest_date}

最新即期買入：{latest:.3f}

最高價：{highest:.3f}

最低價：{lowest:.3f}

平均價：{average:.3f}

波動率：{volatility:.2f}%

---

請依照下列格式撰寫：

一、近期美元匯率走勢

二、市場影響因素

三、企業可能面臨的匯率風險

四、建議採用之避險工具

例如：

- 遠期外匯
- 自然避險
- 分批換匯
- 外幣存款
- 選擇權（可簡述）

五、結論

請使用正式銀行授信分析報告的寫法。

不要使用條列式。

以完整段落撰寫。
"""

    OUTPUT_FILE.write_text(prompt, encoding="utf-8")

    print("=" * 60)
    print("Prompt 已建立")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()