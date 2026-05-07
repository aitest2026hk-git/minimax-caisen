import json
from collections import defaultdict

# Load data
def load_json(path):
    with open(path) as f:
        return json.load(f)['data']['prices']

stocks = {
    '腾讯': load_json('data/0700_monthly.json'),
    '阿里': load_json('data/9988_monthly.json'),
    '中移动': load_json('data/0941_monthly.json'),
    '友邦': load_json('data/1299_monthly.json'),
    '汇丰': load_json('data/0005_monthly.json')
}

# Calculate monthly returns
def calc_return(open_p, close_p):
    return (close_p - open_p) / open_p * 100

# Build monthly returns dictionary
monthly_returns = defaultdict(dict)
for name, data in stocks.items():
    for bar in data:
        date = bar['date'][:7]  # YYYY-MM
        ret = calc_return(bar['open'], bar['close'])
        monthly_returns[date][name] = {'open': bar['open'], 'close': bar['close'], 'return': ret}

# Sort dates
dates = sorted(monthly_returns.keys())

# Backtest: Top 2 each month
results = []
cumulative = 100.0
portfolio_values = [100.0]

print("=" * 80)
print("香港蓝筹股月度选股策略回测 (2018-2026)")
print("策略: 每月初买入上月涨幅前2名, 月末卖出")
print("=" * 80)
print()

# Track individual stock performance
stock_cumulative = {name: 100.0 for name in stocks.keys()}

for i, date in enumerate(dates):
    month_data = monthly_returns[date]

    # Sort by return
    sorted_stocks = sorted(month_data.items(), key=lambda x: x[1]['return'], reverse=True)

    # Get top 2
    top2 = sorted_stocks[:2]

    # Calculate portfolio return (equal weight)
    port_return = sum(s['return'] for _, s in top2) / 2

    # Calculate individual stock cumulative
    for name in stocks.keys():
        if name in month_data:
            stock_cumulative[name] *= (1 + month_data[name]['return']/100)

    cumulative *= (1 + port_return/100)
    portfolio_values.append(cumulative)

    results.append({
        'date': date,
        'top1': top2[0][0],
        'top1_return': top2[0][1]['return'],
        'top2': top2[1][0],
        'top2_return': top2[1][1]['return'],
        'port_return': port_return,
        'cumulative': cumulative
    })

# Print summary
print("【年度表现】")
print("-" * 80)

years = defaultdict(list)
for r in results:
    year = r['date'][:4]
    years[year].append(r)

for year in sorted(years.keys()):
    year_data = years[year]
    if year_data:
        year_return = (year_data[-1]['cumulative'] / year_data[0]['cumulative'] - 1) * 100
        print(f"{year}年: 组合收益 {year_return:+.1f}%")

print("-" * 80)
print()

# Print recent 6 months
print("【最近6个月选股详情】")
print("-" * 80)
print(f"{'月份':<10} {'第1名':<6} {'收益':>8} {'第2名':<6} {'收益':>8} {'组合收益':>10}")
print("-" * 80)

for r in results[-6:]:
    print(f"{r['date']:<10} {r['top1']:<6} {r['top1_return']:>+7.1f}% {r['top2']:<6} {r['top2_return']:>+7.1f}% {r['port_return']:>+9.1f}%")

print("-" * 80)
print()

# Final summary
print("【最终结果】")
print("-" * 80)

# Total return
total_return = (cumulative - 100) / 100 * 100
print(f"初始资金: $100")
print(f"最终价值: ${cumulative:.2f}")
print(f"总收益: {total_return:+.1f}%")
print(f"年化收益: {((cumulative/100)**(1/8)-1)*100:+.1f}%")
print()

# Stock individual performance
print("【个股累计表现】")
print("-" * 40)
for name, val in sorted(stock_cumulative.items(), key=lambda x: x[1], reverse=True):
    ret = (val - 100) / 100 * 100
    print(f"{name:<8}: {ret:>+7.1f}% (${val:.2f})")

print("-" * 40)
print()

# Best and worst months
best = max(results, key=lambda x: x['port_return'])
worst = min(results, key=lambda x: x['port_return'])
print(f"最佳月份: {best['date']} ({best['port_return']:+.1f}%)")
print(f"最差月份: {worst['date']} ({worst['port_return']:+.1f}%)")
print()

# Win rate
wins = sum(1 for r in results if r['port_return'] > 0)
print(f"胜率: {wins}/{len(results)} ({wins/len(results)*100:.1f}%)")
print("=" * 80)

# Export to JSON
output = {
    'summary': {
        'total_return': total_return,
        'final_value': cumulative,
        'annual_return': ((cumulative/100)**(1/8)-1)*100,
        'win_rate': wins/len(results)*100,
        'best_month': best['date'],
        'best_return': best['port_return'],
        'worst_month': worst['date'],
        'worst_return': worst['port_return']
    },
    'stock_performance': {k: v for k, v in stock_cumulative.items()},
    'monthly_data': results
}

with open('data/backtest_results.json', 'w', encoding='utf-8') as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print("\n结果已保存到 data/backtest_results.json")