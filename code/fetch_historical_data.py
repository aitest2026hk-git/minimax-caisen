#!/usr/bin/env python3
"""
Fetch historical stock data from Yahoo Finance
Fetches 5 years of unadjusted data for Cai Sen technical analysis
Fixed symbol formats for Yahoo Finance
"""

import yfinance as yf
import pandas as pd
import json
from datetime import datetime
from pathlib import Path

# Target stocks with CORRECT Yahoo Finance symbols (no leading zeros)
STOCKS = {
    "^HSI": ("Hang Seng Index", "^HSI"),
    "3690.HK": ("Meituan", "3690.HK"),
    "2318.HK": ("China Ping An", "2318.HK"),
    "1880.HK": ("China Duty Free", "1880.HK"),
    "9988.HK": ("Alibaba Group", "9988.HK"),
    "1299.HK": ("AIA Group", "1299.HK"),
    "1810.HK": ("Xiaomi Corporation", "1810.HK"),
    "1398.HK": ("ICBC", "1398.HK"),
    "1211.HK": ("BYD Company", "1211.HK"),
    "981.HK": ("SMIC", "981.HK"),
    "3988.HK": ("Bank of China", "3988.HK"),
    "9999.HK": ("NetEase", "9999.HK"),
    "2628.HK": ("China Life Insurance", "2628.HK"),
    "2899.HK": ("Zijin Mining", "2899.HK"),
    "1024.HK": ("Kuaishou Technology", "1024.HK"),
    "9618.HK": ("JD.com", "9618.HK"),
    "3968.HK": ("China Merchants Bank", "3968.HK"),
    "9961.HK": ("Trip.com Group", "9961.HK"),
    "1088.HK": ("China Shenhua Energy", "1088.HK"),
    "1093.HK": ("CSPC Pharma", "1093.HK"),
    "2269.HK": ("WuXi Biologics", "2269.HK"),
}

def fetch_historical_data(symbol, name, years=5):
    """Fetch historical data for a single stock"""
    print(f"  Fetching {symbol} ({name})...", end=" ", flush=True)
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period=f"{years}y", auto_adjust=False)
        if df is None or df.empty:
            print("No data")
            return None
        print(f"Got {len(df)} rows")
        return df
    except Exception as e:
        print(f"Error: {e}")
        return None

def calculate_technical_indicators(df, symbol):
    """Calculate Cai Sen technical indicators"""
    if df is None or len(df) < 60:
        return None

    data = df.copy()

    # Basic info
    latest = data.iloc[-1]
    prev = data.iloc[-2] if len(data) > 1 else latest

    result = {
        "name": "",
        "symbol": symbol,
        "price": float(latest['Close']),
        "prev_close": float(prev['Close']),
        "open": float(latest['Open']),
        "high": float(latest['High']),
        "low": float(latest['Low']),
        "volume": int(latest['Volume']),
        "adj_close": float(latest.get('Adj Close', latest['Close'])),
        "date": latest.name.strftime("%Y-%m-%d"),
        "intra_high": float(latest['High']),
        "intra_low": float(latest['Low']),
    }

    # 52-week high/low (excluding today)
    data_252 = data.iloc[:-1].tail(252) if len(data) > 1 else data.tail(252)
    result["high_52w"] = float(data_252['High'].max())
    result["low_52w"] = float(data_252['Low'].min())
    result["avg_volume_20d"] = int(data['Volume'].tail(20).mean())

    # Moving averages
    data['MA5'] = data['Close'].rolling(5).mean()
    data['MA20'] = data['Close'].rolling(20).mean()
    data['MA60'] = data['Close'].rolling(60).mean()
    data['MA120'] = data['Close'].rolling(120).mean()

    # Exponentially weighted moving average
    data['EMA12'] = data['Close'].ewm(span=12, adjust=False).mean()
    data['EMA26'] = data['Close'].ewm(span=26, adjust=False).mean()

    # MACD
    data['MACD'] = data['EMA12'] - data['EMA26']
    data['Signal'] = data['MACD'].ewm(span=9, adjust=False).mean()
    data['Histogram'] = data['MACD'] - data['Signal']

    # RSI (14)
    delta = data['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
    rs = gain / loss
    data['RSI'] = 100 - (100 / (1 + rs))

    # Bollinger Bands (20)
    data['BB_MID'] = data['Close'].rolling(20).mean()
    data['BB_STD'] = data['Close'].rolling(20).std()
    data['BB_UPPER'] = data['BB_MID'] + 2 * data['BB_STD']
    data['BB_LOWER'] = data['BB_MID'] - 2 * data['BB_STD']

    # Average True Range
    high_low = data['High'] - data['Low']
    high_close = (data['High'] - data['Close'].shift()).abs()
    low_close = (data['Low'] - data['Close'].shift()).abs()
    true_range = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    data['ATR'] = true_range.rolling(14).mean()

    # Volume indicators
    data['VOL_MA20'] = data['Volume'].rolling(20).mean()
    result["volume_ratio"] = round(result["volume"] / result["avg_volume_20d"], 2) if result["avg_volume_20d"] > 0 else 1.0

    # Latest indicators
    latest_row = data.iloc[-1]
    result["MA5"] = float(latest_row['MA5']) if pd.notna(latest_row['MA5']) else None
    result["MA20"] = float(latest_row['MA20']) if pd.notna(latest_row['MA20']) else None
    result["MA60"] = float(latest_row['MA60']) if pd.notna(latest_row['MA60']) else None
    result["MA120"] = float(latest_row['MA120']) if pd.notna(latest_row['MA120']) else None
    result["RSI"] = float(latest_row['RSI']) if pd.notna(latest_row['RSI']) else None
    result["MACD"] = float(latest_row['MACD']) if pd.notna(latest_row['MACD']) else None
    result["Signal"] = float(latest_row['Signal']) if pd.notna(latest_row['Signal']) else None
    result["BB_UPPER"] = float(latest_row['BB_UPPER']) if pd.notna(latest_row['BB_UPPER']) else None
    result["BB_LOWER"] = float(latest_row['BB_LOWER']) if pd.notna(latest_row['BB_LOWER']) else None
    result["BB_MID"] = float(latest_row['BB_MID']) if pd.notna(latest_row['BB_MID']) else None
    result["ATR"] = float(latest_row['ATR']) if pd.notna(latest_row['ATR']) else None

    # Position analysis
    result["from_high_pct"] = round(((result["high_52w"] - result["price"]) / result["high_52w"]) * 100, 2)
    result["from_low_pct"] = round(((result["price"] - result["low_52w"]) / result["low_52w"]) * 100, 2)
    result["change_pct"] = round(((result["price"] - result["prev_close"]) / result["prev_close"]) * 100, 2)

    # Store raw data for pattern analysis (last 120 days)
    data_for_pattern = data.tail(120).copy()
    data_for_pattern['Date'] = data_for_pattern.index.strftime('%Y-%m-%d')
    historical_list = []
    for idx, row in data_for_pattern.iterrows():
        historical_list.append({
            'Date': idx.strftime('%Y-%m-%d'),
            'Open': float(row['Open']),
            'High': float(row['High']),
            'Low': float(row['Low']),
            'Close': float(row['Close']),
            'Volume': int(row['Volume']),
            'MA20': float(row['MA20']) if pd.notna(row.get('MA20')) else None,
            'RSI': float(row['RSI']) if pd.notna(row.get('RSI')) else None,
        })
    result["historical_data"] = historical_list

    return result

def main():
    print("=" * 60)
    print("Fetching 5-Year Historical Data from Yahoo Finance")
    print("=" * 60)

    all_data = {}

    for symbol, (name, yf_symbol) in STOCKS.items():
        df = fetch_historical_data(symbol, name, years=5)
        if df is not None:
            indicators = calculate_technical_indicators(df, symbol)
            if indicators:
                indicators["name"] = name
                all_data[symbol] = indicators

    # Save to JSON
    output_dir = Path("/workspace/data")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "historical_raw_data.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_data, f, indent=2, default=str, ensure_ascii=False)

    print(f"\nSaved {len(all_data)} stocks to {output_file}")

    # Print summary
    print("\n" + "=" * 60)
    print("DATA SUMMARY")
    print("=" * 60)
    for symbol, data in all_data.items():
        rsi = f"{data.get('RSI', 'N/A'):.1f}" if data.get('RSI') else 'N/A'
        print(f"{symbol}: ${data['price']:.2f} ({data['change_pct']:+.2f}%) | RSI: {rsi} | Vol Ratio: {data.get('volume_ratio', 1):.1f}x | 52W High: ${data.get('high_52w', 0):.2f} | 52W Low: ${data.get('low_52w', 0):.2f}")

    return all_data

if __name__ == "__main__":
    main()
