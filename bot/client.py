from binance.client import Client

class BinanceClient:
    def __init__(self, api_key, api_secret):
        # Enable testnet
        self.client = Client(api_key, api_secret, testnet=True)

        # Set correct futures testnet URL
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
