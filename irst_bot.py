import yfinance as yf

# 1. Define the target
ticker = "mazdock.NS" 

# 2. Fetch data (The "Mars" Action)
print(f"Downloading data for {ticker}...")
# 2. Fetch data (Corrected 'interval')
print(f"Downloading data for {ticker}...")
data = yf.download(ticker, period="6mo", interval="1d")

# 3. Show me the money
print("\n--- PRICE ACTION ---")
print(data.tail())

# 4. Simple Analysis
current_price = data['Close'].iloc[-1].item()
print(f"\nCurrent Price: {current_price:.2f}")

# 5. Calculate the Average
average_price = data['Close'].mean().item()
print(f"Average Price (6 Months): {average_price:.2f}")

# 6. The Logic (This is where the indentation matters!)
if current_price > average_price:
    # These lines MUST have 4 spaces (Tab) at the start
    print("RESULT: BULLISH 🚀 (Price is above average)")
    print("Action: LOOK FOR BUYS")
else:
    # These lines MUST have 4 spaces (Tab) at the start
    print("RESULT: BEARISH 📉 (Price is below average)")
    print("Action: LOOK FOR SELLS")
