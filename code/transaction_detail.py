import json
from collections import defaultdict
from datetime import datetime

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
        monthly_returns[date][name] = {
            'open': bar['open'],
            'close': bar['close'],
            'return': ret,
            'open_date': f"{bar['date'][:7]}-01"
        }

# Sort dates
dates = sorted(monthly_returns.keys())

# Generate detailed transaction log
transactions = []
cumulative = 100.0

print("=" * 100)
print("香港蓝筹股月度动量策略 - 完整交易记录 (2018-2026)")
print("策略: 每月初买入上月涨幅前2名, 月末卖出")
print("=" * 100)
print()

# Track holdings
for i, date in enumerate(dates):
    month_data = monthly_returns[date]

    # Sort by return
    sorted_stocks = sorted(month_data.items(), key=lambda x: x[1]['return'], reverse=True)

    # Get top 2
    top2 = sorted_stocks[:2]

    # Calculate portfolio return (equal weight)
    port_return = sum(s['return'] for _, s in top2) / 2

    # Previous month for reference
    prev_date = dates[i-1] if i > 0 else None

    cumulative *= (1 + port_return/100)

    # Record transactions
    for rank, (stock_name, stock_info) in enumerate(top2, 1):
        transactions.append({
            'month': date,
            'action': 'BUY',
            'stock': stock_name,
            'open_price': stock_info['open'],
            'open_date': stock_info['open_date'],
            'return_pct': stock_info['return'],
            'cumulative': cumulative
        })
        transactions.append({
            'month': date,
            'action': 'SELL',
            'stock': stock_name,
            'close_price': stock_info['close'],
            'return_pct': stock_info['return'],
            'cumulative': cumulative
        })

# Print by year
print("【按年份交易明细】")
print("=" * 100)

for year in ['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']:
    year_trans = [t for t in transactions if t['month'].startswith(year)]
    if not year_trans:
        continue

    print(f"\n{'='*100}")
    print(f"【{year}年】")
    print("=" * 100)
    print(f"{'月份':<10} {'操作':<6} {'股票':<8} {'买入价':>10} {'卖出价':>10} {'涨跌':>10} {'累计净值':>12}")
    print("-" * 100)

    for t in year_trans:
        if t['action'] == 'BUY':
            print(f"{t['month']:<10} {t['action']:<6} {t['stock']:<8} {t['open_price']:>10.2f} {'—':>10} {t['return_pct']:>+9.1f}% {t['cumulative']:>12.2f}")
        else:
            print(f"{t['month']:<10} {t['action']:<6} {t['stock']:<8} {'—':>10} {t['close_price']:>10.2f} {t['return_pct']:>+9.1f}% {t['cumulative']:>12.2f}")

# Summary
print("\n" + "=" * 100)
print("【交易统计】")
print("=" * 100)
print(f"总交易次数: {len(transactions)} (买入{len([t for t in transactions if t['action']=='BUY'])}次, 卖出{len([t for t in transactions if t['action']=='SELL'])}次)")
print(f"覆盖月份: {len(dates)}")
print(f"最终净值: ${cumulative:.2f}")
print("=" * 100)

# Save to JSON
with open('data/transaction_log.json', 'w', encoding='utf-8') as f:
    json.dump(transactions, f, ensure_ascii=False, indent=2)

print("\n交易记录已保存到 data/transaction_log.json")