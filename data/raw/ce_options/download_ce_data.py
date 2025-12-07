import os
import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta


SAVE_FOLDER = "../data/raw/ce_options/"
os.makedirs(SAVE_FOLDER, exist_ok=True)

ce_symbols = ["NIFTY23DEC18000CE", "NIFTY23DEC18100CE"]  

end_date = datetime.today()
start_date = end_date - timedelta(days=30)  

for symbol in ce_symbols:
    try:
       
        df = yf.download(symbol, start=start_date, end=end_date, interval="5m")
        if not df.empty:
            file_name = f"{symbol}_{datetime.today().strftime('%Y%m%d')}.csv"
            df.to_csv(os.path.join(SAVE_FOLDER, file_name))
            print(f"Saved CE data for {symbol} to {file_name}")
        else:
            print(f"No data for {symbol}")
    except Exception as e:
        print(f"Error downloading {symbol}: {e}")
