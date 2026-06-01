from bot.client import get_client

try:
    client = get_client()

    balance = client.futures_account_balance()

    print("Connected Successfully!")

    for item in balance:
        if item["asset"] == "USDT":
            print("USDT Balance:", item["balance"])

except Exception as e:
    print("Connection Failed")
    print(e)