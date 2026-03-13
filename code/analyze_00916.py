#!/usr/bin/env python3
"""
Cai Sen Technical Analysis for 00916 Longyuan using historical data
"""

import json
import csv
from datetime import datetime
from pathlib import Path

def parse_volume(vol_str):
    """Parse volume string like '15.38M' or '1.09B' to integer"""
    vol_str = vol_str.strip()
    if vol_str.endswith('M'):
        return int(float(vol_str[:-1]) * 1000000)
    elif vol_str.endswith('B'):
        return int(float(vol_str[:-1]) * 1000000000)
    elif vol_str.endswith('K'):
        return int(float(vol_str[:-1]) * 1000)
    else:
        return int(float(vol_str))

def load_stock_data(csv_file):
    """Load stock data from CSV file"""
    data = []
    with open(csv_file, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            date = datetime.strptime(row['Date'], '%m/%d/%Y')
            price = float(row['Price'])
            open_price = float(row['Open'])
            high = float(row['High'])
            low = float(row['Low'])
            volume = parse_volume(row['Vol.'])
            change_pct = float(row['Change %'].replace('%', '').replace('+', ''))

            data.append({
                'date': date,
                'price': price,
                'open': open_price,
                'high': high,
                'low': low,
                'volume': volume,
                'change_pct': change_pct
            })

    data.sort(key=lambda x: x['date'], reverse=True)
    return data

def calculate_52w_high_low(data):
    """Calculate 52-week (252 trading days) high and low"""
    if len(data) < 252:
        prices = [d['price'] for d in data]
        volumes = [d['volume'] for d in data]
    else:
        prices = [d['price'] for d in data[:252]]
        volumes = [d['volume'] for d in data[:252]]

    return {
        'high_52w': max(prices),
        'low_52w': min(prices),
        'avg_volume_52w': sum(volumes) / len(volumes),
        'current_price': data[0]['price'],
        'prev_close': data[1]['price'] if len(data) > 1 else data[0]['price']
    }

def calculate_moving_averages(data, periods=[20, 50, 200]):
    """Calculate simple moving averages"""
    result = {}
    for period in periods:
        if len(data) >= period:
            prices = [d['price'] for d in data[:period]]
            result[f'SMA_{period}'] = sum(prices) / period
    return result

def detect_m_top(data, lookback=60):
    """Detect M-top pattern - price near recent high"""
    if len(data) < lookback:
        lookback = len(data)

    prices = [d['price'] for d in data[:lookback]]
    max_price = max(prices)
    max_idx = prices.index(max_price)

    # If price is near the high (within 3%)
    current_price = prices[0]
    if current_price >= max_price * 0.97:
        return True, max_price, max_idx

    return False, max_price, max_idx

def analyze_volume_trend(data, lookback=20):
    """Analyze volume trend"""
    if len(data) < lookback:
        lookback = len(data)

    recent_volumes = [d['volume'] for d in data[:lookback]]
    avg_volume = sum(recent_volumes) / len(recent_volumes)

    if len(data) >= 5:
        recent_5 = sum(d['volume'] for d in data[:5]) / 5
        if recent_5 > avg_volume * 1.2:
            return "increasing", avg_volume
        elif recent_5 < avg_volume * 0.8:
            return "decreasing", avg_volume

    return "stable", avg_volume

def caisen_analysis(data):
    """Apply Cai Sen technical analysis methodology"""

    stats = calculate_52w_high_low(data)
    current_price = stats['current_price']
    prev_close = stats['prev_close']
    high_52w = stats['high_52w']
    low_52w = stats['low_52w']
    avg_volume = stats['avg_volume_52w']

    change = current_price - prev_close
    change_pct = (change / prev_close) * 100
    from_high_pct = ((high_52w - current_price) / high_52w) * 100
    from_low_pct = ((current_price - low_52w) / low_52w) * 100

    ma_data = calculate_moving_averages(data)
    m_top, m_top_level, m_top_idx = detect_m_top(data)
    volume_trend, avg_vol = analyze_volume_trend(data)
    current_volume = data[0]['volume']

    # Initialize
    signals = []
    score = 50
    trend = "neutral" if change_pct == 0 else ("bullish" if change_pct > 0 else "bearish")

    # Cai Sen Analysis

    # 1. Distance from 52-week high (KEY for 00916)
    if from_high_pct < 5:
        signals.append(f"距離52周高點僅 {from_high_pct:.1f}% - 極高風險!")
        score -= 20
    elif from_high_pct < 10:
        signals.append(f"距離52周高點僅 {from_high_pct:.1f}% - 風險偏高")
        score -= 15

    # 2. M-Top pattern detection
    if m_top:
        signals.append(f"M-Top/頭肩頂形態 - 價格在歷史高點整理，可能回落")
        score -= 15

    # 3. Distance from 52-week low
    if from_low_pct > 50:
        signals.append(f"距離52周低點 {from_low_pct:.1f}% - 已遠離支撐")
        score -= 10

    # 4. Recent price momentum (rally check)
    if len(data) >= 20:
        price_20d_ago = data[19]['price']
        rally_pct = ((current_price - price_20d_ago) / price_20d_ago) * 100
        if rally_pct > 15:
            signals.append(f"短期漲幅過大: 20日內上漲 {rally_pct:.1f}% - 警惕回調")
            score -= 10

    # 5. Volume analysis
    if current_volume > avg_volume * 1.5:
        signals.append(f"成交量高於平均 {avg_volume/1000000:.1f}M")
        score += 3

    # 6. Risk/Reward analysis
    if from_high_pct < from_low_pct:
        signals.append(f"風險回報比差: 下跌風險 {from_low_pct:.1f}% > 上漲空間 {from_high_pct:.1f}%")
        score -= 15
    else:
        signals.append(f"上漲空間有限: {from_high_pct:.1f}%")
        score -= 5

    # 7. Price vs Moving Averages
    if 'SMA_20' in ma_data:
        if current_price < ma_data['SMA_20']:
            signals.append("股價低於20日均線 - 短期趨勢轉弱")
            score -= 5

    # Determine recommendation
    if score >= 70:
        recommendation = "Buy"
    elif score >= 55:
        recommendation = "Hold"
    elif score >= 40:
        recommendation = "Watch"
    else:
        recommendation = "Sell"

    result = {
        "stock_code": "00916",
        "stock_name": "Longyuan Power 龍源電力",
        "current_price": current_price,
        "prev_close": prev_close,
        "change_pct": change_pct,
        "high_52w": high_52w,
        "low_52w": low_52w,
        "from_high_pct": from_high_pct,
        "from_low_pct": from_low_pct,
        "avg_volume_52w": avg_volume,
        "current_volume": current_volume,
        "volume_trend": volume_trend,
        "m_top": m_top,
        "moving_averages": ma_data,
        "trend": trend,
        "score": score,
        "recommendation": recommendation,
        "signals": signals
    }

    return result

def main():
    print("=" * 60)
    print("00916 Longyuan 龍源電力 - Cai Sen Analysis")
    print("=" * 60)

    # Load data
    data = load_stock_data("/workspace/user_input_files/Longyuan 2019-2026.csv")
    print(f"\nData loaded: {len(data)} trading days")
    print(f"Date range: {data[-1]['date'].strftime('%Y-%m-%d')} to {data[0]['date'].strftime('%Y-%m-%d')}")

    # Current price
    print(f"\nCurrent Price (latest): HK${data[0]['price']:.2f}")
    print(f"Date: {data[0]['date'].strftime('%Y-%m-%d')}")

    # Analyze
    result = caisen_analysis(data)

    print("\n" + "=" * 60)
    print("Analysis Results")
    print("=" * 60)

    print(f"\nCurrent Price: HK${result['current_price']:.2f}")
    print(f"Previous Close: HK${result['prev_close']:.2f}")
    print(f"Change: {result['change_pct']:+.2f}%")
    print(f"\n52W High: HK${result['high_52w']:.2f}")
    print(f"52W Low: HK${result['low_52w']:.2f}")
    print(f"Distance from 52W High: {result['from_high_pct']:.1f}%")
    print(f"Distance from 52W Low: {result['from_low_pct']:.1f}%")

    print(f"\nAverage Volume (52W): {result['avg_volume_52w']/1000000:.1f}M")
    print(f"Current Volume: {result['current_volume']/1000000:.1f}M")
    print(f"Volume Trend: {result['volume_trend']}")
    print(f"M-Top Pattern: {result['m_top']}")

    if result['moving_averages']:
        print("\nMoving Averages:")
        for k, v in result['moving_averages'].items():
            print(f"  {k}: HK${v:.2f}")

    print(f"\nTrend: {result['trend']}")
    print(f"\n{'='*40}")
    print(f"SCORE: {result['score']}")
    print(f"RECOMMENDATION: {result['recommendation']}")
    print(f"{'='*40}")

    print("\nSignals:")
    for signal in result['signals']:
        print(f"  • {signal}")

    # Save result
    output_file = "/workspace/docs/00916_analysis_result.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"\nResult saved to: {output_file}")

    return result

if __name__ == "__main__":
    main()
