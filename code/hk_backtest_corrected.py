#!/usr/bin/env python3
"""
HSI Blue Chip Monthly Momentum Rotation Backtest (Corrected)
Strategy: Select top 2 based on PREVIOUS month's return, enter at this month's open, exit at this month's close.
Period: 2020-01 to 2026-05 (6 years, with 2018-01 to 2019-12 as warm-up)
"""

import json
from pathlib import Path
from collections import defaultdict

DATA_DIR = Path(__file__).parent.parent / "data"

# HSI Blue Chip Universe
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

# Load monthly OHLC from _raw.json files
def load_monthly(symbol):
    sym = symbol.zfill(4)
    f = DATA_DIR / f"price_{sym}_HK_raw.json"
    if not f.exists():
        return None
    with open(f) as fh:
        data = json.load(fh)
    prices = data.get('data', {}).get('prices', [])
    if not prices:
        return None
    # Build month -> {open, close} mapping
    result = {}
    for bar in prices:
        month = bar['date'][:7]
        if bar.get('open') and bar.get('close') and bar['open'] > 0:
            result[month] = {'open': bar['open'], 'close': bar['close']}
    return result

# Load all stocks
stocks = {}
for symbol, name in HSI_STOCKS.items():
    data = load_monthly(symbol)
    if data and len(data) >= 36:
        stocks[name] = data
        months = sorted(data.keys())
        print(f"  ✅ {name} ({symbol}): {len(data)} months ({months[0]} → {months[-1]})")
    else:
        print(f"  ❌ {name} ({symbol}): {'only ' + str(len(data)) + ' months' if data else 'no data'}")

print(f"\n{'='*90}")
print(f"Loaded {len(stocks)} HSI blue chips")
print(f"{'='*90}")

# Get all months sorted
all_months = sorted(set(m for d in stocks.values() for m in d.keys()))

# Calculate monthly returns for each stock
monthly_returns = {}  # month -> {name: return_pct}
for month in all_months:
    monthly_returns[month] = {}
    for name, data in stocks.items():
        if month in data:
            o, c = data[month]['open'], data[month]['close']
            monthly_returns[month][name] = (c - o) / o * 100

# Backtest: use PREVIOUS month's return to select, enter at this month's open/close
START = '2020-01'
results = []
cumulative = 100.0

for i, month in enumerate(all_months):
    if month < START:
        continue
    
    # Need previous month for selection
    if i == 0:
        continue
    prev_month = all_months[i - 1]
    
    if prev_month not in monthly_returns or month not in monthly_returns:
        continue
    
    # Selection: top 2 from PREVIOUS month
    prev_rets = monthly_returns[prev_month]
    if len(prev_rets) < 2:
        continue
    
    sorted_prev = sorted(prev_rets.items(), key=lambda x: x[1], reverse=True)
    top2_names = [sorted_prev[0][0], sorted_prev[1][0]]
    
    # Execution: this month's return for the selected stocks
    curr_rets = monthly_returns[month]
    port_return = 0
    n_valid = 0
    picks = []
    for name in top2_names:
        if name in curr_rets:
            port_return += curr_rets[name]
            n_valid += 1
            o = stocks[name][month]['open']
            c = stocks[name][month]['close']
            picks.append({
                'name': name,
                'buy': round(o, 2),
                'sell': round(c, 2),
                'ret': round(curr_rets[name], 2)
            })
        else:
            picks.append({'name': name, 'buy': 0, 'sell': 0, 'ret': 0})
    
    if n_valid > 0:
        port_return /= n_valid  # equal weight
    
    cumulative *= (1 + port_return / 100)
    
    # Previous month picks info
    prev_picks = [sorted_prev[0][0], sorted_prev[1][0]]
    prev_rets_val = [round(sorted_prev[0][1], 2), round(sorted_prev[1][1], 2)]
    
    results.append({
        'month': month,
        'signal_month': prev_month,
        'prev_top1': prev_picks[0], 'prev_top1_ret': prev_rets_val[0],
        'prev_top2': prev_picks[1], 'prev_top2_ret': prev_rets_val[1],
        'top1': picks[0]['name'], 'top1_buy': picks[0]['buy'], 'top1_sell': picks[0]['sell'], 'top1_ret': picks[0]['ret'],
        'top2': picks[1]['name'], 'top2_buy': picks[1]['buy'], 'top2_sell': picks[1]['sell'], 'top2_ret': picks[1]['ret'],
        'port_ret': round(port_return, 2),
        'cumulative': round(cumulative, 2)
    })

# ── Output ──
print(f"\n{'='*90}")
print("  HSI BLUE CHIP MOMENTUM ROTATION BACKTEST (NO LOOK-AHEAD BIAS)")
print("  Selection: Previous month's top 2 | Entry: This month's open | Exit: This month's close")
print(f"{'='*90}")

# Yearly summary
print(f"\n📊 YEARLY PERFORMANCE")
print("-" * 65)
years = defaultdict(list)
for r in results:
    years[r['month'][:4]].append(r)

for year in sorted(years.keys()):
    yd = years[year]
    year_start_cum = yd[0]['cumulative'] / (1 + yd[0]['port_ret'] / 100)
    year_ret = (yd[-1]['cumulative'] / year_start_cum - 1) * 100
    wins = sum(1 for r in yd if r['port_ret'] > 0)
    best = max(yd, key=lambda x: x['port_ret'])
    worst = min(yd, key=lambda x: x['port_ret'])
    print(f"  {year}: {year_ret:>+8.1f}%  (win {wins}/{len(yd)})  best: {best['month']}({best['port_ret']:+.1f}%)  worst: {worst['month']}({worst['port_ret']:+.1f}%)")

# Monthly detail
print(f"\n{'='*90}")
print("📋 MONTHLY DETAIL")
print(f"{'='*90}")
print(f"{'Month':<10} {'Selected (prev signal)':<30} {'This Month Execution':<35} {'Port%':>7} {'Cum%':>8}")
print("-" * 90)
for r in results:
    sel = f"{r['prev_top1']}({r['prev_top1_ret']:+.1f}%) + {r['prev_top2']}({r['prev_top2_ret']:+.1f}%)"
    exe = f"{r['top1']} ${r['top1_buy']:.1f}→${r['top1_sell']:.1f}({r['top1_ret']:+.1f}%) | {r['top2']} ${r['top2_buy']:.1f}→${r['top2_sell']:.1f}({r['top2_ret']:+.1f}%)"
    print(f"{r['month']:<10} {sel:<30} {exe:<35} {r['port_ret']:>+7.2f} {r['cumulative']:>+8.1f}")

# Overall summary
total_return = cumulative - 100
n_years = len(results) / 12
annual_return = ((cumulative / 100) ** (1 / n_years) - 1) * 100
wins = sum(1 for r in results if r['port_ret'] > 0)
best = max(results, key=lambda x: x['port_ret'])
worst = min(results, key=lambda x: x['port_ret'])

# Max drawdown
peak = 0
max_dd = 0
for r in results:
    if r['cumulative'] > peak:
        peak = r['cumulative']
    dd = (peak - r['cumulative']) / peak * 100
    if dd > max_dd:
        max_dd = dd

# Sharpe ratio (monthly)
import statistics
port_returns = [r['port_ret'] for r in results]
avg_ret = statistics.mean(port_returns)
std_ret = statistics.stdev(port_returns) if len(port_returns) > 1 else 1
sharpe = (avg_ret / std_ret) * (12 ** 0.5) if std_ret > 0 else 0

print(f"\n{'='*90}")
print("📈 OVERALL SUMMARY (2020-01 to 2026-05)")
print(f"{'='*90}")
print(f"  Period:            {results[0]['month']} → {results[-1]['month']} ({len(results)} months)")
print(f"  Stocks tracked:    {len(stocks)} HSI blue chips")
print(f"  Total Return:      {total_return:+,.1f}%")
print(f"  Final Value:       ${cumulative:,.1f} (from $100)")
print(f"  Annualized Return: {annual_return:+.1f}%")
print(f"  Win Rate:          {wins}/{len(results)} ({wins/len(results)*100:.1f}%)")
print(f"  Best Month:        {best['month']} ({best['port_ret']:+.1f}%) — selected: {best['prev_top1']}+{best['prev_top2']}, executed: {best['top1']}+{best['top2']}")
print(f"  Worst Month:       {worst['month']} ({worst['port_ret']:+.1f}%) — selected: {worst['prev_top1']}+{worst['prev_top2']}, executed: {worst['top1']}+{worst['top2']}")
print(f"  Max Drawdown:      {max_dd:.1f}%")
print(f"  Sharpe Ratio:      {sharpe:.2f} (annualized)")
print(f"  Avg Monthly Ret:   {avg_ret:+.2f}%")
print(f"  Monthly Std Dev:   {std_ret:.2f}%")

# Stock leaderboard (how often selected)
from collections import Counter
selection_count = Counter()
selection_return = defaultdict(list)
for r in results:
    for name in [r['top1'], r['top2']]:
        selection_count[name] += 1
        # Find its return that month
        if name == r['top1']:
            selection_return[name].append(r['top1_ret'])
        else:
            selection_return[name].append(r['top2_ret'])

print(f"\n{'='*90}")
print("🏆 STOCK LEADERBOARD (most selected)")
print(f"{'='*90}")
for name, count in selection_count.most_common(10):
    avg = statistics.mean(selection_return[name])
    print(f"  {name:<12}: selected {count} times, avg return when selected: {avg:+.2f}%")

# Save JSON
output = {
    'strategy': 'Momentum rotation: select top 2 by previous month return, buy open sell close current month',
    'summary': {
        'period': f"{results[0]['month']} → {results[-1]['month']}",
        'months': len(results),
        'stocks_tracked': len(stocks),
        'total_return': round(total_return, 2),
        'annual_return': round(annual_return, 2),
        'win_rate': round(wins / len(results) * 100, 1),
        'max_drawdown': round(max_dd, 2),
        'sharpe_ratio': round(sharpe, 2),
        'best_month': best['month'], 'best_return': best['port_ret'],
        'worst_month': worst['month'], 'worst_return': worst['port_ret'],
        'final_value': round(cumulative, 2)
    },
    'monthly_results': results,
    'selection_stats': {k: {'count': v, 'avg_ret': round(statistics.mean(selection_return[k]), 2)} 
                        for k, v in selection_count.most_common()},
    'universe': list(stocks.keys())
}

with open(DATA_DIR / 'hsi_bluechip_backtest_corrected.json', 'w', encoding='utf-8') as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print(f"\n✅ Results saved to data/hsi_bluechip_backtest_corrected.json")
