#!/usr/bin/env python3
import json

# Load transactions
with open('/workspace/data/extended_transactions.json', 'r') as f:
    transactions = json.load(f)

# Calculate performance
total_pnl = 0
wins = 0
losses = 0
trade_count = 0
compound = 1.0

# Pair trades
for i in range(0, len(transactions), 2):
    buy = transactions[i]
    sell = transactions[i+1] if i+1 < len(transactions) else None
    if not buy or not sell or buy['action'] != 'BUY' or sell['action'] != 'SELL':
        continue

    pnl_pct = (sell['price'] - buy['price']) / buy['price'] * 100
    total_pnl += pnl_pct
    trade_count += 1

    r = (sell['price'] - buy['price']) / buy['price']
    compound *= (1 + r)

    if pnl_pct > 0:
        wins += 1
    else:
        losses += 1

months = 100
total_return = (compound - 1) * 100
cagr = ((compound) ** (12/months) - 1) * 100
win_rate = wins / trade_count * 100

print("=== UPDATED PERFORMANCE ===")
print(f"Total Return: {total_return:,.2f}%")
print(f"CAGR: {cagr:.2f}%")
print(f"Win Rate: {win_rate:.1f}%")
print(f"Total Trades: {trade_count}")
print(f"Wins: {wins}, Losses: {losses}")

# Compare with old values (before price change)
old_return = 10065835.0  # +10,065,235%
old_cagr = 298.4
old_winrate = 95.0

print("\n=== COMPARISON ===")
print(f"Old Total Return: {old_return:,.2f}%")
print(f"New Total Return: {total_return:,.2f}%")
print(f"Difference: {(total_return - old_return):,.2f}%")
print(f"\nOld CAGR: {old_cagr:.2f}%")
print(f"New CAGR: {cagr:.2f}%")