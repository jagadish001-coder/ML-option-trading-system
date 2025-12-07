import os
import yfinance as yf
import datetime


symbol = "^NSEI"  
intervals = ["1m", "5m", "15m", "1d"]  
output_base = "../data/raw"  


for interval in intervals:
    folder = os.path.join(output_base, interval.replace("1d","daily"))
    os.makedirs(folder, exist_ok=True)


for interval in intervals:
    folder = os.path.join(output_base, interval.replace("1d","daily"))
    print(f"Downloading {interval} data for {symbol}...")
    

    if interval == "1m":
        start = datetime.datetime.now() - datetime.timedelta(days=7)
    else:
        start = None
    
    data = yf.download(
        tickers=symbol,
        period="60d" if interval != "1m" else None,
        interval=interval,
        start=start,
        progress=False
    )

    if not data.empty:
        file_path = os.path.join(folder, f"{symbol}_{interval}.csv")
        data.to_csv(file_path)
        print(f"Saved: {file_path}")
    else:
        print(f"No data for {interval}")
