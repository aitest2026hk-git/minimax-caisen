#!/usr/bin/env python3
"""Regenerate transactions with correct OPEN (buy) and CLOSE (sell) prices from daily data"""

import json
import os
from collections import defaultdict

def load_json(path):
    try:
        with open(path, 'r') as f:
            return json.load(f)
    except: return None

# Stock mapping (ticker suffix)
stocks = {
    '腾讯': '0700.HK',
    '阿里': '9988.HK',
    '中移动': '0941.HK',
    '友邦': '1299.HK',
    '汇丰': '0005.HK',
    '工行': '0939.HK',
    '平保': '2318.HK',
    '港交所': '0388.HK',
    '小米': '1810.HK',
    '京东': '9618.HK',
    '美团': '3690.HK',
    '网易': '9999.HK',
    '百度': '9888.HK',
    '中海油': '0883.HK',
    '新鸿基': '0016.HK',
    '长实': '1113.HK',
    '电能': '0006.HK',
    '长和': '0001.HK',
    '银娱': '0027.HK',
}

# Find daily price files for each stock
def find_daily_file(ticker):
    ticker_clean = ticker.replace('.HK', '')
    for f in os.listdir('/workspace/data'):
        if ticker_clean in f and '_HK_' in f and 'monthly' not in f:
            data = load_json(f'/workspace/data/{f}')
            if data and 'data' in data and 'prices' in data['data']:
                prices = data['data']['prices']
                # Check if it has daily data (date format YYYY-MM-DD)
                if prices and 'date' in prices[0]:
                    return f'/workspace/data/{f}'
    return None

# Load daily prices
stock_daily = {}
for name, ticker in stocks.items():
    fpath = find_daily_file(ticker)
    if fpath:
        data = load_json(fpath)
        if data:
            prices = data['data']['prices']
            stock_daily[name] = {p['date']: p for p in prices}
            print(f"Loaded {name}: {len(prices)} daily records")

# Get monthly boundaries (first/last trading day)
def get_month_trading_days(prices_dict, year_month):
    """Get first and last trading day of a month"""
    month_prices = {d: p for d, p in prices_dict.items() if d.startswith(year_month)}
    if not month_prices:
        return None, None
    dates = sorted(month_prices.keys())
    return dates[0], dates[-1]

# Load backtest results
with open('/workspace/data/extended_backtest_results.json', 'r') as f:
    results = json.load(f)

# Generate transactions with correct OPEN/CLOSE
transactions = []
tx_id = 1

for month_result in results.get('monthly_results', []):
    month = month_result['month']  # Format: "YYYY-MM"
    top1 = month_result['top1']
    top2 = month_result['top2']

    # Get buy price (OPEN of first trading day) and sell price (CLOSE of last trading day)
    for stock_name, top_stock in [(top1, True), (top2, top1 != top2)]:
        if stock_name not in stock_daily:
            continue

        # Get previous month for momentum calculation (already done in backtest)
        # Current month trading: buy at start, sell at end
        first_day, last_day = get_month_trading_days(stock_daily[stock_name], month)

        if first_day and last_day:
            buy_price = stock_daily[stock_name][first_day]['open']
            sell_price = stock_daily[stock_name][last_day]['close']

            # BUY transaction (first trading day)
            transactions.append({
                'id': tx_id,
                'date': first_day,
                'stock': stock_name,
                'action': 'BUY',
                'price': round(buy_price, 2)
            })
            tx_id += 1

            # SELL transaction (last trading day)
            transactions.append({
                'id': tx_id,
                'date': last_day,
                'stock': stock_name,
                'action': 'SELL',
                'price': round(sell_price, 2)
            })
            tx_id += 1

# Save transactions
with open('/workspace/data/extended_transactions.json', 'w') as f:
    json.dump(transactions, f, indent=2)

print(f"\nGenerated {len(transactions)} transactions with correct OPEN/CLOSE prices")
print("\nFirst 10 transactions:")
for t in transactions[:10]:
    print(f"  {t['id']:4}. {t['date']} | {t['stock']:6} | {t['action']} | HKD {t['price']:.2f}")
print("\nLast 10 transactions:")
for t in transactions[-10:]:
    print(f"  {t['id']:4}. {t['date']} | {t['stock']:6} | {t['action']} | HKD {t['price']:.2f}")