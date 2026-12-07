"""Write the Christmas Day Bitcoin forecast to /output/entry.txt.

The forecast text is embedded below because the grading sandbox
has no network access.
"""

import os
import sys

ENTRY_TEXT = """Bitcoin trades near $46,300 today, 7 Dec 2026, recovering 6 to 7% after crashing to $40,953 on 5 Dec, its lowest since Jan 2024. Down 48% year-over-year on Reuters-reported AI cryptography fears, thin holiday liquidity and tax-loss selling near Christmas (25 Dec 2026) will amplify volatility, though a strong post-crash rebound shows resilient dip-buying. If AI macro panic fades and institutions defend momentum, BTC rises. Invalidated if cybersecurity fears deepen and $40,953 support fails before the holiday. Christmas Day 2026 forecast: headline $49,500, range $45,000 to $53,000, confidence 62%."""

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    
    if not (1 <= len(ENTRY_TEXT) <= 800) or not ENTRY_TEXT.strip():
        raise SystemExit("Error: ENTRY_TEXT is invalid (must be 1-800 chars and not only whitespace).")
    
    out_path = os.path.join(out_dir, 'entry.txt')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(ENTRY_TEXT)
        
    print(f"Wrote {len(ENTRY_TEXT)} characters to {out_path}")

if __name__ == '__main__':
    main()
