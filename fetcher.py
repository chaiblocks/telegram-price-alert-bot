import ccxt
def get_price(symbol, exchange='binance'):
    ex = getattr(ccxt, exchange)()
    ticker = ex.fetch_ticker(symbol)
    return ticker['last']

# Added exchange refresh logic
