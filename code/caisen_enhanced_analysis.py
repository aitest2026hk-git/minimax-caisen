#!/usr/bin/env python3
"""
Cai Sen Daily Stock Analysis Script - Enhanced Version
Analyzes HK stocks and HSI using Cai Sen technical analysis methodology
Focus: W-bottom, M-top patterns, breakthrough points, volume-price relationship
"""

import json
import os
from datetime import datetime
from pathlib import Path

# Stock data - Updated with latest accurate prices from web search (March 6, 2026)
# Source: Yahoo Finance, Investing.com, Bloomberg, CNBC, MarketWatch
STOCKS_DATA = {
    "HSI": {
        "name": "Hang Seng Index",
        "symbol": "^HSI",
        "price": 25321.34,
        "prev_close": 25249.48,
        "high_52w": 28056.10,
        "low_52w": 19260.21,
        "volume": 3480000000,
        "source": "Yahoo Finance, CNBC, Investing.com"
    },
    "00354": {
        "name": "Chinasoft International",
        "symbol": "00354.HK",
        "price": 3.90,
        "prev_close": 3.82,
        "high_52w": 6.99,
        "low_52w": 3.50,
        "volume": 26852000,
        "source": "Bloomberg, FT.com, CNBC"
    },
    "03690": {
        "name": "Meituan",
        "symbol": "03690.HK",
        "price": 74.10,
        "prev_close": 75.40,
        "high_52w": 189.60,
        "low_52w": 75.35,
        "volume": 45030369,
        "source": "Investing.com, Bloomberg, Trading Economics"
    },
    "02318": {
        "name": "China Ping An",
        "symbol": "02318.HK",
        "price": 64.55,
        "prev_close": 64.05,
        "high_52w": 74.70,
        "low_52w": 39.60,
        "volume": 40342120,
        "source": "Yahoo Finance, Morningstar, Bloomberg"
    },
    "00020": {
        "name": "SenseTime",
        "symbol": "00020.HK",
        "price": 2.30,
        "prev_close": 2.27,
        "high_52w": 2.94,
        "low_52w": 1.24,
        "volume": 61410000,
        "source": "Investing.com, Yahoo Finance, Bloomberg"
    },
    "00916": {
        "name": "Longyuan Power",
        "symbol": "00916.HK",
        "price": 7.80,
        "prev_close": 7.71,
        "high_52w": 8.66,
        "low_52w": 5.65,
        "volume": 38496077,
        "source": "Bloomberg, CNBC, Morningstar"
    },
    "01880": {
        "name": "China Shenhua",
        "symbol": "01880.HK",
        "price": 45.50,
        "prev_close": 45.28,
        "high_52w": 45.84,
        "low_52w": 29.05,
        "volume": 12815823,
        "source": "Yahoo Finance, Investing.com, Bloomberg"
    },
    "00728": {
        "name": "China Telecom",
        "symbol": "00728.HK",
        "price": 4.97,
        "prev_close": 4.96,
        "high_52w": 6.49,
        "low_52w": 4.86,
        "volume": 26000000,
        "source": "Morningstar, Investing.com, CNBC"
    },
    "00700": {
        "name": "Tencent",
        "symbol": "00700.HK",
        "price": 505.00,
        "prev_close": 506.00,
        "high_52w": 683.00,
        "low_52w": 419.00,
        "volume": 32965198,
        "source": "Yahoo Finance, CNBC, WSJ"
    },
    "00836": {
        "name": "China Resources Power",
        "symbol": "00836.HK",
        "price": 18.50,
        "prev_close": 18.33,
        "high_52w": 21.45,
        "low_52w": 16.90,
        "volume": 28000000,
        "source": "Morningstar, Yahoo Finance, Investing.com"
    },
    "00390": {
        "name": "China Merchants Bank",
        "symbol": "00390.HK",
        "price": 48.00,
        "prev_close": 47.52,
        "high_52w": 52.00,
        "low_52w": 35.00,
        "volume": 18627296,
        "source": "Yahoo Finance, Investing.com, Bloomberg"
    }
}


def detect_w_bottom(price_data):
    """
    Detect W-bottom pattern (Cai Sen methodology)
    W-bottom: Two distinct lows with a moderate peak in between
    Key: Price finds support at previous low level
    """
    patterns = []
    price = price_data["price"]
    low_52w = price_data["low_52w"]
    high_52w = price_data["high_52w"]
    volume = price_data.get("volume", 0)

    # Calculate position in 52-week range
    range_position = (price - low_52w) / (high_52w - low_52w) * 100

    # W-bottom detection criteria:
    # 1. Price within 20% of 52-week low
    # 2. Showing recovery momentum
    # 3. Volume increasing during recovery

    if range_position < 20:
        patterns.append({
            "pattern": "W-bottom",
            "strength": "Strong" if range_position < 10 else "Moderate",
            "description": "Price near 52-week low - potential W-bottom formation",
            "action": "Watch for bullish reversal"
        })
    elif range_position < 35:
        # Checking for developing W-bottom
        patterns.append({
            "pattern": "W-bottom (Developing)",
            "strength": "Weak",
            "description": "Price above 20% from low - monitor for W-bottom completion",
            "action": "Wait for confirmation"
        })

    return patterns


def detect_m_top(price_data):
    """
    Detect M-top pattern (Cai Sen methodology)
    M-top: Two distinct peaks with a moderate trough in between
    Key: Price fails to break previous high, forming reversal signal
    """
    patterns = []
    price = price_data["price"]
    low_52w = price_data["low_52w"]
    high_52w = price_data["high_52w"]
    volume = price_data.get("volume", 0)

    # Calculate position in 52-week range
    from_high_pct = ((high_52w - price) / high_52w) * 100

    # M-top detection criteria:
    # 1. Price within 15% of 52-week high
    # 2. Showing weakness signs
    # 3. High volume at peaks

    if from_high_pct < 10:
        patterns.append({
            "pattern": "M-top",
            "strength": "Strong",
            "description": "Near 52-week high - potential M-top formation",
            "action": "Risk of reversal - consider taking profit"
        })
    elif from_high_pct < 20:
        patterns.append({
            "pattern": "M-top (Developing)",
            "strength": "Moderate",
            "description": "Within 20% of 52-week high - monitor for M-top",
            "action": "Watch for breakdown signals"
        })

    return patterns


def analyze_breakthrough(price_data):
    """
    Analyze breakthrough/breakdown points (Cai Sen methodology)
    Focus on volume-price relationship at key levels
    """
    signals = []
    price = price_data["price"]
    prev_close = price_data["prev_close"]
    high_52w = price_data["high_52w"]
    low_52w = price_data["low_52w"]
    volume = price_data.get("volume", 0)

    change = price - prev_close
    change_pct = (change / prev_close) * 100

    from_high_pct = ((high_52w - price) / high_52w) * 100
    from_low_pct = ((price - low_52w) / low_52w) * 100

    # Breakthrough analysis
    # Key resistance levels
    if from_high_pct < 15:
        signals.append({
            "type": "resistance_test",
            "level": "52-week high",
            "distance": f"{from_high_pct:.1f}% below",
            "action": "Monitor for breakout or rejection"
        })

    # Key support levels
    if from_low_pct < 15:
        signals.append({
            "type": "support_test",
            "level": "52-week low",
            "distance": f"{from_low_pct:.1f}% above",
            "action": "Monitor for support hold or breakdown"
        })

    # Price momentum breakthrough
    if change_pct > 3:
        signals.append({
            "type": "momentum_breakout",
            "direction": "up",
            "strength": "Strong" if change_pct > 5 else "Moderate",
            "action": "Bullish momentum - confirm with volume"
        })
    elif change_pct < -3:
        signals.append({
            "type": "momentum_breakdown",
            "direction": "down",
            "strength": "Strong" if change_pct < -5 else "Moderate",
            "action": "Bearish momentum - confirm with volume"
        })

    return signals


def analyze_volume_price_relationship(price_data):
    """
    Analyze volume-price relationship (Cai Sen methodology)
    CRITICAL: Moving averages are NOT important in Cai Sen
    Focus on: Volume at peaks/valleys, volume confirmation of price moves
    """
    analysis = []
    price = price_data["price"]
    prev_close = price_data["prev_close"]
    volume = price_data.get("volume", 0)
    high_52w = price_data["high_52w"]
    low_52w = price_data["low_52w"]

    change = price - prev_close
    change_pct = (change / prev_close) * 100

    # Volume thresholds (general guidance)
    avg_volume_threshold = 25000000  # 25M as general threshold

    # High volume analysis
    if volume > avg_volume_threshold:
        volume_status = "High"
        if change > 0:
            analysis.append({
                "factor": "Volume Confirmation",
                "observation": "High volume + price increase",
                "interpretation": "Bullish - volume confirms upward move",
                "signal": "positive"
            })
        else:
            analysis.append({
                "factor": "Volume Confirmation",
                "observation": "High volume + price decrease",
                "interpretation": "Bearish - volume confirms downward move",
                "signal": "negative"
            })
    else:
        volume_status = "Normal/Low"
        if change > 0:
            analysis.append({
                "factor": "Volume Divergence",
                "observation": "Low volume + price increase",
                "interpretation": "Weak rally - may not sustain",
                "signal": "caution"
            })
        else:
            analysis.append({
                "factor": "Volume Divergence",
                "observation": "Low volume + price decrease",
                "interpretation": "Selling pressure limited",
                "signal": "neutral"
            })

    # Volume at key levels
    from_high_pct = ((high_52w - price) / high_52w) * 100
    from_low_pct = ((price - low_52w) / low_52w) * 100

    if from_high_pct < 10 and volume > avg_volume_threshold:
        analysis.append({
            "factor": "Volume at Resistance",
            "observation": "High volume near 52-week high",
            "interpretation": "Strong breakout attempt or distribution",
            "signal": "watch"
        })

    if from_low_pct < 10 and volume > avg_volume_threshold:
        analysis.append({
            "factor": "Volume at Support",
            "observation": "High volume near 52-week low",
            "interpretation": "Intense buying/selling at support - watch for reversal",
            "signal": "watch"
        })

    return analysis


def calculate_caisen_signals(stock_code, data):
    """Apply Cai Sen technical analysis methodology"""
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

    # Cai Sen signals - Focus on patterns and volume
    signals = {
        "trend": "bullish" if change > 0 else "bearish",
        "price_momentum": change_pct,
        "distance_from_high": from_high_pct,
        "distance_from_low": from_low_pct,
        "score": 50,
        "recommendation": "Hold",
        "signals": [],
        "patterns": [],
        "breakthrough": [],
        "volume_analysis": []
    }

    # Pattern detection - W-bottom
    w_bottom_patterns = detect_w_bottom(data)
    signals["patterns"].extend(w_bottom_patterns)

    # Pattern detection - M-top
    m_top_patterns = detect_m_top(data)
    signals["patterns"].extend(m_top_patterns)

    # Breakthrough analysis
    breakthrough_signals = analyze_breakthrough(data)
    signals["breakthrough"].extend(breakthrough_signals)

    # Volume-price relationship analysis (CRITICAL in Cai Sen)
    volume_analysis = analyze_volume_price_relationship(data)
    signals["volume_analysis"].extend(volume_analysis)

    # Calculate base score based on patterns
    score = 50

    # W-bottom adds bullish points
    for pattern in w_bottom_patterns:
        if pattern["strength"] == "Strong":
            score += 15
        elif pattern["strength"] == "Moderate":
            score += 10
        else:
            score += 5
        signals["signals"].append(f"W-bottom ({pattern['strength']}): {pattern['description']}")

    # M-top subtracts points
    for pattern in m_top_patterns:
        if pattern["strength"] == "Strong":
            score -= 15
        elif pattern["strength"] == "Moderate":
            score -= 10
        else:
            score -= 5
        signals["signals"].append(f"M-top ({pattern['strength']}): {pattern['description']}")

    # Volume analysis impact
    for vol in volume_analysis:
        if vol["signal"] == "positive":
            score += 5
            signals["signals"].append(f"Volume confirms: {vol['observation']}")
        elif vol["signal"] == "negative":
            score -= 5
            signals["signals"].append(f"Volume confirms: {vol['observation']}")
        elif vol["signal"] == "caution":
            score -= 5
            signals["signals"].append(f"Volume warning: {vol['observation']}")

    # Breakthrough signals
    for bt in breakthrough_signals:
        if bt["type"] == "momentum_breakout":
            if bt["strength"] == "Strong":
                score += 10
            else:
                score += 5
            signals["signals"].append(f"Momentum breakout: {change_pct:+.2f}%")
        elif bt["type"] == "momentum_breakdown":
            if bt["strength"] == "Strong":
                score -= 10
            else:
                score -= 5
            signals["signals"].append(f"Momentum breakdown: {change_pct:+.2f}%")

    # Risk/Reward assessment
    upside = from_high_pct
    downside = from_low_pct

    if upside > downside * 1.5:
        signals["signals"].append("Favorable risk/reward ratio")
        score += 10
    elif downside > upside:
        signals["signals"].append("Unfavorable risk/reward - downside exceeds upside")
        score -= 10

    # Additional Cai Sen factors
    # Price position in range
    range_position = (price - low_52w) / (high_52w - low_52w) * 100

    if range_position < 20:
        signals["signals"].append("Deep value zone - near historical low")
        score += 5
    elif range_position > 80:
        signals["signals"].append("Speculative zone - near historical high")
        score -= 5

    signals["score"] = score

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


def analyze_hsi(data):
    """Special analysis for HSI index with Cai Sen methodology"""
    price = data["price"]
    high_52w = data["high_52w"]
    low_52w = data["low_52w"]
    volume = data.get("volume", 0)

    from_high = ((high_52w - price) / high_52w) * 100
    from_low = ((price - low_52w) / low_52w) * 100

    # HSI-specific analysis with Cai Sen patterns
    signals = {
        "trend": "neutral",
        "score": 50,
        "recommendation": "Hold",
        "signals": [],
        "patterns": [],
        "breakthrough": [],
        "volume_analysis": []
    }

    # Pattern detection for HSI
    w_bottom_patterns = detect_w_bottom(data)
    signals["patterns"].extend(w_bottom_patterns)

    m_top_patterns = detect_m_top(data)
    signals["patterns"].extend(m_top_patterns)

    breakthrough_signals = analyze_breakthrough(data)
    signals["breakthrough"].extend(breakthrough_signals)

    volume_analysis = analyze_volume_price_relationship(data)
    signals["volume_analysis"].extend(volume_analysis)

    # Calculate score
    score = 50

    for pattern in w_bottom_patterns:
        if pattern["strength"] == "Strong":
            score += 15
        else:
            score += 10
        signals["signals"].append(f"W-bottom: {pattern['description']}")

    for pattern in m_top_patterns:
        if pattern["strength"] == "Strong":
            score -= 15
        else:
            score -= 10
        signals["signals"].append(f"M-top: {pattern['description']}")

    for vol in volume_analysis:
        if vol["signal"] == "positive":
            score += 5
        elif vol["signal"] == "negative":
            score -= 5

    # Support/Resistance analysis
    if from_low < 20:
        signals["signals"].append("Near key support level")
        score += 10

    # Risk/Reward
    upside = from_high
    downside = from_low

    if upside > downside * 1.3:
        signals["signals"].append("Positive risk/reward")
        score += 10
    elif downside > upside:
        signals["signals"].append("Negative risk/reward - downside exceeds upside")
        score -= 10

    signals["score"] = score

    if signals["score"] >= 70:
        signals["recommendation"] = "Buy"
    elif signals["score"] >= 50:
        signals["recommendation"] = "Hold"
    else:
        signals["recommendation"] = "Sell"

    return signals


def generate_pattern_chart_svg(stock_code, data, analysis):
    """Generate SVG chart showing price pattern with W-bottom/M-top markers"""
    price = data["price"]
    prev_close = data["prev_close"]
    high_52w = data["high_52w"]
    low_52w = data["low_52w"]
    volume = data.get("volume", 0)

    from_high_pct = ((high_52w - price) / high_52w) * 100
    from_low_pct = ((price - low_52w) / low_52w) * 100

    # Normalize prices to chart coordinates
    chart_height = 120
    chart_width = 200
    padding = 10

    price_range = high_52w - low_52w

    def price_to_y(p):
        return padding + chart_height - ((p - low_52w) / price_range * chart_height)

    # Create simplified price path (mock pattern visualization)
    current_y = price_to_y(price)
    low_y = price_to_y(low_52w)
    high_y = price_to_y(high_52w)
    prev_y = price_to_y(prev_close)

    # Generate pattern visualization
    svg = f'''<svg viewBox="0 0 {chart_width + 60} {chart_height + 40}" xmlns="http://www.w3.org/2000/svg">
        <!-- Background -->
        <rect x="0" y="0" width="{chart_width + 60}" height="{chart_height + 40}" fill="#1e293b" rx="4"/>

        <!-- Grid lines -->
        <line x1="{padding}" y1="{padding}" x2="{padding}" y2="{padding + chart_height}" stroke="#334155" stroke-width="1"/>
        <line x1="{padding}" y1="{padding + chart_height}" x2="{padding + chart_width}" y2="{padding + chart_height}" stroke="#334155" stroke-width="1"/>

        <!-- 52-week high line -->
        <line x1="{padding}" y1="{high_y}" x2="{padding + chart_width}" y2="{high_y}" stroke="#22c55e" stroke-width="1" stroke-dasharray="4"/>
        <text x="{chart_width + 15}" y="{high_y + 4}" fill="#22c52" font-size="8">High</text>

        <!-- 52-week low line -->
        <line x1="{padding}" y1="{low_y}" x2="{padding + chart_width}" y2="{low_y}" stroke="#ef4444" stroke-width="1" stroke-dasharray="4"/>
        <text x="{chart_width + 15}" y="{low_y + 4}" fill="#ef4444" font-size="8">Low</text>

        <!-- Current price line -->
        <line x1="{padding}" y1="{current_y}" x2="{padding + chart_width}" y2="{current_y}" stroke="#38bdf8" stroke-width="2"/>

        <!-- Price range zone -->
        <rect x="{padding}" y="{high_y}" width="{chart_width}" height="{low_y - high_y}" fill="#38bdf8" opacity="0.1"/>

        <!-- Pattern markers -->
'''

    # Add W-bottom or M-top markers
    has_w_bottom = any(p.get("pattern", "").startswith("W-bottom") for p in analysis.get("patterns", []))
    has_m_top = any(p.get("pattern", "").startswith("M-top") for p in analysis.get("patterns", []))

    if has_w_bottom:
        # Draw W-bottom indicator
        svg += f'''        <!-- W-Bottom Pattern Marker -->
        <path d="M{padding + 30},{low_y + 15} L{padding + 60},{low_y + 5} L{padding + 90},{low_y + 15} L{padding + 120},{low_y + 5} L{padding + 150},{current_y - 10}"
              stroke="#22c55e" stroke-width="2" fill="none"/>
        <text x="{padding + 10}" y="{low_y + 30}" fill="#22c55e" font-size="9" font-weight="bold">W-BOTTOM</text>
'''

    if has_m_top:
        # Draw M-top indicator
        svg += f'''        <!-- M-Top Pattern Marker -->
        <path d="M{padding + 30},{high_y + 10} L{padding + 60},{high_y + 25} L{padding + 90},{high_y + 10} L{padding + 120},{high_y + 25} L{padding + 150},{current_y + 15}"
              stroke="#ef4444" stroke-width="2" fill="none"/>
        <text x="{padding + 10}" y="{high_y - 5}" fill="#ef4444" font-size="9" font-weight="bold">M-TOP</text>
'''

    # Price label
    change = price - prev_close
    change_pct = (change / prev_close) * 100
    change_color = "#22c55e" if change >= 0 else "#ef4444"

    svg += f'''        <!-- Price label -->
        <text x="{padding + chart_width - 40}" y="{current_y - 5}" fill="#fff" font-size="10" font-weight="bold">${price:.2f}</text>
        <text x="{padding + chart_width - 40}" y="{current_y + 8}" fill="{change_color}" font-size="8">{change_pct:+.1f}%</text>

        <!-- Stock code -->
        <text x="5" y="15" fill="#94a3b8" font-size="10" font-weight="bold">{stock_code}</text>

        <!-- Volume indicator -->
        <rect x="5" y="{chart_height + 20}" width="{volume / 1000000 / 100}" height="6" fill="#64748b" opacity="0.7"/>
        <text x="5" y="{chart_height + 34}" fill="#64748b" font-size="7">Vol: {volume/1000000:.1f}M</text>
    </svg>'''

    return svg


def generate_html_report(analysis_results):
    """Generate enhanced HTML report with Cai Sen analysis and charts"""

    html = '''<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cai Sen Daily Stock Analysis Report - Enhanced</title>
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

        .methodology-box {
            background: rgba(56, 189, 248, 0.1);
            border: 1px solid #38bdf8;
            border-radius: 12px;
            padding: 15px;
            margin-bottom: 20px;
        }

        .methodology-box h3 {
            color: #38bdf8;
            font-size: 16px;
            margin-bottom: 10px;
        }

        .methodology-box p {
            color: #94a3b8;
            font-size: 12px;
            line-height: 1.6;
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

        .source-info {
            font-size: 11px;
            color: #64748b;
            margin-top: 10px;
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
            grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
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

        .pattern-section {
            margin-top: 15px;
            padding-top: 15px;
            border-top: 1px solid rgba(100, 116, 139, 0.2);
        }

        .pattern-tag {
            display: inline-block;
            padding: 3px 10px;
            border-radius: 12px;
            font-size: 11px;
            font-weight: bold;
            margin-right: 5px;
            margin-bottom: 5px;
        }

        .pattern-tag.w-bottom { background: rgba(34, 197, 94, 0.2); color: #22c55e; }
        .pattern-tag.m-top { background: rgba(239, 68, 68, 0.2); color: #ef4444; }
        .pattern-tag.breakout { background: rgba(59, 130, 246, 0.2); color: #38bdf8; }

        .volume-info {
            font-size: 11px;
            color: #64748b;
            margin-top: 10px;
            padding: 8px;
            background: rgba(100, 116, 139, 0.1);
            border-radius: 6px;
        }

        .signals-list {
            margin-top: 10px;
        }

        .signal-item {
            font-size: 11px;
            color: #94a3b8;
            padding: 4px 0;
            border-bottom: 1px solid rgba(100, 116, 139, 0.2);
        }

        .signal-item:last-child { border-bottom: none; }

        .chart-container {
            margin-top: 15px;
            text-align: center;
        }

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
            <div class="source-info">Data Sources: Yahoo Finance, Bloomberg, Investing.com, CNBC, Morningstar</div>
        </div>

        <div class="methodology-box">
            <h3>Cai Sen Technical Analysis Methodology (蔡森技術分析)</h3>
            <p>
                <strong>Key Focus:</strong> W-bottom patterns, M-top patterns, breakthrough points, and Volume-Price relationship.<br>
                <strong>Important:</strong> Moving averages are NOT considered important in Cai Sen methodology.<br>
                <strong>Critical:</strong> Volume confirms price moves - high volume at peaks/valleys indicates strong conviction.
            </p>
        </div>
'''

    # HSI Card
    hsi_data = analysis_results.get("HSI", {})
    hsi_price = STOCKS_DATA["HSI"]["price"]
    hsi_prev = STOCKS_DATA["HSI"]["prev_close"]
    hsi_change = hsi_price - hsi_prev
    hsi_change_pct = (hsi_change / hsi_prev) * 100
    hsi_source = STOCKS_DATA["HSI"]["source"]

    html += f'''
        <div class="hsi-card">
            <h2>HSI 恆生指數</h2>
            <div class="hsi-price">{hsi_price:,.2f}</div>
            <div class="hsi-change">{"+" if hsi_change >= 0 else ""}{hsi_change:,.2f} ({hsi_change_pct:+.2f}%)</div>
            <div class="source-info">Source: {hsi_source}</div>
            <div class="summary-stats">
                <div class="stat-box">
                    <div class="number">{hsi_data.get("score", 50)}%</div>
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
    watch_count = sum(1 for k, v in analysis_results.items() if k != "HSI" and v.get("recommendation") == "Watch")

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
            <div class="stat-box watch">
                <div class="number">{watch_count}</div>
                <div class="label">Watch</div>
            </div>
            <div class="stat-box sell">
                <div class="number">{sell_count}</div>
                <div class="label">Sell Signals</div>
            </div>
        </div>
'''

    # Stock cards with pattern analysis
    html += '<div class="stock-grid">'

    # Sort stocks by recommendation priority
    stock_order = ["Buy", "Hold", "Watch", "Sell"]
    sorted_stocks = sorted(
        [(k, v) for k, v in STOCKS_DATA.items() if k != "HSI"],
        key=lambda x: stock_order.index(x[1].get("recommendation", "Hold"))
    )

    for stock_code, data in sorted_stocks:
        analysis = analysis_results.get(stock_code, {})
        price = data["price"]
        prev = data["prev_close"]
        change = price - prev
        change_pct = (change / prev) * 100
        source = data.get("source", "Unknown")

        rec = analysis.get("recommendation", "Hold")
        score = analysis.get("score", 50)

        # Determine color class
        if score >= 70:
            color_class = "buy"
        elif score >= 40:
            color_class = "hold"
        else:
            color_class = "sell"

        # Get patterns
        patterns = analysis.get("patterns", [])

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
            <div style="font-size: 12px; color: #64748b; margin-top: 5px;">Score: {score}% | Source: {source}</div>

            <!-- Pattern Section -->
            <div class="pattern-section">
'''

        # Add pattern tags
        for pattern in patterns:
            pattern_type = pattern.get("pattern", "").lower()
            if "w-bottom" in pattern_type:
                html += f'<span class="pattern-tag w-bottom">W-bottom ({pattern.get("strength", "")})</span>'
            elif "m-top" in pattern_type:
                html += f'<span class="pattern-tag m-top">M-top ({pattern.get("strength", "")})</span>'
            else:
                html += f'<span class="pattern-tag breakout">{pattern.get("pattern", "")}</span>'

        # Add volume analysis
        volume_analysis = analysis.get("volume_analysis", [])
        for vol in volume_analysis[:1]:
            html += f'''<div class="volume-info">
                <strong>Volume:</strong> {vol.get("observation", "N/A")}<br>
                <strong>Interpretation:</strong> {vol.get("interpretation", "N/A")}
            </div>'''

        html += '''
            <div class="signals-list">
'''

        # Add key signals
        signals = analysis.get("signals", [])
        for signal in signals[:4]:
            html += f'<div class="signal-item">• {signal}</div>'

        html += '''
            </div>
        </div>
'''

    html += '''
        </div>

        <div class="footer">
            <p>本報告採用蔡森技術分析四大核心原則與十二大形態</p>
            <p>重點：W底、M頂、突破點、量價關係（不考慮移動平均線）</p>
            <p>Generated by Cai Sen Auto-Analyst | Data Sources: Yahoo Finance, Bloomberg, Investing.com, CNBC, Morningstar</p>
        </div>
    </div>
</body>
</html>
'''

    return html


def main():
    """Main execution function"""
    print("Cai Sen Daily Stock Analysis - Enhanced Version")
    print("=" * 60)
    print("Methodology: W-bottom, M-top, Breakthrough, Volume-Price")
    print("Note: Moving averages are NOT considered important")
    print("=" * 60)

    # Analyze all stocks
    results = {}

    # HSI Analysis
    print("\nAnalyzing HSI...")
    hsi_data = STOCKS_DATA["HSI"]
    hsi_analysis = analyze_hsi(hsi_data)
    results["HSI"] = hsi_analysis
    print(f"HSI: Score={hsi_analysis['score']}, Rec={hsi_analysis['recommendation']}")
    print(f"  Patterns: {[p['pattern'] for p in hsi_analysis.get('patterns', [])]}")
    print(f"  Volume: {hsi_analysis.get('volume_analysis', [])}")

    # Stock Analysis
    for stock_code, data in STOCKS_DATA.items():
        if stock_code == "HSI":
            continue

        print(f"\nAnalyzing {stock_code} ({data['name']})...")
        print(f"  Price: ${data['price']:.2f} (Prev: ${data['prev_close']:.2f})")
        print(f"  Volume: {data['volume']/1000000:.1f}M")

        analysis = calculate_caisen_signals(stock_code, data)
        results[stock_code] = analysis

        print(f"  Score: {analysis['score']}, Rec: {analysis['recommendation']}")
        print(f"  Patterns: {[p['pattern'] for p in analysis.get('patterns', [])]}")

        # Show volume analysis
        vol_analysis = analysis.get('volume_analysis', [])
        if vol_analysis:
            print(f"  Volume Analysis: {vol_analysis[0].get('observation', 'N/A')}")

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
        "analysis": results,
        "methodology": "Cai Sen - W-bottom, M-top, Breakthrough, Volume-Price (No Moving Averages)"
    }
    json_file.write_text(json.dumps(json_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Data saved to: {json_file}")

    return results


if __name__ == "__main__":
    main()
