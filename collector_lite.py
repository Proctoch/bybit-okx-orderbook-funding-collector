import time
import ccxt
from operator import itemgetter
from datetime import datetime, timezone

# Lite-версия: сбор только по паре BTC/USDT без локального API и Telegram-алертов
bybit = ccxt.bybit({"options": {"defaultType": "swap"}})
okx = ccxt.okx({"options": {"defaultType": "swap"}})
get_price = itemgetter(0)

print("Запущена Lite-версия сборщика (только BTC/USDT)...")

while True:
    now = datetime.now(timezone.utc)
    sym = "BTC/USDT:USDT"
    try:
        ob = bybit.fetch_order_book(sym, limit=5)
        tk_b = bybit.fetch_ticker(sym)
        tk_o = okx.fetch_ticker(sym)

        fb = float(tk_b.get("info", {}).get("fundingRate") or 0)
        fo = float(tk_o.get("info", {}).get("fundingRate") or 0)
        spread = round((fb - fo) * 100, 4)

        best_bid = get_price(ob["bids"].pop(0)) if ob.get("bids") else 0
        best_ask = get_price(ob["asks"].pop(0)) if ob.get("asks") else 0

        print(f"[{now.strftime('%H:%M:%S')} UTC] BTC Bid/Ask: {best_bid}/{best_ask} | Спред фандинга Bybit/OKX: {spread}%")
    except Exception as e:
        print("Ошибка запроса:", e)

    time.sleep(60)
