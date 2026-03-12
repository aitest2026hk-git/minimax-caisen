#!/usr/bin/env python3
"""
Enhanced Cai Sen Technical Analysis for HK Stocks
Based on Cai Sen's 12 Patterns Methodology (十二形態)
Enhanced with: 破底翻, Neckline Analysis, Volume-Price Divergence

Author: MiniMax Agent
Based on Cai Sen (蔡森) YouTube Teaching
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path
import json

def load_stock_data(filepath):
    """Load and clean stock data"""
    df = pd.read_csv(filepath)

    # Clean column names
    df.columns = ['Date', 'Price', 'Open', 'High', 'Low', 'Volume', 'Change']

    # Parse dates
    df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y')

    # Clean numeric columns
    for col in ['Price', 'Open', 'High', 'Low']:
        df[col] = df[col].astype(str).str.replace(',', '').astype(float)

    # Clean volume - handle M (million) and B (billion) suffixes
    def parse_volume(vol):
        vol_str = str(vol).strip()
        if 'B' in vol_str:
            return float(vol_str.replace('B', '').replace(',', '')) * 1000000000
        elif 'M' in vol_str:
            return float(vol_str.replace('M', '').replace(',', '')) * 1000000
        elif 'K' in vol_str:
            return float(vol_str.replace('K', '').replace(',', '')) * 1000
        else:
            try:
                return float(vol_str.replace(',', ''))
            except:
                return 0

    df['Volume'] = df['Volume'].apply(parse_volume)

    # Clean change percentage
    df['Change'] = df['Change'].astype(str).str.replace('%', '').astype(float)

    # Sort by date ascending
    df = df.sort_values('Date').reset_index(drop=True)

    return df


def find_swing_points(df, lookback=10):
    """Find swing highs and lows for pattern recognition"""
    df = df.copy()

    # Find local maxima (swing highs)
    df['swing_high'] = (df['High'] == df['High'].rolling(lookback, center=True, min_periods=1).max())

    # Find local minima (swing lows)
    df['swing_low'] = (df['Low'] == df['Low'].rolling(lookback, center=True, min_periods=1).min())

    return df


def detect_po_difan(df, period_df):
    """
    Detect 破底翻 (Po Di Fan - Breaking Bottom to Go Higher)
    Cai Sen's key buy signal: Price breaks below support but reverses with volume
    """
    if len(period_df) < 20:
        return None, None, None

    signals = []
    score = 0

    # Look for breaking of recent support
    recent_lows = period_df['Low'].tail(10).values
    for i in range(len(recent_lows) - 1):
        # Check if price broke below previous low
        if recent_lows[i+1] < recent_lows[i]:
            # Find the breaking point
            break_idx = len(recent_lows) - 10 + i + 1
            if break_idx < len(period_df) - 3:
                # Check for reversal
                after_break = period_df.iloc[break_idx+1:break_idx+4]
                if len(after_break) >= 2:
                    # Check if price recovered above breaking point
                    break_price = recent_lows[i+1]
                    recovery = after_break[after_break['Price'] > break_price]
                    if len(recovery) > 0:
                        # Check volume at recovery
                        recovery_vol = recovery['Volume'].mean()
                        avg_vol = period_df['Volume'].mean()
                        if recovery_vol > avg_vol * 1.3:
                            signals.append("破底翻 (Po Di Fan) - Breaking bottom reversal with volume confirmation")
                            score += 25

                            # Calculate target using 測幅
                            recovery_price = recovery['Price'].iloc[0]
                            pattern_height = recovery_price - break_price
                            target = recovery_price + pattern_height

                            return signals, score, round(target, 2)

    return signals, score, None


def detect_w_bottom(df, period_df, swing_lows):
    """Detect W-Bottom pattern (蔡森底部形態)"""
    if len(swing_lows) < 3:
        return None, 0

    patterns = []
    score = 0

    # Look for W-bottom: two lows with higher middle
    for i in range(len(swing_lows) - 2):
        left_low = swing_lows[i]
        middle_low = swing_lows[i+1]
        right_low = swing_lows[i+2]

        # Check W shape: middle higher than both sides
        if middle_low > left_low and middle_low > right_low:
            # Check if lows are similar (within 8%)
            if abs(left_low - right_low) / left_low < 0.10:
                patterns.append("W-Bottom (W底) - Classic bottom reversal")
                score += 20

                # Calculate target using 測幅
                neckline = max(swing_lows[i-1] if i > 0 else period_df['High'].max(),
                              swing_lows[i+2] if i+2 < len(swing_lows) else period_df['High'].max())
                target = neckline + (neckline - middle_low)
                return patterns, (score, round(target, 2))

    return patterns, score


def detect_m_top(df, period_df, swing_highs):
    """Detect M-Top pattern (蔡森頭部形態)"""
    if len(swing_highs) < 3:
        return None, 0

    patterns = []
    score = 0

    # Look for M-top: two highs with lower middle
    for i in range(len(swing_highs) - 2):
        left_high = swing_highs[i]
        middle_high = swing_highs[i+1]
        right_high = swing_highs[i+2]

        # Check M shape: middle lower than both sides
        if middle_high < left_high and middle_high < right_high:
            # Check if highs are similar (within 8%)
            if abs(left_high - right_high) / left_high < 0.10:
                patterns.append("M-Top (M頭) - Classic top reversal")
                score -= 20

                # Calculate downside target
                neckline = min(swing_highs[i-1] if i > 0 else period_df['Low'].min(),
                              swing_highs[i+2] if i+2 < len(swing_highs) else period_df['Low'].min())
                target = neckline - (middle_high - neckline)
                return patterns, (score, round(target, 2))

    return patterns, score


def detect_head_shoulders(df, period_df, swing_highs, swing_lows):
    """Detect Head and Shoulders patterns (蔡森頭肩形態)"""
    patterns = []
    score = 0

    # Head and Shoulders Top
    if len(swing_highs) >= 3:
        for i in range(len(swing_highs) - 2):
            left_shoulder = swing_highs[i]
            head = swing_highs[i+1]
            right_shoulder = swing_highs[i+2]

            # Head higher than both shoulders
            if head > left_shoulder * 1.02 and head > right_shoulder * 1.02:
                patterns.append("Head & Shoulders Top (頭肩頂) - Bearish reversal")
                score -= 25

                # Calculate target
                neckline = (swing_lows[-1] if len(swing_lows) > 0 else
                           period_df['Low'].min())
                target = neckline - (head - neckline)
                return patterns, (score, round(target, 2))

    # Inverse Head and Shoulders (Bullish)
    if len(swing_lows) >= 3:
        for i in range(len(swing_lows) - 2):
            left_shoulder = swing_lows[i]
            head = swing_lows[i+1]
            right_shoulder = swing_lows[i+2]

            # Head lower than both shoulders
            if head < left_shoulder * 0.98 and head < right_shoulder * 0.98:
                patterns.append("Inverse H&S (頭肩底) - Bullish reversal")
                score += 25

                # Calculate target
                neckline = (swing_highs[-1] if len(swing_highs) > 0 else
                           period_df['High'].max())
                target = neckline + (neckline - head)
                return patterns, (score, round(target, 2))

    return patterns, score


def detect_volume_price_divergence(df, period_df):
    """
    Detect Volume-Price Divergence (蔡森量價背離)
    Key principle: Price rises but volume decreases = Weak (sell)
    Price falls but volume increases = Strong selling (buy opportunity)
    """
    if len(period_df) < 10:
        return None, 0

    signals = []
    score = 0

    # Get recent price and volume trends
    recent = period_df.tail(10)
    price_change = recent['Close'].iloc[-1] - recent['Close'].iloc[0]
    price_change_pct = (price_change / recent['Close'].iloc[0]) * 100
    volume_change = recent['Volume'].mean() - period_df['Volume'].mean()
    volume_change_pct = (volume_change / period_df['Volume'].mean()) * 100

    # Bullish divergence: Price down but volume up (accumulation)
    if price_change_pct < -3 and volume_change_pct > 20:
        signals.append("Bullish Divergence (量價背離) - Price down but volume up = Accumulation")
        score += 15

    # Bearish divergence: Price up but volume down (distribution)
    elif price_change_pct > 3 and volume_change_pct < -20:
        signals.append("Bearish Divergence (量價背離) - Price up but volume down = Distribution")
        score -= 15

    # Strong volume at price drop
    recent_downs = recent[recent['Close'] < recent['Open']]
    if len(recent_downs) > 0:
        down_vol_ratio = recent_downs['Volume'].mean() / period_df['Volume'].mean()
        if down_vol_ratio > 1.5:
            signals.append(f"High volume on decline ({down_vol_ratio:.1f}x avg) - Institutional selling")
            score -= 10

    # Strong volume at price rise
    recent_ups = recent[recent['Close'] > recent['Open']]
    if len(recent_ups) > 0:
        up_vol_ratio = recent_ups['Volume'].mean() / period_df['Volume'].mean()
        if up_vol_ratio > 1.5:
            signals.append(f"High volume on rally ({up_vol_ratio:.1f}x avg) - Institutional buying")
            score += 10

    return signals, score


def calculate_pattern_targets(df, period_df, swing_highs, swing_lows):
    """
    Calculate price targets using 測幅 (Price Measurement)
   蔡森核心技術：波段漲幅滿足計算
    """
    targets = {}
    signals = []

    if len(swing_highs) >= 2 and len(swing_lows) >= 2:
        # Calculate pattern range
        recent_high = max(swing_highs[-2:])
        recent_low = min(swing_lows[-2:])
        pattern_height = recent_high - recent_low

        # Current position
        current_price = period_df['Close'].iloc[-1]
        midpoint = (recent_high + recent_low) / 2

        # If in lower half (bullish zone)
        if current_price < midpoint:
            # Upside target: pattern height added to current
            upside_target = current_price + pattern_height
            targets['upside'] = round(upside_target, 2)

            # Second wave target (equal distance)
            if current_price > recent_low:
                first_wave = current_price - recent_low
                second_wave_target = current_price + first_wave
                targets['second_wave'] = round(second_wave_target, 2)
                signals.append(f"測幅目標: First wave target ${upside_target:.2f}, Second wave ${second_wave_target:.2f}")

        # If in upper half (bearish zone)
        else:
            # Downside target
            downside_target = current_price - pattern_height
            targets['downside'] = round(downside_target, 2)
            signals.append(f"測幅目標: Downside target ${downside_target:.2f}")

    return signals, targets


def analyze_trend_structure(df, period_df, swing_highs, swing_lows):
    """Analyze trend structure using Cai Sen method"""
    signals = []
    score = 0

    if len(swing_highs) >= 2 and len(swing_lows) >= 2:
        # Get recent structure
        recent_highs = swing_highs[-2:]
        recent_lows = swing_lows[-2:]

        # Uptrend: Higher highs and higher lows
        if recent_highs[1] > recent_highs[0] and recent_lows[1] > recent_lows[0]:
            signals.append("上升趨勢結構 - Uptrend (Higher highs & higher lows)")
            score += 15
        # Downtrend: Lower highs and lower lows
        elif recent_highs[1] < recent_highs[0] and recent_lows[1] < recent_lows[0]:
            signals.append("下降趨勢結構 - Downtrend (Lower highs & lower lows)")
            score -= 15
        # Consolidation
        else:
            signals.append("盤整趨勢結構 - Consolidation (Sideways)")
            score += 0

    return signals, score


def enhanced_caisen_analysis(df, period_name, days):
    """
    Enhanced Cai Sen Technical Analysis
    Based on 蔡森十二形態 and 破底翻 methodology
    """
    end_date = df['Date'].max()
    start_date = end_date - timedelta(days=days)

    period_df = df[df['Date'] >= start_date].copy()

    if len(period_df) < 20:
        return None

    # ============== BASIC DATA ==============
    current_price = period_df['Price'].iloc[-1]
    current_volume = period_df['Volume'].iloc[-1]
    start_price = period_df['Open'].iloc[0]
    period_high = period_df['High'].max()
    period_low = period_df['Low'].min()

    # Price change
    price_change = current_price - start_price
    change_pct = (price_change / start_price) * 100

    # ============== VOLUME ANALYSIS ==============
    avg_volume = period_df['Volume'].mean()
    recent_volume_avg = period_df['Volume'].tail(10).mean()
    volume_ratio = current_volume / avg_volume if avg_volume > 0 else 1
    volume_change_pct = ((recent_volume_avg - avg_volume) / avg_volume) * 100

    # ============== SWING POINTS ==============
    period_df = find_swing_points(period_df, lookback=5)
    swing_highs = sorted(period_df[period_df['swing_high']]['Price'].values)
    swing_lows = sorted(period_df[period_df['swing_low']]['Price'].values)

    # Support and Resistance
    resistance = period_high
    support = period_low
    if len(swing_highs) > 0:
        resistance = swing_highs[-1]
    if len(swing_lows) > 0:
        support = swing_lows[-1]

    # ============== CAI SEN SIGNALS ==============
    all_signals = []
    total_score = 50  # Base score
    patterns_found = []
    price_targets = {}

    # 1. 破底翻 Detection (Po Di Fan)
    podifan_signals, podifan_score, podifan_target = detect_po_difan(df, period_df)
    if podifan_signals:
        all_signals.extend(podifan_signals)
        total_score += podifan_score
        if podifan_target:
            price_targets['破底翻目標'] = podifan_target

    # 2. W-Bottom Detection
    w_signals, w_result = detect_w_bottom(df, period_df, swing_lows)
    if w_signals:
        patterns_found.extend(w_signals)
        if isinstance(w_result, tuple):
            total_score += w_result[0]
            price_targets['W底目標'] = w_result[1]
        else:
            total_score += w_result

    # 3. M-Top Detection
    m_signals, m_result = detect_m_top(df, period_df, swing_highs)
    if m_signals:
        patterns_found.extend(m_signals)
        if isinstance(m_result, tuple):
            total_score += m_result[0]
            price_targets['M頭目標'] = m_result[1]
        else:
            total_score += m_result

    # 4. Head and Shoulders
    hs_signals, hs_result = detect_head_shoulders(df, period_df, swing_highs, swing_lows)
    if hs_signals:
        patterns_found.extend(hs_signals)
        if isinstance(hs_result, tuple):
            total_score += hs_result[0]
            price_targets['頭肩目標'] = hs_result[1]
        else:
            total_score += hs_result

    # 5. Volume-Price Divergence
    divergence_signals, divergence_score = detect_volume_price_divergence(df, period_df)
    if divergence_signals:
        all_signals.extend(divergence_signals)
        total_score += divergence_score

    # 6. 測幅計算 (Price Measurement)
    measurement_signals, targets = calculate_pattern_targets(df, period_df, swing_highs, swing_lows)
    if measurement_signals:
        all_signals.extend(measurement_signals)
        price_targets.update(targets)

    # 7. Trend Structure
    structure_signals, structure_score = analyze_trend_structure(df, period_df, swing_highs, swing_lows)
    if structure_signals:
        all_signals.extend(structure_signals)
        total_score += structure_score

    # 8. Price Position Analysis
    distance_from_high = ((period_high - current_price) / period_high) * 100
    distance_from_low = ((current_price - period_low) / period_low) * 100

    if distance_from_low < 5:
        all_signals.append(f"強支撐區 - Near period low ({distance_from_low:.1f}%)")
        total_score += 15
    elif distance_from_low < 10:
        all_signals.append(f"潛在支撐 - Within 10% of period low")
        total_score += 10

    if distance_from_high < 5:
        all_signals.append(f"壓力區 - Near period high ({distance_from_high:.1f}%)")
        total_score -= 15
    elif distance_from_high < 10:
        all_signals.append(f"觀察區 - Within 10% of period high")
        total_score -= 10

    # 9. Volume Confirmation
    if volume_ratio > 2.0:
        all_signals.append(f"成交量激增 - Exceptional volume ({volume_ratio:.1f}x avg)")
        total_score += 10
    elif volume_ratio > 1.5:
        all_signals.append(f"成交量放大 - High volume ({volume_ratio:.1f}x avg)")
        total_score += 5
    elif volume_ratio < 0.5:
        all_signals.append(f"成交量萎縮 - Low volume ({volume_ratio:.1f}x avg)")
        total_score -= 5

    # 10. Momentum
    if abs(change_pct) > 20:
        all_signals.append(f"強動能 - Strong momentum: {change_pct:+.1f}%")
        total_score += 10
    elif abs(change_pct) > 10:
        all_signals.append(f"中動能 - Moderate momentum: {change_pct:+.1f}%")
        total_score += 5
    elif abs(change_pct) < 3:
        all_signals.append(f"盤整 - Range-bound: {change_pct:+.1f}%")
        total_score -= 5

    # ============== DETERMINE RECOMMENDATION ==============
    if total_score >= 80:
        recommendation = "Strong Buy"
    elif total_score >= 65:
        recommendation = "Buy"
    elif total_score >= 50:
        recommendation = "Hold"
    elif total_score >= 40:
        recommendation = "Watch"
    else:
        recommendation = "Sell"

    # Trend
    if change_pct > 5:
        trend = "bullish"
    elif change_pct < -5:
        trend = "bearish"
    else:
        trend = "neutral"

    return {
        "period": period_name,
        "days": days,
        "start_date": start_date.strftime("%Y-%m-%d"),
        "end_date": end_date.strftime("%Y-%m-%d"),
        "start_price": round(start_price, 2),
        "current_price": round(current_price, 2),
        "period_high": round(period_high, 2),
        "period_low": round(period_low, 2),
        "support": round(support, 2),
        "resistance": round(resistance, 2),
        "price_change": round(price_change, 2),
        "change_pct": round(change_pct, 2),
        "trend": trend,
        "volume": {
            "current": round(current_volume / 1000000, 2),
            "average": round(avg_volume / 1000000, 2),
            "ratio": round(volume_ratio, 2),
            "trend_pct": round(volume_change_pct, 2)
        },
        "patterns": patterns_found,
        "signals": all_signals,
        "price_targets": price_targets,
        "score": total_score,
        "recommendation": recommendation
    }


def generate_enhanced_report(df, results):
    """Generate enhanced HTML report"""

    html = '''<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enhanced Cai Sen Analysis - 蔡森技術分析</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { font-family: 'Segoe UI', 'Microsoft YaHei', sans-serif; background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); min-height: 100vh; padding: 20px; color: #e2e8f0; }
        .container { max-width: 1200px; margin: 0 auto; }
        .header { text-align: center; padding: 30px; background: linear-gradient(135deg, #1e3a5f 0%, #0f172a 100%); border-radius: 20px; margin-bottom: 30px; box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3); }
        .header h1 { font-size: 32px; color: #38bdf8; margin-bottom: 10px; }
        .subtitle { font-size: 14px; color: #94a3b8; margin-bottom: 15px; }
        .methodology-badge { display: inline-block; background: rgba(56, 189, 248, 0.2); color: #38bdf8; padding: 6px 15px; border-radius: 20px; font-size: 12px; margin: 5px; }
        .analysis-card { background: #1e293b; border-radius: 16px; padding: 25px; margin-bottom: 20px; border-left: 5px solid; }
        .analysis-card.strong_buy { border-left-color: #22c55e; }
        .analysis-card.buy { border-left-color: #4ade80; }
        .analysis-card.hold { border-left-color: #f59e0b; }
        .analysis-card.watch { border-left-color: #64748b; }
        .analysis-card.sell { border-left-color: #ef4444; }
        .period-title { font-size: 20px; font-weight: bold; margin-bottom: 15px; color: #fff; }
        .price-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-bottom: 15px; }
        .price-item { background: rgba(255,255,255,0.05); padding: 12px; border-radius: 8px; text-align: center; }
        .price-item .label { font-size: 11px; color: #94a3b8; }
        .price-item .value { font-size: 16px; font-weight: bold; color: #fff; }
        .recommendation { display: inline-block; padding: 10px 25px; border-radius: 20px; font-size: 18px; font-weight: bold; margin: 10px 0; }
        .recommendation.strong_buy { background: rgba(34, 197, 94, 0.3); color: #22c55e; }
        .recommendation.buy { background: rgba(74, 222, 128, 0.3); color: #4ade80; }
        .recommendation.hold { background: rgba(245, 158, 11, 0.3); color: #f59e0b; }
        .recommendation.watch { background: rgba(100, 116, 139, 0.3); color: #94a3b8; }
        .recommendation.sell { background: rgba(239, 68, 68, 0.3); color: #ef4444; }
        .score-bar { height: 12px; background: #0f172a; border-radius: 6px; margin: 15px 0; overflow: hidden; }
        .score-fill { height: 100%; border-radius: 6px; }
        .score-fill.high { background: linear-gradient(90deg, #22c55e, #10b981); }
        .score-fill.medium { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
        .score-fill.low { background: linear-gradient(90deg, #ef4444, #dc2626); }
        .signal-item { font-size: 12px; color: #cbd5e1; padding: 6px 0; border-bottom: 1px solid rgba(100, 116, 139, 0.2); }
        .signal-item:last-child { border-bottom: none; }
        .pattern-tag { display: inline-block; background: rgba(233, 30, 99, 0.2); color: #e91e63; padding: 4px 10px; border-radius: 12px; font-size: 11px; margin: 3px; }
        .target-box { background: rgba(56, 189, 248, 0.1); border: 1px solid #38bdf8; border-radius: 8px; padding: 12px; margin-top: 10px; }
        .target-box .title { font-size: 12px; color: #38bdf8; margin-bottom: 8px; }
        .target-box .value { font-size: 18px; font-weight: bold; color: #38bdf8; }
        .volume-section { background: rgba(255,255,255,0.05); padding: 12px; border-radius: 8px; margin-top: 10px; }
        .volume-item { display: flex; justify-content: space-between; font-size: 12px; padding: 3px 0; }
        .footer { text-align: center; padding: 20px; color: #64748b; font-size: 12px; margin-top: 30px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Enhanced Cai Sen Technical Analysis</h1>
            <div class="subtitle">增強版蔡森技術分析 | 基於十二形態與破底翻</div>
            <div class="subtitle">Analysis Date: ''' + datetime.now().strftime("%Y-%m-%d") + '''</div>
            <div style="margin-top: 15px;">
                <span class="methodology-badge">破底翻</span>
                <span class="methodology-badge">W底/M頭</span>
                <span class="methodology-badge">頭肩頂/底</span>
                <span class="methodology-badge">量價背離</span>
                <span class="methodology-badge">測幅計算</span>
            </div>
        </div>
'''

    for period in ['3-month', '6-month', '1-year']:
        result = results.get(period)
        if not result:
            continue

        trend_class = result['trend']
        score = result['score']

        if score >= 80:
            score_class = "high"
            rec_class = "strong_buy"
        elif score >= 65:
            score_class = "high"
            rec_class = "buy"
        elif score >= 50:
            score_class = "medium"
            rec_class = "hold"
        elif score >= 40:
            score_class = "medium"
            rec_class = "watch"
        else:
            score_class = "low"
            rec_class = "sell"

        period_title = period.replace('-', ' ').title()

        html += f'''
        <div class="analysis-card {trend_class}">
            <div class="period-title">{period_title} Analysis</div>
            <div class="price-grid">
                <div class="price-item"><div class="label">Start Price</div><div class="value">${result['start_price']:.2f}</div></div>
                <div class="price-item"><div class="label">Current Price</div><div class="value">${result['current_price']:.2f}</div></div>
                <div class="price-item"><div class="label">Change</div><div class="value" style="color: {'#22c55e' if result['change_pct'] > 0 else '#ef4444'};">{result['change_pct']:+.2f}%</div></div>
                <div class="price-item"><div class="label">Range</div><div class="value">${result['period_low']:.2f}-{result['period_high']:.2f}</div></div>
            </div>
            <div class="price-grid">
                <div class="price-item"><div class="label">Support</div><div class="value" style="color: #22c55e;">${result['support']:.2f}</div></div>
                <div class="price-item"><div class="label">Resistance</div><div class="value" style="color: #ef4444;">${result['resistance']:.2f}</div></div>
            </div>
'''

        # Patterns
        if result['patterns']:
            html += '<div style="margin-top: 10px;">'
            for pattern in result['patterns']:
                html += f'<span class="pattern-tag">{pattern}</span>'
            html += '</div>'

        # Price targets
        if result.get('price_targets'):
            html += '<div class="target-box"><div class="title">測幅目標 (Price Targets)</div>'
            for name, target in result['price_targets'].items():
                html += f'<div class="value">{name}: ${target:.2f}</div>'
            html += '</div>'

        # Volume
        html += f'''
            <div class="volume-section">
                <div class="volume-item"><span class="label">Current Volume</span><span class="value">{result['volume']['current']:.2f}M</span></div>
                <div class="volume-item"><span class="label">Average Volume</span><span class="value">{result['volume']['average']:.2f}M</span></div>
                <div class="volume-item"><span class="label">Volume Ratio</span><span class="value">{result['volume']['ratio']:.2f}x</span></div>
                <div class="volume-item"><span class="label">Volume Trend</span><span class="value" style="color: {'#22c55e' if result['volume']['trend_pct'] > 0 else '#ef4444'};">{result['volume']['trend_pct']:+.1f}%</span></div>
            </div>
            <span class="recommendation {rec_class}">{result['recommendation']}</span>
            <div class="score-bar">
                <div class="score-fill {score_class}" style="width: {min(score, 100)}%"></div>
            </div>
            <div style="text-align: center; color: #94a3b8; font-size: 13px;">Cai Sen Score: {score}/100</div>
            <div style="margin-top: 15px;">
'''
        for signal in result['signals']:
            html += f'<div class="signal-item">• {signal}</div>'

        html += '''
            </div>
        </div>
'''

    html += '''
        <div class="footer">
            <p>本報告採用增強版蔡森技術分析 | Enhanced Cai Sen Technical Analysis</p>
            <p>Based on 蔡森十二形態 + 破底翻 + 量價背離 + 測幅計算</p>
        </div>
    </div>
</body>
</html>
'''

    return html


def main():
    print("=" * 80)
    print("Enhanced Cai Sen Technical Analysis - 增強版蔡森技術分析")
    print("Based on 蔡森 YouTube Teaching: 十二形態 + 破底翻 + 量價背離")
    print("=" * 80)

    # Load data
    data_path = "/workspace/user_input_files/Longyuan 2019-2026.csv"
    print(f"\nLoading data from: {data_path}")
    df = load_stock_data(data_path)
    print(f"Loaded {len(df)} records")
    print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
    print(f"Current price: ${df['Price'].iloc[-1]:.2f}")

    results = {}

    print("\n" + "=" * 80)
    print("Enhanced Cai Sen Analysis - Using 12 Patterns Methodology")
    print("=" * 80)

    # 3-month analysis
    print("\n--- 3-Month Analysis ---")
    result_3m = enhanced_caisen_analysis(df, "3-month", 90)
    if result_3m:
        results["3-month"] = result_3m
        print(f"Trend: {result_3m['trend']}, Price: ${result_3m['current_price']:.2f} ({result_3m['change_pct']:+.2f}%)")
        print(f"Patterns: {', '.join(result_3m['patterns']) if result_3m['patterns'] else 'None'}")
        print(f"Targets: {result_3m.get('price_targets', {})}")
        print(f"Recommendation: {result_3m['recommendation']} (Score: {result_3m['score']})")

    # 6-month analysis
    print("\n--- 6-Month Analysis ---")
    result_6m = enhanced_caisen_analysis(df, "6-month", 180)
    if result_6m:
        results["6-month"] = result_6m
        print(f"Trend: {result_6m['trend']}, Price: ${result_6m['current_price']:.2f} ({result_6m['change_pct']:+.2f}%)")
        print(f"Patterns: {', '.join(result_6m['patterns']) if result_6m['patterns'] else 'None'}")
        print(f"Targets: {result_6m.get('price_targets', {})}")
        print(f"Recommendation: {result_6m['recommendation']} (Score: {result_6m['score']})")

    # 1-year analysis
    print("\n--- 1-Year Analysis ---")
    result_1y = enhanced_caisen_analysis(df, "1-year", 365)
    if result_1y:
        results["1-year"] = result_1y
        print(f"Trend: {result_1y['trend']}, Price: ${result_1y['current_price']:.2f} ({result_1y['change_pct']:+.2f}%)")
        print(f"Patterns: {', '.join(result_1y['patterns']) if result_1y['patterns'] else 'None'}")
        print(f"Targets: {result_1y.get('price_targets', {})}")
        print(f"Recommendation: {result_1y['recommendation']} (Score: {result_1y['score']})")

    # Generate HTML report
    print("\n" + "=" * 80)
    print("GENERATING ENHANCED REPORT")
    print("=" * 80)

    html_content = generate_enhanced_report(df, results)

    output_dir = Path("/workspace/docs")
    output_file = output_dir / "enhanced_caisen_analysis.html"
    output_file.write_text(html_content, encoding="utf-8")
    print(f"\nReport saved to: {output_file}")

    json_file = output_dir / "enhanced_analysis_data.json"
    json_data = {
        "timestamp": datetime.now().isoformat(),
        "methodology": "Enhanced Cai Sen - 12 Patterns + 破底翻",
        "analysis": results
    }
    json_file.write_text(json.dumps(json_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Data saved to: {json_file}")

    return results


if __name__ == "__main__":
    main()
