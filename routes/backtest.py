from fastapi import APIRouter, HTTPException
import asyncio, datetime, random

router = APIRouter()

@router.post("/backtest")
async def run_backtest(strategy_data: dict):
    try:
        ticker = strategy_data.get("ticker", "AAPL")
        strategy = strategy_data.get("strategy", "Moving Average Crossover")

        await asyncio.sleep(2)  # simulate calc

        init_capital = 10000
        equity_curve = [init_capital]
        returns = []

        for i in range(29):
            base = random.uniform(-0.02, 0.025)
            if i > 10 and len(returns) >= 5:
                base += sum(returns[-5:]) * 0.1
            returns.append(base)
            equity_curve.append(max(equity_curve[-1] * (1 + base), init_capital * 0.5))

        final_val = equity_curve[-1]
        pnl = final_val - init_capital

        results = {
            "ticker": ticker.upper(),
            "strategy": strategy,
            "pnl": round(pnl, 2),
            "total_return": round((pnl / init_capital) * 100, 2),
            "trades": random.randint(8, 20),
            "equity_curve": [round(v, 2) for v in equity_curve],
            "max_drawdown": round(random.uniform(5, 15), 2),
            "sharpe_ratio": round(random.uniform(0.8, 2.2), 2),
            "start_date": (datetime.datetime.now() - datetime.timedelta(days=30)).isoformat(),
            "end_date": datetime.datetime.now().isoformat()
        }

        return results

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Backtest error: {str(e)}")
