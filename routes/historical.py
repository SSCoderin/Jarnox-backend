from fastapi import APIRouter, HTTPException
import yfinance as yf
import pandas as pd

router = APIRouter()

@router.get("/historical/{ticker}")
async def get_historical_data(ticker: str, period: str = "1mo", interval: str = "1d"):
    try:
        if not ticker or len(ticker) > 10:
            raise HTTPException(status_code=400, detail="Invalid ticker format")

        data = yf.download(ticker, period=period, interval=interval, progress=False)

        if data.empty:
            raise HTTPException(status_code=404, detail=f"No data found for {ticker}")

        data = data.reset_index()
        formatted = [
            {
                "Date": row['Date'].isoformat() if hasattr(row['Date'], 'isoformat') else str(row['Date']),
                "Open": float(row['Open']) if not pd.isna(row['Open']) else None,
                "High": float(row['High']) if not pd.isna(row['High']) else None,
                "Low": float(row['Low']) if not pd.isna(row['Low']) else None,
                "Close": float(row['Close']) if not pd.isna(row['Close']) else None,
                "Volume": int(row['Volume']) if not pd.isna(row['Volume']) else None,
            }
            for _, row in data.iterrows()
        ]

        return {"ticker": ticker.upper(), "data": formatted, "period": period, "interval": interval, "count": len(formatted)}

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching data: {str(e)}")
