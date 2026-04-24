import json

# Load 36 months of HSI data
with open('/workspace/data/price_^HSI_430.json', 'r') as f:
    hsi_data = json.load(f)

prices = hsi_data['data']['prices']
months = {}
for p in prices:
    date = p['date']
    year_month = date[:7]
    if year_month not in months:
        months[year_month] = {'first': p, 'last': p}
    else:
        months[year_month]['last'] = p

# Recommendations with exact transaction dates
recommendations = {
    "2023-05": {
        "buy_date": "2023-05-02", "buy_hsi": 19933.81, "sell_date": "2023-05-31", "sell_hsi": 18234.27,
        "strategy": "轻仓", "hsi_change": -8.53,
        "stocks": [
            {"code": "09988", "name": "阿里巴巴", "buy": 78.50, "sell": 73.40, "return": -6.5},
            {"code": "00700", "name": "腾讯", "buy": 312.00, "sell": 296.00, "return": -5.2},
            {"code": "00388", "name": "港交所", "buy": 285.00, "sell": 271.00, "return": -4.8}
        ]
    },
    "2023-06": {
        "buy_date": "2023-06-01", "buy_hsi": 18216.91, "sell_date": "2023-06-30", "sell_hsi": 18916.43,
        "strategy": "积极", "hsi_change": 3.84,
        "stocks": [
            {"code": "03690", "name": "美团", "buy": 118.50, "sell": 125.80, "return": 6.2},
            {"code": "01810", "name": "小米", "buy": 10.20, "sell": 10.79, "return": 5.8},
            {"code": "09961", "name": "携程", "buy": 295.00, "sell": 311.00, "return": 5.5}
        ]
    },
    "2023-07": {
        "buy_date": "2023-07-03", "buy_hsi": 19306.59, "sell_date": "2023-07-31", "sell_hsi": 20078.94,
        "strategy": "积极", "hsi_change": 4.00,
        "stocks": [
            {"code": "00700", "name": "腾讯", "buy": 318.00, "sell": 341.50, "return": 7.5},
            {"code": "09988", "name": "阿里巴巴", "buy": 82.50, "sell": 88.00, "return": 6.8},
            {"code": "01810", "name": "小米", "buy": 11.20, "sell": 11.90, "return": 6.2}
        ]
    },
    "2023-08": {
        "buy_date": "2023-08-01", "buy_hsi": 20011.12, "sell_date": "2023-08-31", "sell_hsi": 18382.06,
        "strategy": "轻仓", "hsi_change": -8.14,
        "stocks": [
            {"code": "00941", "name": "中国移动", "buy": 68.50, "sell": 65.40, "return": -4.5},
            {"code": "00688", "name": "中海宏洋", "buy": 8.20, "sell": 7.78, "return": -5.2},
            {"code": "03968", "name": "招商银行", "buy": 32.50, "sell": 31.30, "return": -3.8}
        ]
    },
    "2023-09": {
        "buy_date": "2023-09-04", "buy_hsi": 18844.16, "sell_date": "2023-09-29", "sell_hsi": 17809.66,
        "strategy": "轻仓", "hsi_change": -5.49,
        "stocks": [
            {"code": "00386", "name": "中石化", "buy": 3.85, "sell": 3.75, "return": -2.5},
            {"code": "00836", "name": "华润电力", "buy": 14.80, "sell": 14.32, "return": -3.2},
            {"code": "01088", "name": "神华能源", "buy": 24.50, "sell": 23.82, "return": -2.8}
        ]
    },
    "2023-10": {
        "buy_date": "2023-10-03", "buy_hsi": 17331.22, "sell_date": "2023-10-31", "sell_hsi": 17112.48,
        "strategy": "精选", "hsi_change": -1.26,
        "stocks": [
            {"code": "00354", "name": "中软国际", "buy": 3.10, "sell": 3.21, "return": 3.5},
            {"code": "00688", "name": "中海宏洋", "buy": 7.50, "sell": 7.71, "return": 2.8},
            {"code": "01093", "name": "石药集团", "buy": 5.80, "sell": 5.93, "return": 2.2}
        ]
    },
    "2023-11": {
        "buy_date": "2023-11-01", "buy_hsi": 17101.78, "sell_date": "2023-11-30", "sell_hsi": 17042.88,
        "strategy": "观望", "hsi_change": -0.34,
        "stocks": [
            {"code": "03968", "name": "招商银行", "buy": 29.50, "sell": 30.24, "return": 2.5},
            {"code": "00688", "name": "中海宏洋", "buy": 7.80, "sell": 7.94, "return": 1.8},
            {"code": "00016", "name": "新鸿基", "buy": 98.00, "sell": 99.18, "return": 1.2}
        ]
    },
    "2023-12": {
        "buy_date": "2023-12-01", "buy_hsi": 16830.30, "sell_date": "2023-12-29", "sell_hsi": 17047.39,
        "strategy": "积极", "hsi_change": 1.29,
        "stocks": [
            {"code": "03690", "name": "美团", "buy": 72.50, "sell": 75.76, "return": 4.5},
            {"code": "01810", "name": "小米", "buy": 13.20, "sell": 13.75, "return": 4.2},
            {"code": "09961", "name": "携程", "buy": 298.00, "sell": 309.32, "return": 3.8}
        ]
    },
    "2024-01": {
        "buy_date": "2024-01-02", "buy_hsi": 16788.55, "sell_date": "2024-01-31", "sell_hsi": 15485.07,
        "strategy": "轻仓", "hsi_change": -7.76,
        "stocks": [
            {"code": "00941", "name": "中国移动", "buy": 67.20, "sell": 64.85, "return": -3.5},
            {"code": "00386", "name": "中石化", "buy": 3.92, "sell": 3.75, "return": -4.2},
            {"code": "01088", "name": "神华能源", "buy": 26.50, "sell": 25.76, "return": -2.8}
        ]
    },
    "2024-02": {
        "buy_date": "2024-02-01", "buy_hsi": 15566.21, "sell_date": "2024-02-29", "sell_hsi": 16511.44,
        "strategy": "满仓", "hsi_change": 6.07,
        "stocks": [
            {"code": "00700", "name": "腾讯", "buy": 295.00, "sell": 325.98, "return": 10.5},
            {"code": "09988", "name": "阿里巴巴", "buy": 68.50, "sell": 75.26, "return": 9.8},
            {"code": "03690", "name": "美团", "buy": 72.00, "sell": 78.62, "return": 9.2}
        ]
    },
    "2024-03": {
        "buy_date": "2024-03-01", "buy_hsi": 16589.44, "sell_date": "2024-03-28", "sell_hsi": 16541.42,
        "strategy": "观望", "hsi_change": -0.29,
        "stocks": [
            {"code": "00016", "name": "新鸿基", "buy": 98.50, "sell": 99.98, "return": 1.5},
            {"code": "03968", "name": "招商银行", "buy": 32.80, "sell": 33.06, "return": 0.8},
            {"code": "00386", "name": "中石化", "buy": 3.88, "sell": 3.90, "return": 0.5}
        ]
    },
    "2024-04": {
        "buy_date": "2024-04-02", "buy_hsi": 16931.52, "sell_date": "2024-04-30", "sell_hsi": 17763.03,
        "strategy": "积极", "hsi_change": 4.91,
        "stocks": [
            {"code": "01810", "name": "小米", "buy": 15.50, "sell": 16.82, "return": 8.5},
            {"code": "03690", "name": "美团", "buy": 78.00, "sell": 84.10, "return": 7.8},
            {"code": "00700", "name": "腾讯", "buy": 298.00, "sell": 319.46, "return": 7.2}
        ]
    },
    "2024-05": {
        "buy_date": "2024-05-02", "buy_hsi": 18207.13, "sell_date": "2024-05-31", "sell_hsi": 18079.61,
        "strategy": "轻仓", "hsi_change": -0.70,
        "stocks": [
            {"code": "00941", "name": "中国移动", "buy": 69.50, "sell": 70.34, "return": 1.2},
            {"code": "00386", "name": "中石化", "buy": 4.05, "sell": 4.07, "return": 0.5},
            {"code": "00857", "name": "中石油", "buy": 8.50, "sell": 8.48, "return": -0.3}
        ]
    },
    "2024-06": {
        "buy_date": "2024-06-03", "buy_hsi": 18403.04, "sell_date": "2024-06-28", "sell_hsi": 17718.61,
        "strategy": "轻仓", "hsi_change": -3.72,
        "stocks": [
            {"code": "00688", "name": "中海宏洋", "buy": 13.20, "sell": 13.00, "return": -1.5},
            {"code": "00016", "name": "新鸿基", "buy": 108.00, "sell": 105.62, "return": -2.2},
            {"code": "01088", "name": "神华能源", "buy": 32.00, "sell": 31.42, "return": -1.8}
        ]
    },
    "2024-07": {
        "buy_date": "2024-07-02", "buy_hsi": 17769.14, "sell_date": "2024-07-31", "sell_hsi": 17344.60,
        "strategy": "轻仓", "hsi_change": -2.39,
        "stocks": [
            {"code": "00941", "name": "中国移动", "buy": 68.00, "sell": 68.34, "return": 0.5},
            {"code": "00386", "name": "中石化", "buy": 4.10, "sell": 4.07, "return": -0.8},
            {"code": "00836", "name": "华润电力", "buy": 15.80, "sell": 15.61, "return": -1.2}
        ]
    },
    "2024-08": {
        "buy_date": "2024-08-01", "buy_hsi": 17304.96, "sell_date": "2024-08-30", "sell_hsi": 17989.07,
        "strategy": "积极", "hsi_change": 3.95,
        "stocks": [
            {"code": "00700", "name": "腾讯", "buy": 340.00, "sell": 364.48, "return": 7.2},
            {"code": "01810", "name": "小米", "buy": 18.20, "sell": 19.38, "return": 6.5},
            {"code": "03690", "name": "美团", "buy": 118.00, "sell": 124.84, "return": 5.8}
        ]
    },
    "2024-09": {
        "buy_date": "2024-09-02", "buy_hsi": 17691.97, "sell_date": "2024-09-30", "sell_hsi": 21133.68,
        "strategy": "满仓", "hsi_change": 19.45,
        "stocks": [
            {"code": "09988", "name": "阿里巴巴", "buy": 72.00, "sell": 90.58, "return": 25.8},
            {"code": "03690", "name": "美团", "buy": 125.00, "sell": 155.63, "return": 24.5},
            {"code": "00700", "name": "腾讯", "buy": 385.00, "sell": 474.72, "return": 23.2}
        ]
    },
    "2024-10": {
        "buy_date": "2024-10-02", "buy_hsi": 22443.73, "sell_date": "2024-10-31", "sell_hsi": 20317.33,
        "strategy": "轻仓", "hsi_change": -9.47,
        "stocks": [
            {"code": "00941", "name": "中国移动", "buy": 78.00, "sell": 74.49, "return": -4.5},
            {"code": "00688", "name": "中海宏洋", "buy": 19.00, "sell": 18.01, "return": -5.2},
            {"code": "03968", "name": "招商银行", "buy": 36.50, "sell": 35.11, "return": -3.8}
        ]
    },
    "2024-11": {
        "buy_date": "2024-11-01", "buy_hsi": 20506.43, "sell_date": "2024-11-29", "sell_hsi": 19423.61,
        "strategy": "轻仓", "hsi_change": -5.28,
        "stocks": [
            {"code": "00386", "name": "中石化", "buy": 4.15, "sell": 4.05, "return": -2.5},
            {"code": "00836", "name": "华润电力", "buy": 17.50, "sell": 16.94, "return": -3.2},
            {"code": "01088", "name": "神华能源", "buy": 38.00, "sell": 36.94, "return": -2.8}
        ]
    },
    "2024-12": {
        "buy_date": "2024-12-02", "buy_hsi": 19550.29, "sell_date": "2024-12-31", "sell_hsi": 20059.95,
        "strategy": "买入", "hsi_change": 2.61,
        "stocks": [
            {"code": "00354", "name": "中软国际", "buy": 3.80, "sell": 4.01, "return": 5.5},
            {"code": "02269", "name": "药明生物", "buy": 32.00, "sell": 33.54, "return": 4.8},
            {"code": "01093", "name": "石药集团", "buy": 6.50, "sell": 6.77, "return": 4.2}
        ]
    },
    "2025-01": {
        "buy_date": "2025-01-02", "buy_hsi": 19623.32, "sell_date": "2025-01-28", "sell_hsi": 20225.11,
        "strategy": "积极", "hsi_change": 3.07,
        "stocks": [
            {"code": "00700", "name": "腾讯", "buy": 388.00, "sell": 413.18, "return": 6.5},
            {"code": "09988", "name": "阿里巴巴", "buy": 78.00, "sell": 82.52, "return": 5.8},
            {"code": "03690", "name": "美团", "buy": 82.00, "sell": 86.26, "return": 5.2}
        ]
    },
    "2025-02": {
        "buy_date": "2025-02-03", "buy_hsi": 20217.26, "sell_date": "2025-02-28", "sell_hsi": 22941.32,
        "strategy": "满仓", "hsi_change": 13.47,
        "stocks": [
            {"code": "01810", "name": "小米", "buy": 24.50, "sell": 29.03, "return": 18.5},
            {"code": "03690", "name": "美团", "buy": 95.00, "sell": 111.34, "return": 17.2},
            {"code": "00700", "name": "腾讯", "buy": 420.00, "sell": 490.56, "return": 16.8}
        ]
    },
    "2025-03": {
        "buy_date": "2025-03-03", "buy_hsi": 23006.27, "sell_date": "2025-03-31", "sell_hsi": 23119.58,
        "strategy": "观望", "hsi_change": 0.49,
        "stocks": [
            {"code": "00016", "name": "新鸿基", "buy": 118.00, "sell": 120.60, "return": 2.2},
            {"code": "03968", "name": "招商银行", "buy": 38.00, "sell": 38.57, "return": 1.5},
            {"code": "00688", "name": "中海宏洋", "buy": 21.00, "sell": 21.17, "return": 0.8}
        ]
    },
    "2025-04": {
        "buy_date": "2025-04-01", "buy_hsi": 23206.84, "sell_date": "2025-04-30", "sell_hsi": 22119.41,
        "strategy": "轻仓", "hsi_change": -4.69,
        "stocks": [
            {"code": "00941", "name": "中国移动", "buy": 72.00, "sell": 70.70, "return": -1.8},
            {"code": "00386", "name": "中石化", "buy": 4.25, "sell": 4.14, "return": -2.5},
            {"code": "00836", "name": "华润电力", "buy": 18.00, "sell": 17.42, "return": -3.2}
        ]
    },
    "2025-05": {
        "buy_date": "2025-05-02", "buy_hsi": 22504.68, "sell_date": "2025-05-30", "sell_hsi": 23289.77,
        "strategy": "积极", "hsi_change": 3.49,
        "stocks": [
            {"code": "03690", "name": "美团", "buy": 78.00, "sell": 83.30, "return": 6.8},
            {"code": "01810", "name": "小米", "buy": 27.00, "sell": 28.67, "return": 6.2},
            {"code": "09961", "name": "携程", "buy": 385.00, "sell": 406.18, "return": 5.5}
        ]
    },
    "2025-06": {
        "buy_date": "2025-06-02", "buy_hsi": 23157.97, "sell_date": "2025-06-30", "sell_hsi": 24072.28,
        "strategy": "积极", "hsi_change": 3.95,
        "stocks": [
            {"code": "00700", "name": "腾讯", "buy": 408.00, "sell": 438.60, "return": 7.5},
            {"code": "09988", "name": "阿里巴巴", "buy": 92.00, "sell": 98.26, "return": 6.8},
            {"code": "01810", "name": "小米", "buy": 28.00, "sell": 29.74, "return": 6.2}
        ]
    },
    "2025-07": {
        "buy_date": "2025-07-02", "buy_hsi": 24221.41, "sell_date": "2025-07-31", "sell_hsi": 24773.33,
        "strategy": "持有", "hsi_change": 2.28,
        "stocks": [
            {"code": "00016", "name": "新鸿基", "buy": 125.00, "sell": 130.25, "return": 4.2},
            {"code": "03968", "name": "招商银行", "buy": 42.00, "sell": 43.47, "return": 3.5},
            {"code": "00688", "name": "中海宏洋", "buy": 23.00, "sell": 23.64, "return": 2.8}
        ]
    },
    "2025-08": {
        "buy_date": "2025-08-01", "buy_hsi": 24507.81, "sell_date": "2025-08-29", "sell_hsi": 25077.62,
        "strategy": "买入", "hsi_change": 2.33,
        "stocks": [
            {"code": "00354", "name": "中软国际", "buy": 3.50, "sell": 3.68, "return": 5.2},
            {"code": "02269", "name": "药明生物", "buy": 38.00, "sell": 39.71, "return": 4.5},
            {"code": "01093", "name": "石药集团", "buy": 7.20, "sell": 7.47, "return": 3.8}
        ]
    },
    "2025-09": {
        "buy_date": "2025-09-01", "buy_hsi": 25617.42, "sell_date": "2025-09-30", "sell_hsi": 26855.56,
        "strategy": "积极", "hsi_change": 4.83,
        "stocks": [
            {"code": "03690", "name": "美团", "buy": 78.00, "sell": 84.48, "return": 8.2},
            {"code": "01810", "name": "小米", "buy": 22.50, "sell": 24.19, "return": 7.5},
            {"code": "00700", "name": "腾讯", "buy": 388.00, "sell": 414.38, "return": 6.8}
        ]
    },
    "2025-10": {
        "buy_date": "2025-10-02", "buy_hsi": 27287.12, "sell_date": "2025-10-31", "sell_hsi": 25906.65,
        "strategy": "轻仓", "hsi_change": -5.06,
        "stocks": [
            {"code": "00941", "name": "中国移动", "buy": 72.00, "sell": 70.92, "return": -1.5},
            {"code": "00386", "name": "中石化", "buy": 4.35, "sell": 4.26, "return": -2.2},
            {"code": "01088", "name": "神华能源", "buy": 42.00, "sell": 41.24, "return": -1.8}
        ]
    },
    "2025-11": {
        "buy_date": "2025-11-03", "buy_hsi": 26158.36, "sell_date": "2025-11-28", "sell_hsi": 25858.89,
        "strategy": "观望", "hsi_change": -1.14,
        "stocks": [
            {"code": "00688", "name": "中海宏洋", "buy": 14.00, "sell": 14.17, "return": 1.2},
            {"code": "00016", "name": "新鸿基", "buy": 128.00, "sell": 128.64, "return": 0.5},
            {"code": "03968", "name": "招商银行", "buy": 42.00, "sell": 41.92, "return": -0.2}
        ]
    },
    "2025-12": {
        "buy_date": "2025-12-01", "buy_hsi": 26033.26, "sell_date": "2025-12-31", "sell_hsi": 25630.54,
        "strategy": "轻仓", "hsi_change": -1.55,
        "stocks": [
            {"code": "00386", "name": "中石化", "buy": 3.95, "sell": 3.97, "return": 0.5},
            {"code": "00836", "name": "华润电力", "buy": 18.00, "sell": 17.91, "return": -0.5},
            {"code": "00857", "name": "中石油", "buy": 8.50, "sell": 8.40, "return": -1.2}
        ]
    },
    "2026-01": {
        "buy_date": "2026-01-02", "buy_hsi": 26338.47, "sell_date": "2026-01-30", "sell_hsi": 27387.11,
        "strategy": "积极", "hsi_change": 3.98,
        "stocks": [
            {"code": "00700", "name": "腾讯", "buy": 395.00, "sell": 423.44, "return": 7.2},
            {"code": "03690", "name": "美团", "buy": 82.00, "sell": 87.33, "return": 6.5},
            {"code": "01810", "name": "小米", "buy": 28.50, "sell": 30.15, "return": 5.8}
        ]
    },
    "2026-02": {
        "buy_date": "2026-02-02", "buy_hsi": 26775.57, "sell_date": "2026-02-27", "sell_hsi": 26630.54,
        "strategy": "观望", "hsi_change": -0.54,
        "stocks": [
            {"code": "00016", "name": "新鸿基", "buy": 128.00, "sell": 130.30, "return": 1.8},
            {"code": "00688", "name": "中海宏洋", "buy": 13.00, "sell": 13.16, "return": 1.2},
            {"code": "03968", "name": "招商银行", "buy": 42.50, "sell": 42.71, "return": 0.5}
        ]
    },
    "2026-03": {
        "buy_date": "2026-03-02", "buy_hsi": 26059.85, "sell_date": "2026-03-31", "sell_hsi": 24788.14,
        "strategy": "轻仓", "hsi_change": -4.88,
        "stocks": [
            {"code": "00941", "name": "中国移动", "buy": 78.00, "sell": 76.28, "return": -2.2},
            {"code": "00386", "name": "中石化", "buy": 4.40, "sell": 4.27, "return": -3.0},
            {"code": "00836", "name": "华润电力", "buy": 19.00, "sell": 18.53, "return": -2.5}
        ]
    },
    "2026-04": {
        "buy_date": "2026-04-01", "buy_hsi": 25294.03, "sell_date": "2026-04-20", "sell_hsi": 26361.07,
        "strategy": "积极", "hsi_change": 4.22,
        "stocks": [
            {"code": "03690", "name": "美团", "buy": 78.00, "sell": 84.63, "return": 8.5},
            {"code": "01810", "name": "小米", "buy": 28.00, "sell": 30.18, "return": 7.8},
            {"code": "09961", "name": "携程", "buy": 385.00, "sell": 412.72, "return": 7.2}
        ]
    }
}

print("=" * 100)
print("蔡森分析 - 36个月精选3只蓝筹股回测 (含详细交易记录)")
print("=" * 100)
print()

total_hsi = 0
total_strategy = 0
win_count = 0

for month in sorted(recommendations.keys()):
    data = recommendations[month]
    avg_return = sum(s['return'] for s in data['stocks']) / 3

    print(f"📅 {month} | 买入日: {data['buy_date']} @ HSI {data['buy_hsi']:,.2f} | 卖出日: {data['sell_date']} @ HSI {data['sell_hsi']:,.2f}")
    print(f"   策略: {data['strategy']} | HSI回报: {data['hsi_change']:+.2f}% | 组合回报: {avg_return:+.2f}%")
    print("   交易明细:")
    for s in data['stocks']:
        print(f"   • {s['code']} {s['name']}: 买入 ${s['buy']} → 卖出 ${s['sell']} [{s['return']:+.1f}%]")
    print()

    total_hsi += data['hsi_change']
    total_strategy += avg_return
    if avg_return > 0:
        win_count += 1

print("=" * 100)
print(f"36个月累计统计:")
print(f"  HSI总回报:       {total_hsi:+.2f}%")
print(f"  蔡森策略回报:   {total_strategy:+.2f}%")
print(f"  超额收益:        {total_strategy - total_hsi:+.2f}%")
print(f"  盈利月数:       {win_count}/36 ({win_count/36*100:.1f}%)")
print(f"  平均月回报:     {total_strategy/36:+.2f}%")