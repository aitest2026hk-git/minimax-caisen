#!/usr/bin/env python3
"""Re-fetch monthly data for all HSI stocks and update raw files"""

import yfinance as yf
import json
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"

HSI_STOCKS = {
    '0001': 'CK Hutchison', '0005': 'HSBC', '0006': 'Power Assets', '0016': 'SHK Properties',
    '0027': 'Galaxy Ent', '0388': 'HKEX', '0669': 'Techtronic', '0700': 'Tencent',
    '0857': 'PetroChina', '0883': 'CNOOC', '0939': 'CCB', '0941': 'China Mobile',
    '1113': 'CK Asset', '1211': 'BYD', '1299': 'AIA', '1398': 'ICBC',
    '1810': 'Xiaomi', '2020': 'Anta', '2318': 'Ping An', '2628': 'China Life',
    '3690': 'Meituan', '3988': 'BOC', '0175': 'Geely', '0386': 'Sinopec',
    '0728': 'China Telecom', '9988': 'Alibaba',
}

results = {}
for sym, name in HSI_STOCKS.items():
    yf_sym = f"{int(sym):04d}.HK"
    print(f"  Fetching {yf_sym} ({name})...", end=" ", flush=True)
    try:
        ticker = yf.Ticker(yf_sym)
        df = ticker.history(period="10y", interval="1mo", auto_adjust=False)
        if df is None or df.empty:
            print("❌ no data")
            continue
        
        prices = []
        for idx, row in df.iterrows():
            prices.append({
                'date': idx.strftime('%Y-%m-%d'),
                'open': round(float(row['Open']), 4),
                'high': round(float(row['High']), 4),
                'low': round(float(row['Low']), 4),
                'close': round(float(row['Close']), 4),
                'volume': int(row['Volume'])
            })
        
        # Save to raw file
        out_file = DATA_DIR / f"price_{sym}_HK_raw.json"
        with open(out_file, 'w') as f:
            json.dump({
                'success': True,
                'data': {'symbol': yf_sym, 'prices': prices}
            }, f, indent=2)
        
        # Check May 2026
        may = [p for p in prices if p['date'].startswith('2026-05')]
        if may:
            m = may[0]
            print(f"✅ {len(prices)} months | May 2026: O={m['open']:.2f} C={m['close']:.2f}")
        else:
            print(f"✅ {len(prices)} months (no May 2026)")
        
        results[sym] = len(prices)
    except Exception as e:
        print(f"❌ {e}")

print(f"\n✅ Updated {len(results)} stocks")
