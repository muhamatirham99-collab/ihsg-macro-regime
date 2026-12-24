from pathlib import Path
import pandas as pd
import yfinance as yf

def fetch_market_snapshot(period: str = "1y") -> pd.DataFrame:
    tickers = {"ihsg": "^JKSE", "usdidr": "USDIDR=X"}
    frames = {}
    for name, sym in tickers.items():
        df = yf.download(sym, period=period, auto_adjust=True, progress=False)
        if not df.empty:
            frames[name] = df["Close"].squeeze()
    out = pd.DataFrame(frames).dropna(how="all")
    out["ihsg_ret_1m"] = out["ihsg"].pct_change(21)
    out["usdidr_ret_1m"] = out["usdidr"].pct_change(21)
    return out

if __name__ == "__main__":
    snap = fetch_market_snapshot()
    Path("data").mkdir(exist_ok=True)
    snap.to_csv("data/market_snapshot.csv")
    print(snap.tail())
