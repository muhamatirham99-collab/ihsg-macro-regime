import pandas as pd
import yfinance as yf

def fetch_market_snapshot(period: str = "6mo") -> pd.DataFrame:
    tickers = {"ihsg": "^JKSE", "usdidr": "USDIDR=X"}
    frames = {}
    for name, sym in tickers.items():
        df = yf.download(sym, period=period, auto_adjust=True, progress=False)
        if not df.empty:
            frames[name] = df["Close"].squeeze()
    return pd.DataFrame(frames).dropna(how="all")

if __name__ == "__main__":
    snap = fetch_market_snapshot()
    print(snap.tail())