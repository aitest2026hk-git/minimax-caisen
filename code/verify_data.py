#!/usr/bin/env python3
"""
蔡森分析 - 36个月精选3只蓝筹股回测
使用真实市场数据 (Yahoo Finance)
"""

import json
import os

# 加载数据
def load_json(path):
    with open(path, 'r') as f:
        data = json.load(f)
    return data

# 读取HSI数据
hsi_data = load_json('/workspace/data/00386_hsi.json')
stock_data = load_json('/workspace/data/00386_price.json')

# 创建日期到价格的映射
def create_price_map(data):
    return {d['date']: d['close'] for d in data}

hsi_prices = create_price_map(hsi_data)
stock_prices = create_price_map(stock_data)

print("=== 数据验证 ===")
print(f"HSI数据范围: {min(hsi_prices.keys())} 到 {max(hsi_prices.keys())}")
print(f"00386数据范围: {min(stock_prices.keys())} 到 {max(stock_prices.keys())}")

# 验证特定日期
print("\n=== 关键日期验证 ===")
test_dates = [
    "2023-09-29",  # 2023-09月收盘
    "2024-02-29",  # 2024-02月收盘
    "2024-04-30",  # 2024-04月收盘
    "2025-06-30",  # 2025-06月收盘
    "2025-07-31",  # 2025-07月收盘
]

for date in test_dates:
    hsi_p = hsi_prices.get(date, "N/A")
    stock_p = stock_prices.get(date, "N/A")
    print(f"{date}: HSI={hsi_p}, 00386={stock_p}")

# 查找2026年数据
print("\n=== 查找2026年数据 ===")
dates_2026 = [k for k in stock_prices.keys() if k.startswith('2026')]
print(f"2026年数据点数: {len(dates_2026)}")
if dates_2026:
    print(f"2026年范围: {dates_2026[0]} 到 {dates_2026[-1]}")

# 查找特定日期
print("\n=== 检查关键月份 ===")
key_months = [
    ("2026-03-02", "2026-03月初"),
    ("2026-03-31", "2026-03月底"),
    ("2026-02-02", "2026-02月初"),
]

for date, desc in key_months:
    stock_p = stock_prices.get(date, "N/A")
    print(f"{desc} ({date}): 00386={stock_p}")

print("\n=== 数据可用性总结 ===")
# 检查每月数据的完整性
months_needed = [
    "2023-05", "2023-06", "2023-07", "2023-08", "2023-09", "2023-10", "2023-11", "2023-12",
    "2024-01", "2024-02", "2024-03", "2024-04", "2024-05", "2024-06", "2024-07", "2024-08", "2024-09", "2024-10", "2024-11", "2024-12",
    "2025-01", "2025-02", "2025-03", "2025-04", "2025-05", "2025-06", "2025-07", "2025-08", "2025-09", "2025-10", "2025-11", "2025-12",
    "2026-01", "2026-02", "2026-03", "2026-04"
]

for month in months_needed:
    first_day = f"{month}-01"
    # 找该月最后一个交易日
    available_dates = [d for d in stock_prices.keys() if d.startswith(month)]
    if available_dates:
        print(f"{month}: 有数据 (最后一天: {max(available_dates)})")
    else:
        print(f"{month}: 无数据")