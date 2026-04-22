#!/usr/bin/env python3
"""
Cai Sen Daily Stock Analysis Script - Enhanced v4.0
Analyzes HK stocks and HSI using Cai Sen technical analysis methodology
Incorporates 12 classic patterns + Neckline Battle + Gap-Up Traps + Volume Exhaustion
Latest techniques from Cai Sen's Episode 461: 爆天量破頸線 + 世紀陷阱 analysis
Updated with:
- False Breakout (假突破/世紀陷阱) detection
- Gap-up trap identification
- Volume exhaustion signals
- Distribution range detection
- Enhanced neckline battle with critical support levels
"""

import json
import os
from datetime import datetime
from pathlib import Path

# Stock data - Latest data from Bloomberg, CNBC, Yahoo Finance, HKEX (April 21, 2026)
STOCKS_DATA = {
    "HSI": {
        "name": "Hang Seng Index",
        "symbol": "^HSI",
        "price": 26487.48,
        "prev_close": 26160.33,
        "open": 26442.29,
        "high": 26529.49,
        "low": 26342.02,
        "high_52w": 28056.10,
        "low_52w": 21712.10,
        "volume": 2460000000,
        "data_source": "Yahoo Finance/WSJ",
        "date": "2026-04-21",
        "intra_high": 26529.49,
        "intra_low": 26342.02,
        "avg_volume_20d": 3322600000,
        "support": 25300,
        "resistance": 27300,
        "short_term_signal": "Positive",
        "medium_term_signal": "Hold",
        "long_term_signal": "Positive"
    },
    "00354": {
        "name": "Chinasoft International",
        "symbol": "00354.HK",
        "price": 3.57,
        "prev_close": 3.61,
        "open": 3.61,
        "high": 3.64,
        "low": 3.54,
        "high_52w": 6.99,
        "low_52w": 3.24,
        "volume": 28000000,
        "data_source": "CNBC/Morningstar",
        "date": "2026-04-14",
        "intra_high": 3.64,
        "intra_low": 3.54,
        "avg_volume_20d": 25000000
    },
    "03690": {
        "name": "Meituan",
        "symbol": "03690.HK",
        "price": 88.20,
        "prev_close": 86.50,
        "open": 87.50,
        "high": 89.50,
        "low": 86.80,
        "high_52w": 149.80,
        "low_52w": 73.60,
        "volume": 45000000,
        "data_source": "Morningstar/Bloomberg",
        "date": "2026-04-21",
        "intra_high": 89.50,
        "intra_low": 86.80,
        "avg_volume_20d": 42000000
    },
    "02318": {
        "name": "China Ping An",
        "symbol": "02318.HK",
        "price": 62.55,
        "prev_close": 62.65,
        "open": 62.65,
        "high": 63.30,
        "low": 62.20,
        "high_52w": 74.70,
        "low_52w": 39.60,
        "volume": 14500000,
        "data_source": "Bloomberg/Reuters",
        "date": "2026-04-15",
        "intra_high": 63.30,
        "intra_low": 62.20,
        "avg_volume_20d": 16000000
    },
    "00020": {
        "name": "SenseTime",
        "symbol": "00020.HK",
        "price": 2.02,
        "prev_close": 2.09,
        "open": 2.06,
        "high": 2.09,
        "low": 2.00,
        "high_52w": 2.94,
        "low_52w": 1.24,
        "volume": 262000000,
        "data_source": "Investing.com",
        "date": "2026-04-17",
        "intra_high": 2.09,
        "intra_low": 2.00,
        "avg_volume_20d": 320000000
    },
    "00916": {
        "name": "Longyuan Power",
        "symbol": "00916.HK",
        "price": 6.30,
        "prev_close": 6.30,
        "open": 6.30,
        "high": 6.40,
        "low": 6.25,
        "high_52w": 8.66,
        "low_52w": 5.65,
        "volume": 22000000,
        "data_source": "Investing.com",
        "date": "2026-04-15",
        "intra_high": 6.40,
        "intra_low": 6.25,
        "avg_volume_20d": 25000000
    },
    "01880": {
        "name": "China Duty Free",
        "symbol": "01880.HK",
        "price": 66.50,
        "prev_close": 65.70,
        "open": 66.40,
        "high": 67.25,
        "low": 65.80,
        "high_52w": 107.00,
        "low_52w": 43.15,
        "volume": 1130000,
        "data_source": "Barrons/Morningstar",
        "date": "2026-04-16",
        "intra_high": 67.25,
        "intra_low": 65.80,
        "avg_volume_20d": 1800000
    },
    "00728": {
        "name": "China Telecom",
        "symbol": "00728.HK",
        "price": 4.90,
        "prev_close": 4.99,
        "open": 5.00,
        "high": 5.00,
        "low": 4.88,
        "high_52w": 6.49,
        "low_52w": 4.86,
        "volume": 57800000,
        "data_source": "Moomoo/Morningstar",
        "date": "2026-04-15",
        "intra_high": 5.00,
        "intra_low": 4.88,
        "avg_volume_20d": 62000000
    },
    "00700": {
        "name": "Tencent",
        "symbol": "00700.HK",
        "price": 515.00,
        "prev_close": 510.50,
        "open": 512.00,
        "high": 518.00,
        "low": 510.00,
        "high_52w": 683.00,
        "low_52w": 440.20,
        "volume": 28000000,
        "data_source": "CNBC/WSJ",
        "date": "2026-04-21",
        "intra_high": 518.00,
        "intra_low": 510.00,
        "avg_volume_20d": 28000000
    },
    "00836": {
        "name": "China Resources Power",
        "symbol": "00836.HK",
        "price": 18.85,
        "prev_close": 18.88,
        "open": 18.88,
        "high": 19.00,
        "low": 18.70,
        "high_52w": 21.45,
        "low_52w": 16.90,
        "volume": 18500000,
        "data_source": "Investing.com/Morningstar",
        "date": "2026-04-15",
        "intra_high": 19.00,
        "intra_low": 18.70,
        "avg_volume_20d": 17000000
    },
    "00390": {
        "name": "China Railway",
        "symbol": "00390.HK",
        "price": 4.52,
        "prev_close": 4.58,
        "open": 4.55,
        "high": 4.60,
        "low": 4.48,
        "high_52w": 5.80,
        "low_52w": 4.20,
        "volume": 14000000,
        "data_source": "Yahoo Finance",
        "date": "2026-04-16",
        "intra_high": 4.60,
        "intra_low": 4.48,
        "avg_volume_20d": 15000000
    },
    # ======== HSI Major Blue Chips ========
    "00005": {
        "name": "HSBC Holdings",
        "symbol": "00005.HK",
        "price": 141.50,
        "prev_close": 142.30,
        "open": 141.50,
        "high": 142.40,
        "low": 140.70,
        "high_52w": 148.00,
        "low_52w": 125.80,
        "volume": 20000000,
        "data_source": "CNBC/Morningstar",
        "date": "2026-04-17",
        "intra_high": 142.40,
        "intra_low": 140.70,
        "avg_volume_20d": 22000000
    },
    "09988": {
        "name": "Alibaba Group",
        "symbol": "09988.HK",
        "price": 136.40,
        "prev_close": 135.80,
        "open": 135.00,
        "high": 137.20,
        "low": 134.60,
        "high_52w": 186.20,
        "low_52w": 72.00,
        "volume": 83000000,
        "data_source": "WSJ/Bloomberg",
        "date": "2026-04-17",
        "intra_high": 137.20,
        "intra_low": 134.60,
        "avg_volume_20d": 95000000
    },
    "01299": {
        "name": "AIA Group",
        "symbol": "01299.HK",
        "price": 87.30,
        "prev_close": 87.50,
        "open": 87.50,
        "high": 88.00,
        "low": 86.80,
        "high_52w": 95.00,
        "low_52w": 68.00,
        "volume": 12000000,
        "data_source": "StockInvest.us",
        "date": "2026-04-14",
        "intra_high": 88.00,
        "intra_low": 86.80,
        "avg_volume_20d": 15000000
    },
    "00939": {
        "name": "China Construction Bank",
        "symbol": "00939.HK",
        "price": 6.78,
        "prev_close": 6.85,
        "open": 6.82,
        "high": 6.88,
        "low": 6.75,
        "high_52w": 7.85,
        "low_52w": 5.20,
        "volume": 95000000,
        "data_source": "Yahoo Finance",
        "date": "2026-04-16",
        "intra_high": 6.88,
        "intra_low": 6.75,
        "avg_volume_20d": 110000000
    },
    "01810": {
        "name": "Xiaomi Corporation",
        "symbol": "01810.HK",
        "price": 32.50,
        "prev_close": 32.00,
        "open": 31.80,
        "high": 32.80,
        "low": 31.50,
        "high_52w": 58.00,
        "low_52w": 30.26,
        "volume": 95000000,
        "data_source": "CNBC/Morningstar",
        "date": "2026-04-21",
        "intra_high": 32.80,
        "intra_low": 31.50,
        "avg_volume_20d": 95000000
    },
    "01398": {
        "name": "Industrial and Commercial Bank of China",
        "symbol": "01398.HK",
        "price": 6.99,
        "prev_close": 7.05,
        "open": 7.00,
        "high": 7.08,
        "low": 6.95,
        "high_52w": 7.50,
        "low_52w": 5.20,
        "volume": 85000000,
        "data_source": "Yahoo Finance",
        "date": "2026-04-16",
        "intra_high": 7.08,
        "intra_low": 6.95,
        "avg_volume_20d": 100000000
    },
    "00388": {
        "name": "Hong Kong Exchanges and Clearing",
        "symbol": "00388.HK",
        "price": 385.00,
        "prev_close": 390.00,
        "open": 388.00,
        "high": 392.00,
        "low": 383.00,
        "high_52w": 480.00,
        "low_52w": 280.00,
        "volume": 8500000,
        "data_source": "HKEX",
        "date": "2026-04-16",
        "intra_high": 392.00,
        "intra_low": 383.00,
        "avg_volume_20d": 10000000
    },
    "00941": {
        "name": "China Mobile",
        "symbol": "00941.HK",
        "price": 81.45,
        "prev_close": 81.60,
        "open": 81.30,
        "high": 81.70,
        "low": 80.75,
        "high_52w": 90.60,
        "low_52w": 75.85,
        "volume": 15000000,
        "data_source": "Morningstar/HKEX",
        "date": "2026-04-17",
        "intra_high": 81.70,
        "intra_low": 80.75,
        "avg_volume_20d": 18000000
    },
    "00883": {
        "name": "CNOOC",
        "symbol": "00883.HK",
        "price": 18.50,
        "prev_close": 18.80,
        "open": 18.70,
        "high": 18.90,
        "low": 18.40,
        "high_52w": 22.00,
        "low_52w": 14.50,
        "volume": 25000000,
        "data_source": "Yahoo Finance",
        "date": "2026-04-16",
        "intra_high": 18.90,
        "intra_low": 18.40,
        "avg_volume_20d": 30000000
    },
    "01211": {
        "name": "BYD Company",
        "symbol": "01211.HK",
        "price": 111.40,
        "prev_close": 113.40,
        "open": 112.00,
        "high": 114.00,
        "low": 110.50,
        "high_52w": 180.00,
        "low_52w": 85.00,
        "volume": 15000000,
        "data_source": "CNBC/TradingEconomics",
        "date": "2026-04-17",
        "intra_high": 114.00,
        "intra_low": 110.50,
        "avg_volume_20d": 18000000
    },
    "00981": {
        "name": "SMIC",
        "symbol": "00981.HK",
        "price": 52.50,
        "prev_close": 54.00,
        "open": 53.50,
        "high": 54.50,
        "low": 52.00,
        "high_52w": 75.00,
        "low_52w": 42.00,
        "volume": 35000000,
        "data_source": "Yahoo Finance",
        "date": "2026-04-16",
        "intra_high": 54.50,
        "intra_low": 52.00,
        "avg_volume_20d": 40000000
    },
    "03988": {
        "name": "Bank of China",
        "symbol": "03988.HK",
        "price": 4.25,
        "prev_close": 4.30,
        "open": 4.28,
        "high": 4.32,
        "low": 4.22,
        "high_52w": 4.80,
        "low_52w": 3.50,
        "volume": 70000000,
        "data_source": "Yahoo Finance",
        "date": "2026-04-16",
        "intra_high": 4.32,
        "intra_low": 4.22,
        "avg_volume_20d": 85000000
    },
    "09999": {
        "name": "NetEase",
        "symbol": "09999.HK",
        "price": 165.00,
        "prev_close": 168.00,
        "open": 167.00,
        "high": 169.00,
        "low": 164.00,
        "high_52w": 210.00,
        "low_52w": 135.00,
        "volume": 12000000,
        "data_source": "HK Warrants",
        "date": "2026-04-16",
        "intra_high": 169.00,
        "intra_low": 164.00,
        "avg_volume_20d": 15000000
    },
    "02628": {
        "name": "China Life Insurance",
        "symbol": "02628.HK",
        "price": 14.50,
        "prev_close": 14.80,
        "open": 14.70,
        "high": 14.90,
        "low": 14.40,
        "high_52w": 18.00,
        "low_52w": 11.50,
        "volume": 35000000,
        "data_source": "Yahoo Finance",
        "date": "2026-04-16",
        "intra_high": 14.90,
        "intra_low": 14.40,
        "avg_volume_20d": 40000000
    },
    "02899": {
        "name": "Zijin Mining",
        "symbol": "02899.HK",
        "price": 37.98,
        "prev_close": 38.50,
        "open": 38.20,
        "high": 38.80,
        "low": 37.60,
        "high_52w": 46.98,
        "low_52w": 16.70,
        "volume": 28000000,
        "data_source": "CNBC/HKEX",
        "date": "2026-04-15",
        "intra_high": 38.80,
        "intra_low": 37.60,
        "avg_volume_20d": 35000000
    },
    "01024": {
        "name": "Kuaishou Technology",
        "symbol": "01024.HK",
        "price": 78.50,
        "prev_close": 80.00,
        "open": 79.50,
        "high": 81.00,
        "low": 78.00,
        "high_52w": 95.00,
        "low_52w": 52.00,
        "volume": 18000000,
        "data_source": "Yahoo Finance",
        "date": "2026-04-16",
        "intra_high": 81.00,
        "intra_low": 78.00,
        "avg_volume_20d": 22000000
    },
    "09618": {
        "name": "JD.com",
        "symbol": "09618.HK",
        "price": 124.50,
        "prev_close": 123.80,
        "open": 123.00,
        "high": 125.00,
        "low": 122.50,
        "high_52w": 180.00,
        "low_52w": 95.00,
        "volume": 18000000,
        "data_source": "Yahoo Finance/Investing",
        "date": "2026-04-17",
        "intra_high": 125.00,
        "intra_low": 122.50,
        "avg_volume_20d": 18000000
    },
    "00175": {
        "name": "Geely Auto",
        "symbol": "00175.HK",
        "price": 24.04,
        "prev_close": 24.50,
        "open": 24.30,
        "high": 24.88,
        "low": 23.64,
        "high_52w": 25.62,
        "low_52w": 18.00,
        "volume": 28000000,
        "data_source": "CNBC",
        "date": "2026-04-16",
        "intra_high": 24.88,
        "intra_low": 23.64,
        "avg_volume_20d": 35000000
    },
    "00386": {
        "name": "Sinopec",
        "symbol": "00386.HK",
        "price": 4.60,
        "prev_close": 4.55,
        "open": 4.58,
        "high": 4.65,
        "low": 4.55,
        "high_52w": 5.20,
        "low_52w": 4.00,
        "volume": 45000000,
        "data_source": "HK Warrants",
        "date": "2026-04-16",
        "intra_high": 4.65,
        "intra_low": 4.55,
        "avg_volume_20d": 50000000
    },
    "00857": {
        "name": "PetroChina",
        "symbol": "00857.HK",
        "price": 10.58,
        "prev_close": 10.91,
        "open": 10.80,
        "high": 10.95,
        "low": 10.50,
        "high_52w": 12.50,
        "low_52w": 8.50,
        "volume": 55000000,
        "data_source": "StockInvest.us",
        "date": "2026-04-15",
        "intra_high": 10.95,
        "intra_low": 10.50,
        "avg_volume_20d": 60000000
    },
    "00001": {
        "name": "CKH Holdings",
        "symbol": "00001.HK",
        "price": 63.90,
        "prev_close": 64.50,
        "open": 64.20,
        "high": 64.80,
        "low": 63.50,
        "high_52w": 75.00,
        "low_52w": 58.00,
        "volume": 8000000,
        "data_source": "Aastocks",
        "date": "2026-04-16",
        "intra_high": 64.80,
        "intra_low": 63.50,
        "avg_volume_20d": 10000000
    },
    "00016": {
        "name": "Sun Hung Kai Properties",
        "symbol": "00016.HK",
        "price": 138.60,
        "prev_close": 137.20,
        "open": 137.80,
        "high": 139.50,
        "low": 136.80,
        "high_52w": 155.00,
        "low_52w": 118.00,
        "volume": 4000000,
        "data_source": "TradingEconomics",
        "date": "2026-04-16",
        "intra_high": 139.50,
        "intra_low": 136.80,
        "avg_volume_20d": 5000000
    },
    "00688": {
        "name": "China Overseas Land & Investment",
        "symbol": "00688.HK",
        "price": 12.52,
        "prev_close": 12.34,
        "open": 12.40,
        "high": 12.70,
        "low": 12.30,
        "high_52w": 18.00,
        "low_52w": 10.50,
        "volume": 22000000,
        "data_source": "CNBC/Investing",
        "date": "2026-04-15",
        "intra_high": 12.70,
        "intra_low": 12.30,
        "avg_volume_20d": 28000000
    },
    "03968": {
        "name": "China Merchants Bank",
        "symbol": "03968.HK",
        "price": 50.80,
        "prev_close": 50.20,
        "open": 50.40,
        "high": 51.20,
        "low": 50.00,
        "high_52w": 56.75,
        "low_52w": 41.90,
        "volume": 15000000,
        "data_source": "StockInvest.us",
        "date": "2026-04-15",
        "intra_high": 51.20,
        "intra_low": 50.00,
        "avg_volume_20d": 18000000
    },
    "09961": {
        "name": "Trip.com Group",
        "symbol": "09961.HK",
        "price": 410.40,
        "prev_close": 397.60,
        "open": 400.00,
        "high": 422.00,
        "low": 410.00,
        "high_52w": 613.00,
        "low_52w": 376.00,
        "volume": 8000000,
        "data_source": "MarketWatch/StockInvest",
        "date": "2026-04-15",
        "intra_high": 422.00,
        "intra_low": 410.00,
        "avg_volume_20d": 10000000
    },
    "01088": {
        "name": "China Shenhua Energy",
        "symbol": "01088.HK",
        "price": 46.08,
        "prev_close": 45.60,
        "open": 45.80,
        "high": 46.50,
        "low": 45.50,
        "high_52w": 52.00,
        "low_52w": 38.00,
        "volume": 12000000,
        "data_source": "Yahoo Finance",
        "date": "2026-04-16",
        "intra_high": 46.50,
        "intra_low": 45.50,
        "avg_volume_20d": 15000000
    },
    "01093": {
        "name": "CSPC Pharma",
        "symbol": "01093.HK",
        "price": 9.44,
        "prev_close": 9.16,
        "open": 9.20,
        "high": 9.50,
        "low": 9.15,
        "high_52w": 12.00,
        "low_52w": 7.50,
        "volume": 22000000,
        "data_source": "StockInvest.us",
        "date": "2026-04-15",
        "intra_high": 9.50,
        "intra_low": 9.15,
        "avg_volume_20d": 28000000
    },
    "02269": {
        "name": "WuXi Biologics",
        "symbol": "02269.HK",
        "price": 37.18,
        "prev_close": 37.00,
        "open": 37.10,
        "high": 37.80,
        "low": 36.90,
        "high_52w": 48.00,
        "low_52w": 28.00,
        "volume": 12000000,
        "data_source": "Investing.com",
        "date": "2026-04-17",
        "intra_high": 37.80,
        "intra_low": 36.90,
        "avg_volume_20d": 15000000
    }
}


def detect_caisen_patterns(data):
    """
    Detect Cai Sen's 12 classic patterns
    Returns detected patterns with confidence scores
    """
    price = data["price"]
    prev_close = data["prev_close"]
    high_52w = data["high_52w"]
    low_52w = data["low_52w"]
    volume = data.get("volume", 0)
    avg_volume = data.get("avg_volume_20d", volume)
    intra_high = data.get("intra_high", data["high"])
    intra_low = data.get("intra_low", data["low"])

    change = price - prev_close
    change_pct = (change / prev_close) * 100

    from_high_pct = ((high_52w - price) / high_52w) * 100
    from_low_pct = ((price - low_52w) / low_52w) * 100

    volume_ratio = volume / avg_volume if avg_volume > 0 else 1

    patterns = []

    # ========================================
    # 1. W底 (W-Bottom) - Bullish Reversal
    # ========================================
    # Detection: Price near 52W low, then bouncing with volume
    if from_low_pct < 15 and change > 0 and volume_ratio > 0.8:
        confidence = min(100, int(50 + (15 - from_low_pct) * 3 + volume_ratio * 20))
        patterns.append({
            "name": "W底",
            "name_en": "W-Bottom",
            "type": "bullish",
            "confidence": confidence,
            "description": "W底形成 - 底部反轉信號",
            "action": "買い機会"
        })

    # ========================================
    # 2. 破底翻 (Breakout from Bottom) - Strong Bullish
    # ========================================
    # Detection: Price had been declining, now breaking above recent low
    # Key: Previous decline + current recovery + volume confirmation
    if from_low_pct > 5 and from_low_pct < 25 and change > 0 and intra_high > prev_close:
        confidence = min(100, int(60 + volume_ratio * 25 + change_pct * 3))
        patterns.append({
            "name": "破底翻",
            "name_en": "Breakout from Bottom",
            "type": "bullish",
            "confidence": confidence,
            "description": "破底翻成功 - 多頭止穩買進訊號",
            "action": "買い・追加買い"
        })

    # ========================================
    # 3. W底破底翻 (W-Bottom Breakout) - Very Strong Bullish
    # ========================================
    if from_low_pct < 12 and change > 0 and volume_ratio > 1.2 and from_high_pct > 20:
        confidence = min(100, int(80 + volume_ratio * 15))
        patterns.append({
            "name": "W底破底翻",
            "name_en": "W-Bottom Breakout",
            "type": "bullish",
            "confidence": confidence,
            "description": "W底突破頸線 - 強烈買進及加倉信號",
            "action": "買い増し"
        })

    # ========================================
    # 4. 下飘旗 (Rising Flag) - Bullish Continuation
    # ========================================
    # Detection: After uptrend, small consolidation with lower volume
    if change > 0 and from_low_pct > 30 and from_high_pct > 15:
        confidence = min(95, int(55 + change_pct * 2 + volume_ratio * 10))
        patterns.append({
            "name": "下飘旗",
            "name_en": "Rising Flag",
            "type": "bullish_continuation",
            "confidence": confidence,
            "description": "上升中繼型態 - 波段漲幅滿足",
            "action": "持有・利食い目標設定"
        })

    # ========================================
    # 5. 上飘旗 (Falling Flag) - Bearish Continuation
    # ========================================
    if change < 0 and from_low_pct < 40 and from_high_pct > 10:
        confidence = min(95, int(55 + abs(change_pct) * 2 + volume_ratio * 10))
        patterns.append({
            "name": "上飘旗",
            "name_en": "Falling Flag",
            "type": "bearish_continuation",
            "confidence": confidence,
            "description": "下降中繼型態 - 波段跌幅滿足",
            "action": "止损・空倉觀望"
        })

    # ========================================
    # 6. M头 (M-Top) - Bearish Reversal
    # ========================================
    # Detection: Price near 52W high, showing exhaustion
    if from_high_pct < 12 and change < 0:
        confidence = min(100, int(60 + (12 - from_high_pct) * 4 + abs(change_pct) * 3))
        patterns.append({
            "name": "M头",
            "name_en": "M-Top",
            "type": "bearish",
            "confidence": confidence,
            "description": "M頭型態 - 頭部反轉信號",
            "action": "卖出・观望"
        })

    # ========================================
    # 7. 假突破 (False Breakout) - Trap Pattern
    # ========================================
    # Detection: Had breakout attempt but failed
    if from_high_pct < 8 and change < -1 and intra_low < prev_close:
        confidence = min(100, int(70 + abs(change_pct) * 4))
        patterns.append({
            "name": "假突破",
            "name_en": "False Breakout",
            "type": "bearish_trap",
            "confidence": confidence,
            "description": "假突破陷阱 - 警惕誘多",
            "action": "不买・止损"
        })

    # ========================================
    # 8. 头肩顶 (Head and Shoulders Top) - Strong Bearish
    # ========================================
    # Simplified detection: Near high with high volume on down day
    if from_high_pct < 15 and change < -1.5 and volume_ratio > 1.3:
        confidence = min(100, int(65 + volume_ratio * 20 + abs(change_pct) * 3))
        patterns.append({
            "name": "头肩顶",
            "name_en": "Head & Shoulders Top",
            "type": "bearish",
            "confidence": confidence,
            "description": "頭肩頂型態 - 強烈空頭反轉",
            "action": "坚决卖出"
        })

    # ========================================
    # 9. 头肩顶假突破 (HS False Breakout)
    # ========================================
    if from_high_pct < 10 and change < -2 and volume_ratio > 1.5:
        confidence = min(100, int(75 + volume_ratio * 15))
        patterns.append({
            "name": "头肩顶假突破",
            "name_en": "HS False Breakout",
            "type": "bearish_trap",
            "confidence": confidence,
            "description": "頭肩頂假突破 - 誘多陷阱",
            "action": "避免买入"
        })

    # ========================================
    # 10. 头肩底 (Head and Shoulders Bottom) - Strong Bullish
    # ========================================
    if from_low_pct < 20 and change > 1.5 and volume_ratio > 1.3:
        confidence = min(100, int(65 + volume_ratio * 20 + change_pct * 3))
        patterns.append({
            "name": "头肩底",
            "name_en": "Head & Shoulders Bottom",
            "type": "bullish",
            "confidence": confidence,
            "description": "頭肩底型態 - 強烈多頭反轉",
            "action": "买入机会"
        })

    # ========================================
    # 11. 收敛三角形头部 (Triangle Top)
    # ========================================
    # Detection: Narrowing range near highs
    range_pct = ((intra_high - intra_low) / price) * 100
    if from_high_pct < 15 and from_low_pct > 25 and range_pct < 5:
        confidence = min(95, int(60 + (15 - from_high_pct) * 3))
        patterns.append({
            "name": "收敛三角形头部",
            "name_en": "Triangle Top",
            "type": "bearish",
            "confidence": confidence,
            "description": "收斂三角頭部 - 方向選擇",
            "action": "观望・做空"
        })

    # ========================================
    # 12. 收敛三角形底部 (Triangle Bottom)
    # ========================================
    if from_low_pct < 15 and from_high_pct > 20 and range_pct < 5:
        confidence = min(95, int(60 + (15 - from_low_pct) * 3))
        patterns.append({
            "name": "收敛三角形底部",
            "name_en": "Triangle Bottom",
            "type": "bullish",
            "confidence": confidence,
            "description": "收斂三角底部 - 突破在即",
            "action": "关注买入"
        })

    # Sort patterns by confidence
    patterns.sort(key=lambda x: x["confidence"], reverse=True)

    return patterns


def detect_neckline_battle(data):
    """
    頸線割喉戰 (Neckline Battle Analysis) - Cai Sen's Latest 2026 Technique

    Key concepts from Cai Sen's Episode 461:
    - 爆天量破頸線: Massive volume breaks neckline
    - 頸線割喉戰: Critical battle at neckline levels
    - 誰先刎頸: Who breaks first - bullish vs bearish at key levels
    - Critical support levels like "Trump Defense Line" concept

    Detection based on:
    - Price near key resistance/support zones
    - Volume surge indicating battle intensity
    - Price position relative to 52W high/low
    """
    price = data["price"]
    prev_close = data["prev_close"]
    high_52w = data["high_52w"]
    low_52w = data["low_52w"]
    volume = data.get("volume", 0)
    avg_volume = data.get("avg_volume_20d", volume)
    intra_high = data.get("intra_high", data["high"])
    intra_low = data.get("intra_low", data["low"])

    change = price - prev_close
    change_pct = (change / prev_close) * 100
    from_high_pct = ((high_52w - price) / high_52w) * 100
    from_low_pct = ((price - low_52w) / low_52w) * 100
    volume_ratio = volume / avg_volume if avg_volume > 0 else 1

    # Calculate key battle zones
    battle_zone = "neutral"
    battle_signal = ""
    battle_confidence = 0

    # Zone 1: Near 52W High (Critical Resistance) - 頸線突破多空分水嶺
    if from_high_pct < 8:
        # At critical resistance - high volume determines outcome
        if volume_ratio > 1.5 and change > 0:
            battle_zone = "bullish_breakout"
            battle_signal = "頸線突破成功 - 多頭勝利"
            battle_confidence = min(95, int(70 + volume_ratio * 15))
        elif volume_ratio > 1.5 and change < 0:
            battle_zone = "bearish_rejection"
            battle_signal = "頸線突破失敗 - 空頭勝利"
            battle_confidence = min(95, int(70 + volume_ratio * 15))
        elif from_high_pct < 5:
            battle_zone = "exhaustion"
            battle_signal = "極度超買 - 警惕頸線割喉戰"
            battle_confidence = 85

    # Zone 2: Near 52W Low (Critical Support) - 底部爭奪戰
    elif from_low_pct < 8:
        if volume_ratio > 1.5 and change > 0:
            battle_zone = "support_hold"
            battle_signal = "底部支撐守住 - 多頭反攻"
            battle_confidence = min(95, int(70 + volume_ratio * 15))
        elif volume_ratio > 1.5 and change < 0:
            battle_zone = "support_break"
            battle_signal = "底部支撐跌破 - 空頭勝"
            battle_confidence = min(95, int(70 + volume_ratio * 15))

    # Zone 3: Middle Zone - 上下皆有頸線
    elif from_high_pct < 20 and from_low_pct < 20:
        if volume_ratio > 1.3:
            if change > 0:
                battle_zone = "bullish_momentum"
                battle_signal = "中位突破往上 - 上攻意圖明顯"
                battle_confidence = 75
            else:
                battle_zone = "bearish_momentum"
                battle_signal = "中位回落往下 - 下殺意圖明顯"
                battle_confidence = 75

    # Zone 4: Recovery Zone - 破底翻區域
    elif from_low_pct > 10 and from_low_pct < 25:
        if volume_ratio > 1.2 and change > 0:
            battle_zone = "bottom_recovery"
            battle_signal = "脫離底部區 - 破底翻進行中"
            battle_confidence = 80

    return {
        "zone": battle_zone,
        "signal": battle_signal,
        "confidence": battle_confidence,
        "volume_ratio": round(volume_ratio, 2)
    }


def detect_gap_up_trap(data):
    """
    假突破/世紀陷阱 (False Breakout / Century Trap) Detection
    Cai Sen's Episode 461 Key Technique

    Gap-up trap occurs when:
    - Price gaps up significantly on high volume
    - Fails to sustain and closes lower (inside day)
    - Volume surge on failure = institutional distribution

    This is the "Century Trap" pattern that signals major tops
    """
    price = data["price"]
    prev_close = data["prev_close"]
    open_price = data.get("open", prev_close)
    intra_high = data.get("intra_high", data["high"])
    intra_low = data.get("intra_low", data["low"])
    volume = data.get("volume", 0)
    avg_volume = data.get("avg_volume_20d", volume)

    change = price - prev_close
    change_pct = (change / prev_close) * 100
    gap_up_pct = ((open_price - prev_close) / prev_close) * 100

    volume_ratio = volume / avg_volume if avg_volume > 0 else 1

    # Calculate intraday range
    range_pct = ((intra_high - intra_low) / price) * 100

    # Detect gap-up trap
    trap_detected = False
    trap_type = "none"
    trap_confidence = 0
    trap_signal = ""

    # Gap-up + high volume + closing lower = Trap
    if gap_up_pct > 1.5 and volume_ratio > 1.3 and price < open_price:
        trap_detected = True
        trap_type = "gap_up_trap"
        trap_confidence = min(95, int(60 + gap_up_pct * 5 + volume_ratio * 15))
        trap_signal = "【世紀陷阱】假突破 - 爆量補回"

    # High volume rejection at high (close near low of day)
    elif volume_ratio > 1.5 and change < -1.5 and intra_low < prev_close:
        trap_detected = True
        trap_type = "rejection_trap"
        trap_confidence = min(95, int(65 + volume_ratio * 18))
        trap_signal = "【頭部陷阱】爆量長黑 - 機構派發"

    # Narrow range + high volume at highs = Distribution range
    elif range_pct < 3 and volume_ratio > 1.4 and change < 0:
        trap_detected = True
        trap_type = "distribution_range"
        trap_confidence = min(90, int(55 + volume_ratio * 20))
        trap_signal = "【派發區間】狹幅整理爆量 - 機構出貨"

    return {
        "detected": trap_detected,
        "type": trap_type,
        "confidence": trap_confidence,
        "signal": trap_signal,
        "gap_up_pct": round(gap_up_pct, 2),
        "volume_ratio": round(volume_ratio, 2)
    }


def detect_volume_exhaustion(data):
    """
    成交量衰竭/機構派發 (Volume Exhaustion / Institutional Distribution)
    Cai Sen's Episode 461 Volume Analysis

    Key indicators:
    - Extreme volume at peaks = institutional distribution (bearish)
    - Rolling volume (滾量) masking true institutional activity
    - Liquidation spikes at century tops
    """
    price = data["price"]
    prev_close = data["prev_close"]
    high_52w = data["high_52w"]
    low_52w = data["low_52w"]
    volume = data.get("volume", 0)
    avg_volume = data.get("avg_volume_20d", volume)

    change = price - prev_close
    change_pct = (change / prev_close) * 100
    from_high_pct = ((high_52w - price) / high_52w) * 100
    from_low_pct = ((price - low_52w) / low_52w) * 100

    volume_ratio = volume / avg_volume if avg_volume > 0 else 1

    exhaustion = "normal"
    exhaustion_signal = ""
    exhaustion_confidence = 0

    # Extreme volume at 52W high = Exhaustion top
    if from_high_pct < 10 and volume_ratio > 2.0:
        if change < 0:
            exhaustion = "top_exhaustion"
            exhaustion_signal = "【頂部衰竭】爆量長黑 - 機構派發確認"
            exhaustion_confidence = min(95, int(70 + volume_ratio * 12))
        elif volume_ratio > 2.5:
            exhaustion = "distribution"
            exhaustion_signal = "【派發進行中】高位爆量 - 謹慎"
            exhaustion_confidence = 80

    # Massive volume surge (>3x) at any level
    elif volume_ratio > 3.0:
        if from_low_pct < 15 and change > 0:
            exhaustion = "bottom_scapling"
            exhaustion_signal = "【底部吸籌】巨量長紅 - 機構建倉"
            exhaustion_confidence = 85
        elif change < 0:
            exhaustion = "distribution"
            exhaustion_signal = "【派發確認】巨量下殺"
            exhaustion_confidence = 90

    # High volume at lows = Potential bottom
    elif from_low_pct < 12 and volume_ratio > 1.5 and change > 0:
        exhaustion = "bottom_accumulation"
        exhaustion_signal = "【底部累積】低位放量 - 買盤進場"
        exhaustion_confidence = 75

    return {
        "status": exhaustion,
        "signal": exhaustion_signal,
        "confidence": exhaustion_confidence,
        "volume_ratio": round(volume_ratio, 2)
    }


def detect_distribution_pattern(data):
    """
    派發區間/頭部型態 (Distribution Pattern Detection)
    Detects when price is in a distribution range at tops
    Key concept from Cai Sen: Sideways action at peaks = institutional harvest
    """
    price = data["price"]
    prev_close = data["prev_close"]
    high_52w = data["high_52w"]
    low_52w = data["low_52w"]
    intra_high = data.get("intra_high", data["high"])
    intra_low = data.get("intra_low", data["low"])
    volume = data.get("volume", 0)
    avg_volume = data.get("avg_volume_20d", volume)

    change = price - prev_close
    from_high_pct = ((high_52w - price) / high_52w) * 100
    from_low_pct = ((price - low_52w) / low_52w) * 100

    range_pct = ((intra_high - intra_low) / price) * 100
    volume_ratio = volume / avg_volume if avg_volume > 0 else 1

    distribution = False
    dist_type = "none"
    dist_signal = ""
    dist_confidence = 0

    # Narrow range + high volume in upper portion = Distribution
    if from_high_pct < 15 and range_pct < 4 and volume_ratio > 1.3:
        distribution = True
        dist_type = "upper_distribution"
        dist_signal = "【派發型態】高檔狹幅爆量"
        dist_confidence = min(85, int(60 + volume_ratio * 15))

    # Wide range + declining volume = Exhaustion
    elif from_high_pct < 10 and range_pct > 6 and volume_ratio < 0.8:
        distribution = True
        dist_type = "exhaustion_top"
        dist_signal = "【衰竭頭部】振幅大縮量"
        dist_confidence = 75

    return {
        "detected": distribution,
        "type": dist_type,
        "signal": dist_signal,
        "confidence": dist_confidence,
        "range_pct": round(range_pct, 2)
    }


def calculate_enhanced_caisen_signals(stock_code, data):
    """Enhanced Cai Sen technical analysis with 12 patterns + Episode 461 techniques"""

    price = data["price"]
    prev_close = data["prev_close"]
    high_52w = data["high_52w"]
    low_52w = data["low_52w"]
    volume = data.get("volume", 0)
    avg_volume = data.get("avg_volume_20d", volume)

    change = price - prev_close
    change_pct = (change / prev_close) * 100

    from_high_pct = ((high_52w - price) / high_52w) * 100
    from_low_pct = ((price - low_52w) / low_52w) * 100

    volume_ratio = volume / avg_volume if avg_volume > 0 else 1

    # Start with neutral score
    base_score = 50
    signals = []
    pattern_signals = []
    critical_signals = []  # Episode 461 high-priority signals

    # ========================================
    # EPISODE 461 NEW DETECTIONS (Highest Priority)
    # ========================================

    # 1. Gap-Up Trap / Century Trap Detection
    gap_trap = detect_gap_up_trap(data)
    if gap_trap["detected"]:
        critical_signals.append(gap_trap["signal"])
        if gap_trap["confidence"] > 70:
            base_score -= min(25, gap_trap["confidence"] // 3)

    # 2. Volume Exhaustion / Institutional Distribution
    vol_exhaustion = detect_volume_exhaustion(data)
    if vol_exhaustion["confidence"] > 60:
        critical_signals.append(vol_exhaustion["signal"])
        if vol_exhaustion["status"] in ["top_exhaustion", "distribution"]:
            base_score -= min(20, vol_exhaustion["confidence"] // 4)
        elif vol_exhaustion["status"] in ["bottom_scapling", "bottom_accumulation"]:
            base_score += min(20, vol_exhaustion["confidence"] // 4)

    # 3. Distribution Pattern Detection
    dist_pattern = detect_distribution_pattern(data)
    if dist_pattern["detected"]:
        critical_signals.append(dist_pattern["signal"])
        if dist_pattern["confidence"] > 65:
            base_score -= 15

    # Detect patterns
    patterns = detect_caisen_patterns(data)
    for p in patterns:
        if p["confidence"] >= 60:
            pattern_signals.append(f"{p['name']}({p['confidence']}) - {p['description']}")

    # ========================================
    # NECKLINE BATTLE ANALYSIS (Episode 461)
    # ========================================
    neckline = detect_neckline_battle(data)
    if neckline["confidence"] > 60:
        signals.append(f"【頸線】{neckline['signal']}")

        # Apply neckline battle score adjustments
        if neckline["zone"] in ["bullish_breakout", "support_hold", "bottom_recovery"]:
            base_score += min(20, neckline["confidence"] // 5)
        elif neckline["zone"] in ["bearish_rejection", "support_break"]:
            base_score -= min(20, neckline["confidence"] // 5)
        elif neckline["zone"] == "exhaustion":
            base_score -= 15

    # ========================================
    # PATTERN WEIGHT (Cai Sen's Core Methodology)
    # ========================================
    # Cai Sen's methodology: Patterns drive the primary signal
    bullish_patterns = [p for p in patterns if p["type"] in ["bullish", "bullish_continuation"]]
    bearish_patterns = [p for p in patterns if p["type"] in ["bearish", "bearish_continuation", "bearish_trap"]]

    if bullish_patterns:
        top_bullish = bullish_patterns[0]
        signals.append(f"【{top_bullish['name']}】{top_bullish['description']}")
        base_score += min(25, top_bullish["confidence"] // 4)

    if bearish_patterns:
        top_bearish = bearish_patterns[0]
        signals.append(f"【{top_bearish['name']}】{top_bearish['description']}")
        base_score -= min(25, top_bearish["confidence"] // 4)

    # ========================================
    # 2. VOLUME ANALYSIS (Critical)
    # ========================================
    if volume_ratio > 2.0:
        if change > 0:
            signals.append("【量】異常放量上漲 - 主力進場確認")
            base_score += 18
        else:
            signals.append("【量】異常放量下跌 - 主力派發警示")
            base_score -= 18
    elif volume_ratio > 1.5:
        if change > 0:
            signals.append("【量】溫和放量上漲 - 趨勢確認")
            base_score += 12
        else:
            signals.append("【量】溫和放量下跌 - 調整壓力")
            base_score -= 12
    elif volume_ratio > 1.0:
        signals.append("【量】量價配合正常")
        base_score += 5
    else:
        signals.append("【量】縮量 - 缺乏方向確認")
        base_score -= 5

    # ========================================
    # 3. 52W POSITION ANALYSIS
    # ========================================
    # Critical support/resistance zones
    if from_low_pct < 8:
        signals.append("【位】極度超賣 - 歷史低位區")
        base_score += 15
    elif from_low_pct < 15:
        signals.append("【位】接近52W低點支撐")
        base_score += 10
    elif from_low_pct < 25:
        signals.append("【位】脫離底部區域")
        base_score += 5

    if from_high_pct < 5:
        signals.append("【位】接近52W高點 - M頭風險")
        base_score -= 15
    elif from_high_pct < 10:
        signals.append("【位】接近52W高點 - 警惕頭部")
        base_score -= 10
    elif from_high_pct < 15:
        signals.append("【位】脫離高點區域")
        base_score -= 5

    # ========================================
    # 4. RISK/REWARD RATIO
    # ========================================
    upside = from_high_pct
    downside = from_low_pct

    if upside > downside * 2.5:
        signals.append("【風】絕佳風險回報 - 上漲空間2.5倍")
        base_score += 20
    elif upside > downside * 2:
        signals.append("【風】優秀風險回報 - 1.8-2.5倍")
        base_score += 15
    elif upside > downside * 1.5:
        signals.append("【風】良好風險回報")
        base_score += 10
    elif downside > upside * 1.5:
        signals.append("【風】不良風險回報 - 下跌空間大")
        base_score -= 15
    elif downside > upside:
        signals.append("【風】負面風險回報")
        base_score -= 8

    # ========================================
    # 5. MOMENTUM ANALYSIS
    # ========================================
    if change_pct > 4:
        signals.append("【動】強勁動能 - 大漲4%+")
        base_score += 12
    elif change_pct > 2:
        signals.append("【動】正向動能 - 上漲2-4%")
        base_score += 8
    elif change_pct > 0.5:
        signals.append("【動】溫和動能")
        base_score += 3
    elif change_pct < -4:
        signals.append("【動】極弱動能 - 大跌4%+")
        base_score -= 12
    elif change_pct < -2:
        signals.append("【動】負向動能 - 下跌2-4%")
        base_score -= 8
    elif change_pct < -0.5:
        signals.append("【動】輕微負向動能")
        base_score -= 3

    # ========================================
    # DETERMINE RECOMMENDATION
    # ========================================
    # Clamp score to 0-100
    final_score = max(0, min(100, base_score))

    if final_score >= 70:
        recommendation = "Buy"
        rec_color = "bullish"
    elif final_score >= 55:
        recommendation = "Hold"
        rec_color = "neutral"
    elif final_score >= 40:
        recommendation = "Watch"
        rec_color = "caution"
    else:
        recommendation = "Sell"
        rec_color = "bearish"

    # Determine trend
    if change > 0 and volume_ratio > 1:
        trend = "上漲趨勢"
    elif change < 0 and volume_ratio > 1:
        trend = "下跌趨勢"
    elif change > 0:
        trend = "反彈回升"
    else:
        trend = "回調整理"

    return {
        "trend": trend,
        "price_momentum": round(change_pct, 2),
        "distance_from_high": round(from_high_pct, 2),
        "distance_from_low": round(from_low_pct, 2),
        "volume_ratio": round(volume_ratio, 2),
        # Episode 461 New Detections
        "gap_trap": gap_trap,  # False breakout / Century trap
        "volume_exhaustion": vol_exhaustion,  # Institutional distribution
        "distribution_pattern": dist_pattern,  # Distribution range
        "neckline_battle": neckline,  # Neckline battle analysis
        "critical_signals": critical_signals,  # High-priority signals
        "score": final_score,
        "recommendation": recommendation,
        "rec_color": rec_color,
        "signals": signals,
        "patterns": patterns[:3],  # Top 3 patterns
        "all_patterns": pattern_signals
    }


def analyze_hsi(data):
    """Special analysis for HSI index with pattern detection"""

    patterns = detect_caisen_patterns(data)

    price = data["price"]
    high_52w = data["high_52w"]
    low_52w = data["low_52w"]
    volume = data.get("volume", 0)
    avg_volume = data.get("avg_volume_20d", volume)

    from_high = ((high_52w - price) / high_52w) * 100
    from_low = ((price - low_52w) / low_52w) * 100
    volume_ratio = volume / avg_volume if avg_volume > 0 else 1

    base_score = 50
    signals = []
    pattern_signals = []

    # HSI-specific pattern analysis - return pattern dicts for HTML rendering
    detected_patterns = [p for p in patterns if p["confidence"] >= 55]

    # Key patterns for index
    bullish_patterns = [p for p in patterns if p["type"] in ["bullish", "bullish_continuation"]]
    bearish_patterns = [p for p in patterns if p["type"] in ["bearish", "bearish_continuation", "bearish_trap"]]

    if bullish_patterns:
        top = bullish_patterns[0]
        signals.append(f"【{top['name']}】{top['description']}")
        pattern_signals.append(f"{top['name']}({top['confidence']})")
        base_score += min(25, top["confidence"] // 4)

    if bearish_patterns:
        top = bearish_patterns[0]
        signals.append(f"【{top['name']}】{top['description']}")
        pattern_signals.append(f"{top['name']}({top['confidence']})")
        base_score -= min(25, top["confidence"] // 4)

    # Volume analysis
    if volume_ratio > 1.5:
        if from_high < 15:
            signals.append("【量】指數放量下跌 - 主力撤退")
            base_score -= 12
        else:
            signals.append("【量】指數放量")
            base_score += 5

    # Risk/Reward
    upside = from_high
    downside = from_low

    if upside > downside * 1.5:
        signals.append("【風】指數正偏風險回報")
        base_score += 10
    elif downside > upside:
        signals.append("【風】指數負偏風險回報")
        base_score -= 10

    # Support/Resistance
    if from_low < 15:
        signals.append("【位】接近關鍵支撐")
        base_score += 8

    if from_high < 10:
        signals.append("【位】接近關鍵阻力")
        base_score -= 8

    final_score = max(0, min(100, base_score))

    if final_score >= 65:
        recommendation = "Buy"
    elif final_score >= 45:
        recommendation = "Hold"
    else:
        recommendation = "Sell"

    return {
        "trend": "neutral",
        "score": final_score,
        "recommendation": recommendation,
        "signals": signals,
        "patterns": detected_patterns[:3]
    }


def generate_html_report(analysis_results):
    """Generate enhanced HTML report with pattern visualization"""

    html = '''<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cai Sen Enhanced Stock Analysis Report v2.0</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }

        body {
            font-family: 'Segoe UI', 'Microsoft YaHei', sans-serif;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            min-height: 100vh;
            padding: 20px;
            color: #e2e8f0;
        }

        .container { max-width: 1500px; margin: 0 auto; }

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

        .version-badge {
            display: inline-block;
            background: linear-gradient(135deg, #f59e0b, #ef4444);
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 12px;
            margin-left: 10px;
        }

        .hsi-card {
            background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(59, 130, 246, 0.3);
        }

        .hsi-card h2 { color: #93c5fd; font-size: 18px; margin-bottom: 15px; }

        .hsi-price { font-size: 48px; font-weight: bold; color: #fff; }
        .hsi-change { font-size: 18px; color: #bfdbfe; margin-top: 5px; }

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

        .stat-box .number { font-size: 24px; font-weight: bold; }
        .stat-box .label { font-size: 12px; color: #bfdbfe; }
        .stat-box.buy .number { color: #22c55e; }
        .stat-box.sell .number { color: #ef4444; }
        .stat-box.hold .number { color: #f59e0b; }

        .stock-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }

        .stock-card {
            background: #1e293b;
            border-radius: 16px;
            padding: 20px;
            border-left: 5px solid;
            transition: transform 0.2s, box-shadow 0.2s;
        }

        .stock-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        }

        .stock-card.buy { border-left-color: #22c55e; }
        .stock-card.sell { border-left-color: #ef4444; }
        .stock-card.hold { border-left-color: #f59e0b; }
        .stock-card.watch { border-left-color: #64748b; }

        .stock-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 12px;
        }

        .stock-code { font-size: 20px; font-weight: bold; color: #fff; }
        .stock-name { font-size: 12px; color: #94a3b8; }

        .stock-price { text-align: right; }
        .stock-price .price { font-size: 24px; font-weight: bold; color: #fff; }
        .stock-price .change { font-size: 14px; }
        .stock-price .change.up { color: #22c55e; }
        .stock-price .change.down { color: #ef4444; }

        .pattern-section {
            background: rgba(56, 189, 248, 0.1);
            border-radius: 8px;
            padding: 10px;
            margin: 10px 0;
        }

        .pattern-badge {
            display: inline-block;
            padding: 3px 10px;
            border-radius: 12px;
            font-size: 11px;
            margin: 2px;
            font-weight: bold;
        }

        .pattern-badge.bullish { background: rgba(34, 197, 94, 0.2); color: #22c55e; }
        .pattern-badge.bearish { background: rgba(239, 68, 68, 0.2); color: #ef4444; }
        .pattern-badge.neutral { background: rgba(100, 116, 139, 0.2); color: #94a3b8; }

        .recommendation-badge {
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 14px;
            font-weight: bold;
            margin: 8px 0;
        }

        .recommendation-badge.buy { background: rgba(34, 197, 94, 0.2); color: #22c55e; }
        .recommendation-badge.sell { background: rgba(239, 68, 68, 0.2); color: #ef4444; }
        .recommendation-badge.hold { background: rgba(245, 158, 11, 0.2); color: #f59e0b; }
        .recommendation-badge.watch { background: rgba(100, 116, 139, 0.2); color: #94a3b8; }

        .score-bar {
            height: 10px;
            background: #0f172a;
            border-radius: 5px;
            margin: 10px 0;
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

        .signals-list { margin-top: 10px; }

        .signal-item {
            font-size: 12px;
            color: #94a3b8;
            padding: 4px 0;
            border-bottom: 1px solid rgba(100, 116, 139, 0.2);
        }

        .signal-item:last-child { border-bottom: none; }

        .critical-signal {
            background: rgba(239, 68, 68, 0.15);
            border: 1px solid rgba(239, 68, 68, 0.3);
            border-radius: 8px;
            padding: 8px;
            margin: 8px 0;
            font-size: 12px;
            color: #fca5a5;
        }

        .critical-signal.bullish {
            background: rgba(34, 197, 94, 0.15);
            border-color: rgba(34, 197, 94, 0.3);
            color: #86efac;
        }

        .trap-badge {
            background: linear-gradient(135deg, #ef4444, #dc2626);
            color: #fff;
            padding: 3px 10px;
            border-radius: 12px;
            font-size: 10px;
            font-weight: bold;
            margin-left: 5px;
        }

        .exhaustion-badge {
            background: linear-gradient(135deg, #f97316, #ea580c);
            color: #fff;
            padding: 3px 10px;
            border-radius: 12px;
            font-size: 10px;
            font-weight: bold;
            margin-left: 5px;
        }

        .methodology-box-ep461 {
            background: linear-gradient(135deg, #7f1d1d 0%, #1e293b 100%);
            border: 2px solid rgba(239, 68, 68, 0.3);
            border-radius: 16px;
            padding: 20px;
            margin-bottom: 30px;
        }

        .methodology-box-ep461 h3 {
            color: #fca5a5;
            margin-bottom: 15px;
        }

        .methodology-box {
            background: #1e293b;
            border-radius: 16px;
            padding: 20px;
            margin-bottom: 30px;
        }

        .methodology-box h3 {
            color: #38bdf8;
            margin-bottom: 15px;
        }

        .method-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 10px;
        }

        .method-item {
            background: rgba(56, 189, 248, 0.1);
            padding: 10px;
            border-radius: 8px;
            font-size: 12px;
        }

        .method-item strong { color: #38bdf8; }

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
            <h1>Cai Sen Enhanced Analysis v4.0<span class="version-badge">Episode 461</span></h1>
            <div class="subtitle">蔡森技術分析增強版 | 爆天量破頸線 + 世紀陷阱 | Analysis Date: ''' + datetime.now().strftime("%Y-%m-%d %H:%M") + '''</div>
        </div>

        <div class="methodology-box-ep461">
            <h3>蔡森 Episode 461 核心技術 (2026年3月最新)</h3>
            <div class="method-grid">
                <div class="method-item"><strong>世紀陷阱：</strong>假突破識別、爆量補回信號</div>
                <div class="method-item"><strong>頸線割喉戰：</strong>爆天量破頸線、誰先刎頸</div>
                <div class="method-item"><strong>機構派發：</strong>高位爆量、長黑派發確認</div>
                <div class="method-item"><strong>派發區間：</strong>狹幅整理爆量、機構出貨識別</div>
            </div>
        </div>

        <div class="methodology-box">
            <h3>蔡森12大經典型態</h3>
            <div class="method-grid">
                <div class="method-item"><strong>多頭型態：</strong>W底、破底翻、頭肩底、收斂三角底</div>
                <div class="method-item"><strong>空頭型態：</strong>M頭、頭肩頂、收斂三角頭</div>
                <div class="method-item"><strong>中繼型態：</strong>下飄旗、上飄旗</div>
                <div class="method-item"><strong>陷阱型態：</strong>假突破、頭肩頂假突破</div>
            </div>
        </div>
'''

    # HSI Card
    hsi_data = analysis_results.get("HSI", {})
    hsi_price = STOCKS_DATA["HSI"]["price"]
    hsi_change = STOCKS_DATA["HSI"]["price"] - STOCKS_DATA["HSI"]["prev_close"]
    hsi_change_pct = (hsi_change / STOCKS_DATA["HSI"]["prev_close"]) * 100

    hsi_patterns = hsi_data.get("patterns", [])
    hsi_pattern_html = ""
    for p in hsi_patterns[:2]:
        # HSI patterns are strings, individual stock patterns are dicts
        if isinstance(p, dict):
            ptype = "bullish" if p.get("type", "") in ["bullish", "bullish_continuation"] else "bearish"
            hsi_pattern_html += f'<span class="pattern-badge {ptype}">{p.get("name", "")}({p.get("confidence", 0)})</span>'
        else:
            hsi_pattern_html += f'<span class="pattern-badge neutral">{p}</span>'

    html += f'''
        <div class="hsi-card">
            <h2>HSI 恆生指數</h2>
            <div class="hsi-price">{hsi_price:,.2f}</div>
            <div class="hsi-change">{"+" if hsi_change >= 0 else ""}{hsi_change:,.2f} ({hsi_change_pct:+.2f}%)</div>
            <div class="pattern-section">
                <span style="color: #94a3b8; font-size: 12px;">檢測型態：</span>
                {hsi_pattern_html}
            </div>
            <div class="summary-stats">
                <div class="stat-box">
                    <div class="number">{hsi_data.get("score", 50)}</div>
                    <div class="label">Signal Score</div>
                </div>
                <div class="stat-box">
                    <div class="number" style="color: #22c55e;">{hsi_data.get("recommendation", "Hold")}</div>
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
            <div class="stat-box" style="background: rgba(100,116,139,0.2);">
                <div class="number" style="color: #94a3b8;">{watch_count}</div>
                <div class="label">Watch</div>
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

        # Pattern badges
        patterns = analysis.get("patterns", [])
        pattern_html = ""
        for p in patterns[:2]:
            ptype = "bullish" if p.get("type", "") in ["bullish", "bullish_continuation"] else "bearish"
            pattern_html += f'<span class="pattern-badge {ptype}">{p.get("name", "")}({p.get("confidence", 0)})</span>'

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

            <div class="pattern-section">
                {pattern_html}
'''

        # Episode 461 Critical Signals
        critical_signals = analysis.get("critical_signals", [])
        if critical_signals:
            for csig in critical_signals:
                is_bullish = any(x in csig for x in ["吸籌", "底部", "建倉", "累積", "突破"])
                html += f'<div class="critical-signal {"bullish" if is_bullish else ""}">⚠️ {csig}</div>'

        # Gap trap indicator
        gap_trap = analysis.get("gap_trap", {})
        if gap_trap.get("detected"):
            html += f'<span class="trap-badge">陷阱!</span>'

        # Volume exhaustion indicator
        vol_exhaust = analysis.get("volume_exhaustion", {})
        if vol_exhaust.get("confidence", 0) > 60:
            if vol_exhaust.get("status") in ["top_exhaustion", "distribution"]:
                html += f'<span class="exhaustion-badge">派發</span>'

        html += f'''</div>

            <span class="recommendation-badge {rec.lower()}">{rec}</span>
            <div class="score-bar">
                <div class="score-fill {score_class}" style="width: {score}%"></div>
            </div>
            <div style="font-size: 12px; color: #64748b; margin-top: 5px;">Score: {score} | Vol Ratio: {analysis.get("volume_ratio", 1):.1f}x</div>
            <div class="signals-list">
'''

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
            <p>本報告採用蔡森技術分析四大核心原則與十二大形態 v2.0</p>
            <p>Generated by Cai Sen Auto-Analyst Enhanced | Data Source: Bloomberg/FT/HKEX</p>
        </div>
    </div>
</body>
</html>
'''

    return html


def main():
    """Main execution function"""
    print("Cai Sen Enhanced Daily Stock Analysis v4.0")
    print("=" * 60)
    print("Incorporating Episode 461: 爆天量破頸線 + 世紀陷阱")
    print("New: Gap-Up Trap + Volume Exhaustion + Distribution Detection")
    print("=" * 60)

    # Analyze all stocks
    results = {}

    # HSI Analysis
    print("\n[HSI Analysis]")
    hsi_data = STOCKS_DATA["HSI"]
    hsi_analysis = analyze_hsi(hsi_data)
    results["HSI"] = hsi_analysis
    print(f"  Score: {hsi_analysis['score']} | Rec: {hsi_analysis['recommendation']}")
    if hsi_analysis.get("patterns"):
        pattern_names = [p['name'] + f"({p['confidence']})" for p in hsi_analysis['patterns']]
        print(f"  Patterns: {', '.join(pattern_names)}")

    # Stock Analysis
    print("\n[Individual Stock Analysis]")
    for stock_code, data in STOCKS_DATA.items():
        if stock_code == "HSI":
            continue

        print(f"\n  [{stock_code}] {data['name']}")
        analysis = calculate_enhanced_caisen_signals(stock_code, data)
        results[stock_code] = analysis

        print(f"    Price: ${data['price']:.2f} ({analysis['price_momentum']:+.2f}%)")
        print(f"    Score: {analysis['score']} | Rec: {analysis['recommendation']}")
        print(f"    Vol Ratio: {analysis['volume_ratio']:.1f}x")

        if analysis.get("patterns"):
            top_pattern = analysis["patterns"][0]
            print(f"    Pattern: {top_pattern['name']} ({top_pattern['confidence']}) - {top_pattern['description']}")

    # Generate HTML
    print("\n[Generating HTML Report]")
    html_content = generate_html_report(results)

    # Save HTML
    output_dir = Path("/workspace/docs")
    output_file = output_dir / "daily_report.html"
    output_file.write_text(html_content, encoding="utf-8")
    print(f"  Report saved: {output_file}")

    # Save JSON data
    json_file = output_dir / "daily_data.json"
    json_data = {
        "version": "2.0",
        "timestamp": datetime.now().isoformat(),
        "stocks": STOCKS_DATA,
        "analysis": results
    }
    json_file.write_text(json.dumps(json_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  Data saved: {json_file}")

    # Summary
    print("\n" + "=" * 60)
    print("ANALYSIS SUMMARY")
    print("=" * 60)
    buy_list = [k for k, v in results.items() if k != "HSI" and v.get("recommendation") == "Buy"]
    sell_list = [k for k, v in results.items() if k != "HSI" and v.get("recommendation") == "Sell"]
    print(f"  BUY signals: {', '.join(buy_list) if buy_list else 'None'}")
    print(f"  SELL signals: {', '.join(sell_list) if sell_list else 'None'}")

    return results


if __name__ == "__main__":
    main()
