--> Stock Market Performance Analysis
--> Overview

This project provides a complete end-to-end stock market analysis pipeline, from data extraction to visualization. It integrates:

Python (ETL + Analysis) For data cleaning, analysis, and database interaction.

MySQL (Data Storage) Contains clean and processed data.

Streamlit (Web Dashboard) Interactive dashboard for real-time analysis.

Power BI (Advanced Visualization & Reporting) Visualizations for stock performance.

The goal is to analyze Nifty 50 stock performance using real or historical price data, visualize trends, assess risk (volatility), and compare sector-wise and correlation-based performance.

-->Project Architecture
Data Source (CSV / API)
        ↓
Python ETL (Data Cleaning + Processing)
        ↓
MySQL Database (stock_prices, stock_summary, sector_data)
        ↓
Streamlit App (Interactive Web Dashboard)
        ↓
Power BI (Analytical Reports & Insights)

-->Setup Instructions
1. Prerequisites

Ensure you have these installed:

Python ≥ 3.10

MySQL Server

Power BI Desktop

Required Python Libraries:

pip install pandas mysql-connector-python sqlalchemy streamlit pymysql matplotlib seaborn

2. Database Setup

Open MySQL and create your database:

CREATE DATABASE stocks_db;
USE stocks_db;


Run your Python database insertion script:

python create_database.py


This script:

Reads data from cleaned_stock_data.csv

Inserts data into MySQL table stock_prices

Generate the summary table:

python stock_summary.py


This script calculates yearly returns and saves them to the stock_summary table.

3. Data Files

Place your CSV files in the csv/ folder:

csv/
 ├── cleaned_stock_data.csv
 └── sector.csv


cleaned_stock_data.csv:
Contains columns → Stock, Date, Open, High, Low, Close, Volume

sector.csv:
Maps each stock to a sector → Stock, Sector

4. Streamlit Dashboard

Run the interactive web dashboard:

streamlit run streamlit_app.py

Features

View Top 10 Best & Worst Performing Stocks

Select any stock to view Close Price Trend

Interactive line charts with dynamic filters

Data fetched directly from MySQL

5. Power BI Dashboard

Use Power BI for advanced visual analytics.

Recommended Data Model

Connect Power BI → MySQL Database (stocks_db)
Tables used:

stock_prices

stock_summary

sector_data

Connectivity Mode

Recommended: Import Mode (for better performance)

For live data: use DirectQuery

Dashboard Pages in Power BI
Page	Visualization	Description
1. Market Overview	Cards + Bar Charts	Overall stock summary, top gainers/losers
2. Volatility Analysis	Bar Chart	Top 10 most volatile stocks
3. Cumulative Return	Line Chart	Long-term growth trend for top stocks
4. Sector Performance	Bar Chart + Treemap	Compare returns by sector
5. Correlation Matrix	Heatmap	Relationship between stock movements
6. Monthly Gainers & Losers	Bar Charts	Month-wise top gainers and losers
DAX Metrics Used in Power BI
Metric	Formula
Daily Return	(Close - PREVIOUSDAY(Close)) / PREVIOUSDAY(Close)
Volatility (StdDev)	STDEVX.P(VALUES('stock_prices'[Date]), 'stock_prices'[Daily Return])
Cumulative Return	PRODUCT(1 + 'stock_prices'[Daily Return]) - 1
Monthly Return	(LASTDATE(Close) - FIRSTDATE(Close)) / FIRSTDATE(Close)
Avg Sector Return	AVERAGEX(VALUES('sector_data'[Sector]), 'stock_summary'[One_Year_Return])

Key Insights Delivered

1. Identify Top & Bottom Performing Stocks
2. Evaluate Volatility (Risk) per stock
3. Compare Cumulative Returns across time
4. Assess Sector-wise Performance
5. Analyze Correlation Matrix for market relationships
6. Track Monthly Gainers & Losers

Folder Structure
DDSA/
 ├── create_database.py
 ├── stock_summary.py
 ├── Analysis.py
 ├── streamlit_app.py
 ├── PowerBI_Dashboard.pbix
 ├── csv/
 │   ├── cleaned_stock_data.csv
 │   └── sector.csv
 └── README.md

Author

Leo Raj
Data Analyst | Business Intelligence | Python + Power BI + SQL
Chennai, India