# Risk Manager - Prop Trading Tool

A dynamic risk management system designed for proprietary traders. Automatically adjusts position sizing based on losses and recovery progress to protect capital and maximize profitability.

## Features

✅ **Dynamic Risk Scaling**
- Automatically cuts risk in half after each loss
- Restores risk once you recover 50% of the loss
- Ignores small losses (< 20% of base risk) to avoid overreaction

✅ **Real-Time Tracking**
- Monitors cumulative P&L and account balance
- Calculates drawdown in real-time
- Detects max drawdown breach (account closure)

✅ **Persistent State**
- Saves session state to JSON file
- Load previous session instantly
- Resume trading without losing progress

✅ **Batch Processing**
- Import trades from CSV (broker statements)
- Process entire trading sessions automatically
- Flexible column name mapping

## How It Works

### Risk Adjustment Logic

```
Loss (-$300) → Risk cuts from $300 to $150
Recovery ($150 profit) → Risk restores to $300
New Loss (-$150) → Risk cuts from $300 to $150
Recovery ($75 profit) → Risk restores to $150
```

**Key Rules:**
1. **On Loss:** Risk is cut in half (only if loss exceeds threshold of $60)
2. **On Recovery:** When profit = 50% of the loss, risk is restored
3. **In Profit:** No risk adjustment (no increase)
4. **Account Blown:** Stops trading if cumulative P&L ≤ -$1500

## Quick Start

### Setup
```bash
cd /Users/victorkostin/Desktop/riskmanager
bash run.sh
```

### Manual Trade Entry
```python
>>> update_risk(-300)  # You lost $300
>>> print(f"Risk: {current_risk}, P&L: {cumulative_pnl}")
Risk: 150.0, P&L: -300
```

### Save & Load State
```python
>>> save_state()          # Save current session
>>> exit()
# Next session:
>>> load_state()          # Resume from last save
```

### Batch Import from CSV
```python
>>> import_trades_csv('trades.csv', pnl_column='Profit/Loss')
```

## Configuration

Edit `risktool.py`:
```python
base_risk = 300           # Initial position size
balance_size = 25000      # Starting account balance
max_drawdown = 1500       # Account closure threshold
min_loss_threshold = 60   # Minimum loss to trigger risk cut (20% of base_risk)
```

## Variables Tracked

| Variable | Meaning |
|----------|---------|
| `current_risk` | Current position size |
| `cumulative_pnl` | Total profit/loss |
| `actual_balance` | Current account value |
| `drawdown` | Current cumulative drawdown |
| `last_loss` | Size of most recent loss |
| `recovery` | Profit accumulated since last loss |

## Testing

Test with realistic 50/50 win/loss ratio:
```bash
python3 risktool.py
```

Output example:
```
Trade 1: -300 → Risk: 300.0 → 150.0 | P&L: -300 | Balance: 24700
Trade 2: +150 → Risk: 150.0 → 300.0 | P&L: -150 | Balance: 24850
Trade 3: -100 → Risk: 300.0 → 150.0 | P&L: -250 | Balance: 24750
```

## Use Cases

- **Daily Session Tracking:** Load morning state, process trades, save at close
- **Multi-Day Trading:** Persistent state survives restarts
- **CSV Import:** Batch process entire trade history from broker
- **Strategy Testing:** Simulate win/loss scenarios

## Example Workflow

```python
# Monday morning
>>> load_state()  # Load Friday's state

# Process trades throughout the day
>>> update_risk(-200)
>>> update_risk(100)
>>> update_risk(250)

# End of day
>>> print(f"Final Risk: {current_risk}, P&L: {cumulative_pnl}")
>>> save_state()
>>> exit()

# Tuesday morning
>>> load_state()  # Resume with Monday's state
```

## Files

- `risktool.py` - Main risk management engine
- `run.sh` - Quick launch script (auto-loads previous state)
- `risk_state.json` - Persistent state storage

## Requirements

- Python 3.6+
- No external dependencies (uses only built-in modules)

## Author

Victor Kostin - Proprietary Trader & Developer

---

**Disclaimer:** This tool is for educational purposes. Always validate your risk management strategy with your broker and compliance guidelines.
