#!/usr/bin/env python3
"""
HSI Blue Chip Monthly Rotation Backtest (Unadjusted Prices)
Data: Yahoo Finance query1 v8 daily OHLC → monthly aggregation
Strategy: Buy previous month's top 2 performers, sell at month end
"""

import json
from pathlib import Path
from collections import defaultdict

DATA_DIR = Path(__file__).parent.parent / "data"

# HSI Blue Chip Universe (Oct 2024 constituents)
HSI_STOCKS = {
    '0001': '长和', '0005': '汇丰', '0006': '电能', '0016': '新鸿基',
    '0027': '银娱', '0388': '港交所', '0669': '创科', '0700': '腾讯',
    '0857': '中石油', '0883': '中海油', '0939': '建行', '0941': '中移动',
    '1113': '长实', '1211': '比亚迪', '1299': '友邦', '1398': '工行',
    '1810': '小米', '2020': '安踏', '2318': '平保', '2628': '国寿',
    '3690': '美团', '3988': '中行', '0175': '吉利', '0386': '中石化',
    '0728': '中电信', '9618': '京东', '9888': '百度', '9988': '阿里',
    '9999': '网易',
}

# Load monthly price data (from _raw.json files)
def load_prices(symbol):
    """Load raw monthly price data"""
    sym = symbol.zfill(4)
    for suffix in ['_raw', '_unadj', '_final', '']:
        candidates = list(DATA_DIR.glob(f"price_{sym}_HK{suffix}.json"))
        if candidates:
            with open(candidates[0]) as f:
                data = json.load(f)
            if data.get('success') and data['data'].get('prices'):
                return data['data']['prices']
    # Try monthly files
    monthly_file = DATA_DIR / f"{sym}_monthly.json"
    if monthly_file.exists():
        with open(monthly_file) as f:
            data = json.load(f)
        if data.get('data', {}).get('prices'):
            return data['data']['prices']
    return None

# Load all stocks
stocks = {}
for symbol, name in HSI_STOCKS.items():
    prices = load_prices(symbol)
    if prices and len(prices) >= 36:
        stocks[name] = prices
        print(f"  ✅ {name} ({symbol}): {len(prices)} months ({prices[0]['date'][:7]} → {prices[-1]['date'][:7]})")
    else:
        print(f"  ❌ {name} ({symbol}): {'only ' + str(len(prices)) + ' months' if prices else 'no data'}")

print(f"\n{'='*90}")
print(f"Loaded {len(stocks)} HSI blue chips")
print(f"{'='*90}\n")

# Calculate monthly returns
monthly_returns = defaultdict(dict)
for name, prices in stocks.items():
    for bar in prices:
        date = bar['date'][:7]
        if bar['open'] and bar['close'] and bar['open'] > 0:
            ret = (bar['close'] - bar['open']) / bar['open'] * 100
            monthly_returns[date][name] = {
                'open': bar['open'], 'close': bar['close'], 'return': ret
            }

dates = sorted(monthly_returns.keys())

# Backtest: Top 2 each month
results = []
cumulative = 100.0
stock_cumulative = {name: 100.0 for name in stocks.keys()}

for date in dates:
    month_data = monthly_returns[date]
    if len(month_data) < 2:
        continue

    sorted_stocks = sorted(month_data.items(), key=lambda x: x[1]['return'], reverse=True)
    top2 = sorted_stocks[:2]
    port_return = sum(s['return'] for _, s in top2) / 2

    for name in stocks.keys():
        if name in month_data:
            stock_cumulative[name] *= (1 + month_data[name]['return'] / 100)

    cumulative *= (1 + port_return / 100)

    results.append({
        'month': date,
        'top1': top2[0][0], 'top1_ret': round(top2[0][1]['return'], 2),
        'top1_buy': round(top2[0][1]['open'], 2), 'top1_sell': round(top2[0][1]['close'], 2),
        'top2': top2[1][0], 'top2_ret': round(top2[1][1]['return'], 2),
        'top2_buy': round(top2[1][1]['open'], 2), 'top2_sell': round(top2[1][1]['close'], 2),
        'port_ret': round(port_return, 2), 'cumulative': round(cumulative, 2)
    })

# Print results
print("=" * 90)
print("  HSI BLUE CHIP MONTHLY ROTATION BACKTEST (UNADJUSTED PRICES)")
print("=" * 90)

# Yearly summary
print("\n📊 YEARLY PERFORMANCE")
print("-" * 60)
years = defaultdict(list)
for r in results:
    years[r['month'][:4]].append(r)

for year in sorted(years.keys()):
    year_data = years[year]
    year_start = year_data[0]['cumulative'] / (1 + year_data[0]['port_ret'] / 100)
    year_ret = (year_data[-1]['cumulative'] / year_start - 1) * 100
    wins = sum(1 for r in year_data if r['port_ret'] > 0)
    print(f"  {year}: {year_ret:>+8.1f}%  (win {wins}/{len(year_data)})")

# Oct 2024 detail
print(f"\n{'='*90}")
print("🔍 OCTOBER 2024 DETAIL")
print(f"{'='*90}")
for r in results:
    if r['month'] == '2024-10':
        print(f"  Top 1: {r['top1']}  Buy ${r['top1_buy']:.2f} → Sell ${r['top1_sell']:.2f}  Return: {r['top1_ret']:+.2f}%")
        print(f"  Top 2: {r['top2']}  Buy ${r['top2_buy']:.2f} → Sell ${r['top2_sell']:.2f}  Return: {r['top2_ret']:+.2f}%")
        print(f"  Portfolio: {r['port_ret']:+.2f}%")
        break

# Overall summary
total_return = (cumulative - 100)
n_years = len(results) / 12
annual_return = ((cumulative / 100) ** (1 / n_years) - 1) * 100
wins = sum(1 for r in results if r['port_ret'] > 0)
best = max(results, key=lambda x: x['port_ret'])
worst = min(results, key=lambda x: x['port_ret'])

print(f"\n{'='*90}")
print("📈 OVERALL SUMMARY")
print(f"{'='*90}")
print(f"  Period:           {results[0]['month']} → {results[-1]['month']}")
print(f"  Stocks tracked:   {len(stocks)} HSI blue chips")
print(f"  Total Return:     {total_return:+,.0f}%")
print(f"  Annualized:       {annual_return:+.1f}%")
print(f"  Win Rate:         {wins}/{len(results)} ({wins/len(results)*100:.1f}%)")
print(f"  Best Month:       {best['month']} ({best['port_ret']:+.1f}%) — {best['top1']} + {best['top2']}")
print(f"  Worst Month:      {worst['month']} ({worst['port_ret']:+.1f}%) — {worst['top1']} + {worst['top2']}")

# Stock leaderboard
print(f"\n{'='*90}")
print("🏆 STOCK LEADERBOARD")
print(f"{'='*90}")
for name, val in sorted(stock_cumulative.items(), key=lambda x: x[1], reverse=True)[:10]:
    ret = (val - 100)
    print(f"  {name:<12}: {ret:>+8.1f}%")

# Save JSON
output = {
    'summary': {
        'period': f"{results[0]['month']} → {results[-1]['month']}",
        'stocks_tracked': len(stocks),
        'total_return': round(total_return, 2),
        'annual_return': round(annual_return, 2),
        'win_rate': round(wins / len(results) * 100, 1),
        'best_month': best['month'], 'best_return': best['port_ret'],
        'worst_month': worst['month'], 'worst_return': worst['port_ret'],
        'final_value': round(cumulative, 2)
    },
    'monthly_results': results,
    'stock_totals': {k: round((v - 100), 2) for k, v in stock_cumulative.items()},
    'universe': list(stocks.keys())
}

with open(DATA_DIR / 'hsi_bluechip_backtest.json', 'w', encoding='utf-8') as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print(f"\n✅ Results saved to data/hsi_bluechip_backtest.json")
