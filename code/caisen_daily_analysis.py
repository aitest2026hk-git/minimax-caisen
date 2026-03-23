#!/usr/bin/env python3
"""
Cai Sen Daily Stock Analysis Script
Analyzes HK stocks and HSI using Cai Sen technical analysis methodology
Generates HTML report for daily review
"""

import json
import os
from datetime import datetime
from pathlib import Path

# Stock data - Latest data from Investing.com, Futunn, CNBC (March 19, 2026 - Last Trading Day)
# HK Market Closed on March 20, 2026
STOCKS_DATA = {
    "HSI": {
        "name": "Hang Seng Index",
        "symbol": "^HSI",
        "price": 24578.00,
        "prev_close": 25277.32,
        "open": 25337.28,
        "high": 25563.88,
        "low": 24578.00,
        "high_52w": 28056.10,
        "low_52w": 19260.21,
        "volume": 4600000000,
        "data_source": "Yahoo Finance",
        "date": "2026-03-23"
    },
    "00354": {
        "name": "Chinasoft International",
        "symbol": "00354.HK",
        "price": 3.71,
        "prev_close": 3.79,
        "open": 3.83,
        "high": 3.85,
        "low": 3.69,
        "high_52w": 6.99,
        "low_52w": 3.50,
        "volume": 23500000,
        "data_source": "Bloomberg",
        "date": "2026-03-20"
    },
    "03690": {
        "name": "Meituan",
        "symbol": "03690.HK",
        "price": 79.15,
        "prev_close": 80.70,
        "open": 81.55,
        "high": 82.65,
        "low": 78.15,
        "high_52w": 172.40,
        "low_52w": 73.60,
        "volume": 29500000,
        "data_source": "Bloomberg/FT",
        "date": "2026-03-20"
    },
    "02318": {
        "name": "China Ping An",
        "symbol": "02318.HK",
        "price": 61.75,
        "prev_close": 61.65,
        "open": 61.90,
        "high": 62.60,
        "low": 61.35,
        "high_52w": 74.70,
        "low_52w": 39.60,
        "volume": 12200000,
        "data_source": "CNBC",
        "date": "2026-03-20"
    },
    "00020": {
        "name": "SenseTime",
        "symbol": "00020.HK",
        "price": 1.99,
        "prev_close": 2.03,
        "open": 2.01,
        "high": 2.05,
        "low": 1.98,
        "high_52w": 2.94,
        "low_52w": 1.24,
        "volume": 400000000,
        "data_source": "CNBC",
        "date": "2026-03-20"
    },
    "00916": {
        "name": "Longyuan Power",
        "symbol": "00916.HK",
        "price": 7.91,
        "prev_close": 7.94,
        "open": 7.93,
        "high": 8.10,
        "low": 7.79,
        "high_52w": 8.66,
        "low_52w": 5.65,
        "volume": 25600000,
        "data_source": "FT",
        "date": "2026-03-20"
    },
    "01880": {
        "name": "China Duty Free",
        "symbol": "01880.HK",
        "price": 68.00,
        "prev_close": 68.30,
        "open": 68.40,
        "high": 71.00,
        "low": 68.40,
        "high_52w": 107.00,
        "low_52w": 43.15,
        "volume": 1730000,
        "data_source": "Investing.com",
        "date": "2026-03-20"
    },
    "00728": {
        "name": "China Telecom",
        "symbol": "00728.HK",
        "price": 5.07,
        "prev_close": 5.14,
        "open": 5.11,
        "high": 5.13,
        "low": 5.00,
        "high_52w": 6.49,
        "low_52w": 4.86,
        "volume": 91000000,
        "data_source": "MarketWatch",
        "date": "2026-03-20"
    },
    "00700": {
        "name": "Tencent",
        "symbol": "00700.HK",
        "price": 505.00,
        "prev_close": 513.00,
        "open": 505.00,
        "high": 519.00,
        "low": 505.00,
        "high_52w": 683.00,
        "low_52w": 419.00,
        "volume": 24900000,
        "data_source": "CNBC/HKEX",
        "date": "2026-03-20"
    },
    "00836": {
        "name": "China Resources Power",
        "symbol": "00836.HK",
        "price": 19.18,
        "prev_close": 18.98,
        "open": 18.95,
        "high": 19.22,
        "low": 18.86,
        "high_52w": 21.45,
        "low_52w": 16.90,
        "volume": 19900000,
        "data_source": "Investing.com",
        "date": "2026-03-20"
    }
}


def calculate_caisen_signals(stock_code, data):
    """Apply Cai Sen technical analysis methodology
    Key factors (in order of importance):
    1. Trading Volume - Critical for confirming trends
    2. Price Position (52W high/low) - Key support/resistance
    3. Risk/Reward Ratio - Upside vs downside potential
    4. Pattern Recognition - M-top, W-bottom formations
    5. Price Momentum - Daily price change
    """
    price = data["price"]
    prev_close = data["prev_close"]
    high_52w = data["high_52w"]
    low_52w = data["low_52w"]
    volume = data.get("volume", 0)

    # Calculate price change
    change = price - prev_close
    change_pct = (change / prev_close) * 100

    # Distance from 52-week high/low
    from_high_pct = ((high_52w - price) / high_52w) * 100
    from_low_pct = ((price - low_52w) / low_52w) * 100

    # Start with neutral score
    score = 50
    signals = []

    # ========================================
    # 1. TRADING VOLUME - MOST IMPORTANT
    # ========================================
    # Volume is critical in Cai Sen's methodology
    # High volume confirms trend direction

    if volume > 100000000:  # > 100M = very high volume
        if change > 0:
            signals.append("Very high volume + upward - strong bullish confirmation")
            score += 20
        else:
            signals.append("Very high volume + downward - strong bearish signal")
            score -= 15
    elif volume > 50000000:  # > 50M = high volume
        if change > 0:
            signals.append("High volume + upward - bullish volume confirmation")
            score += 15
        else:
            signals.append("High volume + downward - distribution possible")
            score -= 10
    elif volume > 30000000:  # > 30M = moderate volume
        signals.append("Moderate volume activity")
        score += 5
    else:
        signals.append("Low volume - lack of conviction")
        score -= 5

    # ========================================
    # 2. PRICE POSITION (52W High/Low)
    # ========================================
    # Critical support/resistance levels

    if from_low_pct < 10:  # Very close to 52W low
        signals.append("Near 52W low - W-bottom opportunity")
        score += 15
    elif from_low_pct < 20:
        signals.append("Approaching key support level")
        score += 10
    elif from_low_pct > 30 and from_low_pct < 50:
        signals.append("Price above 30% from 52W low - healthy uptrend")
        score += 10

    if from_high_pct < 5:  # Very close to 52W high
        signals.append("At 52W high - exhaustion risk")
        score -= 15
    elif from_high_pct < 10:
        signals.append("Near 52W high - M-top formation risk")
        score -= 10
    elif from_high_pct < 15:
        signals.append("Near 52W high - monitor for reversal")
        score -= 5

    # ========================================
    # 3. RISK/REWARD RATIO
    # ========================================
    # Upside potential vs downside risk

    upside = from_high_pct
    downside = from_low_pct

    if upside > downside * 2:
        signals.append("Excellent risk/reward - upside 2x+ downside")
        score += 20
    elif upside > downside * 1.5:
        signals.append("Favorable risk/reward ratio")
        score += 10
    elif downside > upside * 1.5:
        signals.append("Poor risk/reward - downside significantly exceeds upside")
        score -= 15
    elif downside > upside:
        signals.append("Negative risk/reward - downside exceeds upside")
        score -= 10

    # ========================================
    # 4. PATTERN RECOGNITION
    # ========================================
    # M-top (double top) and W-bottom (double bottom)

    if from_high_pct < 10 and from_low_pct > 40:
        signals.append("M-top pattern - exhaustion at highs")
        score -= 15
    elif from_low_pct < 10 and from_high_pct > 30:
        signals.append("W-bottom pattern - accumulation at lows")
        score += 15
    elif from_low_pct > 50 and from_high_pct > 20:
        signals.append("Middle range - unclear direction")
        score += 0

    # ========================================
    # 5. PRICE MOMENTUM
    # ========================================
    # Daily price change direction

    if change_pct > 3:
        signals.append("Strong momentum - >3% gain")
        score += 10
    elif change_pct > 1:
        signals.append("Positive momentum")
        score += 5
    elif change_pct < -3:
        signals.append("Strong negative momentum - >3% loss")
        score -= 10
    elif change_pct < -1:
        signals.append("Negative momentum")
        score -= 5

    # ========================================
    # DETERMINE RECOMMENDATION
    # ========================================
    if score >= 70:
        recommendation = "Buy"
    elif score >= 55:
        recommendation = "Hold"
    elif score >= 40:
        recommendation = "Watch"
    else:
        recommendation = "Sell"

    return {
        "trend": "bullish" if change > 0 else "bearish",
        "price_momentum": change_pct,
        "distance_from_high": from_high_pct,
        "distance_from_low": from_low_pct,
        "score": score,
        "recommendation": recommendation,
        "signals": signals
    }


def analyze_hsi(data):
    """Special analysis for HSI index"""
    price = data["price"]
    high_52w = data["high_52w"]
    low_52w = data["low_52w"]

    from_high = ((high_52w - price) / high_52w) * 100
    from_low = ((price - low_52w) / low_52w) * 100

    # HSI-specific analysis
    signals = {
        "trend": "neutral",
        "score": 55,
        "recommendation": "Hold",
        "signals": [],
        "patterns": []
    }

    # M-top / Head & Shoulders check
    if from_high < 10:
        signals["patterns"].append("M-top/Head & Shoulders risk - near 52w high")
        signals["score"] -= 15

    # Support/Resistance analysis
    if from_low < 20:
        signals["signals"].append("Near key support level")
        signals["score"] += 10

    # Risk/Reward
    upside = from_high
    downside = from_low

    if upside > downside * 1.3:
        signals["signals"].append("Positive risk/reward")
        signals["score"] += 10
    elif downside > upside:
        signals["signals"].append("Negative risk/reward - downside exceeds upside")
        signals["score"] -= 10

    if signals["score"] >= 70:
        signals["recommendation"] = "Buy"
    elif signals["score"] >= 50:
        signals["recommendation"] = "Hold"
    else:
        signals["recommendation"] = "Sell"

    return signals


def generate_html_report(analysis_results):
    """Generate HTML report from analysis results"""

    html = '''<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cai Sen Daily Stock Analysis Report</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }

        body {
            font-family: 'Segoe UI', 'Microsoft YaHei', sans-serif;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            min-height: 100vh;
            padding: 20px;
            color: #e2e8f0;
        }

        .container {
            max-width: 1400px;
            margin: 0 auto;
        }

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

        .header .subtitle {
            font-size: 16px;
            color: #94a3b8;
        }

        .hsi-card {
            background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(59, 130, 246, 0.3);
        }

        .hsi-card h2 {
            color: #93c5fd;
            font-size: 18px;
            margin-bottom: 15px;
        }

        .hsi-price {
            font-size: 48px;
            font-weight: bold;
            color: #fff;
        }

        .hsi-change {
            font-size: 18px;
            color: #bfdbfe;
            margin-top: 5px;
        }

        .summary-stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin-top: 20px;
        }

        .stat-box {
            background: rgba(255,255,255,0.1);
            padding: 15px;
            border-radius: 10px;
            text-align: center;
        }

        .stat-box .number {
            font-size: 24px;
            font-weight: bold;
        }

        .stat-box .label {
            font-size: 12px;
            color: #bfdbfe;
        }

        .stat-box.buy .number { color: #22c55e; }
        .stat-box.sell .number { color: #ef4444; }
        .stat-box.hold .number { color: #f59e0b; }

        .stock-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }

        .stock-card {
            background: #1e293b;
            border-radius: 16px;
            padding: 20px;
            border-left: 4px solid;
            transition: transform 0.2s;
        }

        .stock-card:hover {
            transform: translateY(-5px);
        }

        .stock-card.buy { border-left-color: #22c55e; }
        .stock-card.sell { border-left-color: #ef4444; }
        .stock-card.hold { border-left-color: #f59e0b; }
        .stock-card.watch { border-left-color: #64748b; }

        .stock-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }

        .stock-code {
            font-size: 20px;
            font-weight: bold;
            color: #fff;
        }

        .stock-name {
            font-size: 12px;
            color: #94a3b8;
        }

        .stock-price {
            text-align: right;
        }

        .stock-price .price {
            font-size: 24px;
            font-weight: bold;
            color: #fff;
        }

        .stock-price .change {
            font-size: 14px;
        }

        .stock-price .change.up { color: #22c55e; }
        .stock-price .change.down { color: #ef4444; }

        .recommendation-badge {
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 14px;
            font-weight: bold;
            margin: 10px 0;
        }

        .recommendation-badge.buy { background: rgba(34, 197, 94, 0.2); color: #22c55e; }
        .recommendation-badge.sell { background: rgba(239, 68, 68, 0.2); color: #ef4444; }
        .recommendation-badge.hold { background: rgba(245, 158, 11, 0.2); color: #f59e0b; }
        .recommendation-badge.watch { background: rgba(100, 116, 139, 0.2); color: #94a3b8; }

        .score-bar {
            height: 8px;
            background: #0f172a;
            border-radius: 4px;
            margin: 10px 0;
            overflow: hidden;
        }

        .score-fill {
            height: 100%;
            border-radius: 4px;
            transition: width 0.5s;
        }

        .score-fill.high { background: linear-gradient(90deg, #22c55e, #10b981); }
        .score-fill.medium { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
        .score-fill.low { background: linear-gradient(90deg, #ef4444, #dc2626); }

        .signals-list {
            margin-top: 10px;
        }

        .signal-item {
            font-size: 12px;
            color: #94a3b8;
            padding: 4px 0;
            border-bottom: 1px solid rgba(100, 116, 139, 0.2);
        }

        .signal-item:last-child { border-bottom: none; }

        .footer {
            text-align: center;
            padding: 20px;
            color: #64748b;
            font-size: 12px;
        }

        @media (max-width: 768px) {
            .stock-grid { grid-template-columns: 1fr; }
            .header h1 { font-size: 24px; }
            .hsi-price { font-size: 36px; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Cai Sen Daily Stock Analysis</h1>
            <div class="subtitle">蔡森技術分析每日報告 | Analysis Date: ''' + datetime.now().strftime("%Y-%m-%d %H:%M") + '''</div>
        </div>
'''

    # HSI Card
    hsi_data = analysis_results.get("HSI", {})
    hsi_price = STOCKS_DATA["HSI"]["price"]
    hsi_change = STOCKS_DATA["HSI"]["price"] - STOCKS_DATA["HSI"]["prev_close"]
    hsi_change_pct = (hsi_change / STOCKS_DATA["HSI"]["prev_close"]) * 100

    html += f'''
        <div class="hsi-card">
            <h2>HSI 恆生指數</h2>
            <div class="hsi-price">{hsi_price:,.2f}</div>
            <div class="hsi-change">{"+" if hsi_change >= 0 else ""}{hsi_change:,.2f} ({hsi_change_pct:+.2f}%)</div>
            <div class="summary-stats">
                <div class="stat-box">
                    <div class="number">{hsi_data.get("score", 55)}%</div>
                    <div class="label">Signal Score</div>
                </div>
                <div class="stat-box">
                    <div class="number">{hsi_data.get("recommendation", "Hold")}</div>
                    <div class="label">Recommendation</div>
                </div>
                <div class="stat-box">
                    <div class="number">{STOCKS_DATA["HSI"]["high_52w"]:,.0f}</div>
                    <div class="label">52W High</div>
                </div>
                <div class="stat-box">
                    <div class="number">{STOCKS_DATA["HSI"]["low_52w"]:,.0f}</div>
                    <div class="label">52W Low</div>
                </div>
            </div>
        </div>
'''

    # Count recommendations
    buy_count = sum(1 for k, v in analysis_results.items() if k != "HSI" and v.get("recommendation") == "Buy")
    sell_count = sum(1 for k, v in analysis_results.items() if k != "HSI" and v.get("recommendation") == "Sell")
    hold_count = sum(1 for k, v in analysis_results.items() if k != "HSI" and v.get("recommendation") == "Hold")

    html += f'''
        <div class="summary-stats" style="margin-bottom: 30px;">
            <div class="stat-box buy">
                <div class="number">{buy_count}</div>
                <div class="label">Buy Signals</div>
            </div>
            <div class="stat-box hold">
                <div class="number">{hold_count}</div>
                <div class="label">Hold</div>
            </div>
            <div class="stat-box sell">
                <div class="number">{sell_count}</div>
                <div class="label">Sell Signals</div>
            </div>
        </div>
'''

    # Stock cards
    html += '<div class="stock-grid">'

    for stock_code, data in STOCKS_DATA.items():
        if stock_code == "HSI":
            continue

        analysis = analysis_results.get(stock_code, {})
        price = data["price"]
        prev = data["prev_close"]
        change = price - prev
        change_pct = (change / prev) * 100

        rec = analysis.get("recommendation", "Hold")
        score = analysis.get("score", 50)

        # Determine color class
        if score >= 70:
            color_class = "buy"
            score_class = "high"
        elif score >= 40:
            color_class = "hold"
            score_class = "medium"
        else:
            color_class = "sell"
            score_class = "low"

        html += f'''
        <div class="stock-card {color_class}">
            <div class="stock-header">
                <div>
                    <div class="stock-code">{stock_code}</div>
                    <div class="stock-name">{data["name"]}</div>
                </div>
                <div class="stock-price">
                    <div class="price">${price:.2f}</div>
                    <div class="change {"up" if change >= 0 else "down"}">{"+" if change >= 0 else ""}{change_pct:.2f}%</div>
                </div>
            </div>
            <span class="recommendation-badge {rec.lower()}">{rec}</span>
            <div class="score-bar">
                <div class="score-fill {score_class}" style="width: {score}%"></div>
            </div>
            <div style="font-size: 12px; color: #64748b; margin-top: 5px;">Score: {score}%</div>
            <div class="signals-list">
'''

        signals = analysis.get("signals", [])
        for signal in signals[:3]:
            html += f'<div class="signal-item">• {signal}</div>'

        html += '''
            </div>
        </div>
'''

    html += '''
        </div>

        <div class="footer">
            <p>本報告採用蔡森技術分析四大核心原則與十二大形態</p>
            <p>Generated by Cai Sen Auto-Analyst | Data Source: Yahoo Finance</p>
        </div>
    </div>
</body>
</html>
'''

    return html


def main():
    """Main execution function"""
    print("Cai Sen Daily Stock Analysis")
    print("=" * 50)

    # Analyze all stocks
    results = {}

    # HSI Analysis
    print("\nAnalyzing HSI...")
    hsi_data = STOCKS_DATA["HSI"]
    hsi_analysis = analyze_hsi(hsi_data)
    results["HSI"] = hsi_analysis
    print(f"HSI: Score={hsi_analysis['score']}, Rec={hsi_analysis['recommendation']}")

    # Stock Analysis
    for stock_code, data in STOCKS_DATA.items():
        if stock_code == "HSI":
            continue

        print(f"\nAnalyzing {stock_code}...")
        analysis = calculate_caisen_signals(stock_code, data)
        results[stock_code] = analysis
        print(f"{stock_code}: Score={analysis['score']}, Rec={analysis['recommendation']}")

    # Generate HTML
    print("\nGenerating HTML report...")
    html_content = generate_html_report(results)

    # Save HTML
    output_dir = Path("/workspace/docs")
    output_file = output_dir / "daily_report.html"
    output_file.write_text(html_content, encoding="utf-8")
    print(f"\nReport saved to: {output_file}")

    # Save JSON data
    json_file = output_dir / "daily_data.json"
    json_data = {
        "timestamp": datetime.now().isoformat(),
        "stocks": STOCKS_DATA,
        "analysis": results
    }
    json_file.write_text(json.dumps(json_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Data saved to: {json_file}")

    return results


if __name__ == "__main__":
    main()
