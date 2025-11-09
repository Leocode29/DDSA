import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("mysql+mysqlconnector://root:Root@localhost/stocks_db")


def load_prices():
    df = pd.read_sql("SELECT Stock, Date, Close, Volume FROM stock_prices", engine)
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values(['Stock', 'Date'])
    return df

def load_summary():
    return pd.read_sql("SELECT * FROM stock_summary", engine)

def load_sector():
    # sector.csv must contain: Stock, Sector
    return pd.read_csv(r"csv/sector.csv")

# 1️⃣ **Key Metrics**
def key_metrics():
    summary = load_summary()
    prices = load_prices()

    top_10_green = summary.sort_values("One_Year_Return", ascending=False).head(10)
    top_10_loss = summary.sort_values("One_Year_Return", ascending=True).head(10)

    summary['Performance'] = summary['One_Year_Return'].apply(lambda x: "Green" if x > 0 else "Red")
    total_green = (summary['Performance'] == "Green").sum()
    total_red = (summary['Performance'] == "Red").sum()

    avg_price = prices['Close'].mean()
    avg_volume = prices['Volume'].mean()

    market_summary = {
        "Total Green Stocks": total_green,
        "Total Red Stocks": total_red,
        "Average Price": round(avg_price, 2),
        "Average Volume": round(avg_volume, 2)
    }

    return top_10_green, top_10_loss, market_summary

# 2️⃣ **Volatility Analysis**
def volatility_analysis():
    df = load_prices()
    df['Daily_Return'] = df.groupby('Stock')['Close'].pct_change()
    vol = df.groupby('Stock')['Daily_Return'].std().dropna()
    top_vol = vol.sort_values(ascending=False).head(10)
    return top_vol.reset_index(name="Volatility")

# 3️⃣ **Cumulative Return Over Time**
def cumulative_returns():
    df = load_prices()
    df['Daily_Return'] = df.groupby('Stock')['Close'].pct_change()
    df['Cumulative_Return'] = df.groupby('Stock')['Daily_Return'].transform(lambda x: (1 + x).cumprod() - 1)
    final = df.groupby('Stock')['Cumulative_Return'].last().sort_values(ascending=False)
    top_5 = final.head(5).index
    return df[df['Stock'].isin(top_5)]

# 4️⃣ **Sector-wise Performance**
def sector_performance():
    summary = load_summary()
    sector = load_sector()
    merged = summary.merge(sector, on="Stock", how="left")
    sector_avg = merged.groupby('Sector')['One_Year_Return'].mean().reset_index()
    return sector_avg

# 5️⃣ **Stock Price Correlation**
def correlation_matrix():
    df = load_prices()
    pivot = df.pivot(index='Date', columns='Stock', values='Close')
    corr = pivot.corr()
    return corr

# 6️⃣ **Top 5 Gainers & Losers (Monthly)**
def monthly_gainers_losers():
    df = load_prices()
    df['Month'] = df['Date'].dt.to_period('M')
    df['Month_Return'] = df.groupby('Stock')['Close'].pct_change()

    monthly = df.groupby(['Month', 'Stock'])['Month_Return'].last().reset_index()

    return monthly