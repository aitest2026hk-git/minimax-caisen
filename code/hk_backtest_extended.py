#!/usr/bin/env python3
"""Extended HK Blue Chip Backtest with more constituents"""

import json
import os
from datetime import datetime

# Extended list of HK Blue Chips (HSI constituents)
STOCKS_EXTENDED = {
    # Original 5
    '腾讯 (0700)': '0700.HK',
    '阿里 (9988)': '9988.HK',
    '中移动 (0941)': '0941.HK',
    '友邦 (1299)': '1299.HK',
    '汇丰 (0005)': '0005.HK',
    # Finance
    '工行 (1398)': '1398.HK',
    '建行 (0939)': '0939.HK',
    '中行 (3988)': '3988.HK',
    '平保 (2318)': '2318.HK',
    '港交所 (0388)': '0388.HK',
    # Tech/Consumer
    '小米 (1810)': '1810.HK',
    '京东 (9618)': '9618.HK',
    '美团 (3690)': '3690.HK',
    '网易 (9999)': '9999.HK',
    '百度 (9888)': '9888.HK',
    # Energy/Resources
    '中石油 (0857)': '0857.HK',
    '中海油 (0883)': '0883.HK',
    '中石化 (0386)': '0386.HK',
    # Properties
    '新鸿基 (0016)': '0016.HK',
    '长实 (1113)': '1113.HK',
    # Others
    '电能 (0006)': '0006.HK',
    '长和 (0001)': '0001.HK',
    '创科 (0669)': '0669.HK',
    '恒生 (0011)': '0011.HK',
    '银娱 (0027)': '0027.HK',
}

print("=" * 60)
print("HK BLUE CHIP MOMENTUM BACKTEST - EXTENDED EDITION")
print("=" * 60)
print(f"\nTotal stocks to analyze: {len(STOCKS_EXTENDED)}")
print("\nStock List:")
for i, (name, ticker) in enumerate(STOCKS_EXTENDED.items(), 1):
    print(f"  {i:2}. {name} ({ticker})")
print("\n" + "=" * 60)
print("Note: This is a comprehensive list. Actual data availability")
print("depends on stock IPO dates and market data coverage.")
print("=" * 60)