from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# 資料檔
DATA_FILE = Path("data/usd_history.csv")

# 圖片輸出資料夾
CHART_DIR = Path("charts")
CHART_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = CHART_DIR / "usd_trend.png"


def main():
    # 讀取資料
    df = pd.read_csv(DATA_FILE)

    # 日期格式
    df["Date"] = pd.to_datetime(df["Date"])

    # 日期排序
    df = df.sort_values("Date")

    # 計算移動平均
    df["MA5"] = df["SpotBuy"].rolling(5).mean()
    df["MA20"] = df["SpotBuy"].rolling(20).mean()

    # 建立圖表
    plt.figure(figsize=(12, 6))

    plt.plot(df["Date"], df["SpotBuy"], label="Spot Buy")
    plt.plot(df["Date"], df["MA5"], label="MA5")
    plt.plot(df["Date"], df["MA20"], label="MA20")

    plt.title("USD Spot Buy Trend (Last 3 Months)")
    plt.xlabel("Date")
    plt.ylabel("Exchange Rate")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(OUTPUT_FILE, dpi=300)

    plt.close()

    print("=" * 50)
    print("圖表建立完成")
    print(f"輸出位置：{OUTPUT_FILE}")


if __name__ == "__main__":
    main()