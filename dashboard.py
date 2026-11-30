import urllib.request
import json
from datetime import datetime, timedelta

def get_price():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd,zar"
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())
    return data['bitcoin']['usd'], data['bitcoin']['zar']

def get_block_height():
    url = "https://blockchain.info/q/getblockcount"
    with urllib.request.urlopen(url) as response:
        return int(response.read().decode())

print("==========================================")
print("   KUMESHEN'S BITCOIN DASHBOARD - DURBAN  ")
print("==========================================")
print(f"   Date: {datetime.now().strftime('%d %B %Y - %H:%M')}")
print("==========================================\n")

try:
    usd, zar = get_price()
    block = get_block_height()

    print(f"1. LIVE PRICE")
    print(f"   1 BTC = ${usd:,} USD")
    print(f"   1 BTC = R{zar:,} ZAR\n")

    print(f"2. NETWORK")
    print(f"   Current Block: {block:,}\n")

    # Halving
    blocks_to_next = 210000 - (block % 210000)
    days_left = (blocks_to_next * 10) / 60 / 24
    halving_date = datetime.now() + timedelta(days=days_left)
    print(f"3. NEXT HALVING")
    print(f"   Blocks left: {blocks_to_next:,}")
    print(f"   Days left: {days_left:.1f}")
    print(f"   Estimated: {halving_date.strftime('%d %B %Y')}\n")

    print("------------------------------------------")
    print("MENU - What do you want to do?")
    print("1. Convert BTC to Rand")
    print("2. Check a Wallet")
    print("3. Exit")
    print("------------------------------------------")

    choice = input("\nType 1, 2 or 3: ").strip()

    if choice == "1":
        btc = float(input("\nHow much BTC do you have? Example 0.05: "))
        print(f"\n{b tc} BTC = R{btc * zar:,.2f}")
        print(f"{btc} BTC = ${btc * usd:,.2f}")
        if btc >= 1:
            print("WHOLE COINER! Respect!")
        else:
            sats = int(btc * 100000000)
            print(f"That is {sats:,} satoshis!")

    elif choice == "2":
        wallet = input("\nPaste wallet address: ").strip()
        url = f"https://blockchain.info/rawaddr/{wallet}"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read())
        btc_bal = data['final_balance'] / 100000000
        print(f"\nWallet Balance: {btc_bal:.8f} BTC")
        print(f"Worth: R{btc_bal * zar:,.2f}")
        print(f"Transactions: {data['n_tx']}")

    else:
        print("\nThanks for using Kumeshen's Dashboard. Stay stacking!")

except Exception as e:
    print("Could not load dashboard. Check internet and try again.")