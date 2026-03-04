#!/usr/bin/env python3
"""
03690 Meituan Daily Monitoring Script
Cai Sen Technical Analysis - Daily monitoring for March-April 2026
"""

import json
import os
from datetime import datetime
from pathlib import Path

# Stock data - Will be updated with latest prices
STOCK_DATA = {
    "03690": {
        "name": "Meituan",
        "symbol": "3690.HK",
        "price": 74.65,
        "prev_close": 75.65,
        "high_52w": 189.60,
        "low_52w": 74.65,
        "volume": 635700
    }
}


def calculate_caisen_signals(stock_code, data):
    """Apply Cai Sen technical analysis methodology"""
    price = data["price"]
    prev_close = data["prev_close"]
    high_52w = data["high_52w"]
    low_52w = data["low_52w"]

    # Calculate price change
    change = price - prev_close
    change_pct = (change / prev_close) * 100

    # Distance from 52-week high/low
    from_high_pct = ((high_52w - price) / high_52w) * 100
    from_low_pct = ((price - low_52w) / low_52w) * 100

    # Cai Sen signals
    signals = {
        "trend": "bullish" if change > 0 else "bearish",
        "price_momentum": change_pct,
        "distance_from_high": from_high_pct,
        "distance_from_low": from_low_pct,
        "score": 50,
        "recommendation": "Hold",
        "signals": []
    }

    # Check if at 52-week low (critical support)
    if from_low_pct < 5:
        signals["signals"].append("AT 52-WEEK LOW - Critical support test")
        signals["score"] -= 10

    # Death Cross risk (simplified)
    if from_high_pct > 50:
        signals["signals"].append("Major downtrend -60%+ from 52w high")
        signals["score"] -= 15

    # Volume analysis
    if data.get("volume", 0) > 40000000:
        signals["signals"].append("High volume activity")
        signals["score"] += 5

    # Pattern signals based on price position
    if from_high_pct < 10:
        signals["signals"].append("Near 52w high - possible M-top formation")
        signals["score"] -= 10
    elif from_low_pct < 10:
        signals["signals"].append("Near 52w low - possible W-bottom")
        signals["score"] += 15

    # Risk/Reward assessment
    upside = from_high_pct
    downside = from_low_pct

    if upside > downside * 1.5:
        signals["signals"].append("Favorable risk/reward ratio")
        signals["score"] += 10
    elif downside > upside:
        signals["signals"].append("Unfavorable risk/reward - downside exceeds upside")
        signals["score"] -= 15

    # Determine recommendation based on score
    if signals["score"] >= 70:
        signals["recommendation"] = "Buy"
    elif signals["score"] >= 55:
        signals["recommendation"] = "Hold"
    elif signals["score"] >= 40:
        signals["recommendation"] = "Watch"
    else:
        signals["recommendation"] = "Sell"

    return signals


def generate_monitoring_report(analysis_results):
    """Generate HTML monitoring report"""

    data = STOCK_DATA["03690"]
    analysis = analysis_results["03690"]
    price = data["price"]
    prev = data["prev_close"]
    change = price - prev
    change_pct = (change / prev) * 100

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>03690 美团 Daily Monitoring - Cai Sen's Methodology</title>
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: 'Segoe UI', 'Roboto', 'Microsoft YaHei', sans-serif;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            min-height: 100vh;
            padding: 20px;
            color: #e2e8f0;
        }}
        .container {{ max-width: 1000px; margin: 0 auto; }}
        .header {{
            text-align: center;
            padding: 30px;
            background: linear-gradient(135deg, #f97316 0%, #ea580c 100%);
            border-radius: 20px;
            margin-bottom: 30px;
            box-shadow: 0 10px 40px rgba(249, 115, 22, 0.3);
        }}
        .header h1 {{ font-size: 28px; color: #fff; margin-bottom: 10px; }}
        .header .subtitle {{ font-size: 16px; color: #fed7aa; }}
        .monitoring-period {{
            background: rgba(59, 130, 246, 0.1);
            border: 1px solid rgba(59, 130, 246, 0.3);
            border-radius: 12px;
            padding: 16px;
            margin-bottom: 20px;
            text-align: center;
        }}
        .monitoring-period h3 {{ color: #38bdf8; margin-bottom: 8px; }}
        .monitoring-period p {{ color: #93c5fd; font-size: 14px; }}
        .price-card {{
            background: #1e293b;
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 20px;
            border-left: 4px solid #f97316;
        }}
        .price-row {{ display: flex; justify-content: space-between; align-items: center; }}
        .stock-name {{ font-size: 24px; font-weight: bold; color: #fff; }}
        .stock-code {{ font-size: 14px; color: #94a3b8; }}
        .current-price {{ text-align: right; }}
        .current-price .price {{ font-size: 36px; font-weight: bold; color: #fff; }}
        .current-price .change {{ font-size: 16px; color: #22c55e; }}
        .current-price .change.down {{ color: #ef4444; }}
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-top: 20px;
        }}
        .stat-box {{
            background: #0f172a;
            border-radius: 12px;
            padding: 16px;
            text-align: center;
        }}
        .stat-box .label {{ font-size: 12px; color: #64748b; margin-bottom: 4px; }}
        .stat-box .value {{ font-size: 20px; font-weight: bold; color: #fff; }}
        .stat-box .value.red {{ color: #ef4444; }}
        .stat-box .value.green {{ color: #22c55e; }}
        .signal-box {{
            background: rgba(168, 85, 247, 0.1);
            border: 1px solid rgba(168, 85, 247, 0.3);
            border-radius: 12px;
            padding: 20px;
            margin-top: 20px;
        }}
        .signal-box h3 {{ color: #a855f7; margin-bottom: 12px; }}
        .signal-item {{
            padding: 8px 0;
            border-bottom: 1px solid rgba(100, 116, 139, 0.2);
            color: #d8b4fe;
            font-size: 14px;
        }}
        .signal-item:last-child {{ border-bottom: none; }}
        .recommendation {{
            text-align: center;
            padding: 20px;
            margin-top: 20px;
            border-radius: 12px;
        }}
        .recommendation.buy {{ background: rgba(34, 197, 94, 0.2); border: 2px solid #22c55e; }}
        .recommendation.sell {{ background: rgba(239, 68, 68, 0.2); border: 2px solid #ef4444; }}
        .recommendation.hold {{ background: rgba(245, 158, 11, 0.2); border: 2px solid #f59e0b; }}
        .recommendation.watch {{ background: rgba(100, 116, 139, 0.2); border: 2px solid #64748b; }}
        .recommendation .label {{ font-size: 14px; color: #94a3b8; }}
        .recommendation .value {{ font-size: 28px; font-weight: bold; margin-top: 8px; }}
        .recommendation.buy .value {{ color: #22c55e; }}
        .recommendation.sell .value {{ color: #ef4444; }}
        .recommendation.hold .value {{ color: #f59e0b; }}
        .recommendation.watch .value {{ color: #94a3b8; }}
        .footer {{
            text-align: center;
            padding: 20px;
            color: #64748b;
            font-size: 12px;
            margin-top: 30px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>03690 美团 (Meituan)</h1>
            <div class="subtitle">Daily Monitoring | Cai Sen Technical Analysis</div>
            <div class="subtitle">Monitoring Period: March - April 2026</div>
        </div>

        <div class="monitoring-period">
            <h3>Daily Update: {datetime.now().strftime("%Y-%m-%d")}</h3>
            <p>Tracking price action at 52-week low support | Death Cross in progress</p>
        </div>

        <div class="price-card">
            <div class="price-row">
                <div>
                    <div class="stock-name">Meituan 美团</div>
                    <div class="stock-code">3690.HK | China E-commerce Platform</div>
                </div>
                <div class="current-price">
                    <div class="price">HKD {price:.2f}</div>
                    <div class="change {"down" if change < 0 else "up"}">{"+" if change >= 0 else ""}{change_pct:.2f}%</div>
                </div>
            </div>
            <div class="stats-grid">
                <div class="stat-box">
                    <div class="label">52W High</div>
                    <div class="value red">{data["high_52w"]:.2f}</div>
                </div>
                <div class="stat-box">
                    <div class="label">52W Low</div>
                    <div class="value green">{data["low_52w"]:.2f}</div>
                </div>
                <div class="stat-box">
                    <div class="label">From 52W High</div>
                    <div class="value red">-{analysis["distance_from_high"]:.1f}%</div>
                </div>
            </div>
        </div>

        <div class="recommendation {analysis["recommendation"].lower()}">
            <div class="label">Cai Sen Recommendation</div>
            <div class="value">{analysis["recommendation"]}</div>
        </div>

        <div class="signal-box">
            <h3>Technical Signals</h3>
'''

    for signal in analysis.get("signals", []):
        html += f'<div class="signal-item">• {signal}</div>'

    html += f'''
        </div>

        <div class="footer">
            <p>Analysis Date: {datetime.now().strftime("%Y-%m-%d %H:%M")}</p>
            <p>Cai Sen Technical Analysis | Monitoring 03690 Meituan</p>
        </div>
    </div>
</body>
</html>
'''

    return html


def main():
    """Main execution function"""
    print("=" * 60)
    print("03690 Meituan Daily Monitoring")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d')}")
    print("=" * 60)

    # Analyze stock
    analysis = calculate_caisen_signals("03690", STOCK_DATA["03690"])
    results = {"03690": analysis}

    print(f"\nAnalysis Results:")
    print(f"  Price: HKD {STOCK_DATA['03690']['price']}")
    print(f"  52W High: HKD {STOCK_DATA['03690']['high_52w']}")
    print(f"  52W Low: HKD {STOCK_DATA['03690']['low_52w']}")
    print(f"  Distance from High: {analysis['distance_from_high']:.1f}%")
    print(f"  Score: {analysis['score']}")
    print(f"  Recommendation: {analysis['recommendation']}")
    print(f"\nSignals:")
    for signal in analysis.get("signals", []):
        print(f"  - {signal}")

    # Generate HTML report
    print("\nGenerating monitoring report...")
    html_content = generate_monitoring_report(results)

    # Save HTML
    output_dir = Path("/workspace/docs")
    output_file = output_dir / "03690_monitoring.html"
    output_file.write_text(html_content, encoding="utf-8")
    print(f"Report saved to: {output_file}")

    # Save JSON data
    json_file = output_dir / "03690_monitoring_data.json"
    json_data = {
        "timestamp": datetime.now().isoformat(),
        "stock": STOCK_DATA["03690"],
        "analysis": analysis
    }
    json_file.write_text(json.dumps(json_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Data saved to: {json_file}")

    return results


if __name__ == "__main__":
    main()
