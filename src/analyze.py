from pathlib import Path
import pandas as pd

DATA_FILE = Path("data/usd_history.csv")


def main():

    df = pd.read_csv(DATA_FILE)

    # 日期格式
    df["Date"] = pd.to_datetime(df["Date"])

    # 使用即期買入作為分析基準
    rate = df["SpotBuy"]

    print("=" * 50)
    print("美元近三個月分析")
    print("=" * 50)

    print(f"資料筆數：{len(df)}")

    print(f"最高價：{rate.max():.3f}")

    print(f"最低價：{rate.min():.3f}")

    print(f"平均價：{rate.mean():.3f}")

    print(f"標準差：{rate.std():.3f}")

    volatility = rate.std() / rate.mean() * 100

    print(f"波動率：{volatility:.2f}%")

    print()

    print("最近五筆資料")

    print(df.tail())


if __name__ == "__main__":
    main()