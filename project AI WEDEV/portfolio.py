import pandas as pd
import yfinance as yf

def portfolio_summary():
    try:
        df = pd.read_csv("data/portfolio.csv")
        
        # Fill current_price
        for index, row in df.iterrows():
            symbol = row['symbol']
            if pd.isna(symbol) or symbol == '':
                continue
            try:
                current_price = float(yf.Ticker(symbol).history(period="1d")["Close"].iloc[-1])
                df.at[index, 'current_price'] = current_price
            except:
                df.at[index, 'current_price'] = row['buy_price']  # fallback
        
        # Calculate profit for each
        df['profit'] = (df['current_price'] - df['buy_price']) * df['quantity']
        
        total_profit = df['profit'].sum()
        
        return df, total_profit
    except:
        return pd.DataFrame(), 0