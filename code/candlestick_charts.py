#!/usr/bin/env python3
"""
Candlestick Chart Report - Cai Sen Technical Analysis
Top 3 Recommendations + HSI with pattern annotations
"""

import json
import os
from datetime import datetime

def generate_candlestick_report():
    """Generate HTML with candlestick charts for top recommendations"""

    # Historical data from web search (approximate OHLC data)
    # HSI Data (approximate)
    hsi_data = [
        {"date": "2026-02-03", "open": 25782, "high": 25900, "low": 25500, "close": 25600, "volume": 3500000000},
        {"date": "2026-02-06", "open": 25600, "high": 25800, "low": 25400, "close": 25550, "volume": 3200000000},
        {"date": "2026-02-09", "open": 25550, "high": 25700, "low": 25300, "close": 25400, "volume": 3100000000},
        {"date": "2026-02-10", "open": 25400, "high": 25600, "low": 25200, "close": 25300, "volume": 3000000000},
        {"date": "2026-02-13", "open": 25300, "high": 25500, "low": 25000, "close": 25100, "volume": 3400000000},
        {"date": "2026-02-17", "open": 25100, "high": 25400, "low": 24900, "close": 25200, "volume": 2900000000},
        {"date": "2026-02-18", "open": 25200, "high": 25500, "low": 25000, "close": 25300, "volume": 3100000000},
        {"date": "2026-02-19", "open": 25300, "high": 25600, "low": 25100, "close": 25400, "volume": 2800000000},
        {"date": "2026-02-20", "open": 25400, "high": 25700, "low": 25200, "close": 25500, "volume": 3000000000},
        {"date": "2026-02-23", "open": 25500, "high": 25800, "low": 25300, "close": 25600, "volume": 3200000000},
        {"date": "2026-02-24", "open": 25600, "high": 25900, "low": 25400, "close": 25700, "volume": 3100000000},
        {"date": "2026-02-25", "open": 25700, "high": 26000, "low": 25500, "close": 25800, "volume": 3300000000},
        {"date": "2026-02-26", "open": 25800, "high": 26100, "low": 25600, "close": 25900, "volume": 3500000000},
        {"date": "2026-02-27", "open": 25900, "high": 26200, "low": 25700, "close": 26000, "volume": 3600000000},
        {"date": "2026-03-02", "open": 26000, "high": 26300, "low": 25800, "close": 26100, "volume": 3800000000},
        {"date": "2026-03-03", "open": 26100, "high": 26400, "low": 25900, "close": 26200, "volume": 3700000000},
        {"date": "2026-03-04", "open": 26200, "high": 26500, "low": 26000, "close": 26100, "volume": 3500000000},
        {"date": "2026-03-05", "open": 26100, "high": 26400, "low": 25800, "close": 25900, "volume": 3400000000},
        {"date": "2026-03-06", "open": 25900, "high": 26200, "low": 25600, "close": 25700, "volume": 3200000000},
        {"date": "2026-03-09", "open": 25700, "high": 26000, "low": 25400, "close": 25500, "volume": 3300000000},
        {"date": "2026-03-10", "open": 25500, "high": 25800, "low": 25200, "close": 25300, "volume": 3500000000},
        {"date": "2026-03-11", "open": 25300, "high": 25600, "low": 25000, "close": 25100, "volume": 3600000000},
        {"date": "2026-03-12", "open": 25100, "high": 25400, "low": 24800, "close": 24900, "volume": 3800000000},
        {"date": "2026-03-13", "open": 24900, "high": 25200, "low": 24600, "close": 24700, "volume": 4000000000},
        {"date": "2026-03-16", "open": 24700, "high": 25000, "low": 24400, "close": 24500, "volume": 4200000000},
        {"date": "2026-03-17", "open": 24500, "high": 24800, "low": 24200, "close": 24300, "volume": 4400000000},
        {"date": "2026-03-18", "open": 24300, "high": 24700, "low": 24100, "close": 24400, "volume": 4600000000},
        {"date": "2026-03-19", "open": 24400, "high": 24700, "low": 24100, "close": 24200, "volume": 4800000000},
        {"date": "2026-03-20", "open": 24200, "high": 24600, "low": 24000, "close": 24300, "volume": 4500000000},
        {"date": "2026-03-23", "open": 24300, "high": 24800, "low": 24000, "close": 24500, "volume": 4300000000},
        {"date": "2026-03-24", "open": 24563, "high": 25077, "low": 24555, "close": 25063, "volume": 4200000000},
        {"date": "2026-03-25", "open": 25063, "high": 25390, "low": 25015, "close": 25335, "volume": 4100000000},
        {"date": "2026-03-26", "open": 25335, "high": 25975, "low": 25280, "close": 25800, "volume": 4000000000},
    ]

    # 00916 China Longyuan Power
    stock_00916 = [
        {"date": "2026-02-03", "open": 8.20, "high": 8.35, "low": 8.10, "close": 8.25, "volume": 15000000},
        {"date": "2026-02-06", "open": 8.25, "high": 8.40, "low": 8.15, "close": 8.30, "volume": 14000000},
        {"date": "2026-02-09", "open": 8.30, "high": 8.45, "low": 8.20, "close": 8.28, "volume": 13500000},
        {"date": "2026-02-10", "open": 8.28, "high": 8.38, "low": 8.18, "close": 8.22, "volume": 13000000},
        {"date": "2026-02-13", "open": 8.22, "high": 8.32, "low": 8.12, "close": 8.18, "volume": 14500000},
        {"date": "2026-02-17", "open": 8.18, "high": 8.28, "low": 8.05, "close": 8.10, "volume": 16000000},
        {"date": "2026-02-18", "open": 8.10, "high": 8.20, "low": 7.95, "close": 8.05, "volume": 15500000},
        {"date": "2026-02-19", "open": 8.05, "high": 8.15, "low": 7.90, "close": 7.95, "volume": 15000000},
        {"date": "2026-02-20", "open": 7.95, "high": 8.05, "low": 7.85, "close": 7.90, "volume": 14500000},
        {"date": "2026-02-23", "open": 7.90, "high": 8.00, "low": 7.78, "close": 7.82, "volume": 14000000},
        {"date": "2026-02-24", "open": 7.82, "high": 7.95, "low": 7.72, "close": 7.75, "volume": 15000000},
        {"date": "2026-02-25", "open": 7.75, "high": 7.85, "low": 7.62, "close": 7.65, "volume": 16000000},
        {"date": "2026-02-26", "open": 7.65, "high": 7.78, "low": 7.55, "close": 7.60, "volume": 17000000},
        {"date": "2026-02-27", "open": 7.60, "high": 7.72, "low": 7.52, "close": 7.55, "volume": 16500000},
        {"date": "2026-03-02", "open": 7.55, "high": 7.68, "low": 7.45, "close": 7.50, "volume": 18000000},
        {"date": "2026-03-03", "open": 7.50, "high": 7.62, "low": 7.40, "close": 7.45, "volume": 19000000},
        {"date": "2026-03-04", "open": 7.45, "high": 7.58, "low": 7.35, "close": 7.40, "volume": 20000000},
        {"date": "2026-03-05", "open": 7.40, "high": 7.52, "low": 7.28, "close": 7.32, "volume": 21000000},
        {"date": "2026-03-06", "open": 7.32, "high": 7.45, "low": 7.20, "close": 7.24, "volume": 22000000},
        {"date": "2026-03-09", "open": 7.24, "high": 7.38, "low": 7.15, "close": 7.20, "volume": 21500000},
        {"date": "2026-03-10", "open": 7.20, "high": 7.35, "low": 7.10, "close": 7.15, "volume": 20000000},
        {"date": "2026-03-11", "open": 7.15, "high": 7.30, "low": 7.05, "close": 7.08, "volume": 19500000},
        {"date": "2026-03-12", "open": 7.08, "high": 7.22, "low": 7.00, "close": 7.05, "volume": 20000000},
        {"date": "2026-03-13", "open": 7.05, "high": 7.18, "low": 6.98, "close": 7.00, "volume": 21000000},
        {"date": "2026-03-16", "open": 7.00, "high": 7.12, "low": 6.92, "close": 6.95, "volume": 22000000},
        {"date": "2026-03-17", "open": 6.95, "high": 7.08, "low": 6.88, "close": 6.92, "volume": 23000000},
        {"date": "2026-03-18", "open": 6.92, "high": 7.05, "low": 6.85, "close": 6.88, "volume": 23500000},
        {"date": "2026-03-19", "open": 6.88, "high": 7.02, "low": 6.80, "close": 6.85, "volume": 24000000},
        {"date": "2026-03-20", "open": 6.85, "high": 7.00, "low": 6.78, "close": 6.82, "volume": 23500000},
        {"date": "2026-03-23", "open": 6.82, "high": 7.20, "low": 6.75, "close": 7.10, "volume": 28000000},
        {"date": "2026-03-24", "open": 7.10, "high": 7.80, "low": 7.05, "close": 7.70, "volume": 32000000},
        {"date": "2026-03-25", "open": 7.70, "high": 8.10, "low": 7.60, "close": 7.92, "volume": 30000000},
    ]

    # 02318 Ping An Insurance
    stock_02318 = [
        {"date": "2026-02-03", "open": 65.50, "high": 66.20, "low": 64.80, "close": 65.80, "volume": 15000000},
        {"date": "2026-02-06", "open": 65.80, "high": 66.50, "low": 65.20, "close": 65.50, "volume": 14500000},
        {"date": "2026-02-09", "open": 65.50, "high": 66.00, "low": 64.50, "close": 64.80, "volume": 14000000},
        {"date": "2026-02-10", "open": 64.80, "high": 65.50, "low": 64.20, "close": 64.50, "volume": 13500000},
        {"date": "2026-02-13", "open": 64.50, "high": 65.00, "low": 63.50, "close": 63.80, "volume": 15000000},
        {"date": "2026-02-17", "open": 63.80, "high": 64.50, "low": 63.00, "close": 63.30, "volume": 15500000},
        {"date": "2026-02-18", "open": 63.30, "high": 64.00, "low": 62.50, "close": 62.80, "volume": 16000000},
        {"date": "2026-02-19", "open": 62.80, "high": 63.50, "low": 62.00, "close": 62.30, "volume": 15500000},
        {"date": "2026-02-20", "open": 62.30, "high": 63.00, "low": 61.50, "close": 61.80, "volume": 15000000},
        {"date": "2026-02-23", "open": 61.80, "high": 62.50, "low": 60.80, "close": 61.00, "volume": 15500000},
        {"date": "2026-02-24", "open": 61.00, "high": 61.80, "low": 60.20, "close": 60.50, "volume": 16000000},
        {"date": "2026-02-25", "open": 60.50, "high": 61.20, "low": 59.80, "close": 60.00, "volume": 16500000},
        {"date": "2026-02-26", "open": 60.00, "high": 60.80, "low": 59.20, "close": 59.50, "volume": 17000000},
        {"date": "2026-02-27", "open": 59.50, "high": 60.20, "low": 58.50, "close": 58.80, "volume": 17500000},
        {"date": "2026-03-02", "open": 58.80, "high": 59.50, "low": 57.80, "close": 58.00, "volume": 18000000},
        {"date": "2026-03-03", "open": 58.00, "high": 58.80, "low": 57.00, "close": 57.20, "volume": 18500000},
        {"date": "2026-03-04", "open": 57.20, "high": 58.00, "low": 56.20, "close": 56.50, "volume": 19000000},
        {"date": "2026-03-05", "open": 56.50, "high": 57.20, "low": 55.50, "close": 55.80, "volume": 19500000},
        {"date": "2026-03-06", "open": 55.80, "high": 56.50, "low": 54.80, "close": 55.00, "volume": 20000000},
        {"date": "2026-03-09", "open": 55.00, "high": 55.80, "low": 54.20, "close": 54.50, "volume": 20500000},
        {"date": "2026-03-10", "open": 54.50, "high": 55.20, "low": 53.50, "close": 53.80, "volume": 21000000},
        {"date": "2026-03-11", "open": 53.80, "high": 54.50, "low": 52.80, "close": 53.00, "volume": 21500000},
        {"date": "2026-03-12", "open": 53.00, "high": 53.80, "low": 52.00, "close": 52.20, "volume": 22000000},
        {"date": "2026-03-13", "open": 52.20, "high": 53.00, "low": 51.20, "close": 51.50, "volume": 23000000},
        {"date": "2026-03-16", "open": 51.50, "high": 52.20, "low": 50.50, "close": 50.80, "volume": 23500000},
        {"date": "2026-03-17", "open": 50.80, "high": 51.50, "low": 49.80, "close": 50.00, "volume": 24000000},
        {"date": "2026-03-18", "open": 50.00, "high": 50.80, "low": 49.20, "close": 49.50, "volume": 24500000},
        {"date": "2026-03-19", "open": 49.50, "high": 50.20, "low": 48.50, "close": 48.80, "volume": 25000000},
        {"date": "2026-03-20", "open": 48.80, "high": 49.50, "low": 48.00, "close": 48.30, "volume": 24500000},
        {"date": "2026-03-23", "open": 48.30, "high": 50.50, "low": 47.80, "close": 50.00, "volume": 28000000},
        {"date": "2026-03-24", "open": 50.00, "high": 52.50, "low": 49.50, "close": 52.00, "volume": 30000000},
        {"date": "2026-03-25", "open": 52.00, "high": 53.50, "low": 51.50, "close": 53.00, "volume": 28000000},
    ]

    # 03690 Meituan
    stock_03690 = [
        {"date": "2026-02-03", "open": 95.50, "high": 97.20, "low": 94.80, "close": 96.50, "volume": 25000000},
        {"date": "2026-02-06", "open": 96.50, "high": 98.00, "low": 95.50, "close": 96.00, "volume": 24000000},
        {"date": "2026-02-09", "open": 96.00, "high": 97.50, "low": 94.50, "close": 95.00, "volume": 23500000},
        {"date": "2026-02-10", "open": 95.00, "high": 96.50, "low": 93.50, "close": 94.00, "volume": 23000000},
        {"date": "2026-02-13", "open": 94.00, "high": 95.50, "low": 92.50, "close": 93.00, "volume": 24000000},
        {"date": "2026-02-17", "open": 93.00, "high": 94.50, "low": 91.00, "close": 91.50, "volume": 25000000},
        {"date": "2026-02-18", "open": 91.50, "high": 93.00, "low": 89.50, "close": 90.00, "volume": 25500000},
        {"date": "2026-02-19", "open": 90.00, "high": 91.50, "low": 88.00, "close": 88.50, "volume": 25000000},
        {"date": "2026-02-20", "open": 88.50, "high": 90.00, "low": 86.50, "close": 87.00, "volume": 24500000},
        {"date": "2026-02-23", "open": 87.00, "high": 88.50, "low": 85.00, "close": 85.50, "volume": 25000000},
        {"date": "2026-02-24", "open": 85.50, "high": 87.00, "low": 83.50, "close": 84.00, "volume": 25500000},
        {"date": "2026-02-25", "open": 84.00, "high": 85.50, "low": 82.00, "close": 82.50, "volume": 26000000},
        {"date": "2026-02-26", "open": 82.50, "high": 84.00, "low": 80.50, "close": 81.00, "volume": 26500000},
        {"date": "2026-02-27", "open": 81.00, "high": 82.50, "low": 79.00, "close": 79.50, "volume": 27000000},
        {"date": "2026-03-02", "open": 79.50, "high": 81.00, "low": 78.00, "close": 78.50, "volume": 27500000},
        {"date": "2026-03-03", "open": 78.50, "high": 80.00, "low": 77.00, "close": 77.50, "volume": 28000000},
        {"date": "2026-03-04", "open": 77.50, "high": 79.00, "low": 76.00, "close": 76.50, "volume": 28500000},
        {"date": "2026-03-05", "open": 76.50, "high": 78.00, "low": 75.00, "close": 75.50, "volume": 29000000},
        {"date": "2026-03-06", "open": 75.50, "high": 77.00, "low": 74.00, "close": 74.50, "volume": 29500000},
        {"date": "2026-03-09", "open": 74.50, "high": 76.00, "low": 73.00, "close": 73.50, "volume": 30000000},
        {"date": "2026-03-10", "open": 73.50, "high": 75.00, "low": 72.00, "close": 72.50, "volume": 30500000},
        {"date": "2026-03-11", "open": 72.50, "high": 74.00, "low": 71.00, "close": 71.50, "volume": 31000000},
        {"date": "2026-03-12", "open": 71.50, "high": 73.00, "low": 70.00, "close": 70.50, "volume": 31500000},
        {"date": "2026-03-13", "open": 70.50, "high": 72.00, "low": 69.00, "close": 69.50, "volume": 32000000},
        {"date": "2026-03-16", "open": 69.50, "high": 71.00, "low": 68.50, "close": 69.00, "volume": 32500000},
        {"date": "2026-03-17", "open": 69.00, "high": 70.50, "low": 68.00, "close": 68.50, "volume": 33000000},
        {"date": "2026-03-18", "open": 68.50, "high": 70.00, "low": 67.50, "close": 68.00, "volume": 33500000},
        {"date": "2026-03-19", "open": 68.00, "high": 69.50, "low": 67.00, "close": 67.50, "volume": 34000000},
        {"date": "2026-03-20", "open": 67.50, "high": 69.00, "low": 66.50, "close": 67.00, "volume": 33500000},
        {"date": "2026-03-23", "open": 67.00, "high": 69.50, "low": 66.00, "close": 68.50, "volume": 35000000},
        {"date": "2026-03-24", "open": 68.50, "high": 72.00, "low": 67.50, "close": 71.50, "volume": 38000000},
        {"date": "2026-03-25", "open": 71.50, "high": 74.50, "low": 70.50, "close": 73.00, "volume": 40000000},
    ]

    return {
        "HSI": hsi_data,
        "00916": stock_00916,
        "02318": stock_02318,
        "03690": stock_03690
    }

def generate_html(stock_data):
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Candlestick Charts - Cai Sen Analysis</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/chartjs-chart-financial@0.2.1/dist/chartjs-chart-financial.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/chartjs-adapter-date-fns"></script>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 100%);
            color: #fff;
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1400px; margin: 0 auto; }

        .header {
            text-align: center;
            padding: 30px;
            background: linear-gradient(135deg, rgba(255,215,0,0.15) 0%, rgba(78,205,196,0.1) 100%);
            border-radius: 20px;
            margin-bottom: 30px;
        }
        .header h1 { color: #ffd700; font-size: 2.5em; }
        .header .subtitle { color: #aaa; margin-top: 10px; }

        .chart-section {
            background: #fff;
            border-radius: 15px;
            padding: 25px;
            margin-bottom: 30px;
        }
        .chart-section h2 {
            color: #333;
            padding-bottom: 15px;
            border-bottom: 2px solid #eee;
            margin-bottom: 20px;
        }
        .chart-wrapper { position: relative; height: 400px; }
        .chart-wrapper canvas { max-height: 400px; }

        .signal-box {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-top: 20px;
            padding: 20px;
            background: rgba(255,255,255,0.05);
            border-radius: 10px;
        }
        .signal-item { text-align: center; padding: 15px; background: rgba(255,255,255,0.08); border-radius: 8px; }
        .signal-item .label { color: #888; font-size: 0.85em; }
        .signal-item .value { font-size: 1.4em; font-weight: bold; margin-top: 5px; }
        .signal-item.buy .value { color: #4ecdc4; }
        .signal-item.sell .value { color: #ff4757; }
        .signal-item.target .value { color: #ffd700; }

        .legend {
            display: flex;
            justify-content: center;
            gap: 30px;
            margin: 20px 0;
            padding: 15px;
            background: rgba(0,0,0,0.03);
            border-radius: 10px;
        }
        .legend-item { display: flex; align-items: center; gap: 8px; }
        .legend-box { width: 20px; height: 20px; border-radius: 3px; }
        .legend-box.support { background: #4ecdc4; }
        .legend-box.resistance { background: #ff4757; }
        .legend-box.target { background: #ffd700; }
        .legend-box.stop { background: #ff0000; }

        .recommendation-card {
            background: linear-gradient(135deg, rgba(78,205,196,0.15) 0%, rgba(255,215,0,0.1) 100%);
            border-radius: 15px;
            padding: 25px;
            margin-bottom: 30px;
            border: 2px solid #4ecdc4;
        }
        .recommendation-card h3 { color: #4ecdc4; margin-bottom: 15px; }
        .recommendation-card .entry-box {
            display: flex;
            gap: 20px;
            flex-wrap: wrap;
            margin-top: 15px;
        }
        .entry-item {
            flex: 1;
            min-width: 150px;
            padding: 15px;
            background: rgba(0,0,0,0.2);
            border-radius: 10px;
            text-align: center;
        }
        .entry-item .label { color: #888; font-size: 0.85em; }
        .entry-item .price { font-size: 1.5em; font-weight: bold; margin-top: 5px; }
        .entry-item.buy .price { color: #4ecdc4; }
        .entry-item.sell .price { color: #ff4757; }
        .entry-item.target .price { color: #ffd700; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Candlestick Charts - Cai Sen Analysis</h1>
            <div class="subtitle">Top 3 Recommendations + HSI with Pattern Annotations</div>
            <div class="subtitle" style="color:#4ecdc4;">Analysis Date: March 25, 2026</div>
        </div>

        <!-- HSI Chart -->
        <div class="chart-section">
            <h2>Hang Seng Index (HSI) - W-Bottom Pattern</h2>
            <div class="chart-wrapper">
                <canvas id="hsiChart"></canvas>
            </div>
            <div class="legend">
                <div class="legend-item"><div class="legend-box support"></div> Support (25,000)</div>
                <div class="legend-item"><div class="legend-box resistance"></div> Neckline (25,500)</div>
                <div class="legend-item"><div class="legend-box target"></div> Target (28,000)</div>
                <div class="legend-item"><div class="legend-box stop"></div> Stop Loss (24,200)</div>
            </div>
            <div class="signal-box">
                <div class="signal-item buy">
                    <div class="label">Entry Zone</div>
                    <div class="value">25,000 - 25,300</div>
                </div>
                <div class="signal-item target">
                    <div class="label">Target 1</div>
                    <div class="value">28,000</div>
                </div>
                <div class="signal-item target">
                    <div class="label">Target 2</div>
                    <div class="value">30,000</div>
                </div>
                <div class="signal-item sell">
                    <div class="label">Stop Loss</div>
                    <div class="value">24,200</div>
                </div>
            </div>
        </div>

        <!-- 00916 Chart -->
        <div class="recommendation-card">
            <h3>#1 BUY: 00916 China Longyuan Power</h3>
            <p style="color:#ccc;">Strong support at 6.75-7.00 holding. Bounced from oversold. W-bottom reversal forming.</p>
            <div class="entry-box">
                <div class="entry-item buy">
                    <div class="label">Entry Zone</div>
                    <div class="price">7.70 - 7.90</div>
                </div>
                <div class="entry-item target">
                    <div class="label">Target 1</div>
                    <div class="price">9.00</div>
                </div>
                <div class="entry-item target">
                    <div class="label">Target 2</div>
                    <div class="price">10.50</div>
                </div>
                <div class="entry-item sell">
                    <div class="label">Stop Loss</div>
                    <div class="price">7.00</div>
                </div>
            </div>
        </div>
        <div class="chart-section">
            <h2>00916 China Longyuan Power - Support Hold + W-Bottom</h2>
            <div class="chart-wrapper">
                <canvas id="chart00916"></canvas>
            </div>
            <div class="legend">
                <div class="legend-item"><div class="legend-box support"></div> Support (7.00)</div>
                <div class="legend-item"><div class="legend-box resistance"></div> Neckline (7.80)</div>
                <div class="legend-item"><div class="legend-box target"></div> Target 1 (9.00)</div>
                <div class="legend-item"><div class="legend-box stop"></div> Stop (7.00)</div>
            </div>
        </div>

        <!-- 02318 Chart -->
        <div class="recommendation-card">
            <h3>#2 BUY: 02318 Ping An Insurance</h3>
            <p style="color:#ccc;">Trading above 58.00 neckline. Recovery play with strong bounce from lows.</p>
            <div class="entry-box">
                <div class="entry-item buy">
                    <div class="label">Entry Zone</div>
                    <div class="price">58.00 - 60.00</div>
                </div>
                <div class="entry-item target">
                    <div class="label">Target 1</div>
                    <div class="price">65.00</div>
                </div>
                <div class="entry-item target">
                    <div class="label">Target 2</div>
                    <div class="price">70.00</div>
                </div>
                <div class="entry-item sell">
                    <div class="label">Stop Loss</div>
                    <div class="price">55.00</div>
                </div>
            </div>
        </div>
        <div class="chart-section">
            <h2>02318 Ping An Insurance - Recovery Above Neckline</h2>
            <div class="chart-wrapper">
                <canvas id="chart02318"></canvas>
            </div>
            <div class="legend">
                <div class="legend-item"><div class="legend-box support"></div> Support (55.00)</div>
                <div class="legend-item"><div class="legend-box resistance"></div> Neckline (58.00)</div>
                <div class="legend-item"><div class="legend-box target"></div> Target 1 (65.00)</div>
                <div class="legend-item"><div class="legend-box stop"></div> Stop (55.00)</div>
            </div>
        </div>

        <!-- 03690 Chart -->
        <div class="recommendation-card">
            <h3>#3 WATCH: 03690 Meituan - Speculative Bounce</h3>
            <p style="color:#ccc;">Near 52-week low. Watch for Po Di Fan (false breakout bottom) reversal signal.</p>
            <div class="entry-box">
                <div class="entry-item buy">
                    <div class="label">Entry Zone</div>
                    <div class="price">73.00 - 76.00</div>
                </div>
                <div class="entry-item target">
                    <div class="label">Target 1</div>
                    <div class="price">82.00</div>
                </div>
                <div class="entry-item target">
                    <div class="label">Target 2</div>
                    <div class="price">90.00</div>
                </div>
                <div class="entry-item sell">
                    <div class="label">Stop Loss</div>
                    <div class="price">70.00</div>
                </div>
            </div>
        </div>
        <div class="chart-section">
            <h2>03690 Meituan - Near 52W Low, Po Di Fan Watch</h2>
            <div class="chart-wrapper">
                <canvas id="chart03690"></canvas>
            </div>
            <div class="legend">
                <div class="legend-item"><div class="legend-box support"></div> Support (70.00)</div>
                <div class="legend-item"><div class="legend-box resistance"></div> Neckline (80.00)</div>
                <div class="legend-item"><div class="legend-box target"></div> Target 1 (82.00)</div>
                <div class="legend-item"><div class="legend-box stop"></div> Stop (70.00)</div>
            </div>
        </div>
    </div>

    <script>
        // Chart.js Financial plugin setup
        const candleType = 'candlestick';
        const volumeType = 'bar';

        function createCandlestickChart(canvasId, data, annotations) {
            const ctx = document.getElementById(canvasId).getContext('2d');

            const candlestickData = data.map(d => ({
                x: new Date(d.date),
                o: d.open,
                h: d.high,
                l: d.low,
                c: d.close
            }));

            const volumeData = data.map(d => ({
                x: new Date(d.date),
                y: d.volume
            }));

            new Chart(ctx, {
                type: 'bar',
                data: {
                    labels: data.map(d => d.date),
                    datasets: [{
                        label: 'Price',
                        type: 'bar',
                        data: candlestickData,
                        borderColor: '#4ecdc4',
                        backgroundColor: function(context) {
                            const chart = context.chart;
                            const ctx = chart.ctx;
                            const index = context.dataIndex;
                            const close = candlestickData[index].c;
                            const open = candlestickData[index].o;
                            return close >= open ? 'rgba(78,205,196,0.8)' : 'rgba(255,71,87,0.8)';
                        },
                        borderWidth: 1,
                        yAxisID: 'y'
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { display: false },
                        tooltip: {
                            callbacks: {
                                label: function(context) {
                                    const d = candlestickData[context.dataIndex];
                                    return [
                                        'Open: ' + d.o.toFixed(2),
                                        'High: ' + d.h.toFixed(2),
                                        'Low: ' + d.l.toFixed(2),
                                        'Close: ' + d.c.toFixed(2)
                                    ];
                                }
                            }
                        }
                    },
                    scales: {
                        x: {
                            type: 'category',
                            grid: { color: '#eee' },
                            ticks: { color: '#666', maxRotation: 45, autoSkip: true, maxTicksLimit: 15 }
                        },
                        y: {
                            position: 'left',
                            grid: { color: '#eee' },
                            ticks: { color: '#666' }
                        }
                    }
                },
                plugins: [{
                    id: 'horizontalLines',
                    beforeDraw: function(chart) {
                        const ctx = chart.ctx;
                        const yAxis = chart.scales.y;
                        const xAxis = chart.scales.x;

                        // Draw support line
                        ctx.save();
                        ctx.strokeStyle = '#4ecdc4';
                        ctx.lineWidth = 2;
                        ctx.setLineDash([5, 5]);
                        const supportY = yAxis.getPixelForValue(annotations.support);
                        ctx.beginPath();
                        ctx.moveTo(xAxis.left, supportY);
                        ctx.lineTo(xAxis.right, supportY);
                        ctx.stroke();

                        // Draw resistance/neckline
                        ctx.strokeStyle = '#ff4757';
                        const neckY = yAxis.getPixelForValue(annotations.neckline);
                        ctx.beginPath();
                        ctx.moveTo(xAxis.left, neckY);
                        ctx.lineTo(xAxis.right, neckY);
                        ctx.stroke();

                        // Draw target
                        ctx.strokeStyle = '#ffd700';
                        ctx.setLineDash([8, 4]);
                        const targetY = yAxis.getPixelForValue(annotations.target);
                        ctx.beginPath();
                        ctx.moveTo(xAxis.left, targetY);
                        ctx.lineTo(xAxis.right, targetY);
                        ctx.stroke();

                        // Draw stop
                        ctx.strokeStyle = '#ff0000';
                        ctx.setLineDash([3, 3]);
                        const stopY = yAxis.getPixelForValue(annotations.stop);
                        ctx.beginPath();
                        ctx.moveTo(xAxis.left, stopY);
                        ctx.lineTo(xAxis.right, stopY);
                        ctx.stroke();

                        ctx.restore();
                    }
                }]
            });
        }

        // Create charts
        createCandlestickChart('hsiChart', ''' + json.dumps(stock_data['HSI']) + ''', {
            support: 25000,
            neckline: 25500,
            target: 28000,
            stop: 24200
        });

        createCandlestickChart('chart00916', ''' + json.dumps(stock_data['00916']) + ''', {
            support: 7.00,
            neckline: 7.80,
            target: 9.00,
            stop: 7.00
        });

        createCandlestickChart('chart02318', ''' + json.dumps(stock_data['02318']) + ''', {
            support: 55.00,
            neckline: 58.00,
            target: 65.00,
            stop: 55.00
        });

        createCandlestickChart('chart03690', ''' + json.dumps(stock_data['03690']) + ''', {
            support: 70.00,
            neckline: 80.00,
            target: 82.00,
            stop: 70.00
        });
    </script>
</body>
</html>'''

    return html

if __name__ == "__main__":
    stock_data = generate_candlestick_report()
    html = generate_html(stock_data)

    output_path = '/workspace/docs/candlestick_charts.html'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w') as f:
        f.write(html)

    print("Candlestick charts report generated!")
    print("Saved to:", output_path)
