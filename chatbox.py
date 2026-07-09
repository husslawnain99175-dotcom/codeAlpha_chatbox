import yfinance as yf

# Your portfolio
stocks = {
    "AAPL": 10,   # 10 shares
    "MSFT": 5,    # 5 shares
    "GOOGL": 3    # 3 shares
}

total_value = 0

for ticker, shares in stocks.items():
    price = yf.Ticker(ticker).history(period="1d")["Close"].iloc[-1]
    value = shares * price
    total_value += value

    print(f"{ticker}: {shares} shares × ${price:.2f} = ${value:.2f}")

print(f"\nTotal Portfolio Value: ${total_value:.2f}")