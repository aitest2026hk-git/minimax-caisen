#!/usr/bin/env python3
"""
Gold Price Analysis - Enhanced with Cai Sen Training Techniques
Incorporates M-top, Po Di Fan, Volume Analysis, and Measured Move targets
"""

import json
import os
from datetime import datetime
from pathlib import Path

# Load gold price data
with open('/workspace/data/price_GC=F_d3d.json', 'r') as f:
    data = json.load(f)

prices = data['data']['prices']

def enhanced_causen_analysis():
    """
    Enhanced Cai Sen Analysis with Video Techniques
    """
    analysis = {
        "symbol": "GC=F (Gold Futures)",
        "analysis_date": "2026-03-25",

        # Key Price Points
        "peak1_date": "2026-03-02",
        "peak1_price": 5405.0,
        "peak2_date": "2026-03-10",
        "peak2_price": 5229.7,
        "neckline_date": "2026-03-13",
        "neckline_price": 5009.5,
        "breakdown_date": "2026-03-19",
        "breakdown_price": 4554.0,
        "current_date": "2026-03-23",
        "current_price": 4407.9,

        # Volume Analysis (inferred from data)
        "volume_normal": 500-2000,
        "volume_spike": 62900,  # March 23 massive volume

        # M-Top Calculation
        "m_top_height": 5405.0 - 5009.5,  # 395.5
        "measured_target": 5009.5 - 395.5,  # 4614
        "wave1_target": 4614.0 - 395.5,  # 4218.5 (wave 2 projection)

        # Drop Statistics
        "total_drop_pct": ((5405.0 - 4407.9) / 5405.0) * 100,  # 18.4%

        # Risk-Reward
        "stop_loss": 4615.0,
        "risk": 4615.0 - 4407.9,  # 207.1
        "reward_to_target1": 4614.0 - 4407.9,  # 206.1
        "reward_to_target2": 4218.5 - 4407.9,  # -189.4 (below current)
    }

    return analysis

def generate_enhanced_report(prices, analysis):
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gold Analysis - Cai Sen Enhanced</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
            color: #fff;
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1400px; margin: 0 auto; }

        .header {
            text-align: center;
            padding: 30px;
            background: linear-gradient(135deg, rgba(255,215,0,0.1) 0%, rgba(255,107,107,0.1) 100%);
            border-radius: 20px;
            border: 1px solid rgba(255,215,0,0.3);
            margin-bottom: 30px;
        }
        .header h1 { color: #ffd700; font-size: 2.5em; margin-bottom: 10px; }
        .header .subtitle { color: #aaa; font-size: 1.2em; }
        .header .updated { color: #4ecdc4; margin-top: 10px; }

        .alert-banner {
            background: linear-gradient(135deg, #ff4757 0%, #ff6b6b 100%);
            padding: 25px;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 30px;
            box-shadow: 0 10px 40px rgba(255,71,87,0.3);
        }
        .alert-banner h2 { font-size: 2em; margin-bottom: 15px; }
        .alert-banner .big-number { font-size: 3.5em; font-weight: bold; color: #fff; }
        .alert-banner .drop { font-size: 1.5em; color: #ff0; }

        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px; margin-bottom: 30px; }

        .card {
            background: rgba(255,255,255,0.05);
            border-radius: 15px;
            padding: 25px;
            border: 1px solid rgba(255,255,255,0.1);
        }
        .card.gold { border-color: #ffd700; background: rgba(255,215,0,0.05); }
        .card.red { border-color: #ff4757; background: rgba(255,71,87,0.05); }
        .card.green { border-color: #4ecdc4; background: rgba(78,205,196,0.05); }

        .card h3 { color: #aaa; font-size: 0.9em; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 15px; }
        .card .value { font-size: 2.2em; font-weight: bold; margin-bottom: 8px; }
        .card.gold .value { color: #ffd700; }
        .card.red .value { color: #ff4757; }
        .card.green .value { color: #4ecdc4; }
        .card .label { color: #888; font-size: 0.85em; }

        .pattern-section {
            background: rgba(255,255,255,0.03);
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 30px;
            border: 2px solid #ffd700;
        }
        .pattern-section h2 { color: #ffd700; font-size: 1.8em; margin-bottom: 25px; text-align: center; }

        .m-top-diagram {
            background: #fff;
            border-radius: 15px;
            padding: 30px;
            margin: 20px 0;
        }
        .m-top-diagram svg { width: 100%; height: auto; }

        .technique-box {
            background: rgba(78,205,196,0.1);
            border-left: 4px solid #4ecdc4;
            padding: 20px;
            margin: 20px 0;
            border-radius: 0 10px 10px 0;
        }
        .technique-box h4 { color: #4ecdc4; margin-bottom: 10px; font-size: 1.1em; }
        .technique-box p { color: #ccc; line-height: 1.7; }

        .volume-box {
            background: rgba(255,71,87,0.1);
            border-left: 4px solid #ff4757;
            padding: 20px;
            margin: 20px 0;
            border-radius: 0 10px 10px 0;
        }
        .volume-box h4 { color: #ff4757; margin-bottom: 10px; font-size: 1.1em; }

        .target-box {
            background: linear-gradient(135deg, #ff4757 0%, #ff6b6b 100%);
            padding: 30px;
            border-radius: 15px;
            text-align: center;
            margin: 25px 0;
        }
        .target-box h3 { font-size: 1.3em; margin-bottom: 15px; opacity: 0.9; }
        .target-box .price { font-size: 3em; font-weight: bold; }
        .target-box .note { font-size: 0.9em; opacity: 0.8; margin-top: 10px; }

        .signal-cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin: 30px 0;
        }
        .signal-card {
            background: rgba(255,255,255,0.05);
            border-radius: 12px;
            padding: 20px;
            text-align: center;
        }
        .signal-card.short { border-top: 4px solid #ff4757; }
        .signal-card.long { border-top: 4px solid #4ecdc4; }
        .signal-card.stop { border-top: 4px solid #ffd700; }
        .signal-card h4 { margin-bottom: 10px; font-size: 1.1em; }
        .signal-card .price { font-size: 1.5em; font-weight: bold; }

        .chart-container {
            background: #fff;
            border-radius: 15px;
            padding: 25px;
            margin: 30px 0;
        }
        .chart-container h3 { color: #333; margin-bottom: 20px; }

        .suggestion-section {
            background: linear-gradient(135deg, rgba(255,215,0,0.1) 0%, rgba(255,107,107,0.1) 100%);
            border-radius: 20px;
            padding: 30px;
            margin-top: 30px;
        }
        .suggestion-section h2 { color: #ffd700; margin-bottom: 25px; text-align: center; }
        .suggestion-section ul { list-style: none; padding: 0; }
        .suggestion-section li {
            padding: 15px 20px;
            margin: 10px 0;
            background: rgba(255,255,255,0.05);
            border-radius: 10px;
            border-left: 4px solid #ffd700;
        }

        .video-insight {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 25px;
            border-radius: 15px;
            margin: 25px 0;
        }
        .video-insight h3 { margin-bottom: 15px; }
        .video-insight p { line-height: 1.8; opacity: 0.95; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>GOLD (GC=F) Technical Analysis</h1>
            <div class="subtitle">Cai Sen Enhanced Methodology - Updated with Training Insights</div>
            <div class="updated">Analysis Date: ''' + datetime.now().strftime("%Y-%m-%d %H:%M") + '''</div>
        </div>

        <div class="alert-banner">
            <h2>MAJOR TECHNICAL BREAKDOWN</h2>
            <div class="big-number">$''' + f"{analysis['current_price']:.2f}" + '''</div>
            <div class="drop">
                From Peak: $''' + f"{analysis['peak1_price']:.2f}" + ''' → Current: $''' + f"{analysis['current_price']:.2f}" + '''
                <br>DROP: ''' + f"{analysis['total_drop_pct']:.1f}%" + '''
            </div>
        </div>

        <div class="grid">
            <div class="card gold">
                <h3>Peak Price (M-Top)</h3>
                <div class="value">$''' + f"{analysis['peak1_price']:.2f}" + '''</div>
                <div class="label">''' + analysis['peak1_date'] + '''</div>
            </div>
            <div class="card red">
                <h3>Current Price</h3>
                <div class="value">$''' + f"{analysis['current_price']:.2f}" + '''</div>
                <div class="label">''' + analysis['current_date'] + '''</div>
            </div>
            <div class="card red">
                <h3>Neckline (Support)</h3>
                <div class="value">$''' + f"{analysis['neckline_price']:.2f}" + '''</div>
                <div class="label">BREAKDOWN CONFIRMED</div>
            </div>
            <div class="card green">
                <h3>Target Zone 1</h3>
                <div class="value">$''' + f"{analysis['measured_target']:.2f}" + '''</div>
                <div class="label">Measured Move Target</div>
            </div>
        </div>

        <div class="pattern-section">
            <h2>M-Top Pattern Analysis (Cai Sen Method)</h2>

            <div class="m-top-diagram">
                <svg viewBox="0 0 900 450" xmlns="http://www.w3.org/2000/svg">
                    <!-- Background grid -->
                    <defs>
                        <pattern id="grid" width="45" height="45" patternUnits="userSpaceOnUse">
                            <path d="M 45 0 L 0 0 0 45" fill="none" stroke="#e8e8e8" stroke-width="0.5"/>
                        </pattern>
                        <linearGradient id="chartGradient" x1="0" y1="0" x2="0" y2="1">
                            <stop offset="0%" stop-color="#4ecdc4" stop-opacity="0.3"/>
                            <stop offset="100%" stop-color="#4ecdc4" stop-opacity="0"/>
                        </linearGradient>
                    </defs>
                    <rect width="900" height="450" fill="url(#grid)"/>

                    <!-- Y-axis labels -->
                    <text x="10" y="55" fill="#666" font-size="13">5400</text>
                    <text x="10" y="105" fill="#666" font-size="13">5200</text>
                    <text x="10" y="155" fill="#666" font-size="13">5000</text>
                    <text x="10" y="205" fill="#666" font-size="13">4800</text>
                    <text x="10" y="255" fill="#666" font-size="13">4600</text>
                    <text x="10" y="305" fill="#666" font-size="13">4400</text>
                    <text x="10" y="355" fill="#666" font-size="13">4200</text>
                    <text x="10" y="405" fill="#666" font-size="13">4000</text>

                    <!-- Peak 1 marker -->
                    <circle cx="120" cy="55" r="10" fill="#ff4757"/>
                    <line x1="120" y1="55" x2="120" y2="450" stroke="#ff4757" stroke-width="2" stroke-dasharray="8,4"/>
                    <text x="120" y="35" fill="#ff4757" font-size="14" text-anchor="middle" font-weight="bold">Peak 1: $5405</text>

                    <!-- Peak 2 marker -->
                    <circle cx="280" cy="95" r="10" fill="#ff4757"/>
                    <line x1="280" y1="95" x2="280" y2="450" stroke="#ff4757" stroke-width="2" stroke-dasharray="8,4"/>
                    <text x="280" y="75" fill="#ff4757" font-size="14" text-anchor="middle" font-weight="bold">Peak 2: $5230</text>

                    <!-- Neckline -->
                    <line x1="50" y1="155" x2="850" y2="155" stroke="#4ecdc4" stroke-width="3"/>
                    <text x="360" y="145" fill="#4ecdc4" font-size="16" font-weight="bold">NECKLINE: $5009</text>

                    <!-- M-Top Height arrow -->
                    <line x1="90" y1="55" x2="90" y2="155" stroke="#ffd700" stroke-width="2"/>
                    <line x1="80" y1="55" x2="100" y2="55" stroke="#ffd700" stroke-width="2"/>
                    <line x1="80" y1="155" x2="100" y2="155" stroke="#ffd700" stroke-width="2"/>
                    <text x="70" y="110" fill="#ffd700" font-size="14" transform="rotate(-90, 70, 110)">H = $396</text>

                    <!-- Target Zone -->
                    <rect x="450" y="250" width="400" height="60" fill="rgba(255,71,87,0.2)" rx="5"/>
                    <line x1="450" y1="280" x2="850" y2="280" stroke="#ff4757" stroke-width="3"/>
                    <text x="450" y="240" fill="#ff4757" font-size="18" font-weight="bold">TARGET ZONE: $4,615</text>

                    <!-- Target 2 -->
                    <line x1="650" y1="325" x2="850" y2="325" stroke="#ff4757" stroke-width="2" stroke-dasharray="6,3"/>
                    <text x="660" y="340" fill="#ff4757" font-size="14">Target 2: $4,219</text>

                    <!-- Current Price -->
                    <circle cx="780" cy="305" r="12" fill="#ffd700"/>
                    <line x1="780" y1="55" x2="780" y2="305" stroke="#ffd700" stroke-width="2" stroke-dasharray="5,5"/>
                    <text x="780" y="330" fill="#ffd700" font-size="16" text-anchor="middle" font-weight="bold">Current: $4408</text>

                    <!-- Volume spike indicator -->
                    <rect x="700" y="380" width="150" height="50" fill="rgba(255,71,87,0.3)" rx="8"/>
                    <text x="775" y="400" fill="#ff4757" font-size="12" text-anchor="middle">VOLUME SPIKE</text>
                    <text x="775" y="420" fill="#ff4757" font-size="16" text-anchor="middle" font-weight="bold">62,900</text>

                    <!-- M-Top curve -->
                    <path d="M 50 380 Q 80 150 120 55 Q 160 120 200 155 Q 240 100 280 95 Q 320 140 360 155"
                          fill="none" stroke="#4ecdc4" stroke-width="4"/>

                    <!-- Breakdown arrow -->
                    <path d="M 400 155 L 400 280" stroke="#ff4757" stroke-width="3" fill="none" marker-end="url(#arrow)"/>
                    <defs>
                        <marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                            <path d="M0,0 L0,6 L9,3 z" fill="#ff4757"/>
                        </marker>
                    </defs>
                    <text x="410" y="220" fill="#ff4757" font-size="14">BREAKDOWN</text>
                </svg>
            </div>

            <div class="technique-box">
                <h4>Cai Sen M-Top Formation</h4>
                <p>Based on the training video, an M-top forms when:</p>
                <ul style="margin-top:10px; padding-left:20px; color:#ccc;">
                    <li>Peak 1 reaches a high ($5,405 on Mar 2)</li>
                    <li>Price retraces to neckline ($5,009 on Mar 13)</li>
                    <li>Peak 2 FAILS to exceed Peak 1 ($5,230 vs $5,405) - KEY bearish signal</li>
                    <li>Price breaks decisively below neckline (Mar 19)</li>
                </ul>
            </div>

            <div class="volume-box">
                <h4>Volume Analysis (Cai Sen Key Insight)</h4>
                <p>From the training: <strong>"Heavy volume at peaks = institutional distribution"</strong></p>
                <ul style="margin-top:10px; padding-left:20px; color:#ccc;">
                    <li>Normal volume: 200-2,000 contracts</li>
                    <li>March 23 spike: <strong>62,900 contracts</strong> - MASSIVE institutional selling</li>
                    <li>This volume pattern confirms smart money distribution at highs</li>
                </ul>
            </div>

            <div class="target-box">
                <h3>MEASURED MOVE TARGET (Cai Sen Formula)</h3>
                <div class="price">$''' + f"{analysis['measured_target']:.2f}" + '''</div>
                <div class="note">
                    Target = Neckline ($''' + f"{analysis['neckline_price']:.0f}" + ''') - M-Top Height ($''' + f"{analysis['m_top_height']:.2f}" + ''')
                </div>
            </div>
        </div>

        <div class="signal-cards">
            <div class="signal-card short">
                <h4>Short Entry</h4>
                <div class="price" style="color:#ff4757;">BREAKDOWN</div>
                <div style="color:#888; margin-top:8px;">Entry: Below $4,600</div>
            </div>
            <div class="signal-card stop">
                <h4>Stop Loss</h4>
                <div class="price" style="color:#ffd700;">$4,615</div>
                <div style="color:#888; margin-top:8px;">Above neckline</div>
            </div>
            <div class="signal-card long">
                <h4>Target 1</h4>
                <div class="price" style="color:#4ecdc4;">$4,614</div>
                <div style="color:#888; margin-top:8px;">Measured Move</div>
            </div>
            <div class="signal-card long">
                <h4>Target 2</h4>
                <div class="price" style="color:#4ecdc4;">$4,219</div>
                <div style="color:#888; margin-top:8px;">Wave 2 Projection</div>
            </div>
        </div>

        <div class="chart-container">
            <h3>Gold Price & Volume with M-Top Pattern</h3>
            <canvas id="goldChart" height="100"></canvas>
        </div>

        <div class="video-insight">
            <h3>Cai Sen Training Video Insights Applied</h3>
            <p>From the video analysis, Cai Sen emphasizes:</p>
            <ul style="margin-top:15px; padding-left:20px; color:#ddd; line-height:2;">
                <li><strong>"Charts show trends BEFORE news breaks"</strong> - The technical breakdown was visible before Iran conflict news</li>
                <li><strong>Avoid chasing moves</strong> after targets are met - Take profits at $4,614 even if fundamentals improve</li>
                <li><strong>Watch for Po Di Fan (false breakout bottom)</strong> - Could provide bounce opportunities</li>
                <li><strong>Risk-to-reward ratio</strong>: Risk $207 to earn $206 (1:1) at Target 1, then reassess</li>
            </ul>
        </div>

        <div class="suggestion-section">
            <h2>Trading Recommendations (Cai Sen Methodology)</h2>
            <ul>
                <li><strong>Immediate Action:</strong> Current price $4,408 is BELOW measured target $4,614 - target already met!</li>
                <li><strong>Scenario A - Bounce:</strong> If gold bounces from $4,300-$4,400, watch for $4,800-$5,000 resistance</li>
                <li><strong>Scenario B - Continue Down:</strong> Wave 2 target at $4,219, then look for Po Di Fan reversal pattern</li>
                <li><strong>HK Market Impact:</strong> Gold drop + HSI drop ($25,578 → $24,578) suggests broad risk-off sentiment</li>
                <li><strong>Key Levels to Watch:</strong>
                    <br>Resistance: $4,600, $4,800, $5,000
                    <br>Support: $4,300, $4,200, $4,000
                </li>
            </ul>
        </div>
    </div>

    <script>
        const priceData = ''' + json.dumps(prices) + ''';
        const dates = priceData.map(p => p.date);
        const closes = priceData.map(p => p.close);
        const volumes = priceData.map(p => p.volume);

        const peak1Idx = dates.indexOf("2026-03-02");
        const peak2Idx = dates.indexOf("2026-03-10");
        const necklineIdx = dates.indexOf("2026-03-13");

        const ctx = document.getElementById('goldChart').getContext('2d');
        new Chart(ctx, {
            type: 'line',
            data: {
                labels: dates,
                datasets: [{
                    label: 'Gold Price ($)',
                    data: closes,
                    borderColor: '#4ecdc4',
                    backgroundColor: 'rgba(78,205,196,0.1)',
                    fill: true,
                    tension: 0.4,
                    yAxisID: 'y'
                }, {
                    label: 'Volume',
                    data: volumes,
                    type: 'bar',
                    backgroundColor: 'rgba(255,71,87,0.5)',
                    yAxisID: 'y1'
                }]
            },
            options: {
                responsive: true,
                interaction: { mode: 'index', intersect: false },
                plugins: {
                    legend: { position: 'top', labels: { color: '#333' } },
                    annotation: {
                        annotations: {
                            target: {
                                type: 'line',
                                yMin: 4614,
                                yMax: 4614,
                                borderColor: '#ff4757',
                                borderWidth: 2,
                                label: { content: 'Target: $4,614', enabled: true }
                            }
                        }
                    }
                },
                scales: {
                    x: { grid: { color: '#eee' }, ticks: { color: '#666', maxRotation: 45 } },
                    y: {
                        position: 'left',
                        grid: { color: '#eee' },
                        ticks: { color: '#666', callback: v => '$' + v },
                        title: { display: true, text: 'Price ($)', color: '#333' }
                    },
                    y1: {
                        position: 'right',
                        grid: { display: false },
                        ticks: { color: '#ff4757' },
                        title: { display: true, text: 'Volume', color: '#ff4757' }
                    }
                }
            }
        });
    </script>
</body>
</html>'''

    return html

if __name__ == "__main__":
    analysis = enhanced_causen_analysis()
    report = generate_enhanced_report(prices, analysis)

    output_path = '/workspace/docs/gold_analysis_enhanced.html'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w') as f:
        f.write(report)

    print("Enhanced analysis saved!")
    print(f"\n=== CAI SEN ENHANCED ANALYSIS ===")
    print(f"Current Price: ${analysis['current_price']:.2f}")
    print(f"Measured Target: ${analysis['measured_target']:.2f}")
    print(f"Target Status: {'TARGET REACHED - WATCH FOR BOUNCE' if analysis['current_price'] < analysis['measured_target'] else 'Still above target'}")
    print(f"Wave 2 Target: ${analysis['wave1_target']:.2f}")
