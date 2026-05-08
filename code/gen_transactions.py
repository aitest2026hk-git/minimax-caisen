#!/usr/bin/env python3
"""Generate transaction log with real stock prices"""

import json

def load_json(path):
    try:
        with open(path, 'r') as f:
            return json.load(f)
    except: return None

# Stock mapping
stocks_files = {
    '腾讯': '/workspace/data/price_0700_HK_4e2.json',
    '阿里': '/workspace/data/price_9988_HK_437.json',
    '中移动': '/workspace/data/price_0941_HK_dde.json',
    '友邦': '/workspace/data/price_1299_HK_c52.json',
    '汇丰': '/workspace/data/price_0005_HK_507.json',
    '工行': '/workspace/data/price_0939_HK_870.json',
    '平保': '/workspace/data/price_2318_HK_be6.json',
    '港交所': '/workspace/data/price_0388_HK_652.json',
    '小米': '/workspace/data/price_1810_HK_437.json',
    '京东': '/workspace/data/price_9618_HK_38b.json',
    '美团': '/workspace/data/price_3690_HK_05f.json',
    '网易': '/workspace/data/price_9999_HK_b2c.json',
    '百度': '/workspace/data/price_9888_HK_21c.json',
    '中海油': '/workspace/data/price_0883_HK_7e6.json',
    '新鸿基': '/workspace/data/price_0016_HK_f38.json',
    '长实': '/workspace/data/price_1113_HK_325.json',
    '电能': '/workspace/data/price_0006_HK_297.json',
    '长和': '/workspace/data/price_0001_HK_796.json',
    '银娱': '/workspace/data/price_0027_HK_7d8.json',
}

# Load all stock data
stock_prices = {}
for name, path in stocks_files.items():
    data = load_json(path)
    if data and 'data' in data and 'prices' in data['data']:
        prices = data['data']['prices']
        stock_prices[name] = {p['date'][:7]: p for p in prices}

# Load extended backtest results
with open('/workspace/data/extended_backtest_results.json', 'r') as f:
    results = json.load(f)

# Generate transaction log with real prices
transactions = []
tx_id = 1

for month_result in results.get('monthly_results', []):
    month = month_result['month']
    top1 = month_result['top1']
    top2 = month_result['top2']

    # Get previous month for buy price
    if top1 in stock_prices:
        months = sorted(stock_prices[top1].keys())
        if month in months:
            month_idx = months.index(month)
            if month_idx > 0:
                prev_month = months[month_idx - 1]

                # Buy transactions
                if prev_month in stock_prices[top1]:
                    buy_price1 = stock_prices[top1][prev_month]['close']
                    transactions.append({
                        'id': tx_id,
                        'date': f"{month[:7]}-01",
                        'stock': top1,
                        'action': 'BUY',
                        'price': round(buy_price1, 2)
                    })
                    tx_id += 1

                if top2 in stock_prices and prev_month in stock_prices[top2]:
                    buy_price2 = stock_prices[top2][prev_month]['close']
                    transactions.append({
                        'id': tx_id,
                        'date': f"{month[:7]}-01",
                        'stock': top2,
                        'action': 'BUY',
                        'price': round(buy_price2, 2)
                    })
                    tx_id += 1

                # Sell transactions (end of month)
                if month in stock_prices[top1]:
                    sell_price1 = stock_prices[top1][month]['close']
                    transactions.append({
                        'id': tx_id,
                        'date': f"{month[:7]}-28",
                        'stock': top1,
                        'action': 'SELL',
                        'price': round(sell_price1, 2)
                    })
                    tx_id += 1

                if top2 in stock_prices and month in stock_prices[top2]:
                    sell_price2 = stock_prices[top2][month]['close']
                    transactions.append({
                        'id': tx_id,
                        'date': f"{month[:7]}-28",
                        'stock': top2,
                        'action': 'SELL',
                        'price': round(sell_price2, 2)
                    })
                    tx_id += 1

# Save transactions
with open('/workspace/data/extended_transactions.json', 'w') as f:
    json.dump(transactions, f, indent=2)

print(f"Generated {len(transactions)} transactions")
print("\nSample transactions (first 15):")
for t in transactions[:15]:
    print(f"  {t['id']:4}. {t['date']} | {t['stock']:6} | {t['action']} | HKD {t['price']:.2f}")
print("...")
print(f"\nLast 5 transactions:")
for t in transactions[-5:]:
    print(f"  {t['id']:4}. {t['date']} | {t['stock']:6} | {t['action']} | HKD {t['price']:.2f}")

# Generate HTML table data
print("\n\nGenerating HTML-ready data...")
html_data = []
for t in transactions:
    html_data.append(f"{{id:{t['id']},date:'{t['date']}',stock:'{t['stock']}',action:'{t['action']}',price:{t['price']}}}")

print(f"HTML data snippet: [{','.join(html_data[:5])}...]")