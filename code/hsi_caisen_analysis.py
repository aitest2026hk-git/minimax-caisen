#!/usr/bin/env python3
"""
Cai Sen Technical Analysis for HSI Historical Data
Analyzes 3-month, 6-month, and 1-year trends using Cai Sen methodology
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path
import json

# Load and process data
def load_hsi_data(filepath):
    """Load and clean HSI historical data"""
    df = pd.read_csv(filepath)

    # Clean column names
    df.columns = ['Date', 'Price', 'Open', 'High', 'Low', 'Volume', 'Change']

    # Parse dates
    df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y')

    # Clean numeric columns
    for col in ['Price', 'Open', 'High', 'Low']:
        df[col] = df[col].astype(str).str.replace(',', '').astype(float)

    # Clean volume
    df['Volume'] = df['Volume'].astype(str).str.replace('B', '000000000').str.replace('M', '000000').str.replace(',', '')
    df['Volume'] = pd.to_numeric(df['Volume'], errors='coerce')

    # Clean change percentage
    df['Change'] = df['Change'].astype(str).str.replace('%', '').astype(float)

    # Sort by date ascending
    df = df.sort_values('Date').reset_index(drop=True)

    return df

def calculate_moving_averages(df):
    """Calculate key moving averages"""
    df['MA20'] = df['Price'].rolling(window=20).mean()
    df['MA60'] = df['Price'].rolling(window=60).mean()
    df['MA120'] = df['Price'].rolling(window=120).mean()
    df['MA240'] = df['Price'].rolling(window=240).mean()

    # Exponential moving averages
    df['EMA20'] = df['Price'].ewm(span=20).mean()
    df['EMA60'] = df['Price'].ewm(span=60).mean()

    return df

def find_local_extrema(df, window=10):
    """Find local maxima and minima for pattern recognition"""
    df['is_local_max'] = df['Price'].rolling(window=window, center=True).max() == df['Price']
    df['is_local_min'] = df['Price'].rolling(window=window, center=True).min() == df['Price']
    return df

def calculate_volatility(df, window=20):
    """Calculate volatility measures"""
    df['volatility'] = df['Price'].pct_change().rolling(window=window).std() * 100
    df['atr'] = df['High'].rolling(window=14).max() - df['Low'].rolling(window=14).min()
    return df

def analyze_trend(df, period_name, days):
    """Analyze trend for a specific period using Cai Sen methodology"""
    end_date = df['Date'].max()
    start_date = end_date - timedelta(days=days)

    period_df = df[df['Date'] >= start_date].copy()

    if len(period_df) < 10:
        return None

    current_price = period_df['Price'].iloc[-1]
    start_price = period_df['Price'].iloc[0]
    period_high = period_df['High'].max()
    period_low = period_df['Low'].min()

    # Calculate change
    price_change = current_price - start_price
    change_pct = (price_change / start_price) * 100

    # Moving averages for this period
    ma_values = {}
    for ma in ['MA20', 'MA60', 'MA120', 'MA240']:
        if ma in period_df.columns:
            ma_values[ma] = period_df[ma].iloc[-1]

    # Golden Cross / Death Cross detection
    ma_status = "neutral"
    if 'MA50' in period_df.columns and 'MA200' in period_df.columns:
        ma50 = period_df['MA50'].iloc[-1] if not pd.isna(period_df['MA50'].iloc[-1]) else current_price
        ma200 = period_df['MA200'].iloc[-1] if not pd.isna(period_df['MA200'].iloc[-1]) else current_price
        if ma50 > ma200:
            ma_status = "golden_cross"
        elif ma50 < ma200:
            ma_status = "death_cross"

    # Support and Resistance
    support = period_low
    resistance = period_high

    # Find key levels (recent swing highs/lows)
    period_df = find_local_extrema(period_df, window=5)
    highs = period_df[period_df['is_local_max']]['Price'].tail(5).tolist()
    lows = period_df[period_df['is_local_min']]['Price'].tail(5).tolist()

    # Determine trend direction
    if change_pct > 5:
        trend = "bullish"
    elif change_pct < -5:
        trend = "bearish"
    else:
        trend = "neutral"

    # Cai Sen pattern signals
    signals = []
    score = 50

    # Price position analysis
    distance_from_high = ((period_high - current_price) / period_high) * 100
    distance_from_low = ((current_price - period_low) / period_low) * 100

    if distance_from_low < 10:
        signals.append("Near period low - possible W-bottom formation")
        score += 15
    elif distance_from_high < 10:
        signals.append("Near period high - possible M-top formation")
        score -= 10

    # Moving average position
    if 'MA20' in ma_values and not pd.isna(ma_values['MA20']):
        if current_price > ma_values['MA20']:
            signals.append("Price above MA20 - short-term bullish")
            score += 5
        else:
            signals.append("Price below MA20 - short-term bearish")
            score -= 5

    if 'MA60' in ma_values and not pd.isna(ma_values['MA60']):
        if current_price > ma_values['MA60']:
            signals.append("Price above MA60 - medium-term bullish")
            score += 5
        else:
            signals.append("Price below MA60 - medium-term bearish")
            score -= 5

    # Trend strength
    if abs(change_pct) > 15:
        signals.append(f"Strong momentum: {change_pct:.1f}%")
        score += 10
    elif abs(change_pct) < 3:
        signals.append(f"Weak momentum: {change_pct:.1f}%")
        score -= 5

    # Volume analysis
    avg_volume = period_df['Volume'].mean()
    recent_volume = period_df['Volume'].tail(5).mean()
    if recent_volume > avg_volume * 1.2:
        signals.append("High volume activity - institutional interest")
        score += 5

    # Determine recommendation
    if score >= 70:
        recommendation = "Buy"
    elif score >= 55:
        recommendation = "Hold"
    elif score >= 40:
        recommendation = "Watch"
    else:
        recommendation = "Sell"

    return {
        "period": period_name,
        "days": days,
        "start_date": start_date.strftime("%Y-%m-%d"),
        "end_date": end_date.strftime("%Y-%m-%d"),
        "start_price": round(start_price, 2),
        "current_price": round(current_price, 2),
        "period_high": round(period_high, 2),
        "period_low": round(period_low, 2),
        "price_change": round(price_change, 2),
        "change_pct": round(change_pct, 2),
        "trend": trend,
        "support": round(support, 2),
        "resistance": round(resistance, 2),
        "ma_values": {k: round(v, 2) if not pd.isna(v) else None for k, v in ma_values.items()},
        "ma_status": ma_status,
        "signals": signals,
        "score": score,
        "recommendation": recommendation
    }

def detect_chart_patterns(df, lookback_days):
    """Detect major Cai Sen chart patterns"""
    end_date = df['Date'].max()
    start_date = end_date - timedelta(days=lookback_days)

    period_df = df[df['Date'] >= start_date].copy()

    patterns = []

    # Find local extrema
    period_df = find_local_extrema(period_df, window=10)

    local_highs = period_df[period_df['is_local_max']]['Price'].values
    local_lows = period_df[period_df['is_local_min']]['Price'].values

    # W-bottom detection
    if len(local_lows) >= 3:
        # Check for W-bottom: two lows with a higher middle low
        for i in range(len(local_lows) - 2):
            if local_lows[i+1] > local_lows[i] and local_lows[i+1] > local_lows[i+2]:
                # Check if the two outer lows are similar
                if abs(local_lows[i] - local_lows[i+2]) / local_lows[i] < 0.05:
                    patterns.append({
                        "type": "W-Bottom",
                        "confidence": "medium",
                        "description": "Double bottom formation detected"
                    })
                    break

    # M-top detection
    if len(local_highs) >= 3:
        for i in range(len(local_highs) - 2):
            if local_highs[i+1] < local_highs[i] and local_highs[i+1] < local_highs[i+2]:
                if abs(local_highs[i] - local_highs[i+2]) / local_highs[i] < 0.05:
                    patterns.append({
                        "type": "M-Top",
                        "confidence": "medium",
                        "description": "Double top formation detected"
                    })
                    break

    # Head and Shoulders (simplified)
    if len(local_highs) >= 3:
        # Look for head and shoulders pattern
        for i in range(len(local_highs) - 2):
            if local_highs[i+1] > local_highs[i] and local_highs[i+1] > local_highs[i+2]:
                # Head is higher than shoulders
                if local_highs[i+1] > local_highs[i] * 1.05 and local_highs[i+1] > local_highs[i+2] * 1.05:
                    patterns.append({
                        "type": "Head and Shoulders",
                        "confidence": "low",
                        "description": "Potential head and shoulders pattern"
                    })
                    break

    return patterns

def generate_analysis_report(df, analysis_results, patterns):
    """Generate HTML report for Cai Sen analysis"""

    html = '''<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HSI Cai Sen Technical Analysis Report</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }

        body {
            font-family: 'Segoe UI', 'Microsoft YaHei', sans-serif;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            min-height: 100vh;
            padding: 20px;
            color: #e2e8f0;
        }

        .container { max-width: 1400px; margin: 0 auto; }

        .header {
            text-align: center;
            padding: 30px;
            background: linear-gradient(135deg, #1e3a5f 0%, #0f172a 100%);
            border-radius: 20px;
            margin-bottom: 30px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
        }

        .header h1 {
            font-size: 32px;
            color: #38bdf8;
            margin-bottom: 10px;
        }

        .header .subtitle { font-size: 16px; color: #94a3b8; }

        .summary-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }

        .analysis-card {
            background: #1e293b;
            border-radius: 16px;
            padding: 25px;
            border-left: 4px solid;
        }

        .analysis-card.bullish { border-left-color: #22c55e; }
        .analysis-card.bearish { border-left-color: #ef4444; }
        .analysis-card.neutral { border-left-color: #f59e0b; }

        .card-title {
            font-size: 20px;
            font-weight: bold;
            margin-bottom: 15px;
            color: #fff;
        }

        .price-info {
            display: flex;
            justify-content: space-between;
            margin-bottom: 15px;
        }

        .price-item { text-align: center; }
        .price-item .label { font-size: 12px; color: #94a3b8; }
        .price-item .value { font-size: 18px; font-weight: bold; color: #fff; }

        .recommendation {
            display: inline-block;
            padding: 8px 20px;
            border-radius: 20px;
            font-size: 18px;
            font-weight: bold;
            margin: 10px 0;
        }

        .recommendation.buy { background: rgba(34, 197, 94, 0.2); color: #22c55e; }
        .recommendation.sell { background: rgba(239, 68, 68, 0.2); color: #ef4444; }
        .recommendation.hold { background: rgba(245, 158, 11, 0.2); color: #f59e0b; }
        .recommendation.watch { background: rgba(100, 116, 139, 0.2); color: #94a3b8; }

        .signals-list { margin-top: 15px; }

        .signal-item {
            font-size: 13px;
            color: #94a3b8;
            padding: 6px 0;
            border-bottom: 1px solid rgba(100, 116, 139, 0.2);
        }

        .signal-item:last-child { border-bottom: none; }

        .score-bar {
            height: 10px;
            background: #0f172a;
            border-radius: 5px;
            margin: 15px 0;
            overflow: hidden;
        }

        .score-fill { height: 100%; border-radius: 5px; transition: width 0.5s; }
        .score-fill.high { background: linear-gradient(90deg, #22c55e, #10b981); }
        .score-fill.medium { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
        .score-fill.low { background: linear-gradient(90deg, #ef4444, #dc2626); }

        .pattern-section {
            background: #1e293b;
            border-radius: 16px;
            padding: 25px;
            margin-bottom: 30px;
        }

        .pattern-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 15px;
            margin-top: 15px;
        }

        .pattern-item {
            background: rgba(255,255,255,0.05);
            padding: 15px;
            border-radius: 10px;
        }

        .pattern-type { font-weight: bold; color: #38bdf8; margin-bottom: 5px; }
        .pattern-desc { font-size: 13px; color: #94a3b8; }

        .stats-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
        }

        .stats-table th, .stats-table td {
            padding: 10px;
            text-align: left;
            border-bottom: 1px solid rgba(100, 116, 139, 0.2);
        }

        .stats-table th { color: #94a3b8; font-weight: normal; }
        .stats-table td { color: #fff; }

        .footer {
            text-align: center;
            padding: 20px;
            color: #64748b;
            font-size: 12px;
        }

        @media (max-width: 768px) {
            .summary-grid { grid-template-columns: 1fr; }
            .header h1 { font-size: 24px; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>HSI Cai Sen Technical Analysis</h1>
            <div class="subtitle">蔡森技術分析 | Analysis Date: ''' + datetime.now().strftime("%Y-%m-%d %H:%M") + '''</div>
            <div class="subtitle">Data Range: ''' + df['Date'].min().strftime("%Y-%m-%d") + ''' to ''' + df['Date'].max().strftime("%Y-%m-%d") + '''</div>
        </div>
'''

    # Summary statistics
    current_price = df['Price'].iloc[-1]
    price_1y_ago = df[df['Date'] >= df['Date'].max() - timedelta(days=365)]['Price'].iloc[0]
    high_all = df['High'].max()
    low_all = df['Low'].min()

    html += f'''
        <div class="summary-grid">
            <div class="analysis-card neutral">
                <div class="card-title">Current Market Status</div>
                <div class="price-info">
                    <div class="price-item">
                        <div class="label">Current Price</div>
                        <div class="value">{current_price:,.2f}</div>
                    </div>
                    <div class="price-item">
                        <div class="label">1Y Ago</div>
                        <div class="value">{price_1y_ago:,.2f}</div>
                    </div>
                </div>
                <div class="price-info">
                    <div class="price-item">
                        <div class="label">All-Time High</div>
                        <div class="value" style="color: #ef4444;">{high_all:,.2f}</div>
                    </div>
                    <div class="price-item">
                        <div class="label">All-Time Low</div>
                        <div class="value" style="color: #22c55e;">{low_all:,.2f}</div>
                    </div>
                </div>
            </div>
        </div>
'''

    # Period analysis
    for period in ['3-month', '6-month', '1-year']:
        result = analysis_results.get(period)
        if not result:
            continue

        trend_class = result['trend']
        score = result['score']

        if score >= 70:
            score_class = "high"
        elif score >= 40:
            score_class = "medium"
        else:
            score_class = "low"

        period_title = period.replace('-', ' ').title()

        html += f'''
        <div class="analysis-card {trend_class}">
            <div class="card-title">{period_title} Analysis</div>
            <div class="price-info">
                <div class="price-item">
                    <div class="label">Start Price</div>
                    <div class="value">{result['start_price']:,.2f}</div>
                </div>
                <div class="price-item">
                    <div class="label">Current Price</div>
                    <div class="value">{result['current_price']:,.2f}</div>
                </div>
                <div class="price-item">
                    <div class="label">Change</div>
                    <div class="value" style="color: {'#22c55e' if result['change_pct'] > 0 else '#ef4444'};">{result['change_pct']:+.2f}%</div>
                </div>
            </div>
            <div class="price-info">
                <div class="price-item">
                    <div class="label">Period High</div>
                    <div class="value" style="color: #ef4444;">{result['period_high']:,.2f}</div>
                </div>
                <div class="price-item">
                    <div class="label">Period Low</div>
                    <div class="value" style="color: #22c55e;">{result['period_low']:,.2f}</div>
                </div>
                <div class="price-item">
                    <div class="label">Support</div>
                    <div class="value" style="color: #22c55e;">{result['support']:,.2f}</div>
                </div>
                <div class="price-item">
                    <div class="label">Resistance</div>
                    <div class="value" style="color: #ef4444;">{result['resistance']:,.2f}</div>
                </div>
            </div>

            <span class="recommendation {result['recommendation'].lower()}">{result['recommendation']}</span>

            <div class="score-bar">
                <div class="score-fill {score_class}" style="width: {score}%"></div>
            </div>
            <div style="text-align: center; color: #94a3b8; font-size: 14px;">Cai Sen Score: {score}/100</div>

            <div class="signals-list">
'''

        for signal in result['signals']:
            html += f'<div class="signal-item">• {signal}</div>'

        html += '''
            </div>
        </div>
'''

    # Pattern analysis section
    html += '''
        <div class="pattern-section">
            <div class="card-title">Chart Patterns Detected</div>
            <div class="pattern-grid">
'''

    # Add patterns for each timeframe
    for period_name, days in [('3-month', 90), ('6-month', 180), ('1-year', 365)]:
        period_patterns = patterns.get(period_name, [])
        if period_patterns:
            for pattern in period_patterns:
                html += f'''
                <div class="pattern-item">
                    <div class="pattern-type">{pattern['type']} ({period_name})</div>
                    <div class="pattern-desc">{pattern['description']}</div>
                </div>
'''

    if not any(patterns.values()):
        html += '<div class="pattern-item"><div class="pattern-desc">No clear patterns detected in current setup</div></div>'

    html += '''
            </div>
        </div>
'''

    # Moving averages table
    latest = df.iloc[-1]
    html += f'''
        <div class="pattern-section">
            <div class="card-title">Key Moving Averages</div>
            <table class="stats-table">
                <tr>
                    <th>MA Type</th>
                    <th>Value</th>
                    <th>Position</th>
                </tr>
'''

    for ma in ['MA20', 'MA60', 'MA120', 'MA240']:
        if ma in df.columns:
            ma_val = latest[ma]
            if not pd.isna(ma_val):
                position = "Above" if current_price > ma_val else "Below"
                color = "#22c55e" if position == "Above" else "#ef4444"
                html += f'''
                <tr>
                    <td>{ma}</td>
                    <td>{ma_val:,.2f}</td>
                    <td style="color: {color};">{position} Price</td>
                </tr>
'''

    html += '''
            </table>
        </div>
'''

    html += '''
        <div class="footer">
            <p>本報告採用蔡森技術分析原則</p>
            <p>Cai Sen Technical Analysis | Data Source: Historical HSI Data</p>
        </div>
    </div>
</body>
</html>
'''

    return html

def main():
    """Main execution function"""
    print("=" * 60)
    print("HSI Cai Sen Technical Analysis")
    print("=" * 60)

    # Load data
    data_path = "/workspace/user_input_files/HSI Historical Data 80-26.csv"
    print(f"\nLoading data from: {data_path}")
    df = load_hsi_data(data_path)
    print(f"Loaded {len(df)} records")
    print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")

    # Calculate indicators
    print("\nCalculating moving averages...")
    df = calculate_moving_averages(df)
    df = calculate_volatility(df)

    # Analyze different timeframes
    analysis_results = {}
    patterns = {}

    print("\n" + "=" * 60)
    print("TREND ANALYSIS")
    print("=" * 60)

    # 3-month analysis
    print("\n--- 3-Month Analysis ---")
    result_3m = analyze_trend(df, "3-month", 90)
    if result_3m:
        analysis_results["3-month"] = result_3m
        print(f"Trend: {result_3m['trend']}")
        print(f"Price: {result_3m['current_price']:,.2f} ({result_3m['change_pct']:+.2f}%)")
        print(f"Recommendation: {result_3m['recommendation']} (Score: {result_3m['score']})")
        print(f"Support: {result_3m['support']:,.2f}")
        print(f"Resistance: {result_3m['resistance']:,.2f}")

    patterns["3-month"] = detect_chart_patterns(df, 90)

    # 6-month analysis
    print("\n--- 6-Month Analysis ---")
    result_6m = analyze_trend(df, "6-month", 180)
    if result_6m:
        analysis_results["6-month"] = result_6m
        print(f"Trend: {result_6m['trend']}")
        print(f"Price: {result_6m['current_price']:,.2f} ({result_6m['change_pct']:+.2f}%)")
        print(f"Recommendation: {result_6m['recommendation']} (Score: {result_6m['score']})")
        print(f"Support: {result_6m['support']:,.2f}")
        print(f"Resistance: {result_6m['resistance']:,.2f}")

    patterns["6-month"] = detect_chart_patterns(df, 180)

    # 1-year analysis
    print("\n--- 1-Year Analysis ---")
    result_1y = analyze_trend(df, "1-year", 365)
    if result_1y:
        analysis_results["1-year"] = result_1y
        print(f"Trend: {result_1y['trend']}")
        print(f"Price: {result_1y['current_price']:,.2f} ({result_1y['change_pct']:+.2f}%)")
        print(f"Recommendation: {result_1y['recommendation']} (Score: {result_1y['score']})")
        print(f"Support: {result_1y['support']:,.2f}")
        print(f"Resistance: {result_1y['resistance']:,.2f}")

    patterns["1-year"] = detect_chart_patterns(df, 365)

    # Generate HTML report
    print("\n" + "=" * 60)
    print("GENERATING REPORT")
    print("=" * 60)

    html_content = generate_analysis_report(df, analysis_results, patterns)

    # Save HTML
    output_dir = Path("/workspace/docs")
    output_file = output_dir / "hsi_caisen_analysis.html"
    output_file.write_text(html_content, encoding="utf-8")
    print(f"\nReport saved to: {output_file}")

    # Save JSON data
    json_file = output_dir / "hsi_analysis_data.json"
    json_data = {
        "timestamp": datetime.now().isoformat(),
        "data_range": {
            "start": df['Date'].min().isoformat(),
            "end": df['Date'].max().isoformat()
        },
        "analysis": analysis_results,
        "patterns": patterns
    }
    json_file.write_text(json.dumps(json_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Data saved to: {json_file}")

    return analysis_results, patterns

if __name__ == "__main__":
    main()
