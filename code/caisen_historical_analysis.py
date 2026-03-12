#!/usr/bin/env python3
"""
Cai Sen Technical Analysis using actual historical data
Uses 5-year price/volume data for accurate analysis
"""

import json
import csv
from datetime import datetime, timedelta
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
            # Parse date
            date = datetime.strptime(row['Date'], '%m/%d/%Y')

            # Parse price data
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

    # Sort by date (newest first)
    data.sort(key=lambda x: x['date'], reverse=True)
    return data

def calculate_52w_high_low(data):
    """Calculate 52-week (252 trading days) high and low"""
    if len(data) < 252:
        # Use all available data if less than 252 days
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
            # Use reversed data (oldest to newest) for MA calculation
            prices = [d['price'] for d in data[:period]]
            result[f'SMA_{period}'] = sum(prices) / period
    return result

def detect_w_bottom(data, lookback=60):
    """Detect W-bottom pattern using actual historical data"""
    if len(data) < lookback:
        lookback = len(data)

    prices = [d['price'] for d in data[:lookback]]
    min_price = min(prices)
    min_idx = prices.index(min_price)

    # Check if there are two bottoms
    if min_idx < lookback * 0.7 and min_idx > lookback * 0.2:
        # Found first bottom, look for second
        second_section = prices[min_idx:]
        if len(second_section) > 10:
            second_min = min(second_section)
            if second_min < min_price * 1.1:  # Within 10% of first bottom
                return True, min_price

    return False, min_price if prices else 0

def detect_m_top(data, lookback=60):
    """Detect M-top (head and shoulders) pattern"""
    if len(data) < lookback:
        lookback = len(data)

    prices = [d['price'] for d in data[:lookback]]
    max_price = max(prices)
    max_idx = prices.index(max_price)

    if max_idx < lookback * 0.7 and max_idx > lookback * 0.2:
        return True, max_price

    return False, max_price if prices else 0

def analyze_volume_trend(data, lookback=20):
    """Analyze volume trend"""
    if len(data) < lookback:
        lookback = len(data)

    recent_volumes = [d['volume'] for d in data[:lookback]]
    avg_volume = sum(recent_volumes) / len(recent_volumes)

    # Check if volume is increasing
    if len(data) >= 5:
        recent_5 = sum(d['volume'] for d in data[:5]) / 5
        if recent_5 > avg_volume * 1.2:
            return "increasing", avg_volume
        elif recent_5 < avg_volume * 0.8:
            return "decreasing", avg_volume

    return "stable", avg_volume

def caisen_analysis(stock_code, data):
    """Apply Cai Sen technical analysis methodology"""

    # Get current and 52-week data
    stats = calculate_52w_high_low(data)
    current_price = stats['current_price']
    prev_close = stats['prev_close']
    high_52w = stats['high_52w']
    low_52w = stats['low_52w']
    avg_volume = stats['avg_volume_52w']

    # Calculate key metrics
    change = current_price - prev_close
    change_pct = (change / prev_close) * 100
    from_high_pct = ((high_52w - current_price) / high_52w) * 100
    from_low_pct = ((current_price - low_52w) / low_52w) * 100

    # Calculate moving averages
    ma_data = calculate_moving_averages(data)

    # Pattern detection
    w_bottom, w_bottom_level = detect_w_bottom(data)
    m_top, m_top_level = detect_m_top(data)

    # Volume analysis
    volume_trend, avg_vol = analyze_volume_trend(data)
    current_volume = data[0]['volume']

    # Initialize signals
    signals = []
    score = 50
    trend = "neutral"

    # Price momentum
    if change_pct > 0:
        trend = "bullish"
    else:
        trend = "bearish"

    # Cai Sen signals based on actual data

    # 1. W-Bottom detection
    if w_bottom:
        signals.append(f"W-Bottom 形態: 價格接近低點 {low_52w:.2f}")
        score += 15

    # 2. Distance from 52-week low
    if from_low_pct < 10:
        signals.append(f"距離52周低點僅 {from_low_pct:.1f}% - 強支撐")
        score += 15
    elif from_low_pct < 20:
        signals.append(f"距離52周低點 {from_low_pct:.1f}% - 潛在支撐")
        score += 10

    # 3. Distance from 52-week high
    if from_high_pct < 15:
        signals.append(f"距離52周高點僅 {from_high_pct:.1f}% - 關注回落風險")
        score -= 5

    # 4. M-top risk
    if m_top:
        signals.append(f"M-Top/頭肩頂風險 - 價格接近高點 {high_52w:.2f}")
        score -= 10

    # 5. Volume analysis
    if current_volume > avg_volume * 1.5:
        signals.append(f"成交量高於平均 {avg_volume/1000000:.1f}M - 活躍買賣")
        score += 5
    elif current_volume > avg_volume * 2:
        signals.append(f"成交量大幅高於平均 - 機構動作")
        score += 10

    if volume_trend == "increasing":
        signals.append("成交量上升趨勢 - 動能增強")
        score += 5
    elif volume_trend == "decreasing":
        signals.append("成交量下降趨勢 - 動能減弱")
        score -= 5

    # 6. Moving average analysis
    if 'SMA_20' in ma_data and current_price > ma_data['SMA_20']:
        signals.append("價格站上20日均線")
        score += 5
    if 'SMA_50' in ma_data and current_price > ma_data['SMA_50']:
        signals.append("價格站上50日均線")
        score += 5

    # 7. Risk/Reward analysis
    if from_high_pct > from_low_pct * 1.5:
        signals.append(f"風險回報比優異: 上漲空間 {from_high_pct:.1f}% > 下跌風險 {from_low_pct:.1f}%")
        score += 10
    elif from_low_pct > from_high_pct:
        signals.append(f"風險回報比差: 下跌風險 {from_low_pct:.1f}% > 上漲空間 {from_high_pct:.1f}%")
        score -= 15

    # Determine recommendation
    if score >= 70:
        recommendation = "Buy"
    elif score >= 55:
        recommendation = "Hold"
    elif score >= 40:
        recommendation = "Watch"
    else:
        recommendation = "Sell"

    # Build result
    result = {
        "stock_code": stock_code,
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
        "w_bottom": w_bottom,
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
    print("Cai Sen Technical Analysis with Historical Data")
    print("=" * 60)

    # Load historical data
    print("\nLoading historical data...")

    data_03690 = load_stock_data("/workspace/user_input_files/03690 history.csv")
    print(f"03690 Meituan: {len(data_03690)} trading days")
    print(f"  Date range: {data_03690[-1]['date'].strftime('%Y-%m-%d')} to {data_03690[0]['date'].strftime('%Y-%m-%d')}")
    print(f"  Current price: HK${data_03690[0]['price']:.2f}")

    data_00728 = load_stock_data("/workspace/user_input_files/00728 history.csv")
    print(f"\n00728 China Telecom: {len(data_00728)} trading days")
    print(f"  Date range: {data_00728[-1]['date'].strftime('%Y-%m-%d')} to {data_00728[0]['date'].strftime('%Y-%m-%d')}")
    print(f"  Current price: HK${data_00728[0]['price']:.2f}")

    # Analyze stocks
    print("\n" + "=" * 60)
    print("Cai Sen Analysis Results")
    print("=" * 60)

    # Analyze 03690
    print("\n" + "-" * 40)
    print("03690 Meituan 美團")
    print("-" * 40)
    result_03690 = analyze_03690("03690", data_03690)

    print(f"Current Price: HK${result_03690['current_price']:.2f}")
    print(f"Previous Close: HK${result_03690['prev_close']:.2f}")
    print(f"Change: {result_03690['change_pct']:+.2f}%")
    print(f"52W High: HK${result_03690['high_52w']:.2f}")
    print(f"52W Low: HK${result_03690['low_52w']:.2f}")
    print(f"Distance from 52W High: {result_03690['from_high_pct']:.1f}%")
    print(f"Distance from 52W Low: {result_03690['from_low_pct']:.1f}%")
    print(f"Average Volume: {result_03690['avg_volume_52w']/1000000:.1f}M")
    print(f"Current Volume: {result_03690['current_volume']/1000000:.1f}M")
    print(f"Volume Trend: {result_03690['volume_trend']}")
    print(f"W-Bottom: {result_03690['w_bottom']}")
    print(f"M-Top: {result_03690['m_top']}")

    if result_03690['moving_averages']:
        print("Moving Averages:")
        for k, v in result_03690['moving_averages'].items():
            print(f"  {k}: HK${v:.2f}")

    print(f"\nTrend: {result_03690['trend']}")
    print(f"Score: {result_03690['score']}")
    print(f"Recommendation: {result_03690['recommendation']}")
    print("\nSignals:")
    for signal in result_03690['signals']:
        print(f"  • {signal}")

    # Analyze 00728
    print("\n" + "-" * 40)
    print("00728 China Telecom 中國電信")
    print("-" * 40)
    result_00728 = analyze_00728("00728", data_00728)

    print(f"Current Price: HK${result_00728['current_price']:.2f}")
    print(f"Previous Close: HK${result_00728['prev_close']:.2f}")
    print(f"Change: {result_00728['change_pct']:+.2f}%")
    print(f"52W High: HK${result_00728['high_52w']:.2f}")
    print(f"52W Low: HK${result_00728['low_52w']:.2f}")
    print(f"Distance from 52W High: {result_00728['from_high_pct']:.1f}%")
    print(f"Distance from 52W Low: {result_00728['from_low_pct']:.1f}%")
    print(f"Average Volume: {result_00728['avg_volume_52w']/1000000:.1f}M")
    print(f"Current Volume: {result_00728['current_volume']/1000000:.1f}M")
    print(f"Volume Trend: {result_00728['volume_trend']}")
    print(f"W-Bottom: {result_00728['w_bottom']}")
    print(f"M-Top: {result_00728['m_top']}")

    if result_00728['moving_averages']:
        print("Moving Averages:")
        for k, v in result_00728['moving_averages'].items():
            print(f"  {k}: HK${v:.2f}")

    print(f"\nTrend: {result_00728['trend']}")
    print(f"Score: {result_00728['score']}")
    print(f"Recommendation: {result_00728['recommendation']}")
    print("\nSignals:")
    for signal in result_00728['signals']:
        print(f"  • {signal}")

    # Save results
    results = {
        "analysis_date": datetime.now().isoformat(),
        "03690": result_03690,
        "00728": result_00728
    }

    output_file = "/workspace/docs/historical_analysis_results.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\n\nResults saved to: {output_file}")

    return results

if __name__ == "__main__":
    # Wrapper functions to match the expected function names
    analyze_03690 = lambda code, data: caisen_analysis(code, data)
    analyze_00728 = lambda code, data: caisen_analysis(code, data)
    main()
