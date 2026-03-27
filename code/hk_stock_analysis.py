#!/usr/bin/env python3
"""
HK Stock Analysis - Cai Sen Technical Analysis
Comprehensive analysis of HSI and HK stocks with recommendations
"""

import json
import os
from datetime import datetime

def generate_hk_analysis():
    """
    Generate comprehensive HK stock analysis with Cai Sen methodology
    """

    # Latest data - UPDATED March 26, 2026
    stocks = {
        "HSI": {
            "name": "Hang Seng Index",
            "current": 25335.95,
            "prev_close": 25063.71,
            "52w_high": 28056.10,
            "52w_low": 19260.21,
            "change_pct": 1.09,
            "analysis": "STRONG_RECOVERY",
            "signal": "BUY"
        },
        "03690": {
            "name": "Meituan",
            "current": 90.00,
            "prev_close": 79.00,
            "52w_high": 165.80,
            "52w_low": 73.60,
            "change_pct": 13.92,
            "analysis": "BREAKOUT",
            "signal": "WATCH"
        },
        "00916": {
            "name": "China Longyuan Power",
            "current": 7.85,
            "prev_close": 7.70,
            "52w_high": 13.71,
            "52w_low": 7.24,
            "change_pct": 1.95,
            "analysis": "RECOVERY",
            "signal": "BUY"
        },
        "02318": {
            "name": "Ping An Insurance",
            "current": 60.45,
            "prev_close": 59.50,
            "52w_high": 74.70,
            "52w_low": 39.60,
            "change_pct": 1.60,
            "analysis": "RECOVERY",
            "signal": "BUY"
        },
        "00700": {
            "name": "Tencent Holdings",
            "current": 508.00,
            "prev_close": 514.00,
            "52w_high": 683.00,
            "52w_low": 419.00,
            "change_pct": -1.17,
            "analysis": "CORRECTION",
            "signal": "WATCH"
        },
        "00836": {
            "name": "CLP Holdings",
            "current": 72.60,
            "prev_close": 73.10,
            "52w_high": 75.10,
            "52w_low": 65.00,
            "change_pct": -0.68,
            "analysis": "STABLE",
            "signal": "HOLD"
        },
        "00354": {
            "name": "Chinasoft International",
            "current": 3.50,
            "prev_close": 3.55,
            "52w_high": 6.99,
            "52w_low": 3.48,
            "change_pct": -1.41,
            "analysis": "NEAR_52W_LOW",
            "signal": "SPECULATE"
        },
        "01880": {
            "name": "CTG Duty-Free",
            "current": 68.00,
            "prev_close": 69.50,
            "52w_high": 95.00,
            "52w_low": 55.00,
            "change_pct": -2.16,
            "analysis": "CORRECTION",
            "signal": "WATCH"
        }
    }

    # Cai Sen analysis for each stock - UPDATED March 26, 2026
    analysis_notes = {
        "HSI": {
            "pattern": "W-Bottom Breakout",
            "neckline": "25,500",
            "breakout": "25,000",
            "target1": "28,000",
            "target2": "30,000",
            "stop": "24,200",
            "comment": "HSI broke above 25,500 neckline! Strong recovery +1.09%. W-bottom confirmed."
        },
        "03690": {
            "pattern": "BREAKOUT +13.92%",
            "neckline": "80.00",
            "target1": "100.00",
            "target2": "120.00",
            "stop": "78.00",
            "comment": "Meituan surged 13.92%! Broke resistance. News: regulators urged end to food-delivery price war."
        },
        "00916": {
            "pattern": "Support Hold",
            "neckline": "7.20",
            "target1": "9.00",
            "target2": "10.50",
            "stop": "7.00",
            "comment": "Strong support at 7.24 holding. Bounce from oversold. Target 52-week mid-range."
        },
        "02318": {
            "pattern": "Recovery Mode",
            "neckline": "58.00",
            "target1": "65.00",
            "target2": "70.00",
            "stop": "55.00",
            "comment": "Trading above key neckline 58.00. Watch for W-bottom continuation."
        },
        "00700": {
            "pattern": "Consolidation",
            "neckline": "480.00",
            "target1": "550.00",
            "target2": "620.00",
            "stop": "460.00",
            "comment": "Mid-range consolidation. Major support at 480, resistance at 550."
        },
        "00836": {
            "pattern": "Range Bound",
            "neckline": "70.00",
            "target1": "76.00",
            "target2": "80.00",
            "stop": "68.00",
            "comment": "Stable utility stock. Trading near 52-week high. Good defensive hold."
        },
        "00354": {
            "pattern": "Near Bottom",
            "neckline": "3.40",
            "target1": "4.50",
            "target2": "5.50",
            "stop": "3.20",
            "comment": "Near 52-week low 3.48. High risk/reward speculation. Watch for Po Di Fan."
        },
        "01880": {
            "pattern": "Recovery",
            "neckline": "65.00",
            "target1": "80.00",
            "target2": "90.00",
            "stop": "58.00",
            "comment": "Tourism recovery play. Trading above key support. Medium risk."
        }
    }

    return stocks, analysis_notes

def generate_html_report(stocks, analysis_notes):
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HK Stock Analysis - Cai Sen Recommendations</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
            color: #fff;
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1400px; margin: 0 auto; }

        .header {
            text-align: center;
            padding: 35px;
            background: linear-gradient(135deg, rgba(78,205,196,0.15) 0%, rgba(255,215,0,0.1) 100%);
            border-radius: 20px;
            border: 1px solid rgba(78,205,196,0.3);
            margin-bottom: 30px;
        }
        .header h1 { color: #4ecdc4; font-size: 2.8em; margin-bottom: 10px; }
        .header .subtitle { color: #ffd700; font-size: 1.3em; margin-bottom: 15px; }
        .header .date { color: #aaa; font-size: 1em; }
        .header .hsidata { color: #4ecdc4; font-size: 2em; font-weight: bold; margin-top: 15px; }

        .alert-box {
            background: linear-gradient(135deg, #4ecdc4 0%, #44a08d 100%);
            padding: 20px 30px;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 30px;
        }
        .alert-box h2 { color: #fff; margin-bottom: 10px; }
        .alert-box p { color: rgba(255,255,255,0.9); }

        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 20px; margin-bottom: 30px; }

        .stock-card {
            background: rgba(255,255,255,0.05);
            border-radius: 15px;
            padding: 25px;
            border: 1px solid rgba(255,255,255,0.1);
            transition: transform 0.3s, box-shadow 0.3s;
        }
        .stock-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(78,205,196,0.2);
        }
        .stock-card.buy { border-left: 4px solid #4ecdc4; }
        .stock-card.hold { border-left: 4px solid #ffd700; }
        .stock-card.sell { border-left: 4px solid #ff4757; }
        .stock-card.watch { border-left: 4px solid #aaa; }
        .stock-card.speculate { border-left: 4px solid #9b59b6; }

        .stock-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px; }
        .stock-name { font-size: 1.4em; font-weight: bold; color: #fff; }
        .stock-symbol { color: #888; font-size: 0.9em; }
        .signal-badge {
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.85em;
            font-weight: bold;
        }
        .signal-BUY { background: #4ecdc4; color: #000; }
        .signal-HOLD { background: #ffd700; color: #000; }
        .signal-SELL { background: #ff4757; color: #fff; }
        .signal-WATCH { background: #888; color: #fff; }
        .signal-SPECULATE { background: #9b59b6; color: #fff; }
        .signal-ACCUMULATE { background: #27ae60; color: #fff; }

        .price-info { margin: 15px 0; }
        .current-price { font-size: 2.2em; font-weight: bold; color: #4ecdc4; }
        .change { font-size: 1.1em; margin-left: 10px; }
        .change.positive { color: #4ecdc4; }
        .change.negative { color: #ff4757; }
        .prev-close { color: #888; font-size: 0.9em; margin-top: 5px; }

        .range-info { margin: 15px 0; font-size: 0.85em; color: #888; }
        .range-info div { margin: 5px 0; }

        .analysis-box {
            background: rgba(255,255,255,0.05);
            border-radius: 10px;
            padding: 15px;
            margin-top: 15px;
        }
        .analysis-box h4 { color: #ffd700; margin-bottom: 10px; font-size: 0.95em; }
        .analysis-box .pattern { color: #4ecdc4; font-weight: bold; margin-bottom: 8px; }
        .analysis-box .comment { color: #ccc; font-size: 0.9em; line-height: 1.5; }

        .target-box {
            display: flex;
            justify-content: space-between;
            margin-top: 15px;
            padding-top: 15px;
            border-top: 1px solid rgba(255,255,255,0.1);
        }
        .target-item { text-align: center; }
        .target-label { color: #888; font-size: 0.8em; }
        .target-price { font-size: 1.1em; font-weight: bold; margin-top: 3px; }
        .target-price.t1 { color: #4ecdc4; }
        .target-price.t2 { color: #ffd700; }
        .stop-price { color: #ff4757; }

        .summary-section {
            background: rgba(255,255,255,0.03);
            border-radius: 20px;
            padding: 30px;
            margin: 30px 0;
            border: 2px solid rgba(78,205,196,0.3);
        }
        .summary-section h2 { color: #4ecdc4; margin-bottom: 25px; text-align: center; font-size: 1.8em; }

        .recommendation-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 20px;
        }
        .rec-card {
            background: rgba(255,255,255,0.05);
            border-radius: 12px;
            padding: 20px;
            text-align: center;
        }
        .rec-card h4 { margin-bottom: 10px; font-size: 1.1em; }
        .rec-card.buy h4 { color: #4ecdc4; }
        .rec-card.hold h4 { color: #ffd700; }
        .rec-card.watch h4 { color: #888; }
        .rec-card ul { list-style: none; padding: 0; text-align: left; }
        .rec-card li { padding: 8px 0; color: #ccc; border-bottom: 1px solid rgba(255,255,255,0.05); }

        .market-insight {
            background: linear-gradient(135deg, rgba(102,126,234,0.2) 0%, rgba(118,75,162,0.2) 100%);
            border-radius: 15px;
            padding: 25px;
            margin: 25px 0;
        }
        .market-insight h3 { color: #667eea; margin-bottom: 15px; }
        .market-insight p { color: #ccc; line-height: 1.8; }

        .causen-tips {
            background: linear-gradient(135deg, rgba(255,215,0,0.1) 0%, rgba(255,107,107,0.1) 100%);
            border-radius: 15px;
            padding: 25px;
            margin: 25px 0;
        }
        .causen-tips h3 { color: #ffd700; margin-bottom: 15px; }
        .causen-tips ul { list-style: none; padding: 0; }
        .causen-tips li {
            padding: 12px 15px;
            margin: 8px 0;
            background: rgba(255,255,255,0.05);
            border-radius: 8px;
            border-left: 3px solid #ffd700;
            color: #ccc;
        }

        .chart-section {
            background: #fff;
            border-radius: 15px;
            padding: 25px;
            margin: 30px 0;
        }
        .chart-section h3 { color: #333; margin-bottom: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>HK Stock Analysis</h1>
            <div class="subtitle">Cai Sen Technical Analysis Methodology</div>
            <div class="date">Analysis Date: March 25, 2026</div>
            <div class="hsidata">HSI: 25,073.05 <span style="font-size:0.5em; color:#aaa;">(+0.04%)</span></div>
        </div>

        <div class="alert-box">
            <h2>Market Status: RECOVERY MODE</h2>
            <p>HSI rebounding from 24,578 low. Key resistance at 25,500 (neckline). Support at 25,000.</p>
        </div>

        <div class="summary-section">
            <h2>Stock Recommendations Summary</h2>
            <div class="recommendation-grid">
                <div class="rec-card buy">
                    <h4>BUY / ACCUMULATE</h4>
                    <ul>
                        <li><strong>00916</strong> - China Longyuan Power - Strong support hold</li>
                        <li><strong>02318</strong> - Ping An Insurance - Recovery above neckline</li>
                    </ul>
                </div>
                <div class="rec-card hold">
                    <h4>HOLD</h4>
                    <ul>
                        <li><strong>00700</strong> - Tencent - Mid-range consolidation</li>
                        <li><strong>00836</strong> - CLP Holdings - Stable defensive</li>
                    </ul>
                </div>
                <div class="rec-card watch">
                    <h4>WATCH / SPECULATE</h4>
                    <ul>
                        <li><strong>03690</strong> - Meituan - Near 52w low, bounce potential</li>
                        <li><strong>00354</strong> - Chinasoft - High risk/reward spec</li>
                        <li><strong>01880</strong> - CTG Duty-Free - Recovery play</li>
                    </ul>
                </div>
            </div>
        </div>

        <div class="grid">
'''

    # Generate stock cards
    for symbol, data in stocks.items():
        note = analysis_notes[symbol]
        change_class = "positive" if data["change_pct"] >= 0 else "negative"
        signal_class = data["signal"].lower()
        pattern = note["pattern"]

        html += f'''
            <div class="stock-card {signal_class}">
                <div class="stock-header">
                    <div>
                        <div class="stock-name">{data["name"]}</div>
                        <div class="stock-symbol">{symbol}</div>
                    </div>
                    <span class="signal-badge signal-{data["signal"]}">{data["signal"]}</span>
                </div>
                <div class="price-info">
                    <span class="current-price">{"${:,.2f}".format(data["current"]) if symbol == "HSI" else "HK${:,.2f}".format(data["current"])}</span>
                    <span class="change {change_class}">{"▲" if data["change_pct"] >= 0 else "▼"} {abs(data["change_pct"]):.2f}%</span>
                    <div class="prev-close">Prev: {"${:,.2f}".format(data["prev_close"]) if symbol == "HSI" else "HK${:,.2f}".format(data["prev_close"])}</div>
                </div>
                <div class="range-info">
                    <div>52W High: {"${:,.2f}".format(data["52w_high"]) if symbol == "HSI" else "HK${:,.2f}".format(data["52w_high"])}</div>
                    <div>52W Low: {"${:,.2f}".format(data["52w_low"]) if symbol == "HSI" else "HK${:,.2f}".format(data["52w_low"])}</div>
                </div>
                <div class="analysis-box">
                    <h4>Cai Sen Analysis</h4>
                    <div class="pattern">Pattern: {pattern}</div>
                    <div class="comment">{note["comment"]}</div>
                </div>
                <div class="target-box">
                    <div class="target-item">
                        <div class="target-label">Target 1</div>
                        <div class="target-price t1">{note.get("target1", note.get("target", "N/A"))}</div>
                    </div>
                    <div class="target-item">
                        <div class="target-label">Target 2</div>
                        <div class="target-price t2">{note.get("target2", "N/A")}</div>
                    </div>
                    <div class="target-item">
                        <div class="target-label">Stop Loss</div>
                        <div class="target-price stop-price">{note["stop"]}</div>
                    </div>
                </div>
            </div>
'''

    html += '''
        </div>

        <div class="market-insight">
            <h3>Market Insight - Cai Sen Training Applied</h3>
            <p>Based on Cai Sen methodology and the training video insights:</p>
            <ul style="margin-top:15px; padding-left:20px; color:#ccc; line-height:2;">
                <li><strong>HSI W-Bottom:</strong> Index forming potential W-bottom above 25,000 support. Neckline at 25,500.</li>
                <li><strong>Gold Impact:</strong> Gold's 18% drop from $5,405 to $4,408 signals risk-off sentiment globally.</li>
                <li><strong>Volume Analysis:</strong> Heavy institutional selling visible in gold and tech stocks.</li>
                <li><strong>Recovery Play:</strong> Insurance and utility stocks showing defensive strength.</li>
                <li><strong>Tech Caution:</strong> Meituan, Chinasoft near 52-week lows - high risk but potential bounce plays.</li>
            </ul>
        </div>

        <div class="causen-tips">
            <h3>Key Trading Principles (Cai Sen)</h3>
            <ul>
                <li><strong>Measured Move:</strong> Target = Neckline ± Pattern Height</li>
                <li><strong>Po Di Fan (破底翻):</strong> Watch for false breakout bottom reversals on near-52w-low stocks</li>
                <li><strong>Risk/Reward:</strong> Always calculate R/R ratio before entry</li>
                <li><strong>Charts Lead News:</strong> Technical patterns appear before fundamental catalysts</li>
                <li><strong>Avoid Chasing:</strong> Take profits at targets, don't chase extended moves</li>
                <li><strong>Stop Loss Discipline:</strong> Exit immediately when stop is hit</li>
            </ul>
        </div>

        <div class="chart-section">
            <h3>HSI Recovery Chart - W-Bottom Pattern</h3>
            <canvas id="hsiChart"></canvas>
        </div>

        <div class="summary-section">
            <h2>Top 3 Recommendations</h2>
            <div class="recommendation-grid">
                <div class="rec-card buy" style="border:2px solid #4ecdc4;">
                    <h4>#1 00916 - China Longyuan Power</h4>
                    <p style="color:#ccc; margin:15px 0;">Strong support at 7.24 holding. Bounce from oversold with target 9.00-10.50. Low risk entry.</p>
                    <div style="margin-top:15px;">
                        <span style="color:#4ecdc4;">Entry: 7.70-7.90</span><br>
                        <span style="color:#ff4757;">Stop: 7.00</span><br>
                        <span style="color:#ffd700;">Target: 9.00 / 10.50</span>
                    </div>
                </div>
                <div class="rec-card buy" style="border:2px solid #4ecdc4;">
                    <h4>#2 02318 - Ping An Insurance</h4>
                    <p style="color:#ccc; margin:15px 0;">Trading above 58.00 neckline. Recovery play with solid fundamentals.</p>
                    <div style="margin-top:15px;">
                        <span style="color:#4ecdc4;">Entry: 58.00-60.00</span><br>
                        <span style="color:#ff4757;">Stop: 55.00</span><br>
                        <span style="color:#ffd700;">Target: 65.00 / 70.00</span>
                    </div>
                </div>
                <div class="rec-card watch" style="border:2px solid #9b59b6;">
                    <h4>#3 03690 - Meituan (Speculative)</h4>
                    <p style="color:#ccc; margin:15px 0;">Near 52-week low with bounce potential. Watch for Po Di Fan reversal signal.</p>
                    <div style="margin-top:15px;">
                        <span style="color:#9b59b6;">Entry: 73.00-76.00</span><br>
                        <span style="color:#ff4757;">Stop: 70.00</span><br>
                        <span style="color:#ffd700;">Target: 82.00 / 90.00</span>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        // HSI Recovery Chart
        const ctx = document.getElementById('hsiChart').getContext('2d');
        new Chart(ctx, {
            type: 'line',
            data: {
                labels: ['Feb 20', 'Feb 27', 'Mar 6', 'Mar 13', 'Mar 19', 'Mar 20', 'Mar 23', 'Mar 24', 'Mar 25'],
                datasets: [{
                    label: 'HSI',
                    data: [25700, 25400, 25600, 25200, 24578, 24782, 24382, 25063, 25073],
                    borderColor: '#4ecdc4',
                    backgroundColor: 'rgba(78,205,196,0.1)',
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: true, labels: { color: '#333' } },
                    annotation: {
                        annotations: {
                            neckline: {
                                type: 'line',
                                yMin: 25500,
                                yMax: 25500,
                                borderColor: '#ffd700',
                                borderWidth: 2,
                                label: { content: 'Neckline 25,500', enabled: true, position: 'start' }
                            },
                            support: {
                                type: 'line',
                                yMin: 25000,
                                yMax: 25000,
                                borderColor: '#4ecdc4',
                                borderWidth: 2,
                                borderDash: [5, 5],
                                label: { content: 'Support 25,000', enabled: true, position: 'start' }
                            },
                            low: {
                                type: 'point',
                                x: 4,
                                y: 24578,
                                backgroundColor: '#ff4757',
                                radius: 8,
                                label: { content: 'Low: 24,578', enabled: true }
                            }
                        }
                    }
                },
                scales: {
                    x: { grid: { color: '#eee' }, ticks: { color: '#666' } },
                    y: {
                        grid: { color: '#eee' },
                        ticks: { color: '#666', callback: v => v.toLocaleString() }
                    }
                }
            }
        });
    </script>
</body>
</html>'''

    return html

if __name__ == "__main__":
    stocks, analysis_notes = generate_hk_analysis()
    html_report = generate_html_report(stocks, analysis_notes)

    output_path = '/workspace/docs/hk_stock_analysis.html'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w') as f:
        f.write(html_report)

    print("HK Stock Analysis Report Generated!")
    print("\n=== TOP RECOMMENDATIONS ===")
    print("1. BUY 00916 China Longyuan Power - Support hold, target 9.00")
    print("2. BUY 02318 Ping An Insurance - Above neckline, target 65-70")
    print("3. WATCH 03690 Meituan - Near 52w low, speculative bounce play")
    print("\nReport saved to:", output_path)
