
import ccxt
import pandas as pd
import time

# Binance Spot connection (public market data)
exchange = ccxt.binance({
    "enableRateLimit": True
})

SYMBOL = "BTC/USDT"
TIMEFRAME = "1h"
LIMIT = 100

def get_market_data():
    candles = exchange.fetch_ohlcv(
        SYMBOL,
        timeframe=TIMEFRAME,
        limit=LIMIT
    )

    df = pd.DataFrame(
        candles,
        columns=[
            "time", "open", "high",
            "low", "close", "volume"
        ]
    )

    return df

def analyze_market(df):
    df["ema20"] = df["close"].ewm(span=20).mean()
    df["ema50"] = df["close"].ewm(span=50).mean()

    latest = df.iloc[-1]
    previous = df.iloc[-2]

    price = latest["close"]

    if (
        latest["ema20"] > latest["ema50"]
        and price > latest["ema20"]
    ):
        signal = "BUY BIAS"

    elif (
        latest["ema20"] < latest["ema50"]
        and price < latest["ema20"]
    ):
        signal = "SELL BIAS"

    else:
        signal = "NEUTRAL"

    return signal, price

def main():
    print("CRYPTO AI TRADING AGENT STARTED")

    while True:
        try:
            df = get_market_data()
            signal, price = analyze_market(df)

            print("-------------------------")
            print("Symbol:", SYMBOL)
            print("Price:", price)
            print("Signal:", signal)
            print("-------------------------")

        except Exception as error:
            print("Error:", error)

        time.sleep(60)

if __name__ == "__main__":
    main()
