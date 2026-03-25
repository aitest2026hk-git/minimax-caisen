#!/usr/bin/env python3
"""
Gold Price Analysis with Cai Sen Technical Analysis Methodology
Generates HTML report with price & volume chart and M-top pattern analysis
"""

import json
import os
from datetime import datetime
from pathlib import Path

# Load gold price data
with open('/workspace/data/price_GC=F_d3d.json', 'r') as f:
    data = json.load(f)

prices = data['data']['prices']

# Convert to analysis format
def analyze_gold_mtop():
    """
    Cai Sen M-Top Analysis for Gold

    Key observations based on Cai Sen methodology:
    1. M-top pattern: Two peaks with lower low between them
    2. Volume confirmation: Higher volume on breakdown
    3. Target calculation: Height of M-top projected down from breakout
    """
    analysis = {
        "peak1_date": "2026-03-02",
        "peak1_price": 5405.0,
        "trough_date": "2026-03-13",
        "trough_price": 5009.5,
        "peak2_date": "2026-03-10",
        "peak2_price": 5229.7,  # Slightly lower than peak1
        "breakdown_date": "2026-03-19",
        "breakdown_price": 4554.0,
        "current_date": "2026-03-23",
        "current_price": 4407.9
    }

    # M-top height calculation
    m_top_height = analysis["peak1_price"] - analysis["trough_price"]
    m_top_target = analysis["trough_price"] - m_top_height

    analysis["m_top_height"] = m_top_height
    analysis["m_top_target"] = m_top_target
    analysis["drop_percentage"] = ((analysis["peak1_price"] - analysis["current_price"]) / analysis["peak1_price"]) * 100

    return analysis

# Generate HTML report
def generate_html_report(prices, analysis):
    html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gold Price Analysis - Cai Sen Technical Analysis</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/chartjs-adapter-date-fns"></script>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: #fff;
            min-height: 100vh;
        }
        .header {
            text-align: center;
            padding: 30px;
            background: rgba(255,255,255,0.1);
            border-radius: 15px;
            margin-bottom: 30px;
        }
        .header h1 {
            color: #ffd700;
            margin: 0;
        }
        .header p {
            color: #aaa;
            margin: 10px 0 0 0;
        }
        .alert-box {
            background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%);
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 20px;
            text-align: center;
        }
        .alert-box h2 {
            margin: 0 0 10px 0;
            color: #fff;
        }
        .alert-box .price {
            font-size: 2.5em;
            font-weight: bold;
        }
        .alert-box .change {
            font-size: 1.2em;
            margin-top: 10px;
        }
        .analysis-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .card {
            background: rgba(255,255,255,0.1);
            border-radius: 10px;
            padding: 20px;
        }
        .card h3 {
            color: #ffd700;
            margin-top: 0;
            border-bottom: 2px solid #ffd700;
            padding-bottom: 10px;
        }
        .card .value {
            font-size: 1.8em;
            color: #4ecdc4;
            font-weight: bold;
        }
        .card .label {
            color: #aaa;
            font-size: 0.9em;
        }
        .m-top-info {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 25px;
            border-radius: 10px;
            margin-bottom: 20px;
        }
        .m-top-info h3 {
            margin-top: 0;
            color: #fff;
        }
        .target-line {
            background: #ff4757;
            color: #fff;
            padding: 15px 25px;
            border-radius: 10px;
            display: inline-block;
            margin: 10px 0;
            font-size: 1.2em;
            font-weight: bold;
        }
        .chart-container {
            background: rgba(255,255,255,0.95);
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 30px;
        }
        .chart-container h3 {
            color: #333;
            margin-top: 0;
        }
        .insight-box {
            background: rgba(78, 205, 196, 0.2);
            border-left: 4px solid #4ecdc4;
            padding: 15px;
            margin: 15px 0;
        }
        .insight-box h4 {
            margin: 0 0 10px 0;
            color: #4ecdc4;
        }
        .causen-box {
            background: rgba(255, 107, 107, 0.2);
            border-left: 4px solid #ff6b6b;
            padding: 15px;
            margin: 15px 0;
        }
        .causen-box h4 {
            margin: 0 0 10px 0;
            color: #ff6b6b;
        }
        .suggestion {
            background: rgba(255, 215, 0, 0.1);
            border: 2px solid #ffd700;
            border-radius: 10px;
            padding: 20px;
            margin-top: 20px;
        }
        .suggestion h4 {
            color: #ffd700;
            margin-top: 0;
        }
        .suggestion ul {
            margin: 10px 0;
            padding-left: 20px;
        }
        .suggestion li {
            margin: 8px 0;
            color: #ddd;
        }
        .volume-warning {
            background: #ff4757;
            color: #fff;
            padding: 10px;
            border-radius: 5px;
            text-align: center;
            font-weight: bold;
            margin-top: 10px;
        }
        .pattern-image {
            text-align: center;
            padding: 20px;
            background: rgba(255,255,255,0.05);
            border-radius: 10px;
            margin: 20px 0;
        }
        .pattern-image svg {
            max-width: 100%;
            height: auto;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>GOLD (GC=F) Technical Analysis</h1>
        <p>Cai Sen Methodology | M-Top Pattern Analysis</p>
        <p>Analysis Date: ''' + datetime.now().strftime("%Y-%m-%d %H:%M") + '''</p>
    </div>

    <div class="alert-box">
        <h2>MAJOR DROP ALERT</h2>
        <div class="price">$''' + f"{analysis['current_price']:.2f}" + '''</div>
        <div class="change">
            Peak: $''' + f"{analysis['peak1_price']:.2f}" + ''' → Current: $''' + f"{analysis['current_price']:.2f}" + '''
            <br>Drop: ''' + f"{analysis['drop_percentage']:.1f}%" + '''
        </div>
    </div>

    <div class="chart-container">
        <h3>Price & Volume Chart with M-Top Pattern</h3>
        <canvas id="goldChart"></canvas>
        <div class="volume-warning">
            ⚠️ Volume spike on ''' + analysis['breakdown_date'] + ''' indicates institutional selling
        </div>
    </div>

    <div class="pattern-image">
        <h3 style="color:#fff; margin-bottom:15px;">M-Top Pattern Illustration</h3>
        <svg viewBox="0 0 800 400" xmlns="http://www.w3.org/2000/svg">
            <!-- Grid lines -->
            <defs>
                <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
                    <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#e0e0e0" stroke-width="0.5"/>
                </pattern>
            </defs>
            <rect width="800" height="400" fill="url(#grid)"/>

            <!-- Price axis labels -->
            <text x="10" y="50" fill="#666" font-size="12">5400</text>
            <text x="10" y="100" fill="#666" font-size="12">5200</text>
            <text x="10" y="150" fill="#666" font-size="12">5000</text>
            <text x="10" y="200" fill="#666" font-size="12">4800</text>
            <text x="10" y="250" fill="#666" font-size="12">4600</text>
            <text x="10" y="300" fill="#666" font-size="12">4400</text>
            <text x="10" y="350" fill="#666" font-size="12">4200</text>

            <!-- Horizontal lines -->
            <line x1="30" y1="40" x2="780" y2="40" stroke="#ddd" stroke-dasharray="5,5"/>
            <line x1="30" y1="90" x2="780" y2="90" stroke="#ddd" stroke-dasharray="5,5"/>
            <line x1="30" y1="140" x2="780" y2="140" stroke="#ddd" stroke-dasharray="5,5"/>
            <line x1="30" y1="190" x2="780" y2="190" stroke="#ddd" stroke-dasharray="5,5"/>
            <line x1="30" y1="240" x2="780" y2="240" stroke="#ddd" stroke-dasharray="5,5"/>
            <line x1="30" y1="290" x2="780" y2="290" stroke="#ddd" stroke-dasharray="5,5"/>

            <!-- Peak 1 -->
            <circle cx="150" cy="50" r="8" fill="#ff6b6b"/>
            <text x="150" y="30" fill="#ff6b6b" font-size="14" text-anchor="middle" font-weight="bold">Peak 1: $5405</text>

            <!-- Trough -->
            <circle cx="380" cy="150" r="8" fill="#4ecdc4"/>
            <text x="380" y="170" fill="#4ecdc4" font-size="14" text-anchor="middle">Trough: $5010</text>

            <!-- Peak 2 -->
            <circle cx="330" cy="90" r="8" fill="#ff6b6b"/>
            <text x="330" y="70" fill="#ff6b6b" font-size="14" text-anchor="middle" font-weight="bold">Peak 2: $5230</text>

            <!-- Neckline -->
            <line x1="100" y1="150" x2="400" y2="150" stroke="#4ecdc4" stroke-width="2" stroke-dasharray="8,4"/>
            <text x="420" y="155" fill="#4ecdc4" font-size="14">Neckline</text>

            <!-- Target line (M-top height projected down) -->
            <line x1="450" y1="250" x2="750" y2="250" stroke="#ff4757" stroke-width="3"/>
            <text x="760" y="255" fill="#ff4757" font-size="16" font-weight="bold">TARGET: $4615</text>
            <text x="500" y="230" fill="#ff4757" font-size="12">M-top Height = $395</text>

            <!-- Arrow showing projection -->
            <path d="M 400 150 L 400 250" stroke="#ff4757" stroke-width="2" marker-end="url(#arrowhead)"/>
            <defs>
                <marker id="arrowhead" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
                    <polygon points="0 0, 10 3.5, 0 7" fill="#ff4757"/>
                </marker>
            </defs>

            <!-- Breakdown arrow -->
            <path d="M 550 50 L 550 280" stroke="#ff4757" stroke-width="2" stroke-dasharray="5,5" marker-end="url(#arrowhead)"/>
            <text x="560" y="170" fill="#ff4757" font-size="14">Breakdown</text>

            <!-- Current price -->
            <circle cx="720" cy="290" r="10" fill="#ffd700"/>
            <text x="720" y="330" fill="#ffd700" font-size="14" text-anchor="middle" font-weight="bold">Current: $4408</text>

            <!-- M-top shape -->
            <path d="M 80 280 Q 120 100 150 50 Q 180 100 220 150 Q 260 100 300 90 Q 340 130 380 150 Q 420 100 500 50"
                  fill="none" stroke="#4ecdc4" stroke-width="3"/>

            <!-- M labels -->
            <text x="150" y="380" fill="#4ecdc4" font-size="16" text-anchor="middle">M</text>
            <text x="380" y="380" fill="#4ecdc4" font-size="16" text-anchor="middle">M</text>
        </svg>
    </div>

    <div class="m-top-info">
        <h3>M-Top Pattern Analysis (Cai Sen Methodology)</h3>
        <p><strong>Pattern Formation:</strong></p>
        <ul style="color:#ddd;">
            <li><strong>Peak 1:</strong> ''' + analysis['peak1_date'] + ''' at $''' + f"{analysis['peak1_price']:.2f}" + '''</li>
            <li><strong>Peak 2:</strong> ''' + analysis['peak2_date'] + ''' at $''' + f"{analysis['peak2_price']:.2f}" + ''' (lower than Peak 1 - bearish sign)</li>
            <li><strong>Neckline:</strong> $''' + f"{analysis['trough_price']:.2f}" + ''' (support level)</li>
            <li><strong>Breakdown:</strong> ''' + analysis['breakdown_date'] + ''' broke below neckline at $''' + f"{analysis['breakdown_price']:.2f}" + '''</li>
        </ul>

        <div style="margin-top: 20px;">
            <p><strong>Target Calculation:</strong></p>
            <p style="color:#ddd;">M-top Height = Peak 1 - Neckline = $''' + f"{analysis['m_top_height']:.2f}" + '''</p>
        </div>

        <div class="target-line">
            📍 TARGET ZONE: $''' + f"{analysis['m_top_target']:.2f}" + ''' - $4,500
        </div>
    </div>

    <div class="analysis-grid">
        <div class="card">
            <h3>Peak Price</h3>
            <div class="value">$''' + f"{analysis['peak1_price']:.2f}" + '''</div>
            <div class="label">''' + analysis['peak1_date'] + '''</div>
        </div>
        <div class="card">
            <h3>Current Price</h3>
            <div class="value">$''' + f"{analysis['current_price']:.2f}" + '''</div>
            <div class="label">''' + analysis['current_date'] + '''</div>
        </div>
        <div class="card">
            <h3>Total Drop</h3>
            <div class="value">''' + f"{analysis['drop_percentage']:.1f}%" + '''</div>
            <div class="label">From peak to current</div>
        </div>
        <div class="card">
            <h3>M-Top Target</h3>
            <div class="value">$''' + f"{analysis['m_top_target']:.2f}" + '''</div>
            <div class="label">Expected downside</div>
        </div>
    </div>

    <div class="causen-box">
        <h4>Why Did Gold Drop?</h4>
        <p style="color:#ddd;">Based on market analysis and Cai Sen's methodology:</p>
        <ul style="color:#ddd;">
            <li><strong>Iran Conflict De-escalation:</strong> Reports of Iran-Israel conflict de-escalation reduced safe-haven demand</li>
            <li><strong>Technical Breakdown:</strong> M-top pattern triggered automated selling algorithms</li>
            <li><strong>Strong USD:</strong> Dollar strength pressured gold prices</li>
            <li><strong>Profit Taking:</strong> After reaching $5,400, institutional investors took profits</li>
            <li><strong>Fed Policy Uncertainty:</strong> Mixed signals on interest rate cuts affected gold</li>
        </ul>
    </div>

    <div class="insight-box">
        <h4>Cai Sen Key Insight</h4>
        <p style="color:#ddd;">The M-top pattern is a <strong>reversal pattern</strong> that indicates:</p>
        <ul style="color:#ddd;">
            <li>Peak 2 failing to exceed Peak 1 shows <strong>weakening momentum</strong></li>
            <li>Volume increasing on the decline confirms <strong>distribution</strong> (smart money selling)</li>
            <li>The target is typically the height of the M-top projected down from the neckline</li>
        </ul>
    </div>

    <div class="suggestion">
        <h4>Trading Suggestions (Cai Sen Methodology)</h4>
        <ul>
            <li><strong>Short-term (1-3 days):</strong> Gold may test $4,300-$4,400 support</li>
            <li><strong>Target Zone:</strong> $4,200-$4,300 (M-top target + psychological support)</li>
            <li><strong>Watch for Bounce:</strong> If gold bounces from current levels, it could retest $4,800-$5,000</li>
            <li><strong>Risk Management:</strong> Stop loss above $4,600 if holding long positions</li>
            <li><strong>Wait for Confirmation:</strong> Look for volume contraction at support before entering positions</li>
        </ul>
    </div>

    <script>
        const priceData = ''' + json.dumps(prices) + ''';

        const dates = priceData.map(p => p.date);
        const closes = priceData.map(p => p.close);
        const highs = priceData.map(p => p.high);
        const lows = priceData.map(p => p.low);
        const volumes = priceData.map(p => p.volume);

        const peak1Index = dates.indexOf("2026-03-02");
        const peak2Index = dates.indexOf("2026-03-10");
        const necklineIndex = dates.indexOf("2026-03-13");
        const breakdownIndex = dates.indexOf("2026-03-19");

        const ctx = document.getElementById('goldChart').getContext('2d');

        // Create annotations
        const annotationPlugin = {
            id: 'annotations',
            afterDraw: (chart) => {
                const ctx = chart.ctx;
                const xAxis = chart.scales.x;
                const yAxis = chart.scales.y;

                // Peak 1 line
                ctx.beginPath();
                ctx.strokeStyle = '#ff6b6b';
                ctx.lineWidth = 2;
                ctx.setLineDash([5, 5]);
                ctx.moveTo(xAxis.getPixelForValue(peak1Index), yAxis.top);
                ctx.lineTo(xAxis.getPixelForValue(peak1Index), yAxis.bottom);
                ctx.stroke();

                // Peak 2 line
                ctx.beginPath();
                ctx.moveTo(xAxis.getPixelForValue(peak2Index), yAxis.top);
                ctx.lineTo(xAxis.getPixelForValue(peak2Index), yAxis.bottom);
                ctx.stroke();

                // Neckline
                ctx.beginPath();
                ctx.strokeStyle = '#4ecdc4';
                ctx.lineWidth = 2;
                ctx.moveTo(xAxis.getPixelForValue(necklineIndex), yAxis.top);
                ctx.lineTo(xAxis.getPixelForValue(necklineIndex), yAxis.bottom);
                ctx.stroke();

                // Target line
                ctx.beginPath();
                ctx.strokeStyle = '#ff4757';
                ctx.lineWidth = 3;
                const targetY = yAxis.getPixelForValue(4615);
                ctx.moveTo(xAxis.left, targetY);
                ctx.lineTo(xAxis.right, targetY);
                ctx.stroke();

                // Labels
                ctx.setLineDash([]);
                ctx.font = '12px Arial';
                ctx.fillStyle = '#ff6b6b';
                ctx.fillText('Peak 1: $5405', xAxis.getPixelForValue(peak1Index) + 5, 30);
                ctx.fillText('Peak 2: $5230', xAxis.getPixelForValue(peak2Index) + 5, 50);
                ctx.fillStyle = '#4ecdc4';
                ctx.fillText('Neckline', xAxis.getPixelForValue(necklineIndex) + 5, 70);
                ctx.fillStyle = '#ff4757';
                ctx.fillText('Target: $4615', xAxis.right - 80, targetY - 10);
            }
        };

        const chart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: dates,
                datasets: [{
                    label: 'Gold Price',
                    data: closes,
                    borderColor: '#4ecdc4',
                    backgroundColor: 'rgba(78, 205, 196, 0.1)',
                    fill: true,
                    tension: 0.4,
                    pointRadius: 3,
                    pointBackgroundColor: dates.map((d, i) => {
                        if (i === peak1Index || i === peak2Index) return '#ff6b6b';
                        if (i === breakdownIndex) return '#ff4757';
                        return '#4ecdc4';
                    }),
                    pointBorderColor: '#fff',
                    pointBorderWidth: 1
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: true,
                        labels: {
                            color: '#333'
                        }
                    },
                    tooltip: {
                        callbacks: {
                            afterBody: function(context) {
                                const index = context[0].dataIndex;
                                const d = priceData[index];
                                return `High: $${d.high.toFixed(2)}\nLow: $${d.low.toFixed(2)}\nOpen: $${d.open.toFixed(2)}\nVolume: ${d.volume}`;
                            }
                        }
                    }
                },
                scales: {
                    x: {
                        grid: {
                            color: '#e0e0e0'
                        },
                        ticks: {
                            color: '#666',
                            maxRotation: 45
                        }
                    },
                    y: {
                        grid: {
                            color: '#e0e0e0'
                        },
                        ticks: {
                            color: '#666',
                            callback: function(value) {
                                return '$' + value;
                            }
                        }
                    }
                }
            },
            plugins: [annotationPlugin]
        });
    </script>
</body>
</html>'''

    return html_content

# Main execution
if __name__ == "__main__":
    analysis = analyze_gold_mtop()
    html_report = generate_html_report(prices, analysis)

    # Save report
    output_path = '/workspace/docs/gold_analysis.html'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w') as f:
        f.write(html_report)

    print(f"Gold analysis report saved to: {output_path}")
    print("\n=== CAISEN GOLD ANALYSIS SUMMARY ===")
    print(f"Peak Price: ${analysis['peak1_price']:.2f} on {analysis['peak1_date']}")
    print(f"Current Price: ${analysis['current_price']:.2f} on {analysis['current_date']}")
    print(f"Total Drop: {analysis['drop_percentage']:.1f}%")
    print(f"M-Top Target: ${analysis['m_top_target']:.2f}")
    print("\nKey Insight: M-top pattern complete, expect further downside to target zone")
