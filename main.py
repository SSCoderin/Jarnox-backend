

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api import user
from routes import health, historical, websocket, backtest

app = FastAPI(title="Trading Dashboard API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update with frontend URL in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router, prefix="/user", tags=["user"])
app.include_router(health.router, prefix="/api", tags=["health"])
app.include_router(historical.router, prefix="/api", tags=["historical"])
app.include_router(websocket.router, prefix="/ws", tags=["websocket"])
app.include_router(backtest.router, prefix="/api", tags=["backtest"])

@app.get("/")
async def root():
    return {"message": "Trading Dashboard API is running"}

if __name__ == "__main__":
    import uvicorn
    print("Starting Trading Dashboard API...")
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
