#!/usr/bin/env python3
"""Extended HK Blue Chip Momentum Backtest with 20 stocks"""

import json
import os
from collections import defaultdict

def load_json(path):
    try:
        with open(path, 'r') as f:
            return json.load(f)
    except: return None

# Load all available stock data (correct format)
stocks_data = {
    '腾讯': load_json('/workspace/data/price_0700_HK_4e2.json'),
    '阿里': load_json('/workspace/data/price_9988_HK_437.json'),
    '中移动': load_json('/workspace/data/price_0941_HK_dde.json'),
    '友邦': load_json('/workspace/data/price_1299_HK_c52.json'),
    '汇丰': load_json('/workspace/data/price_0005_HK_507.json'),
    '工行': load_json('/workspace/data/price_0939_HK_870.json'),
    '平保': load_json('/workspace/data/price_2318_HK_be6.json'),
    '港交所': load_json('/workspace/data/price_0388_HK_652.json'),
    '小米': load_json('/workspace/data/price_1810_HK_437.json'),
    '京东': load_json('/workspace/data/price_9618_HK_38b.json'),
    '美团': load_json('/workspace/data/price_3690_HK_05f.json'),
    '网易': load_json('/workspace/data/price_9999_HK_b2c.json'),
    '百度': load_json('/workspace/data/price_9888_HK_21c.json'),
    '中海油': load_json('/workspace/data/price_0883_HK_7e6.json'),
    '新鸿基': load_json('/workspace/data/price_0016_HK_f38.json'),
    '长实': load_json('/workspace/data/price_1113_HK_325.json'),
    '电能': load_json('/workspace/data/price_0006_HK_297.json'),
    '长和': load_json('/workspace/data/price_0001_HK_796.json'),
    '银娱': load_json('/workspace/data/price_0027_HK_7d8.json'),
}

# Filter out failed loads
stocks_data = {k: v for k, v in stocks_data.items() if v and v.get('data', {}).get('prices')}
print(f"Successfully loaded {len(stocks_data)} stocks\n")

# Extract monthly data - correct format
def get_monthly_returns(name, data):
    monthly = {}
    prices = data.get('data', {}).get('prices', [])
    for p in prices:
        date = p.get('date', '')
        open_price = p.get('open')
        close_price = p.get('close')
        if date and open_price and close_price:
            month_key = date[:7]  # YYYY-MM
            if month_key not in monthly:
                monthly[month_key] = {'open': open_price, 'close': close_price}
    return monthly

# Build monthly returns for each stock
stock_monthly = {}
for name, data in stocks_data.items():
    monthly = get_monthly_returns(name, data)
    if monthly:
        stock_monthly[name] = monthly
        print(f"  {name}: {len(monthly)} months")

print(f"\nTotal stocks with data: {len(stock_monthly)}")

# Calculate monthly returns
def calc_returns(name, monthly):
    returns = {}
    months = sorted(monthly.keys())
    for i in range(1, len(months)):
        prev_close = monthly[months[i-1]]['close']
        curr_close = monthly[months[i]]['close']
        if prev_close > 0:
            returns[months[i]] = (curr_close - prev_close) / prev_close * 100
    return returns

stock_returns = {name: calc_returns(name, data) for name, data in stock_monthly.items()}

# Get all unique months
all_months = set()
for returns in stock_returns.values():
    all_months.update(returns.keys())
all_months = sorted(all_months)

if not all_months:
    print("ERROR: No monthly data found!")
    exit(1)

# Backtest: Select top 2 performers each month
print(f"\nRunning momentum backtest from {all_months[0]} to {all_months[-1]}...")

portfolio = 100.0
cumulative = 100.0
transactions = []
monthly_results = []
wins = 0

for month in all_months:
    # Calculate returns for all stocks that have data for this month
    month_returns = []
    for name, returns in stock_returns.items():
        if month in returns:
            month_returns.append((name, returns[month]))

    if len(month_returns) < 2:
        continue

    # Sort by return (descending)
    month_returns.sort(key=lambda x: x[1], reverse=True)
    top1_name, top1_ret = month_returns[0]
    top2_name, top2_ret = month_returns[1]

    # Calculate portfolio return (equal weight)
    port_ret = (top1_ret + top2_ret) / 2
    cumulative = cumulative * (1 + port_ret / 100)

    if port_ret > 0:
        wins += 1

    monthly_results.append({
        'month': month,
        'top1': top1_name,
        'top1_ret': top1_ret,
        'top2': top2_name,
        'top2_ret': top2_ret,
        'port_ret': port_ret,
        'cumulative': cumulative
    })

# Summary
total_months = len(monthly_results)
win_rate = (wins / total_months * 100) if total_months > 0 else 0
total_return = cumulative - 100
annual_return = ((cumulative / 100) ** (12 / total_months) - 1) * 100 if total_months > 0 else 0

print(f"\n{'='*60}")
print("EXTENDED HK BLUE CHIP MOMENTUM BACKTEST RESULTS")
print(f"{'='*60}")
print(f"Stocks analyzed: {len(stock_monthly)}")
print(f"Period: {all_months[0]} to {all_months[-1]}")
print(f"Total months traded: {total_months}")
print(f"\nPerformance:")
print(f"  Total Return: +{total_return:.2f}%")
print(f"  Final Portfolio: {cumulative:.2f}")
print(f"  Annual Return (CAGR): +{annual_return:.2f}%")
print(f"  Win Rate: {win_rate:.1f}%")

# Top performers
print(f"\n{'='*60}")
print("INDIVIDUAL STOCK 8-YEAR RETURNS")
print(f"{'='*60}")
stock_totals = {}
for name, data in stock_monthly.items():
    if len(data) >= 12:  # At least 1 year
        sorted_months = sorted(data.keys())
        first_close = data[sorted_months[0]]['close']
        last_close = data[sorted_months[-1]]['close']
        total_ret = (last_close - first_close) / first_close * 100
        stock_totals[name] = total_ret

sorted_stocks = sorted(stock_totals.items(), key=lambda x: x[1], reverse=True)
for name, ret in sorted_stocks:
    months = len(stock_monthly[name])
    print(f"  {name:8}: {ret:>+8.2f}% ({months} months)")

# Save results
results = {
    'summary': {
        'stocks_analyzed': len(stock_monthly),
        'total_months': total_months,
        'total_return': total_return,
        'final_value': cumulative,
        'annual_return': annual_return,
        'win_rate': win_rate
    },
    'monthly_results': monthly_results,
    'stock_totals': stock_totals
}

with open('/workspace/data/extended_backtest_results.json', 'w') as f:
    json.dump(results, f, indent=2)

print(f"\n{'='*60}")
print("Results saved to: /workspace/data/extended_backtest_results.json")
print(f"{'='*60}")