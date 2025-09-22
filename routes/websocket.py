from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from core.manager import manager
import yfinance as yf
import datetime, random, asyncio, json

router = APIRouter()

@router.websocket("/live-feed/{ticker}")
async def live_data_websocket(websocket: WebSocket, ticker: str):
    await manager.connect(websocket, ticker)

    try:
        if not ticker or len(ticker) > 10:
            await websocket.send_text(json.dumps({"error": "Invalid ticker format"}))
            return

        try:
            hist = yf.download(ticker, period="5d", interval="1d", progress=False)
            last_price = float(hist['Close'].iloc[-1]) if not hist.empty else 100.0
        except:
            last_price = 100.0

        await websocket.send_text(json.dumps({
            "ticker": ticker.upper(),
            "price": round(last_price, 2),
            "timestamp": datetime.datetime.now().isoformat(),
            "change": 0.0,
            "change_percent": 0.0
        }))

        prev = last_price

        while True:
            change_percent = random.uniform(-0.002, 0.002)
            change_amt = last_price * change_percent
            last_price = max(last_price + change_amt, 0.01)

            diff = last_price - prev
            diff_pct = (diff / prev) * 100 if prev else 0

            await websocket.send_text(json.dumps({
                "ticker": ticker.upper(),
                "price": round(last_price, 2),
                "timestamp": datetime.datetime.now().isoformat(),
                "change": round(diff, 2),
                "change_percent": round(diff_pct, 2),
                "volume": random.randint(1000, 10000)
            }))

            prev = last_price
            await asyncio.sleep(random.uniform(1, 2))

    except WebSocketDisconnect:
        print(f"WebSocket disconnected: {ticker}")
    finally:
        manager.disconnect(ticker)
