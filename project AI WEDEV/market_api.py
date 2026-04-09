import yfinance as yf


def get_market_data():

    nifty = float(yf.Ticker("^NSEI").history(period="1d")["Close"].iloc[-1])

    sensex = float(yf.Ticker("^BSESN").history(period="1d")["Close"].iloc[-1])

    gold_usd_per_ounce = float(yf.Ticker("GC=F").history(period="1d")["Close"].iloc[-1])

    usd_inr = float(yf.Ticker("INR=X").history(period="1d")["Close"].iloc[-1])

    gold_inr_per_gram = (gold_usd_per_ounce * usd_inr) / 31.1

    bitcoin = float(yf.Ticker("BTC-USD").history(period="1d")["Close"].iloc[-1])

   

    return {
        "Nifty": round(nifty, 2),
        "Sensex": round(sensex, 2),
        "Gold (₹/gram)": round(float(gold_inr_per_gram), 2),
        "Bitcoin": round(bitcoin, 2),
    }