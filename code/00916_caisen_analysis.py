#!/usr/bin/env python3
"""
Cai Sen Technical Analysis for Longyuan Power (00916)
Focus on Price and Volume Analysis (No MA)
Analyzes 3-month, 6-month, and 1-year trends
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path
import json

def load_stock_data(filepath):
    """Load and clean stock data"""
    df = pd.read_csv(filepath)

    # Clean column names
    df.columns = ['Date', 'Price', 'Open', 'High', 'Low', 'Volume', 'Change']

    # Parse dates
    df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y')

    # Clean numeric columns
    for col in ['Price', 'Open', 'High', 'Low']:
        df[col] = df[col].astype(str).str.replace(',', '').astype(float)

    # Clean volume - handle M (million) and B (billion) suffixes
    def parse_volume(vol):
        vol_str = str(vol).strip()
        if 'B' in vol_str:
            return float(vol_str.replace('B', '').replace(',', '')) * 1000000000
        elif 'M' in vol_str:
            return float(vol_str.replace('M', '').replace(',', '')) * 1000000
        elif 'K' in vol_str:
            return float(vol_str.replace('K', '').replace(',', '')) * 1000
        else:
            try:
                return float(vol_str.replace(',', ''))
            except:
                return 0

    df['Volume'] = df['Volume'].apply(parse_volume)

    # Clean change percentage
    df['Change'] = df['Change'].astype(str).str.replace('%', '').astype(float)

    # Sort by date ascending
    df = df.sort_values('Date').reset_index(drop=True)

    return df

def find_swing_points(df, lookback=10):
    """Find swing highs and lows for pattern recognition"""
    df = df.copy()

    # Find local maxima (swing highs)
    df['swing_high'] = (df['High'] == df['High'].rolling(lookback, center=True, min_periods=1).max())

    # Find local minima (swing lows)
    df['swing_low'] = (df['Low'] == df['Low'].rolling(lookback, center=True, min_periods=1).min())

    return df

def analyze_price_volume(df, period_name, days):
    """
    Cai Sen Price and Volume Analysis (No MA)
    Focus on:
    - Price momentum and structure
    - Volume analysis
    - Support/Resistance levels
    - Pattern recognition
    - Price measurement (測幅)
    """
    end_date = df['Date'].max()
    start_date = end_date - timedelta(days=days)

    period_df = df[df['Date'] >= start_date].copy()

    if len(period_df) < 20:
        return None

    # Current data
    current_price = period_df['Price'].iloc[-1]
    current_volume = period_df['Volume'].iloc[-1]
    start_price = period_df['Price'].iloc[0]
    period_high = period_df['High'].max()
    period_low = period_df['Low'].min()

    # Price change
    price_change = current_price - start_price
    change_pct = (price_change / start_price) * 100

    # Volume analysis
    avg_volume = period_df['Volume'].mean()
    recent_volume_avg = period_df['Volume'].tail(10).mean()
    volume_ratio = current_volume / avg_volume if avg_volume > 0 else 1

    # Volume trend
    volume_change_pct = ((recent_volume_avg - avg_volume) / avg_volume) * 100

    # Find swing points
    period_df = find_swing_points(period_df, lookback=5)
    swing_highs = period_df[period_df['swing_high']]['Price'].values
    swing_lows = period_df[period_df['swing_low']]['Price'].values

    # Support and Resistance
    resistance = period_high
    support = period_low

    # Find key support/resistance from swing points
    if len(swing_highs) > 0:
        resistance = swing_highs[-1]  # Recent swing high
    if len(swing_lows) > 0:
        support = swing_lows[-1]  # Recent swing low

    # Cai Sen signals
    signals = []
    score = 50

    # 1. Price Position Analysis (Cai Sen core principle)
    distance_from_high = ((period_high - current_price) / period_high) * 100
    distance_from_low = ((current_price - period_low) / period_low) * 100

    if distance_from_low < 5:
        signals.append(f"Near period low ({distance_from_low:.1f}%) - Strong support zone")
        score += 20
    elif distance_from_low < 10:
        signals.append(f"Within 10% of period low - Potential W-bottom")
        score += 15
    elif distance_from_high < 5:
        signals.append(f"Near period high ({distance_from_high:.1f}%) - Resistance zone")
        score -= 15
    elif distance_from_high < 10:
        signals.append(f"Within 10% of period high - Monitor for M-top")
        score -= 10

    # 2. Volume Analysis (Cai Sen volume principle)
    if volume_ratio > 2.0:
        signals.append(f"Exceptional volume spike ({volume_ratio:.1f}x avg) - Strong conviction")
        score += 15
    elif volume_ratio > 1.5:
        signals.append(f"High volume ({volume_ratio:.1f}x avg) - Institutional interest")
        score += 10
    elif volume_ratio < 0.5:
        signals.append(f"Low volume ({volume_ratio:.1f}x avg) - Weak participation")
        score -= 5

    # Volume trend
    if volume_change_pct > 50:
        signals.append(f"Volume increasing (+{volume_change_pct:.0f}%) - Accumulation possible")
        score += 10
    elif volume_change_pct < -50:
        signals.append(f"Volume declining ({volume_change_pct:.0f}%) - Distribution possible")
        score -= 10

    # 3. Price Momentum
    if abs(change_pct) > 20:
        signals.append(f"Strong momentum: {change_pct:+.1f}%")
        score += 10
    elif abs(change_pct) > 10:
        signals.append(f"Moderate momentum: {change_pct:+.1f}%")
        score += 5
    elif abs(change_pct) < 3:
        signals.append(f"Range-bound: {change_pct:+.1f}%")
        score -= 5

    # 4. Pattern Recognition (Cai Sen 12 patterns)
    patterns_found = []

    # W-bottom detection
    if len(swing_lows) >= 3:
        for i in range(len(swing_lows) - 2):
            # Two lows with higher middle (W shape)
            if swing_lows[i+1] > swing_lows[i] and swing_lows[i+1] > swing_lows[i+2]:
                if abs(swing_lows[i] - swing_lows[i+2]) / swing_lows[i] < 0.08:
                    patterns_found.append("W-Bottom (Double Bottom)")
                    score += 15
                    break

    # M-top detection
    if len(swing_highs) >= 3:
        for i in range(len(swing_highs) - 2):
            # Two highs with lower middle (M shape)
            if swing_highs[i+1] < swing_highs[i] and swing_highs[i+1] < swing_highs[i+2]:
                if abs(swing_highs[i] - swing_highs[i+2]) / swing_highs[i] < 0.08:
                    patterns_found.append("M-Top (Double Top)")
                    score -= 15
                    break

    # Head and Shoulders detection
    if len(swing_highs) >= 3:
        for i in range(len(swing_highs) - 2):
            # Head higher than both shoulders
            if swing_highs[i+1] > swing_highs[i] * 1.03 and swing_highs[i+1] > swing_highs[i+2] * 1.03:
                patterns_found.append("Head and Shoulders (Bearish)")
                score -= 20
                break

    # Inverse Head and Shoulders
    if len(swing_lows) >= 3:
        for i in range(len(swing_lows) - 2):
            # Head lower than both shoulders
            if swing_lows[i+1] < swing_lows[i] * 0.97 and swing_lows[i+1] < swing_lows[i+2] * 0.97:
                patterns_found.append("Inverse Head and Shoulders (Bullish)")
                score += 20
                break

    # 5. Price Measurement (測幅)
    # Calculate pattern height for target projection
    if len(swing_highs) >= 2 and len(swing_lows) >= 2:
        recent_high = max(swing_highs[-2:])
        recent_low = min(swing_lows[-2:])
        pattern_height = recent_high - recent_low

        # Upside target (if bullish)
        if current_price < (recent_high + recent_low) / 2:  # In lower half
            upside_target = current_price + pattern_height
            signals.append(f"Price measurement target: {upside_target:.2f} (pattern height: {pattern_height:.2f})")
            if upside_target > period_high:
                score += 5

        # Downside target (if bearish)
        if current_price > (recent_high + recent_low) / 2:  # In upper half
            downside_target = current_price - pattern_height
            signals.append(f"Price measurement target: {downside_target:.2f}")
            if downside_target < period_low:
                score -= 10

    # 6. Trend Structure
    # Higher highs and higher lows = uptrend
    # Lower highs and lower lows = downtrend
    if len(swing_highs) >= 2 and len(swing_lows) >= 2:
        recent_2_highs = swing_highs[-2:]
        recent_2_lows = swing_lows[-2:]

        if recent_2_highs[1] > recent_2_highs[0] and recent_2_lows[1] > recent_2_lows[0]:
            signals.append("Uptrend structure - Higher highs and higher lows")
            score += 10
        elif recent_2_highs[1] < recent_2_highs[0] and recent_2_lows[1] < recent_2_lows[0]:
            signals.append("Downtrend structure - Lower highs and lower lows")
            score -= 10

    # 7. Volatility analysis
    price_std = period_df['Price'].pct_change().std() * 100
    if price_std > 5:
        signals.append(f"High volatility ({price_std:.1f}%) - Higher risk")
        score -= 5
    elif price_std < 2:
        signals.append(f"Low volatility ({price_std:.1f}%) - Consolidation")

    # Determine recommendation
    if score >= 75:
        recommendation = "Strong Buy"
    elif score >= 65:
        recommendation = "Buy"
    elif score >= 50:
        recommendation = "Hold"
    elif score >= 40:
        recommendation = "Watch"
    else:
        recommendation = "Sell"

    # Determine trend
    if change_pct > 5:
        trend = "bullish"
    elif change_pct < -5:
        trend = "bearish"
    else:
        trend = "neutral"

    return {
        "period": period_name,
        "days": days,
        "start_date": start_date.strftime("%Y-%m-%d"),
        "end_date": end_date.strftime("%Y-%m-%d"),
        "start_price": round(start_price, 2),
        "current_price": round(current_price, 2),
        "period_high": round(period_high, 2),
        "period_low": round(period_low, 2),
        "support": round(support, 2),
        "resistance": round(resistance, 2),
        "price_change": round(price_change, 2),
        "change_pct": round(change_pct, 2),
        "trend": trend,
        "volume": {
            "current": round(current_volume / 1000000, 2),
            "average": round(avg_volume / 1000000, 2),
            "ratio": round(volume_ratio, 2),
            "trend_pct": round(volume_change_pct, 2)
        },
        "patterns": patterns_found,
        "signals": signals,
        "score": score,
        "recommendation": recommendation
    }

def generate_report(df, results):
    """Generate HTML report for Cai Sen analysis"""

    html = '''<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>00916 Longyuan Power - Cai Sen Price-Volume Analysis</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }

        body {
            font-family: 'Segoe UI', 'Microsoft YaHei', sans-serif;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            min-height: 100vh;
            padding: 20px;
            color: #e2e8f0;
        }

        .container { max-width: 1200px; margin: 0 auto; }

        .header {
            text-align: center;
            padding: 30px;
            background: linear-gradient(135deg, #1e3a5f 0%, #0f172a 100%);
            border-radius: 20px;
            margin-bottom: 30px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
        }

        .header h1 {
            font-size: 28px;
            color: #38bdf8;
            margin-bottom: 10px;
        }

        .stock-info {
            display: flex;
            justify-content: center;
            gap: 30px;
            margin-top: 15px;
        }

        .stock-info-item {
            text-align: center;
        }

        .stock-info-item .label { font-size: 12px; color: #94a3b8; }
        .stock-info-item .value { font-size: 18px; font-weight: bold; color: #fff; }

        .summary-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            margin-bottom: 30px;
        }

        @media (max-width: 768px) {
            .summary-grid { grid-template-columns: 1fr; }
        }

        .analysis-card {
            background: #1e293b;
            border-radius: 16px;
            padding: 25px;
            border-left: 5px solid;
        }

        .analysis-card.strong_buy { border-left-color: #22c55e; }
        .analysis-card.buy { border-left-color: #4ade80; }
        .analysis-card.hold { border-left-color: #f59e0b; }
        .analysis-card.watch { border-left-color: #64748b; }
        .analysis-card.sell { border-left-color: #ef4444; }
        .analysis-card.bullish { border-left-color: #22c55e; }
        .analysis-card.bearish { border-left-color: #ef4444; }
        .analysis-card.neutral { border-left-color: #f59e0b; }

        .period-title {
            font-size: 20px;
            font-weight: bold;
            margin-bottom: 15px;
            color: #fff;
        }

        .price-section {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 10px;
            margin-bottom: 15px;
        }

        .price-item {
            background: rgba(255,255,255,0.05);
            padding: 10px;
            border-radius: 8px;
            text-align: center;
        }

        .price-item .label { font-size: 11px; color: #94a3b8; }
        .price-item .value { font-size: 16px; font-weight: bold; color: #fff; }

        .recommendation {
            display: inline-block;
            padding: 8px 20px;
            border-radius: 20px;
            font-size: 16px;
            font-weight: bold;
            margin: 10px 0;
        }

        .recommendation.strong_buy { background: rgba(34, 197, 94, 0.3); color: #22c55e; }
        .recommendation.buy { background: rgba(74, 222, 128, 0.3); color: #4ade80; }
        .recommendation.hold { background: rgba(245, 158, 11, 0.3); color: #f59e0b; }
        .recommendation.watch { background: rgba(100, 116, 139, 0.3); color: #94a3b8; }
        .recommendation.sell { background: rgba(239, 68, 68, 0.3); color: #ef4444; }

        .score-bar {
            height: 12px;
            background: #0f172a;
            border-radius: 6px;
            margin: 15px 0;
            overflow: hidden;
        }

        .score-fill { height: 100%; border-radius: 6px; transition: width 0.5s; }
        .score-fill.high { background: linear-gradient(90deg, #22c55e, #10b981); }
        .score-fill.medium { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
        .score-fill.low { background: linear-gradient(90deg, #ef4444, #dc2626); }

        .signals-section {
            margin-top: 15px;
        }

        .signal-item {
            font-size: 12px;
            color: #cbd5e1;
            padding: 6px 0;
            border-bottom: 1px solid rgba(100, 116, 139, 0.2);
        }

        .signal-item:last-child { border-bottom: none; }

        .volume-section {
            background: rgba(255,255,255,0.05);
            padding: 12px;
            border-radius: 8px;
            margin-top: 10px;
        }

        .volume-item {
            display: flex;
            justify-content: space-between;
            font-size: 12px;
            padding: 3px 0;
        }

        .volume-item .label { color: #94a3b8; }
        .volume-item .value { color: #fff; font-weight: bold; }

        .pattern-tag {
            display: inline-block;
            background: rgba(56, 189, 248, 0.2);
            color: #38bdf8;
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 11px;
            margin: 5px 3px;
        }

        .footer {
            text-align: center;
            padding: 20px;
            color: #64748b;
            font-size: 12px;
            margin-top: 30px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>00916 Longyuan Power (龍源電力)</h1>
            <div class="subtitle">Cai Sen Price & Volume Analysis | 蔡森量價分析</div>
            <div class="subtitle">Analysis Date: ''' + datetime.now().strftime("%Y-%m-%d %H:%M") + '''</div>
            <div class="stock-info">
                <div class="stock-info-item">
                    <div class="label">Data Range</div>
                    <div class="value">''' + df['Date'].min().strftime("%Y-%m-%d") + ''' to ''' + df['Date'].max().strftime("%Y-%m-%d") + '''</div>
                </div>
                <div class="stock-info-item">
                    <div class="label">Current Price</div>
                    <div class="value">$''' + f"{df['Price'].iloc[-1]:.2f}" + '''</div>
                </div>
                <div class="stock-info-item">
                    <div class="label">Total Records</div>
                    <div class="value">''' + str(len(df)) + '''</div>
                </div>
            </div>
        </div>
'''

    # Analysis cards for each period
    for period in ['3-month', '6-month', '1-year']:
        result = results.get(period)
        if not result:
            continue

        trend_class = result['trend']
        score = result['score']

        if score >= 75:
            score_class = "high"
            rec_class = "strong_buy"
        elif score >= 65:
            score_class = "high"
            rec_class = "buy"
        elif score >= 50:
            score_class = "medium"
            rec_class = "hold"
        elif score >= 40:
            score_class = "medium"
            rec_class = "watch"
        else:
            score_class = "low"
            rec_class = "sell"

        period_title = period.replace('-', ' ').title()

        html += f'''
        <div class="analysis-card {trend_class}">
            <div class="period-title">{period_title} Analysis</div>

            <div class="price-section">
                <div class="price-item">
                    <div class="label">Start Price</div>
                    <div class="value">${result['start_price']:.2f}</div>
                </div>
                <div class="price-item">
                    <div class="label">Current Price</div>
                    <div class="value">${result['current_price']:.2f}</div>
                </div>
                <div class="price-item">
                    <div class="label">Change</div>
                    <div class="value" style="color: {'#22c55e' if result['change_pct'] > 0 else '#ef4444'};">{result['change_pct']:+.2f}%</div>
                </div>
                <div class="price-item">
                    <div class="label">Period Range</div>
                    <div class="value">${result['period_low']:.2f} - ${result['period_high']:.2f}</div>
                </div>
            </div>

            <div class="price-section">
                <div class="price-item">
                    <div class="label">Support</div>
                    <div class="value" style="color: #22c55e;">${result['support']:.2f}</div>
                </div>
                <div class="price-item">
                    <div class="label">Resistance</div>
                    <div class="value" style="color: #ef4444;">${result['resistance']:.2f}</div>
                </div>
            </div>

            <div class="volume-section">
                <div class="volume-item">
                    <span class="label">Current Volume</span>
                    <span class="value">{result['volume']['current']:.2f}M</span>
                </div>
                <div class="volume-item">
                    <span class="label">Average Volume</span>
                    <span class="value">{result['volume']['average']:.2f}M</span>
                </div>
                <div class="volume-item">
                    <span class="label">Volume Ratio</span>
                    <span class="value">{result['volume']['ratio']:.2f}x</span>
                </div>
                <div class="volume-item">
                    <span class="label">Volume Trend</span>
                    <span class="value" style="color: {'#22c55e' if result['volume']['trend_pct'] > 0 else '#ef4444'};">{result['volume']['trend_pct']:+.1f}%</span>
                </div>
            </div>
'''

        # Add patterns
        if result['patterns']:
            html += '<div style="margin-top: 10px;">'
            for pattern in result['patterns']:
                html += f'<span class="pattern-tag">{pattern}</span>'
            html += '</div>'

        html += f'''
            <span class="recommendation {rec_class}">{result['recommendation']}</span>

            <div class="score-bar">
                <div class="score-fill {score_class}" style="width: {score}%"></div>
            </div>
            <div style="text-align: center; color: #94a3b8; font-size: 13px;">Cai Sen Score: {score}/100</div>

            <div class="signals-section">
'''

        for signal in result['signals']:
            html += f'<div class="signal-item">• {signal}</div>'

        html += '''
            </div>
        </div>
'''

    html += '''
        <div class="footer">
            <p>本報告採用蔡森技術分析 - 專注於價格與成交量</p>
            <p>Cai Sen Technical Analysis - Price & Volume Focus | No Moving Averages</p>
        </div>
    </div>
</body>
</html>
'''

    return html

def main():
    print("=" * 70)
    print("00916 Longyuan Power - Cai Sen Price & Volume Analysis")
    print("=" * 70)

    # Load data
    data_path = "/workspace/user_input_files/Longyuan 2019-2026.csv"
    print(f"\nLoading data from: {data_path}")
    df = load_stock_data(data_path)
    print(f"Loaded {len(df)} records")
    print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
    print(f"Current price: ${df['Price'].iloc[-1]:.2f}")

    # Analyze different timeframes
    results = {}

    print("\n" + "=" * 70)
    print("Cai Sen Price & Volume Analysis (No MA)")
    print("=" * 70)

    # 3-month analysis
    print("\n--- 3-Month Analysis ---")
    result_3m = analyze_price_volume(df, "3-month", 90)
    if result_3m:
        results["3-month"] = result_3m
        print(f"Trend: {result_3m['trend']}")
        print(f"Price: ${result_3m['current_price']:.2f} ({result_3m['change_pct']:+.2f}%)")
        print(f"Volume: {result_3m['volume']['current']:.2f}M (avg: {result_3m['volume']['average']:.2f}M)")
        print(f"Support: ${result_3m['support']:.2f} | Resistance: ${result_3m['resistance']:.2f}")
        print(f"Patterns: {', '.join(result_3m['patterns']) if result_3m['patterns'] else 'None'}")
        print(f"Recommendation: {result_3m['recommendation']} (Score: {result_3m['score']})")

    # 6-month analysis
    print("\n--- 6-Month Analysis ---")
    result_6m = analyze_price_volume(df, "6-month", 180)
    if result_6m:
        results["6-month"] = result_6m
        print(f"Trend: {result_6m['trend']}")
        print(f"Price: ${result_6m['current_price']:.2f} ({result_6m['change_pct']:+.2f}%)")
        print(f"Volume: {result_6m['volume']['current']:.2f}M (avg: {result_6m['volume']['average']:.2f}M)")
        print(f"Support: ${result_6m['support']:.2f} | Resistance: ${result_6m['resistance']:.2f}")
        print(f"Patterns: {', '.join(result_6m['patterns']) if result_6m['patterns'] else 'None'}")
        print(f"Recommendation: {result_6m['recommendation']} (Score: {result_6m['score']})")

    # 1-year analysis
    print("\n--- 1-Year Analysis ---")
    result_1y = analyze_price_volume(df, "1-year", 365)
    if result_1y:
        results["1-year"] = result_1y
        print(f"Trend: {result_1y['trend']}")
        print(f"Price: ${result_1y['current_price']:.2f} ({result_1y['change_pct']:+.2f}%)")
        print(f"Volume: {result_1y['volume']['current']:.2f}M (avg: {result_1y['volume']['average']:.2f}M)")
        print(f"Support: ${result_1y['support']:.2f} | Resistance: ${result_1y['resistance']:.2f}")
        print(f"Patterns: {', '.join(result_1y['patterns']) if result_1y['patterns'] else 'None'}")
        print(f"Recommendation: {result_1y['recommendation']} (Score: {result_1y['score']})")

    # Generate HTML report
    print("\n" + "=" * 70)
    print("GENERATING REPORT")
    print("=" * 70)

    html_content = generate_report(df, results)

    # Save HTML
    output_dir = Path("/workspace/docs")
    output_file = output_dir / "00916_longyuan_analysis.html"
    output_file.write_text(html_content, encoding="utf-8")
    print(f"\nReport saved to: {output_file}")

    # Save JSON data
    json_file = output_dir / "00916_analysis_data.json"
    json_data = {
        "timestamp": datetime.now().isoformat(),
        "stock": "00916 Longyuan Power",
        "data_range": {
            "start": df['Date'].min().isoformat(),
            "end": df['Date'].max().isoformat()
        },
        "analysis": results
    }
    json_file.write_text(json.dumps(json_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Data saved to: {json_file}")

    return results

if __name__ == "__main__":
    main()
