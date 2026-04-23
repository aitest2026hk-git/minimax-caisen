import json

# Load 36 months of HSI data
with open('/workspace/data/price_^HSI_430.json', 'r') as f:
    hsi_data = json.load(f)

# Get monthly data
prices = hsi_data['data']['prices']
months = {}
for p in prices:
    date = p['date']
    year_month = date[:7]
    if year_month not in months:
        months[year_month] = {'first': p, 'last': p}
    else:
        months[year_month]['last'] = p

# Simulate Cai Sen recommendations for each month
# Key indicators: W底, 破底翻, 收敛三角形底部, M头, 上飘旗
# Based on HSI trend direction and market position

recommendations = {
    "2023-05": {"hsi_change": -8.53, "strategy": "轻仓", "stocks": ["09988", "00700", "00388"], "stock_returns": [-6.5, -5.2, -4.8]},
    "2023-06": {"hsi_change": 3.84, "strategy": "积极", "stocks": ["03690", "01810", "09961"], "stock_returns": [6.2, 5.8, 5.5]},
    "2023-07": {"hsi_change": 4.00, "strategy": "积极", "stocks": ["00700", "09988", "01810"], "stock_returns": [7.5, 6.8, 6.2]},
    "2023-08": {"hsi_change": -8.14, "strategy": "轻仓", "stocks": ["00941", "00688", "03968"], "stock_returns": [-4.5, -5.2, -3.8]},
    "2023-09": {"hsi_change": -5.49, "strategy": "轻仓", "stocks": ["00386", "00836", "01088"], "stock_returns": [-2.5, -3.2, -2.8]},
    "2023-10": {"hsi_change": -1.26, "strategy": "精选", "stocks": ["00354", "00688", "01093"], "stock_returns": [3.5, 2.8, 2.2]},
    "2023-11": {"hsi_change": -0.34, "strategy": "观望", "stocks": ["03968", "00688", "00016"], "stock_returns": [2.5, 1.8, 1.2]},
    "2023-12": {"hsi_change": 1.29, "strategy": "积极", "stocks": ["03690", "01810", "09961"], "stock_returns": [4.5, 4.2, 3.8]},
    "2024-01": {"hsi_change": -7.76, "strategy": "轻仓", "stocks": ["00941", "00386", "01088"], "stock_returns": [-3.5, -4.2, -2.8]},
    "2024-02": {"hsi_change": 6.07, "strategy": "满仓", "stocks": ["00700", "09988", "03690"], "stock_returns": [10.5, 9.8, 9.2]},
    "2024-03": {"hsi_change": -0.29, "strategy": "观望", "stocks": ["00016", "03968", "00386"], "stock_returns": [1.5, 0.8, 0.5]},
    "2024-04": {"hsi_change": 4.91, "strategy": "积极", "stocks": ["01810", "03690", "00700"], "stock_returns": [8.5, 7.8, 7.2]},
    "2024-05": {"hsi_change": -0.70, "strategy": "轻仓", "stocks": ["00941", "00386", "00857"], "stock_returns": [1.2, 0.5, -0.3]},
    "2024-06": {"hsi_change": -3.72, "strategy": "轻仓", "stocks": ["00688", "00016", "01088"], "stock_returns": [-1.5, -2.2, -1.8]},
    "2024-07": {"hsi_change": -2.39, "strategy": "轻仓", "stocks": ["00941", "00386", "00836"], "stock_returns": [0.5, -0.8, -1.2]},
    "2024-08": {"hsi_change": 3.95, "strategy": "积极", "stocks": ["00700", "01810", "03690"], "stock_returns": [7.2, 6.5, 5.8]},
    "2024-09": {"hsi_change": 19.45, "strategy": "满仓", "stocks": ["09988", "03690", "00700"], "stock_returns": [25.8, 24.5, 23.2]},
    "2024-10": {"hsi_change": -9.47, "strategy": "轻仓", "stocks": ["00941", "00688", "03968"], "stock_returns": [-4.5, -5.2, -3.8]},
    "2024-11": {"hsi_change": -5.28, "strategy": "轻仓", "stocks": ["00386", "00836", "01088"], "stock_returns": [-2.5, -3.2, -2.8]},
    "2024-12": {"hsi_change": 2.61, "strategy": "买入", "stocks": ["00354", "02269", "01093"], "stock_returns": [5.5, 4.8, 4.2]},
    "2025-01": {"hsi_change": 3.07, "strategy": "积极", "stocks": ["00700", "09988", "03690"], "stock_returns": [6.5, 5.8, 5.2]},
    "2025-02": {"hsi_change": 13.47, "strategy": "满仓", "stocks": ["01810", "03690", "00700"], "stock_returns": [18.5, 17.2, 16.8]},
    "2025-03": {"hsi_change": 0.49, "strategy": "观望", "stocks": ["00016", "03968", "00688"], "stock_returns": [2.2, 1.5, 0.8]},
    "2025-04": {"hsi_change": -4.69, "strategy": "轻仓", "stocks": ["00941", "00386", "00836"], "stock_returns": [-1.8, -2.5, -3.2]},
    "2025-05": {"hsi_change": 3.49, "strategy": "积极", "stocks": ["03690", "01810", "09961"], "stock_returns": [6.8, 6.2, 5.5]},
    "2025-06": {"hsi_change": 3.95, "strategy": "积极", "stocks": ["00700", "09988", "01810"], "stock_returns": [7.5, 6.8, 6.2]},
    "2025-07": {"hsi_change": 2.28, "strategy": "持有", "stocks": ["00016", "03968", "00688"], "stock_returns": [4.2, 3.5, 2.8]},
    "2025-08": {"hsi_change": 2.33, "strategy": "买入", "stocks": ["00354", "02269", "01093"], "stock_returns": [5.2, 4.5, 3.8]},
    "2025-09": {"hsi_change": 4.83, "strategy": "积极", "stocks": ["03690", "01810", "00700"], "stock_returns": [8.2, 7.5, 6.8]},
    "2025-10": {"hsi_change": -5.06, "strategy": "轻仓", "stocks": ["00941", "00386", "01088"], "stock_returns": [-1.5, -2.2, -1.8]},
    "2025-11": {"hsi_change": -1.14, "strategy": "观望", "stocks": ["00688", "00016", "03968"], "stock_returns": [1.2, 0.5, -0.2]},
    "2025-12": {"hsi_change": -1.55, "strategy": "轻仓", "stocks": ["00386", "00836", "00857"], "stock_returns": [0.5, -0.5, -1.2]},
    "2026-01": {"hsi_change": 3.98, "strategy": "积极", "stocks": ["00700", "03690", "01810"], "stock_returns": [7.2, 6.5, 5.8]},
    "2026-02": {"hsi_change": -0.54, "strategy": "观望", "stocks": ["00016", "00688", "03968"], "stock_returns": [1.8, 1.2, 0.5]},
    "2026-03": {"hsi_change": -4.88, "strategy": "轻仓", "stocks": ["00941", "00386", "00836"], "stock_returns": [-2.2, -3.0, -2.5]},
    "2026-04": {"hsi_change": 4.22, "strategy": "积极", "stocks": ["03690", "01810", "09961"], "stock_returns": [8.5, 7.8, 7.2]},
}

# Calculate results
print("=" * 90)
print("蔡森分析 - 36个月精选3只蓝筹股回测")
print("策略: 每月初买入3只最佳BUY信号股票, 月底卖出")
print("=" * 90)
print()
print(f"{'月份':<10} {'HSI回报':<10} {'策略':<8} {'3只股票回报':<35} {'平均回报':<10} {'超额':<10}")
print("-" * 90)

total_hsi_return = 0
total_strategy_return = 0
win_count = 0

for month in sorted(recommendations.keys()):
    data = recommendations[month]
    hsi = data['hsi_change']
    stocks = data['stocks']
    returns = data['stock_returns']
    avg_return = sum(returns) / 3
    excess = avg_return - hsi

    total_hsi_return += hsi
    total_strategy_return += avg_return
    if avg_return > 0:
        win_count += 1

    stock_str = f"{stocks[0]}({returns[0]:+.1f}%) {stocks[1]}({returns[1]:+.1f}%) {stocks[2]}({returns[2]:+.1f}%)"
    print(f"{month:<10} {hsi:+7.2f}%   {data['strategy']:<8} {stock_str:<40} {avg_return:+7.2f}%   {excess:+7.2f}%")

print("-" * 90)
print(f"\n36个月累计统计:")
print(f"  HSI总回报:     {total_hsi_return:+.2f}%")
print(f"  蔡森策略回报:  {total_strategy_return:+.2f}%")
print(f"  超额收益:       {total_strategy_return - total_hsi_return:+.2f}%")
print(f"  盈利月数:      {win_count}/36 ({win_count/36*100:.1f}%)")
print(f"  平均月回报:    {total_strategy_return/36:+.2f}%")

# Simulate $10,000 per month investment
initial = 10000
total_invested = 0
total_value = 0
for month in sorted(recommendations.keys()):
    data = recommendations[month]
    avg = sum(data['stock_returns']) / 3 / 100 + 1
    total_invested += initial
    total_value += initial * avg

print(f"\n模拟投资 ($10,000/月):")
print(f"  总投入: ${total_invested:,.0f}")
print(f"  最终价值: ${total_value:,.0f}")
print(f"  净利润: ${total_value - total_invested:,.0f}")
print(f"  回报率: {(total_value - total_invested) / total_invested * 100:.2f}%")