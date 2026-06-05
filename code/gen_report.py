#!/usr/bin/env python3
"""Generate HTML report from backtest results"""
import json
from collections import defaultdict
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"

with open(DATA_DIR / 'hsi_bluechip_backtest_corrected.json') as f:
    data = json.load(f)

summary = data['summary']
results = data['monthly_results']
sel_stats = data['selection_stats']

months = [r['month'] for r in results]
cumulative = [r['cumulative'] for r in results]
port_returns = [r['port_ret'] for r in results]

years_data = defaultdict(list)
for r in results:
    years_data[r['month'][:4]].append(r)

yearly_rows = ""
for year in sorted(years_data.keys()):
    yd = years_data[year]
    year_start_cum = yd[0]['cumulative'] / (1 + yd[0]['port_ret'] / 100)
    year_ret = (yd[-1]['cumulative'] / year_start_cum - 1) * 100
    wins = sum(1 for r in yd if r['port_ret'] > 0)
    best = max(yd, key=lambda x: x['port_ret'])
    worst = min(yd, key=lambda x: x['port_ret'])
    color = '#22c55e' if year_ret > 0 else '#ef4444'
    yearly_rows += f'<tr><td><strong>{year}</strong></td><td style="color:{color};font-weight:700">{year_ret:+.1f}%</td><td>{wins}/{len(yd)}</td><td>{best["month"]} ({best["port_ret"]:+.1f}%)</td><td>{worst["month"]} ({worst["port_ret"]:+.1f}%)</td></tr>\n'

monthly_rows = ""
for r in results:
    pc = '#22c55e' if r['port_ret'] > 0 else '#ef4444'
    monthly_rows += f'<tr><td>{r["month"]}</td><td>{r["prev_top1"]}({r["prev_top1_ret"]:+.1f}%) + {r["prev_top2"]}({r["prev_top2_ret"]:+.1f}%)</td><td>{r["top1"]} ${r["top1_buy"]:.1f}→${r["top1_sell"]:.1f} ({r["top1_ret"]:+.1f}%)</td><td>{r["top2"]} ${r["top2_buy"]:.1f}→${r["top2_sell"]:.1f} ({r["top2_ret"]:+.1f}%)</td><td style="color:{pc};font-weight:700">{r["port_ret"]:+.2f}%</td><td>{r["cumulative"]:.1f}%</td></tr>\n'

leaderboard_rows = ""
top_stocks = sorted(sel_stats.items(), key=lambda x: x[1]['count'], reverse=True)[:15]
for name, info in top_stocks:
    ac = '#22c55e' if info['avg_ret'] > 0 else '#ef4444'
    bar_w = min(info['count'] / 18 * 100, 100)
    leaderboard_rows += f'<tr><td><strong>{name}</strong></td><td>{info["count"]}</td><td style="color:{ac};font-weight:600">{info["avg_ret"]:+.2f}%</td><td><div style="background:linear-gradient(90deg,#3b82f6 {bar_w}%,transparent {bar_w}%);height:18px;border-radius:4px;min-width:4px"></div></td></tr>\n'

drawdown = []
peak = 0
for r in results:
    if r['cumulative'] > peak: peak = r['cumulative']
    dd = (r['cumulative'] - peak) / peak * 100
    drawdown.append(round(dd, 2))

streaks = []
current_streak = 0
for r in results:
    if r['port_ret'] > 0:
        current_streak = current_streak + 1 if current_streak > 0 else 1
    else:
        current_streak = current_streak - 1 if current_streak < 0 else -1
    streaks.append(current_streak)
max_win_streak = max(streaks) if streaks else 0
max_loss_streak = abs(min(streaks)) if streaks else 0

yearly_chart = {}
for y, r2 in years_data.items():
    year_start = r2[0]['cumulative'] / (1 + r2[0]['port_ret'] / 100)
    yearly_chart[y] = round((r2[-1]['cumulative'] / year_start - 1) * 100, 1)

# Chart data as JSON strings
months_json = json.dumps(months)
cum_json = json.dumps(cumulative)
ret_json = json.dumps(port_returns)
dd_json = json.dumps(drawdown)
sn_json = json.dumps([s[0] for s in top_stocks])
sc_json = json.dumps([s[1]['count'] for s in top_stocks])
sr_json = json.dumps([s[1]['avg_ret'] for s in top_stocks])
yc_json = json.dumps(yearly_chart)

ret_class = 'p' if summary['total_return'] > 0 else 'n'
ann_class = 'p' if summary['annual_return'] > 0 else 'n'

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>HSI Blue Chip Momentum Rotation Backtest</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.7/dist/chart.umd.min.js"></script>
<style>
:root{{--bg:#0f172a;--s:#1e293b;--s2:#334155;--b:#475569;--t:#e2e8f0;--t2:#94a3b8;--a:#3b82f6;--g:#22c55e;--r:#ef4444}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:var(--bg);color:var(--t);font-family:'Inter',-apple-system,sans-serif;padding:24px}}
.c{{max-width:1400px;margin:0 auto}}
h1{{font-size:28px;margin-bottom:4px}}.sub{{color:var(--t2);margin-bottom:32px;font-size:14px}}
.g{{display:grid;gap:16px;margin-bottom:24px}}.g4{{grid-template-columns:repeat(4,1fr)}}.g2{{grid-template-columns:repeat(2,1fr)}}
@media(max-width:900px){{.g4{{grid-template-columns:repeat(2,1fr)}}}}@media(max-width:600px){{.g4,.g2{{grid-template-columns:1fr}}}}
.cd{{background:var(--s);border:1px solid var(--b);border-radius:12px;padding:20px}}
.cd h3{{color:var(--t2);font-size:12px;text-transform:uppercase;letter-spacing:1px;margin-bottom:8px}}
.cd .v{{font-size:32px;font-weight:800}}.cd .d{{color:var(--t2);font-size:13px;margin-top:4px}}
.p{{color:var(--g)}}.n{{color:var(--r)}}
.cc{{background:var(--s);border:1px solid var(--b);border-radius:12px;padding:24px;margin-bottom:24px}}
.cc h2{{font-size:18px;margin-bottom:16px}}
table{{width:100%;border-collapse:collapse;font-size:13px}}
th{{background:var(--s2);color:var(--t2);text-transform:uppercase;font-size:11px;letter-spacing:1px;padding:10px 12px;text-align:left;position:sticky;top:0}}
td{{padding:8px 12px;border-bottom:1px solid var(--b)}}tr:hover td{{background:rgba(59,130,246,.05)}}
.tw{{max-height:600px;overflow-y:auto;border-radius:8px;border:1px solid var(--b)}}
.sb{{background:var(--s);border:1px solid var(--a);border-radius:12px;padding:20px;margin-bottom:24px}}
.sb h2{{color:var(--a);margin-bottom:8px}}.sb p{{color:var(--t2);line-height:1.7}}
.ft{{text-align:center;color:var(--t2);font-size:12px;margin-top:40px;padding-top:20px;border-top:1px solid var(--b)}}
canvas{{max-height:400px}}
</style></head><body><div class="c">

<h1>📊 HSI Blue Chip Momentum Rotation Backtest</h1>
<p class="sub">Select top 2 by <strong>previous month's return</strong> → buy open → sell close | {summary['period']} | {summary['stocks_tracked']} stocks | Unadjusted prices</p>

<div class="sb"><h2>📐 Strategy Rules</h2><p>
<strong>Universe:</strong> {summary['stocks_tracked']} HSI blue chip constituents<br>
<strong>Signal:</strong> Rank all stocks by previous month's return (open→close)<br>
<strong>Selection:</strong> Pick the top 2 performers from the <em>previous</em> month<br>
<strong>Execution:</strong> Buy both at equal weight at this month's open, sell at this month's close<br>
<strong>Rebalance:</strong> Monthly rotation — no transaction costs or slippage</p></div>

<div class="g g4">
<div class="cd"><h3>Total Return</h3><div class="v {ret_class}">{summary['total_return']:+.1f}%</div><div class="d">$100 → ${summary['final_value']:.1f}</div></div>
<div class="cd"><h3>Annualized Return</h3><div class="v {ann_class}">{summary['annual_return']:+.1f}%</div><div class="d">{summary['months']} months</div></div>
<div class="cd"><h3>Win Rate</h3><div class="v">{summary['win_rate']:.1f}%</div><div class="d">Streak: {max_win_streak}W / {max_loss_streak}L</div></div>
<div class="cd"><h3>Max Drawdown</h3><div class="v n">{summary['max_drawdown']:.1f}%</div><div class="d">Sharpe: {summary['sharpe_ratio']:.2f}</div></div>
</div>

<div class="g g2">
<div class="cc"><h2>📈 Cumulative Return</h2><canvas id="c1"></canvas></div>
<div class="cc"><h2>📊 Monthly Returns</h2><canvas id="c2"></canvas></div>
</div>
<div class="g g2">
<div class="cc"><h2>📉 Drawdown</h2><canvas id="c3"></canvas></div>
<div class="cc"><h2>📅 Yearly Performance</h2><canvas id="c4"></canvas></div>
</div>

<div class="cc"><h2>📅 Yearly Summary</h2><div class="tw"><table>
<thead><tr><th>Year</th><th>Return</th><th>Win Rate</th><th>Best</th><th>Worst</th></tr></thead>
<tbody>{yearly_rows}</tbody></table></div></div>

<div class="g g2">
<div class="cc"><h2>🏆 Stock Leaderboard</h2><div class="tw" style="max-height:400px"><table>
<thead><tr><th>Stock</th><th>×</th><th>Avg Ret</th><th></th></tr></thead>
<tbody>{leaderboard_rows}</tbody></table></div></div>
<div class="cc"><h2>🎯 Selection Frequency</h2><canvas id="c5"></canvas></div>
</div>

<div class="cc"><h2>📋 Monthly Detail ({summary['months']} months)</h2><div class="tw" style="max-height:500px"><table>
<thead><tr><th>Month</th><th>Signal (prev)</th><th>Top 1 Exec</th><th>Top 2 Exec</th><th>Port%</th><th>Cum%</th></tr></thead>
<tbody>{monthly_rows}</tbody></table></div></div>

<div class="ft">HSI Blue Chip Momentum Rotation Backtest · {summary['period']} · Yahoo Finance unadjusted prices</div>
</div>

<script>
var M={months_json};
var C={cum_json};
var P={ret_json};
var D={dd_json};
var SN={sn_json};
var SC={sc_json};
var SR={sr_json};
var YC={yc_json};
Chart.defaults.color='#94a3b8';
Chart.defaults.borderColor='#334155';
new Chart(document.getElementById('c1'),{{type:'line',data:{{labels:M,datasets:[{{label:'Cumulative',data:C,borderColor:'#3b82f6',backgroundColor:'rgba(59,130,246,.08)',fill:true,tension:.3,pointRadius:2,pointHoverRadius:6}},{{label:'Baseline',data:M.map(function(){{return 100}}),borderColor:'#475569',borderDash:[5,5],pointRadius:0}}]}},options:{{responsive:true,plugins:{{legend:{{display:false}},tooltip:{{callbacks:{{label:function(c){{return c.parsed.y.toFixed(1)+'%'}}}}}}}},scales:{{x:{{ticks:{{maxTicksLimit:12}}}},y:{{ticks:{{callback:function(v){{return v+'%'}}}}}}}}}}}});
new Chart(document.getElementById('c2'),{{type:'bar',data:{{labels:M,datasets:[{{data:P,backgroundColor:P.map(function(v){{return v>=0?'rgba(34,197,94,.7)':'rgba(239,68,68,.7)'}}),borderRadius:3}}]}},options:{{responsive:true,plugins:{{legend:{{display:false}}}},scales:{{x:{{ticks:{{maxTicksLimit:12}}}},y:{{ticks:{{callback:function(v){{return v+'%'}}}}}}}}}}}});
new Chart(document.getElementById('c3'),{{type:'line',data:{{labels:M,datasets:[{{data:D,borderColor:'#ef4444',backgroundColor:'rgba(239,68,68,.1)',fill:true,tension:.3,pointRadius:2}}]}},options:{{responsive:true,plugins:{{legend:{{display:false}}}},scales:{{x:{{ticks:{{maxTicksLimit:12}}}},y:{{ticks:{{callback:function(v){{return v+'%'}}}},max:0}}}}}}}});
new Chart(document.getElementById('c4'),{{type:'bar',data:{{labels:Object.keys(YC),datasets:[{{data:Object.values(YC),backgroundColor:Object.values(YC).map(function(v){{return v>=0?'rgba(34,197,94,.7)':'rgba(239,68,68,.7)'}}),borderRadius:6}}]}},options:{{responsive:true,plugins:{{legend:{{display:false}}}},scales:{{y:{{ticks:{{callback:function(v){{return v+'%'}}}}}}}}}}}});
new Chart(document.getElementById('c5'),{{type:'bar',data:{{labels:SN,datasets:[{{data:SC,backgroundColor:SR.map(function(v){{return v>=0?'rgba(59,130,246,.7)':'rgba(239,68,68,.7)'}}),borderRadius:4}}]}},options:{{responsive:true,indexAxis:'y',plugins:{{legend:{{display:false}}}},scales:{{x:{{beginAtZero:true}}}}}}}});
</script></body></html>"""

out = Path(__file__).parent.parent / 'hsi_backtest_report.html'
with open(out, 'w', encoding='utf-8') as f:
    f.write(html)
print(f"✅ Report: {out} ({len(html):,} bytes)")
