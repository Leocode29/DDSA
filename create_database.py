import pandas as pd
from sqlalchemy import create_engine

# Database connection
engine = create_engine("mysql+pymysql://root:Root@localhost/stocks_db")

def stock_summary():
    # Load data from stock_prices
    df = pd.read_sql("SELECT Stock, Date, Close FROM stock_prices", engine)

    if df.empty:
        print("⚠️ No stock price data found. Summary cannot be generated.")
        return

    # Ensure date is proper
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df = df.dropna(subset=['Date', 'Close'])

    # Sort by Date
    df = df.sort_values('Date')

    # Calculate summary
    summary = df.groupby('Stock').agg(
        Start_Price=('Close', lambda x: x.iloc[0]),
        End_Price=('Close', lambda x: x.iloc[-1])
    ).reset_index()

    summary['One_Year_Return'] = ((summary['End_Price'] - summary['Start_Price']) / summary['Start_Price']) * 100

    # Save to MySQL table (lowercase table name)
    summary.to_sql("stock_summary", engine, if_exists="replace", index=False)

    print("✅ stock_summary table updated successfully!")

if __name__ == "__main__":
    stock_summary()
    