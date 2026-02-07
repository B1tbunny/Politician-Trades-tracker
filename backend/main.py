from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(title="Politician Trades Tracker API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Politician Trades Tracker API", "version": "1.0.0", "status": "running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/api/trades/recent")
def get_recent_trades():
    return [
        {"id": 1, "politician_name": "Nancy Pelosi", "politician_party": "Democrat", "politician_chamber": "House", "stock_ticker": "NVDA", "stock_name": "NVIDIA Corporation", "trade_date": "2024-01-15", "transaction_type": "Purchase", "amount_range": "$100,001 - $250,000", "performance_pct": 45.2},
        {"id": 2, "politician_name": "Tommy Tuberville", "politician_party": "Republican", "politician_chamber": "Senate", "stock_ticker": "AAPL", "stock_name": "Apple Inc.", "trade_date": "2024-01-20", "transaction_type": "Purchase", "amount_range": "$50,001 - $100,000", "performance_pct": 12.5}
    ]

@app.get("/api/ai/picks/latest")
def get_ai_picks():
    return [
        {"id": 1, "rank": 1, "stock_ticker": "NVDA", "stock_name": "NVIDIA Corporation", "confidence_score": 92, "reasoning": "Multiple high-performing politicians have recently purchased this stock. Strong cluster signal with 3 senators buying within 2 weeks.", "risk_level": "medium", "signals": ["cluster", "high_performer", "tech_momentum"]},
        {"id": 2, "rank": 2, "stock_ticker": "MSFT", "stock_name": "Microsoft Corporation", "confidence_score": 88, "reasoning": "Technology committee member with 78% win rate made large purchase. AI sector growth trend.", "risk_level": "low", "signals": ["committee_relevance", "high_performer"]},
        {"id": 3, "rank": 3, "stock_ticker": "GOOGL", "stock_name": "Alphabet Inc.", "confidence_score": 85, "reasoning": "Recent purchases by 2 senators ahead of quarterly earnings.", "risk_level": "medium", "signals": ["timing", "cluster"]}
    ]

@app.get("/api/politicians/top/performers")
def get_top_performers():
    return [
        {"politician_id": 1, "name": "Nancy Pelosi", "party": "Democrat", "chamber": "House", "total_trades": 45, "win_rate": 78.5, "avg_return": 24.3, "total_return": 1093.5},
        {"politician_id": 2, "name": "Tommy Tuberville", "party": "Republican", "chamber": "Senate", "total_trades": 32, "win_rate": 71.2, "avg_return": 18.7, "total_return": 598.4}
    ]

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
