from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from slotmachine_logic import play_round, stats

app = FastAPI(title="Slot Machine API (Advanced Mode)")

app.mount("/assets", StaticFiles(directory="dist/assets"), name="assets")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class SpinRequest(BaseModel):
    balance: int
    bet: int
    lines: int

@app.post("/spin")
def spin(req: SpinRequest):
    return play_round(req.balance, req.bet, req.lines)

@app.get("/rules")
def rules():
    return {
        "description": "Match symbols on enabled rows or diagonals. Wild 🃏 substitutes anything.",
        "symbols": {
            "🍒": "Low tier",
            "🍋": "Medium tier",
            "🍇": "Strong tier",
            "🔔": "High tier",
            "⭐": "Jackpot tier",
            "🃏": "Wild symbol"
        },
        "payout_formula": "Winnings = Symbol Value × Bet",
        "winning_lines": "You can win on enabled rows (1..lines) + 2 diagonals",
        "bet_limits": {
            "min_bet": 500,
            "max_bet": 10000
        }
    }

@app.get("/stats")
def get_stats():
    return stats

@app.get("/")
def root():
    return {"status": "ok", "message": "Slot Machine API (Advanced Mode) Running"}

@app.get("/{full_path:path}")
def serve_frontend(full_path: str):
    return FileResponse("dist/index.html")

