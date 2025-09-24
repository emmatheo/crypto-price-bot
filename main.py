import requests

def get_crypto_price(coin_id, currency="usd"):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies={currency}&include_24hr_change=true"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        price = data[coin_id][currency]
        change = data[coin_id][f"{currency}_24h_change"]
        return price, change
    else:
        print("⚠️ Error fetching data")
        return None, None


def main():
    print("💰 Crypto Price Tracker 💰")
    while True:
        coin = input("Enter crypto (e.g., bitcoin, ethereum) or 'quit' to exit: ").lower()
        if coin == "quit":
            print("👋 Goodbye!")
            break

        price, change = get_crypto_price(coin)
        if price is not None:
            print(f"{coin.capitalize()} price: ${price:,.2f}")
            print(f"24h change: {change:.2f}%\n")


if __name__ == "__main__":
    main()
