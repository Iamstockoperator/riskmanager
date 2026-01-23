import json
import csv

def save_state(filename='risk_state.json'):
    """Save current state to JSON file"""
    global current_risk, cumulative_pnl, actual_balance, last_loss, recovery, drawdown, previous_risk
    state = {
        'current_risk': current_risk,
        'cumulative_pnl': cumulative_pnl,
        'actual_balance': actual_balance,
        'last_loss': last_loss,
        'recovery': recovery,
        'drawdown': drawdown,
        'previous_risk': previous_risk
    }
    with open(filename, 'w') as f:
        json.dump(state, f, indent=2)
    print(f"State saved to {filename}")

def load_state(filename='risk_state.json'):
    """Load state from JSON file"""
    global current_risk, cumulative_pnl, actual_balance, last_loss, recovery, drawdown, previous_risk
    try:
        with open(filename, 'r') as f:
            state = json.load(f)
        current_risk = state['current_risk']
        cumulative_pnl = state['cumulative_pnl']
        actual_balance = state['actual_balance']
        last_loss = state['last_loss']
        recovery = state['recovery']
        drawdown = state['drawdown']
        previous_risk = state['previous_risk']
        print(f"State loaded from {filename}")
    except FileNotFoundError:
        print(f"No saved state found. Starting fresh.")

def import_trades_csv(csv_file, pnl_column='Profit/Loss'):
    """Import trades from CSV and process through risk manager"""
    print(f"\n=== IMPORTING TRADES FROM {csv_file} ===\n")
    try:
        with open(csv_file, 'r') as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader, 1):
                try:
                    trade_pnl = float(row[pnl_column])
                    update_risk(trade_pnl)
                    print(f"Trade {i}: {trade_pnl:+.2f} → Risk: {current_risk:.1f} | P&L: {cumulative_pnl:+.2f} | Balance: {actual_balance}")
                    if cumulative_pnl <= -max_drawdown:
                        print("⚠️  ACCOUNT BLOWN - Max drawdown exceeded")
                        break
                except ValueError:
                    print(f"Skip row {i}: Invalid P&L value")
    except FileNotFoundError:
        print(f"CSV file '{csv_file}' not found!")

base_risk = 300 
balance_size = 25000
max_drawdown = 1500 
min_loss_threshold = base_risk * 0.2  # Only cut risk on losses > $60

actual_balance = balance_size 
current_risk = base_risk    # Risk with no previous losses
previous_risk = base_risk   # Risk from previous trade
drawdown = 0
last_loss = 0
recovery = 0                # profit since last loss 
cumulative_pnl = 0          # Total profit tracked

def update_risk(last_trade_result):
    global current_risk, drawdown, last_loss, recovery, cumulative_pnl, actual_balance, previous_risk

    if last_trade_result < 0:
        loss_amount = abs(last_trade_result)
        
        # Only count as "real loss" if it exceeds threshold
        if loss_amount >= min_loss_threshold:
            last_loss = loss_amount
            drawdown += loss_amount
            recovery = 0
            
            cumulative_pnl += last_trade_result
            actual_balance += last_trade_result
            previous_risk = current_risk
            current_risk = current_risk / 2  # Cut risk in half
        else:
            # Small loss, ignore for risk management
            cumulative_pnl += last_trade_result
            actual_balance += last_trade_result
    elif last_trade_result > 0:
        cumulative_pnl += last_trade_result
        actual_balance += last_trade_result
        
        # If there's an active loss to recover from, track recovery
        if last_loss > 0:
            recovery += last_trade_result
            drawdown = max(0, drawdown - last_trade_result)
        # else: in profit with no active loss, nothing to recover
    # else: Zero trade result - no change needed

    if cumulative_pnl <= -max_drawdown:
        print("ACCOUNT BLOWN - PAY TO PLAY")    # Prop firm blowup drawdown 
    if recovery >= (last_loss * 0.5) and last_loss > 0:
        current_risk = previous_risk
        recovery = 0 
        last_loss = 0



# ===== READY FOR REAL TRADING =====
if __name__ == "__main__":
    print("Risk Manager Ready!")
    print(f"Starting Balance: {actual_balance}")
    print(f"Base Risk: {base_risk}")
    print(f"Max Drawdown: {max_drawdown}\n")
    print("Usage Examples:")
    print("  load_state()  # Load previous session")
    print("  update_risk(-300)  # Process a loss")
    print("  update_risk(150)  # Process a win")
    print("  print(f'Risk: {current_risk}, P&L: {cumulative_pnl}')")
    print("  save_state()  # Save current state")
    print("  import_trades_csv('trades.csv')  # Import from CSV")
