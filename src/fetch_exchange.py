import pandas as pd
from pathlib import Path

URL = "https://rate.bot.com.tw/xrt/quote/ltm/USD?Lang=zh-TW"

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)


def main():

    print("下載近三個月美元歷史匯率...")

    df = pd.read_html(URL)[0]

    # 將 MultiIndex 攤平成單層欄位
    df.columns = [
        "Date",
        "Currency",
        "CashBuy",
        "CashSell",
        "SpotBuy",
        "SpotSell",
        "Col6",
        "Col7",
        "Col8",
    ]

    # 保留需要的欄位
    df = df[
        [
            "Date",
            "CashBuy",
            "CashSell",
            "SpotBuy",
            "SpotSell",
        ]
    ]

    # 日期格式
    df["Date"] = pd.to_datetime(df["Date"])

    # 數值格式
    numeric_cols = [
        "CashBuy",
        "CashSell",
        "SpotBuy",
        "SpotSell",
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col])

    # 依日期排序（舊→新）
    df = df.sort_values("Date")

    filename = DATA_DIR / "usd_history.csv"

    df.to_csv(
        filename,
        index=False,
        encoding="utf-8-sig",
    )

    print(df.head())

    print()
    print("=" * 50)
    print(f"共 {len(df)} 筆資料")
    print(f"已儲存：{filename}")


if __name__ == "__main__":
    main()