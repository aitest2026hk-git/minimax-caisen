#!/usr/bin/env python3
"""
Cai Sen Enhanced Daily Stock Analysis v5.0
Uses 5 years of unadjusted historical data from Yahoo Finance
Enhanced with RSI, MACD, Bollinger Bands, Moving Averages
"""

import json
import pandas as pd
from datetime import datetime
from pathlib import Path

def load_historical_data():
    """Load the fetched historical data"""
    with open("/workspace/data/historical_raw_data.json", 'r', encoding='utf-8') as f:
        return json.load(f)

def detect_patterns_from_history(data, symbol):
    """Detect Cai Sen patterns using historical data"""
    if not data.get("historical_data"):
        return [], 50, "Hold"

    hist = data["historical_data"]
    if len(hist) < 30:
        return [], 50, "Hold"

    price = data['price']
    prev_close = data['prev_close']
    high_52w = data.get('high_52w', price * 1.1)
    low_52w = data.get('low_52w', price * 0.9)
    rsi = data.get('RSI', 50)
    macd = data.get('MACD', 0)
    signal = data.get('Signal', 0)

    change_pct = data.get('change_pct', 0)
    from_high_pct = data.get('from_high_pct', 0)
    from_low_pct = data.get('from_low_pct', 0)
    vol_ratio = data.get('volume_ratio', 1)

    patterns = []
    signals = []
    base_score = 50

    # Get moving averages
    ma5 = data.get('MA5')
    ma20 = data.get('MA20')
    ma60 = data.get('MA60')
    ma120 = data.get('MA120')

    # MA Cross patterns
    if ma5 and ma20:
        if ma5 > ma20 * 1.02:
            patterns.append({"name": "MA黃金交叉", "type": "bullish", "confidence": 85, "description": "MA5上穿MA20 - 多頭排列"})
            base_score += 15
        elif ma5 < ma20 * 0.98:
            patterns.append({"name": "MA死亡交叉", "type": "bearish", "confidence": 85, "description": "MA5下穿MA20 - 空頭排列"})
            base_score -= 15

    # MA Price Position
    if ma20:
        if price > ma20 * 1.05:
            patterns.append({"name": "站上MA20", "type": "bullish", "confidence": 75, "description": "價格突破MA20均線"})
            base_score += 10
        elif price < ma20 * 0.95:
            patterns.append({"name": "跌破MA20", "type": "bearish", "confidence": 75, "description": "價格跌破MA20均線"})
            base_score -= 10

    if ma60 and price > ma60:
        base_score += 5
        signals.append("【MA】價格站在MA60均線上方")
    elif ma60 and price < ma60:
        base_score -= 5
        signals.append("【MA】價格在MA60均線下方")

    # RSI Analysis
    if rsi:
        if rsi > 70:
            patterns.append({"name": "RSI超買", "type": "bearish", "confidence": 70, "description": f"RSI={rsi:.1f} 超買區"})
            base_score -= 12
        elif rsi < 30:
            patterns.append({"name": "RSI超賣", "type": "bullish", "confidence": 70, "description": f"RSI={rsi:.1f} 超賣區"})
            base_score += 12
        elif rsi > 60:
            patterns.append({"name": "RSI偏多", "type": "bullish", "confidence": 55, "description": f"RSI={rsi:.1f} 偏多區"})
            base_score += 5
        elif rsi < 40:
            patterns.append({"name": "RSI偏空", "type": "bearish", "confidence": 55, "description": f"RSI={rsi:.1f} 偏空區"})
            base_score -= 5

    # MACD Analysis
    if macd and signal:
        if macd > signal > 0:
            patterns.append({"name": "MACD多頭", "type": "bullish", "confidence": 75, "description": "MACD在零軸上方"})
            base_score += 10
        elif macd < signal < 0:
            patterns.append({"name": "MACD空頭", "type": "bearish", "confidence": 75, "description": "MACD在零軸下方"})
base_score -= 10

    # Bollinger Bands Analysis
    bb_upper = data.get('BB_UPPER')
    bb_lower = data.get('BB_LOWER')

    if bb_upper and bb_lower:
        if price > bb_upper:
            patterns.append({"name": "BB突破上軌", "type": "bearish", "confidence": 70, "description": "價格突破BB上軌 - 超買"})
            base_score -= 10
        elif price < bb_lower:
            patterns.append({"name": "BB觸及下軌", "type": "bullish", "confidence": 70, "description": "價格觸及BB下軌 - 超賣"})
            base_score += 10

    # Classic Cai Sen Patterns
    if from_low_pct < 15 and change_pct > 0:
        patterns.append({"name": "W底", "type": "bullish", "confidence": 80, "description": "W底形成 - 底部反轉"})
        base_score += 20

    if from_low_pct > 5 and from_low_pct < 25 and change_pct > 0:
        patterns.append({"name": "破底翻", "type": "bullish", "confidence": 82, "description": "破底翻成功 - 多頭止穩"})
        base_score += 18

    if from_high_pct < 10 and change_pct < 0:
        patterns.append({"name": "M頭", "type": "bearish", "confidence": 80, "description": "M頭形成 - 頭部反轉"})
        base_score -= 20

    if from_high_pct < 8 and change_pct < -2:
        patterns.append({"name": "假突破陷阱", "type": "bearish_trap", "confidence": 75, "description": "世紀陷阱 - 誘多失敗"})
        base_score -= 15

    # Volume Analysis
    if vol_ratio > 2.0:
        if change_pct > 0:
            signals.append("【量】異常放量上漲")
            base_score += 15
        else:
            signals.append("【量】異常放量下跌")
            base_score -= 15
    elif vol_ratio > 1.5:
        if change_pct > 0:
            signals.append("【量】溫和放量上漲")
            base_score += 8
        else:
            signals.append("【量】溫和放量下跌")
            base_score -= 8

    # 52-week Position
    if from_low_pct < 8:
        signals.append("【位】極度超賣 - 歷史低位區")
        base_score += 12
    elif from_high_pct < 5:
        signals.append("【位】接近52W高點 - M頭風險")
        base_score -= 12

    # Risk/Reward
    upside = from_high_pct
    downside = from_low_pct
    if upside > downside * 2:
        signals.append("【風】優秀風險回報比")
        base_score += 12
    elif downside > upside * 1.5:
        signals.append("【風】不良風險回報比")
        base_score -= 12

    # Sort patterns by confidence
    patterns.sort(key=lambda x: x.get("confidence", 0), reverse=True)

    # Clamp score
    final_score = max(0, min(100, base_score))

    # Recommendation
    if final_score >= 70:
        recommendation = "Buy"
    elif final_score >= 55:
        recommendation = "Hold"
    elif final_score >= 40:
        recommendation = "Watch"
    else:
        recommendation = "Sell"

    return patterns[:5], final_score, recommendation

def main():
    """Main execution function"""
    print("=" * 60)
    print("Cai Sen Enhanced Analysis v5.0 - 5-Year Historical Data")
    print("=" * 60)

    # Load historical data
    print("\n[Loading Historical Data from Yahoo Finance]")
    historical_data = load_historical_data()
    print(f"  Loaded {len(historical_data)} stocks with 5-year data")

    # Analyze each stock
    results = {}
    print("\n[Running Technical Analysis]")

    for symbol, data in historical_data.items():
        patterns, score, recommendation = detect_patterns_from_history(data, symbol)
        signals = []

        for p in patterns:
            if p.get('confidence', 0) >= 70:
                signals.append(f"【{p['name']}】{p['description']}")

        results[symbol] = {
            "patterns": patterns,
            "signals": signals,
            "score": score,
            "recommendation": recommendation
        }

        rsi = data.get('RSI', 'N/A')
        rsi_str = f"{rsi:.1f}" if isinstance(rsi, float) else str(rsi)
        print(f"  {symbol}: Score={score} | Rec={recommendation} | RSI={rsi_str}")

    # Summary
    print("\n" + "=" * 60)
    print("ANALYSIS SUMMARY")
    print("=" * 60)
    buy_list = [k for k, v in results.items() if v.get("recommendation") == "Buy"]
    sell_list = [k for k, v in results.items() if v.get("recommendation") == "Sell"]
    print(f"  BUY signals: {', '.join(buy_list) if buy_list else 'None'}")
    print(f"  SELL signals: {', '.join(sell_list) if sell_list else 'None'}")

    return results, historical_data

if __name__ == "__main__":
    main()
