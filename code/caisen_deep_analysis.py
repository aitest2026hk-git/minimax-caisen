#!/usr/bin/env python3
"""
Cai Sen Deep Technical Analysis Script - 24 Months Historical Data
Enhanced analysis with advanced pattern recognition and trend detection
"""

import json
import os
from datetime import datetime
from pathlib import Path

# Historical data from Yahoo Finance (24 months)
HISTORICAL_DATA = {
    "03690": {
        "name": "Meituan",
        "symbol": "3690.HK",
        "current": 80.70,  # Yahoo Finance real-time price (2026-03-19)
        "prev_close": 80.30,
        "high_52w": 175.90,
        "low_52w": 73.60,
        "data": [
            {"date": "2024-04-01", "open": 99.80, "high": 117.50, "low": 92.40, "close": 109.50, "volume": 747823547},
            {"date": "2024-05-01", "open": 111.50, "high": 129.20, "low": 104.20, "close": 105.10, "volume": 764432463},
            {"date": "2024-06-01", "open": 107.40, "high": 122.40, "low": 106.40, "close": 111.10, "volume": 669235214},
            {"date": "2024-07-01", "open": 111.40, "high": 122.30, "low": 105.10, "close": 109.30, "volume": 620188357},
            {"date": "2024-08-01", "open": 108.10, "high": 121.90, "low": 100.10, "close": 118.20, "volume": 660567544},
            {"date": "2024-09-01", "open": 118.50, "high": 178.00, "low": 115.80, "close": 172.00, "volume": 891182485},
            {"date": "2024-10-01", "open": 178.00, "high": 217.00, "low": 167.10, "close": 182.50, "volume": 1144209340},
            {"date": "2024-11-01", "open": 186.40, "high": 205.40, "low": 158.20, "close": 168.70, "volume": 684138372},
            {"date": "2024-12-01", "open": 160.00, "high": 182.90, "low": 151.40, "close": 152.50, "volume": 702206246},
            {"date": "2025-01-01", "open": 151.70, "high": 160.40, "low": 133.50, "close": 148.60, "volume": 631398956},
            {"date": "2025-02-01", "open": 148.20, "high": 179.30, "low": 140.00, "close": 162.00, "volume": 1354538123},
            {"date": "2025-03-01", "open": 162.80, "high": 189.60, "low": 154.10, "close": 155.80, "volume": 900529732},
            {"date": "2025-04-01", "open": 157.70, "high": 160.80, "low": 125.00, "close": 130.30, "volume": 1096556501},
            {"date": "2025-05-01", "open": 129.60, "high": 145.90, "low": 122.30, "close": 138.00, "volume": 1113732788},
            {"date": "2025-06-01", "open": 136.30, "high": 149.80, "low": 125.30, "close": 125.30, "volume": 1028369535},
            {"date": "2025-07-01", "open": 127.20, "high": 136.10, "low": 115.80, "close": 121.60, "volume": 1296860200},
            {"date": "2025-08-01", "open": 121.10, "high": 127.00, "low": 100.20, "close": 102.70, "volume": 1304023897},
            {"date": "2025-09-01", "open": 101.50, "high": 109.70, "low": 95.35, "close": 104.50, "volume": 1915864169},
            {"date": "2025-10-01", "open": 104.20, "high": 107.80, "low": 94.05, "close": 102.00, "volume": 1051631298},
            {"date": "2025-11-01", "open": 102.90, "high": 105.20, "low": 95.15, "close": 102.50, "volume": 813101799},
            {"date": "2025-12-01", "open": 100.10, "high": 106.70, "low": 95.40, "close": 102.80, "volume": 870740979},
            {"date": "2026-01-01", "open": 103.30, "high": 108.00, "low": 96.10, "close": 97.20, "volume": 965837447},
            {"date": "2026-02-01", "open": 96.50, "high": 96.95, "low": 80.10, "close": 81.15, "volume": 864802759},
            {"date": "2026-03-01", "open": 79.60, "high": 82.20, "low": 73.60, "close": 80.30, "volume": 637518039}
        ]
    },
    "00916": {
        "name": "Longyuan Power",
        "symbol": "0916.HK",
        "current": 7.94,  # Yahoo Finance real-time price (2026-03-19)
        "prev_close": 8.03,
        "high_52w": 8.66,
        "low_52w": 5.65,
        "data": [
            {"date": "2024-04-01", "open": 5.49, "high": 6.03, "low": 5.31, "close": 5.51, "volume": 606545921},
            {"date": "2024-05-01", "open": 5.51, "high": 7.66, "low": 5.41, "close": 7.13, "volume": 1268372673},
            {"date": "2024-06-01", "open": 7.19, "high": 8.25, "low": 6.72, "close": 7.02, "volume": 1173312755},
            {"date": "2024-07-01", "open": 7.33, "high": 7.83, "low": 6.88, "close": 7.02, "volume": 900860798},
            {"date": "2024-08-01", "open": 7.05, "high": 7.30, "low": 5.92, "close": 6.10, "volume": 727334946},
            {"date": "2024-09-01", "open": 6.15, "high": 7.18, "low": 5.12, "close": 7.05, "volume": 888569417},
            {"date": "2024-10-01", "open": 7.09, "high": 8.30, "low": 6.23, "close": 6.91, "volume": 1075542398},
            {"date": "2024-11-01", "open": 7.00, "high": 7.20, "low": 6.12, "close": 6.41, "volume": 557661609},
            {"date": "2024-12-01", "open": 6.41, "high": 7.04, "low": 6.35, "close": 6.44, "volume": 393973953},
            {"date": "2025-01-01", "open": 6.45, "high": 6.46, "low": 5.51, "close": 5.73, "volume": 453591536},
            {"date": "2025-02-01", "open": 5.67, "high": 6.49, "low": 5.50, "close": 5.98, "volume": 703435675},
            {"date": "2025-03-01", "open": 5.99, "high": 6.39, "low": 5.93, "close": 6.23, "volume": 497737517},
            {"date": "2025-04-01", "open": 6.25, "high": 6.59, "low": 5.65, "close": 6.14, "volume": 703856385},
            {"date": "2025-05-01", "open": 6.12, "high": 6.83, "low": 5.98, "close": 6.51, "volume": 467669089},
            {"date": "2025-06-01", "open": 6.48, "high": 7.16, "low": 6.24, "close": 7.07, "volume": 549681838},
            {"date": "2025-07-01", "open": 7.13, "high": 7.50, "low": 6.83, "close": 7.09, "volume": 575674712},
            {"date": "2025-08-01", "open": 7.10, "high": 7.24, "low": 6.63, "close": 6.72, "volume": 553675494},
            {"date": "2025-09-01", "open": 6.66, "high": 8.43, "low": 6.66, "close": 8.31, "volume": 784218929},
            {"date": "2025-10-01", "open": 8.20, "high": 8.66, "low": 7.17, "close": 7.20, "volume": 659127794},
            {"date": "2025-11-01", "open": 7.21, "high": 7.58, "low": 6.81, "close": 6.88, "volume": 304079322},
            {"date": "2025-12-01", "open": 6.91, "high": 7.01, "low": 6.55, "close": 6.65, "volume": 267758270},
            {"date": "2026-01-01", "open": 6.64, "high": 7.26, "low": 6.62, "close": 7.10, "volume": 341214013},
            {"date": "2026-02-01", "open": 7.10, "high": 7.60, "low": 6.78, "close": 7.57, "volume": 257597110},
            {"date": "2026-03-01", "open": 7.52, "high": 8.57, "low": 7.48, "close": 8.03, "volume": 559810695}
        ]
    },
    "00728": {
        "name": "China Telecom",
        "symbol": "0728.HK",
        "current": 5.14,  # Yahoo Finance real-time price (2026-03-19)
        "prev_close": 5.13,
        "high_52w": 6.49,
        "low_52w": 4.86,
        "data": [
            {"date": "2024-04-01", "open": 4.21, "high": 4.56, "low": 4.09, "close": 4.32, "volume": 1338544236},
            {"date": "2024-05-01", "open": 4.30, "high": 4.55, "low": 4.16, "close": 4.48, "volume": 1420957598},
            {"date": "2024-06-01", "open": 4.48, "high": 4.83, "low": 4.19, "close": 4.63, "volume": 1221898432},
            {"date": "2024-07-01", "open": 4.67, "high": 5.00, "low": 4.42, "close": 4.59, "volume": 1398937109},
            {"date": "2024-08-01", "open": 4.58, "high": 4.83, "low": 4.08, "close": 4.75, "volume": 1210232481},
            {"date": "2024-09-01", "open": 4.74, "high": 4.77, "low": 4.18, "close": 4.46, "volume": 1580899973},
            {"date": "2024-10-01", "open": 4.47, "high": 4.93, "low": 4.42, "close": 4.44, "volume": 1749649543},
            {"date": "2024-11-01", "open": 4.44, "high": 4.53, "low": 4.23, "close": 4.52, "volume": 1083944642},
            {"date": "2024-12-01", "open": 4.51, "high": 4.92, "low": 4.49, "close": 4.86, "volume": 1039891082},
            {"date": "2025-01-01", "open": 4.86, "high": 4.95, "low": 4.62, "close": 4.87, "volume": 877367305},
            {"date": "2025-02-01", "open": 4.78, "high": 6.98, "low": 4.76, "close": 5.84, "volume": 4131991218},
            {"date": "2025-03-01", "open": 5.84, "high": 6.32, "low": 5.57, "close": 5.84, "volume": 1654865426},
            {"date": "2025-04-01", "open": 5.85, "high": 6.11, "low": 5.26, "close": 5.34, "volume": 1699482698},
            {"date": "2025-05-01", "open": 5.34, "high": 6.12, "low": 5.31, "close": 5.98, "volume": 1106988334},
            {"date": "2025-06-01", "open": 5.97, "high": 5.98, "low": 5.53, "close": 5.58, "volume": 809850022},
            {"date": "2025-07-01", "open": 5.58, "high": 6.12, "low": 5.48, "close": 6.05, "volume": 1108240177},
            {"date": "2025-08-01", "open": 6.05, "high": 6.49, "low": 5.76, "close": 5.80, "volume": 1348387159},
            {"date": "2025-09-01", "open": 5.85, "high": 5.88, "low": 5.27, "close": 5.31, "volume": 2145799261},
            {"date": "2025-10-01", "open": 5.34, "high": 5.78, "low": 5.22, "close": 5.47, "volume": 1518012405},
            {"date": "2025-11-01", "open": 5.48, "high": 6.03, "low": 5.45, "close": 5.94, "volume": 1299850751},
            {"date": "2025-12-01", "open": 5.91, "high": 6.08, "low": 5.35, "close": 5.40, "volume": 1109508762},
            {"date": "2026-01-01", "open": 5.44, "high": 5.54, "low": 5.06, "close": 5.38, "volume": 1553618109},
            {"date": "2026-02-01", "open": 5.04, "high": 5.12, "low": 4.86, "close": 4.98, "volume": 1218503888},
            {"date": "2026-03-01", "open": 4.96, "high": 5.17, "low": 4.90, "close": 5.13, "volume": 667152345}
        ]
    },
    "HSI": {
        "name": "Hang Seng Index",
        "symbol": "^HSI",
        "current": 25500.58,  # Yahoo Finance real-time price (2026-03-19)
        "prev_close": 26025.42,
        "high_52w": 28056.10,
        "low_52w": 19260.21,
        "data": [
            {"date": "2024-04-01", "open": 16811.74, "high": 18031.16, "low": 16044.45, "close": 17763.03, "volume": 60561400000},
            {"date": "2024-05-01", "open": 17760.68, "high": 19706.12, "low": 17740.62, "close": 18079.61, "volume": 74518400000},
            {"date": "2024-06-01", "open": 18283.56, "high": 18724.62, "low": 17583.19, "close": 17718.61, "volume": 54373600000},
            {"date": "2024-07-01", "open": 17669.42, "high": 18317.31, "low": 16924.58, "close": 17344.60, "volume": 56317900000},
            {"date": "2024-08-01", "open": 17327.85, "high": 18202.60, "low": 16441.44, "close": 17989.07, "volume": 53102500000},
            {"date": "2024-09-01", "open": 17862.59, "high": 21488.75, "low": 16964.28, "close": 21133.68, "volume": 68517700000},
            {"date": "2024-10-01", "open": 21289.60, "high": 23241.74, "low": 19977.35, "close": 20317.33, "volume": 99214600000},
            {"date": "2024-11-01", "open": 20427.88, "high": 21355.44, "low": 19054.40, "close": 19423.61, "volume": 65227400000},
            {"date": "2024-12-01", "open": 19442.31, "high": 21070.05, "low": 19386.82, "close": 20059.95, "volume": 56349200000},
            {"date": "2025-01-01", "open": 19932.80, "high": 20337.46, "low": 18671.49, "close": 20225.11, "volume": 52385800000},
            {"date": "2025-02-01", "open": 20048.87, "high": 24076.53, "low": 19764.67, "close": 22941.32, "volume": 93960700000},
            {"date": "2025-03-01", "open": 23135.12, "high": 24874.39, "low": 22547.53, "close": 23119.58, "volume": 83152100000},
            {"date": "2025-04-01", "open": 23217.11, "high": 23456.58, "low": 19260.21, "close": 22119.41, "volume": 90823300000},
            {"date": "2025-05-01", "open": 22192.51, "high": 23917.00, "low": 22058.30, "close": 23289.77, "volume": 66936800000},
            {"date": "2025-06-01", "open": 23043.10, "high": 24533.39, "low": 22668.35, "close": 24072.28, "volume": 79223700000},
            {"date": "2025-07-01", "open": 24304.31, "high": 25735.89, "low": 23690.94, "close": 24773.33, "volume": 78671500000},
            {"date": "2025-08-01", "open": 24744.34, "high": 25918.86, "low": 24372.51, "close": 25077.62, "volume": 68970400000},
            {"date": "2025-09-01", "open": 25508.21, "high": 27058.03, "low": 25013.26, "close": 26855.56, "volume": 78389200000},
            {"date": "2025-10-01", "open": 26918.30, "high": 27381.84, "low": 25145.34, "close": 25906.65, "volume": 63430900000},
            {"date": "2025-11-01", "open": 25999.17, "high": 27188.81, "low": 25178.63, "close": 25858.89, "volume": 58909800000},
            {"date": "2025-12-01", "open": 25945.87, "high": 26264.13, "low": 25086.54, "close": 25630.54, "volume": 53898600000},
            {"date": "2026-01-01", "open": 25717.42, "high": 28056.10, "low": 25717.42, "close": 27387.11, "volume": 72363700000},
            {"date": "2026-02-01", "open": 27097.34, "high": 27397.65, "low": 26295.03, "close": 26630.54, "volume": 45896900000},
            {"date": "2026-03-01", "open": 26305.58, "high": 26403.85, "low": 24906.00, "close": 26025.42, "volume": 47408700000}
        ]
    }
}


def calculate_sma(data, period):
    """Calculate Simple Moving Average"""
    if len(data) < period:
        return None
    return sum(data[-period:]) / period


def calculate_volatility(data):
    """Calculate price volatility (standard deviation of returns)"""
    if len(data) < 2:
        return 0
    returns = []
    for i in range(1, len(data)):
        ret = (data[i] - data[i-1]) / data[i-1]
        returns.append(ret)
    mean = sum(returns) / len(returns)
    variance = sum((r - mean) ** 2 for r in returns) / len(returns)
    return (variance ** 0.5) * 100


def detect_trend(data, months=6):
    """Detect overall trend from monthly data"""
    if len(data) < months:
        months = len(data)

    recent = [d["close"] for d in data[-months:]]
    first = recent[0]
    last = recent[-1]

    # Calculate trend direction
    change = (last - first) / first * 100

    if change > 10:
        return "Strong Uptrend", change
    elif change > 3:
        return "Uptrend", change
    elif change > -3:
        return "Sideways", change
    elif change > -10:
        return "Downtrend", change
    else:
        return "Strong Downtrend", change


def find_support_resistance(data):
    """Find key support and resistance levels"""
    highs = [d["high"] for d in data]
    lows = [d["low"] for d in data]

    # 24-month high and low
    max_high = max(highs)
    min_low = min(lows)

    # Find local highs and lows
    local_highs = []
    local_lows = []

    for i in range(1, len(data) - 1):
        if data[i]["high"] > data[i-1]["high"] and data[i]["high"] > data[i+1]["high"]:
            local_highs.append(data[i]["high"])
        if data[i]["low"] < data[i-1]["low"] and data[i]["low"] < data[i+1]["low"]:
            local_lows.append(data[i]["low"])

    # Average of local extremes
    avg_local_high = sum(local_highs) / len(local_highs) if local_highs else max_high
    avg_local_low = sum(local_lows) / len(local_lows) if local_lows else min_low

    return {
        "24m_high": max_high,
        "24m_low": min_low,
        "local_resistance": avg_local_high,
        "local_support": avg_local_low
    }


def detect_patterns(data):
    """Detect M-top and W-bottom patterns"""
    signals = []
    prices = [d["close"] for d in data]

    if len(prices) < 12:
        return signals

    # Check for M-top (double top around recent highs)
    recent_highs = prices[:6]
    earlier_highs = prices[6:12]

    recent_max = max(recent_highs)
    earlier_max = max(earlier_highs)

    if abs(recent_max - earlier_max) / earlier_max < 0.05:  # Within 5%
        signals.append("Potential M-Top (Double Top) Formation")

    # Check for W-bottom (double bottom around recent lows)
    recent_lows = prices[-6:]
    earlier_lows = prices[-12:-6]

    recent_min = min(recent_lows)
    earlier_min = min(earlier_lows)

    if abs(recent_min - earlier_min) / earlier_min < 0.05:  # Within 5%
        signals.append("Potential W-Bottom (Double Bottom) Formation")

    # Check for higher high and higher low (bullish structure)
    if len(prices) >= 6:
        if prices[-1] > prices[-6] and prices[-3] > prices[-6]:
            signals.append("Higher High Pattern - Bullish Structure")

    # Check for head and shoulders
    if len(prices) >= 9:
        mid_section = prices[3:6]
        if max(mid_section) > prices[2] and max(mid_section) > prices[6]:
            signals.append("Potential Head & Shoulders Pattern")

    return signals


def analyze_volume_trend(data):
    """Analyze volume trends"""
    if len(data) < 6:
        return "Neutral", 0

    recent_vol = sum(d["volume"] for d in data[-3:]) / 3
    earlier_vol = sum(d["volume"] for d in data[-6:-3]) / 3

    change = (recent_vol - earlier_vol) / earlier_vol * 100

    if change > 20:
        return "Volume Expanding", change
    elif change > 0:
        return "Volume Stable", change
    elif change > -20:
        return "Volume Contracting", change
    else:
        return "Volume Declining", change


def deep_caisen_analysis(stock_code, stock_info):
    """Deep Cai Sen technical analysis using 24-month data"""
    data = stock_info["data"]
    current = stock_info["current"]

    # Get 52W high/low from real-time data
    high_52w = stock_info.get("high_52w", max(d["high"] for d in data))
    low_52w = stock_info.get("low_52w", min(d["low"] for d in data))

    # Calculate basic metrics
    closes = [d["close"] for d in data]
    volumes = [d["volume"] for d in data]

    # Trend detection
    trend, trend_pct = detect_trend(data, 6)
    long_term_trend, lt_trend_pct = detect_trend(data, 12)

    # Moving averages
    ma_6 = calculate_sma(closes, 6)
    ma_12 = calculate_sma(closes, 12)

    # Support/Resistance from 52W data
    sr_levels = {
        "24m_high": high_52w,
        "24m_low": low_52w,
        "local_resistance": high_52w,
        "local_support": low_52w
    }

    # Pattern recognition
    patterns = detect_patterns(data)

    # Volume analysis
    vol_trend, vol_change = analyze_volume_trend(data)

    # Volatility
    volatility = calculate_volatility(closes)

    # Score calculation
    score = 50
    signals = []

    # === TREND ANALYSIS ===
    if trend == "Strong Uptrend" or trend == "Uptrend":
        score += 20
        signals.append(f"{trend}: {trend_pct:.1f}% in 6 months")
    elif trend == "Strong Downtrend":
        # Check if near support
        from_support = ((current - low_52w) / low_52w) * 100
        if from_support < 15:
            score += 15
            signals.append(f"Near 52W support ({from_support:.1f}%) - Potential bounce")
        else:
            score -= 15
            signals.append(f"{trend}: {trend_pct:.1f}% - Weak momentum")
    elif trend == "Downtrend":
        from_support = ((current - low_52w) / low_52w) * 100
        if from_support < 10:
            score += 10
            signals.append(f"Near 52W support level")

    # === MOVING AVERAGE ANALYSIS ===
    if ma_6 and ma_12:
        if current > ma_6 > ma_12:
            score += 15
            signals.append("Price above MA6 > MA12 - Strong bullish alignment")
        elif current > ma_6:
            score += 5
            signals.append("Price above MA6 - Short-term bullish")
        elif current < ma_6 < ma_12:
            score -= 15
            signals.append("Price below MA6 < MA12 - Bearish alignment")
        elif current < ma_6:
            score -= 5
            signals.append("Price below MA6 - Short-term bearish")

    # === SUPPORT/RESISTANCE ===
    distance_from_high = ((sr_levels["24m_high"] - current) / sr_levels["24m_high"]) * 100
    distance_from_low = ((current - sr_levels["24m_low"]) / sr_levels["24m_low"]) * 100

    if distance_from_high < 10:
        score -= 10
        signals.append(f"At {distance_from_high:.1f}% from 24M high - Resistance nearby")

    if distance_from_low < 10:
        score += 15
        signals.append(f"At {distance_from_low:.1f}% from 24M low - Strong support zone")
    elif distance_from_low < 20:
        score += 10
        signals.append(f"Near support zone ({distance_from_low:.1f}% from 24M low)")

    # === RISK/REWARD ===
    upside = distance_from_high
    downside = distance_from_low

    if upside > downside * 2:
        score += 20
        signals.append(f"Excellent R/R: Upside {upside:.1f}% vs Downside {downside:.1f}%")
    elif upside > downside * 1.5:
        score += 10
        signals.append(f"Favorable R/R: {upside:.1f}% upside vs {downside:.1f}% downside")
    elif downside > upside * 1.5:
        score -= 15
        signals.append(f"Poor R/R: More downside ({downside:.1f}%) than upside ({upside:.1f}%)")

    # === VOLUME ANALYSIS ===
    if "Expanding" in vol_trend:
        score += 10
        signals.append(f"{vol_trend}: {vol_change:.1f}% volume increase")
    elif "Declining" in vol_trend:
        score -= 5
        signals.append(f"{vol_trend}: Lack of conviction")

    # === PATTERN RECOGNITION ===
    for pattern in patterns:
        if "M-Top" in pattern:
            score -= 15
            signals.append(f"{pattern} - Bearish signal")
        elif "W-Bottom" in pattern:
            score += 15
            signals.append(f"{pattern} - Bullish signal")
        elif "Higher High" in pattern:
            score += 10
            signals.append(f"{pattern}")
        elif "Head & Shoulders" in pattern:
            score -= 10
            signals.append(f"{pattern} - Potential reversal")

    # === VOLATILITY ===
    if volatility > 30:
        signals.append(f"High volatility: {volatility:.1f}% - Treat with caution")
    elif volatility < 15:
        signals.append(f"Low volatility: {volatility:.1f}% - Stable")

    # === RECOMMENDATION ===
    if score >= 75:
        recommendation = "Strong Buy"
    elif score >= 60:
        recommendation = "Buy"
    elif score >= 45:
        recommendation = "Hold"
    elif score >= 30:
        recommendation = "Watch"
    else:
        recommendation = "Sell"

    return {
        "trend": trend,
        "long_term_trend": long_term_trend,
        "trend_pct": trend_pct,
        "long_term_trend_pct": lt_trend_pct,
        "ma_6": ma_6,
        "ma_12": ma_12,
        "support": sr_levels["24m_low"],
        "resistance": sr_levels["24m_high"],
        "local_support": sr_levels["local_support"],
        "local_resistance": sr_levels["local_resistance"],
        "volatility": volatility,
        "volume_trend": vol_trend,
        "patterns": patterns,
        "score": score,
        "recommendation": recommendation,
        "signals": signals[:6],  # Top 6 signals
        "distance_from_high": distance_from_high,
        "distance_from_low": distance_from_low
    }


def generate_html_report(analysis_results):
    """Generate comprehensive HTML report"""

    html = '''<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cai Sen Deep Technical Analysis - 24 Months</title>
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
            background: rgba(59, 130, 246, 0.1);
            border: 1px solid rgba(59, 130, 246, 0.3);
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 30px;
        }

        .methodology-box h3 {
            color: #38bdf8;
            margin-bottom: 10px;
        }

        .methodology-box p {
            color: #94a3b8;
            font-size: 14px;
            line-height: 1.6;
        }

        .stock-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 25px;
            margin-bottom: 30px;
        }

        .stock-card {
            background: #1e293b;
            border-radius: 16px;
            padding: 25px;
            border-left: 5px solid;
            transition: transform 0.3s, box-shadow 0.3s;
        }

        .stock-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0, 0, 0, 0.3);
        }

        .stock-card.strong-buy { border-left-color: #059669; }
        .stock-card.buy { border-left-color: #22c55e; }
        .stock-card.hold { border-left-color: #f59e0b; }
        .stock-card.watch { border-left-color: #64748b; }
        .stock-card.sell { border-left-color: #ef4444; }

        .stock-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }

        .stock-code {
            font-size: 22px;
            font-weight: bold;
            color: #fff;
        }

        .stock-name {
            font-size: 13px;
            color: #94a3b8;
        }

        .stock-price {
            text-align: right;
        }

        .stock-price .price {
            font-size: 28px;
            font-weight: bold;
            color: #fff;
        }

        .recommendation-badge {
            display: inline-block;
            padding: 6px 16px;
            border-radius: 20px;
            font-size: 14px;
            font-weight: bold;
            margin: 10px 0;
        }

        .recommendation-badge.strong-buy { background: rgba(5, 150, 105, 0.2); color: #059669; }
        .recommendation-badge.buy { background: rgba(34, 197, 94, 0.2); color: #22c55e; }
        .recommendation-badge.hold { background: rgba(245, 158, 11, 0.2); color: #f59e0b; }
        .recommendation-badge.watch { background: rgba(100, 116, 139, 0.2); color: #94a3b8; }
        .recommendation-badge.sell { background: rgba(239, 68, 68, 0.2); color: #ef4444; }

        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 10px;
            margin: 15px 0;
        }

        .metric-box {
            background: rgba(255,255,255,0.05);
            padding: 10px;
            border-radius: 8px;
            text-align: center;
        }

        .metric-box .value {
            font-size: 16px;
            font-weight: bold;
            color: #fff;
        }

        .metric-box .label {
            font-size: 11px;
            color: #64748b;
        }

        .trend-indicator {
            display: flex;
            align-items: center;
            gap: 8px;
            margin: 10px 0;
        }

        .trend-indicator .trend-name {
            font-size: 14px;
            color: #94a3b8;
        }

        .trend-indicator .trend-value {
            font-size: 14px;
            font-weight: bold;
        }

        .trend-indicator .trend-value.bullish { color: #22c55e; }
        .trend-indicator .trend-value.bearish { color: #ef4444; }
        .trend-indicator .trend-value.neutral { color: #f59e0b; }

        .signals-list {
            margin-top: 15px;
        }

        .signal-item {
            font-size: 12px;
            color: #94a3b8;
            padding: 6px 0;
            border-bottom: 1px solid rgba(100, 116, 139, 0.2);
            display: flex;
            align-items: flex-start;
            gap: 8px;
        }

        .signal-item:last-child { border-bottom: none; }
        .signal-item::before { content: "•"; color: #38bdf8; }

        .patterns-section {
            margin-top: 15px;
            padding-top: 15px;
            border-top: 1px solid rgba(100, 116, 139, 0.3);
        }

        .pattern-badge {
            display: inline-block;
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 11px;
            margin: 3px;
        }

        .pattern-badge.bullish { background: rgba(34, 197, 94, 0.2); color: #22c55e; }
        .pattern-badge.bearish { background: rgba(239, 68, 68, 0.2); color: #ef4444; }

        .score-bar {
            height: 10px;
            background: #0f172a;
            border-radius: 5px;
            margin: 15px 0 5px;
            overflow: hidden;
        }

        .score-fill {
            height: 100%;
            border-radius: 5px;
            transition: width 0.5s;
        }

        .score-fill.high { background: linear-gradient(90deg, #22c55e, #10b981); }
        .score-fill.medium { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
        .score-fill.low { background: linear-gradient(90deg, #ef4444, #dc2626); }

        .score-label {
            font-size: 12px;
            color: #64748b;
            text-align: right;
        }

        .footer {
            text-align: center;
            padding: 30px;
            color: #64748b;
            font-size: 12px;
        }

        @media (max-width: 768px) {
            .stock-grid { grid-template-columns: 1fr; }
            .header h1 { font-size: 24px; }
            .metrics-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Cai Sen Deep Technical Analysis</h1>
            <div class="subtitle">蔡森深度技術分析 | 24 Months Historical Data | Analysis Date: ''' + datetime.now().strftime("%Y-%m-%d") + '''</div>
        </div>

        <div class="methodology-box">
            <h3>Analysis Methodology (分析 methodology)</h3>
            <p>
                <strong>Cai Sen Technical Analysis</strong> combines 24-month historical data with key indicators:
                <br>• <strong>Trend Detection:</strong> 6-month and 12-month trend analysis
                <br>• <strong>Moving Averages:</strong> MA6 and MA12 crossover signals
                <br>• <strong>Support/Resistance:</strong> 24-month high/low with local levels
                <br>• <strong>Pattern Recognition:</strong> M-Top, W-Bottom, Head & Shoulders detection
                <br>• <strong>Volume Analysis:</strong> Volume expansion/contraction trends
                <br>• <strong>Risk/Reward:</strong> Distance from support vs resistance levels
            </p>
        </div>
'''

    # Generate stock cards
    for stock_code, analysis in analysis_results.items():
        stock_info = HISTORICAL_DATA[stock_code]
        current = stock_info["current"]

        rec = analysis["recommendation"].lower().replace(" ", "-")
        score_class = "high" if analysis["score"] >= 60 else ("medium" if analysis["score"] >= 40 else "low")

        # Determine trend color
        trend_class = "bullish" if analysis["trend_pct"] > 0 else "bearish" if analysis["trend_pct"] < -3 else "neutral"

        html += f'''
        <div class="stock-card {rec}">
            <div class="stock-header">
                <div>
                    <div class="stock-code">{stock_code}</div>
                    <div class="stock-name">{stock_info["name"]}</div>
                </div>
                <div class="stock-price">
                    <div class="price">${current:.2f}</div>
                </div>
            </div>

            <span class="recommendation-badge {rec}">{analysis["recommendation"]}</span>

            <div class="score-bar">
                <div class="score-fill {score_class}" style="width: {analysis["score"]}%"></div>
            </div>
            <div class="score-label">Score: {analysis["score"]}%</div>

            <div class="trend-indicator">
                <span class="trend-name">6M Trend:</span>
                <span class="trend-value {trend_class}">{analysis["trend"]} ({analysis["trend_pct"]:+.1f}%)</span>
            </div>

            <div class="metrics-grid">
                <div class="metric-box">
                    <div class="value">${analysis["support"]:.2f}</div>
                    <div class="label">24M Support</div>
                </div>
                <div class="metric-box">
                    <div class="value">${analysis["resistance"]:.2f}</div>
                    <div class="label">24M Resistance</div>
                </div>
                <div class="metric-box">
                    <div class="value">{analysis["distance_from_low"]:.1f}%</div>
                    <div class="label">From Support</div>
                </div>
                <div class="metric-box">
                    <div class="value">{analysis["distance_from_high"]:.1f}%</div>
                    <div class="label">From Resistance</div>
                </div>
            </div>
'''

        if analysis["ma_6"] and analysis["ma_12"]:
            ma_diff = ((current - analysis["ma_6"]) / analysis["ma_6"]) * 100
            html += f'''
            <div class="metrics-grid">
                <div class="metric-box">
                    <div class="value">${analysis["ma_6"]:.2f}</div>
                    <div class="label">MA6 ({ma_diff:+.1f}%)</div>
                </div>
                <div class="metric-box">
                    <div class="value">${analysis["ma_12"]:.2f}</div>
                    <div class="label">MA12</div>
                </div>
            </div>
'''

        html += f'''
            <div class="metrics-grid">
                <div class="metric-box">
                    <div class="value">{analysis["volatility"]:.1f}%</div>
                    <div class="label">Volatility</div>
                </div>
                <div class="metric-box">
                    <div class="value">{analysis["volume_trend"]}</div>
                    <div class="label">Volume Trend</div>
                </div>
            </div>
'''

        # Patterns
        if analysis["patterns"]:
            html += '<div class="patterns-section"><span style="font-size: 12px; color: #64748b;">Patterns: </span>'
            for pattern in analysis["patterns"]:
                p_class = "bullish" if "W-Bottom" in pattern or "Higher High" in pattern else "bearish"
                html += f'<span class="pattern-badge {p_class}">{pattern}</span>'
            html += '</div>'

        # Signals
        html += '<div class="signals-list">'
        for signal in analysis["signals"]:
            html += f'<div class="signal-item">{signal}</div>'
        html += '</div></div>'

    html += '''
        <div class="footer">
            <p>本報告採用蔡森技術分析四大核心原則與十二大形態</p>
            <p>Data Source: Yahoo Finance (24 months monthly data) | Generated: ''' + datetime.now().strftime("%Y-%m-%d %H:%M") + '''</p>
        </div>
    </div>
</body>
</html>
'''

    return html


def main():
    """Main execution"""
    print("Cai Sen Deep Technical Analysis - 24 Months")
    print("=" * 60)

    results = {}

    for stock_code, stock_info in HISTORICAL_DATA.items():
        print(f"\nAnalyzing {stock_code} ({stock_info['name']})...")
        analysis = deep_caisen_analysis(stock_code, stock_info)
        results[stock_code] = analysis

        print(f"  Score: {analysis['score']}% | Rec: {analysis['recommendation']}")
        print(f"  Trend: {analysis['trend']} ({analysis['trend_pct']:+.1f}%)")
        print(f"  Support: ${analysis['support']:.2f} | Resistance: ${analysis['resistance']:.2f}")
        print(f"  Patterns: {', '.join(analysis['patterns']) if analysis['patterns'] else 'None'}")

    # Generate HTML
    print("\nGenerating HTML report...")
    html_content = generate_html_report(results)

    # Save HTML
    output_dir = Path("/workspace/docs")
    output_file = output_dir / "deep_analysis_report.html"
    output_file.write_text(html_content, encoding="utf-8")
    print(f"Report saved to: {output_file}")

    # Save JSON
    json_file = output_dir / "deep_analysis_data.json"
    json_data = {
        "timestamp": datetime.now().isoformat(),
        "analysis": results
    }
    json_file.write_text(json.dumps(json_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Data saved to: {json_file}")

    return results


if __name__ == "__main__":
    main()
