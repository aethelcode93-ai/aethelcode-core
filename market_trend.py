# Third script for AethelCode
# Checks if a stock price is going up or down compared to yesterday

def check_trend(yesterday_price, today_price):
    if today_price > yesterday_price:
        return "UPWARD TREND"
    elif today_price < yesterday_price:
        return "DOWNWARD TREND"
    else:
        return "NO CHANGE"

# Testing with sample tech stock prices
status = check_trend(180, 195)
print("Market status:", status)
