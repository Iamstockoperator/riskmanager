#!/bin/bash
cd /Users/victorkostin/Desktop/riskmanager
python3 << 'EOF'
import json

# Load saved state if it exists
try:
    with open('risk_state.json', 'r') as f:
        state = json.load(f)
    print("✓ State loaded from previous session")
    print(f"  Current Risk: {state['current_risk']}")
    print(f"  P&L: {state['cumulative_pnl']:+d}")
    print(f"  Balance: {state['actual_balance']}")
except FileNotFoundError:
    print("✓ Starting fresh (no saved state)")

# Now start interactive session with risktool
exec(open('risktool.py').read())
EOF
