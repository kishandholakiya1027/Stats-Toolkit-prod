from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Any
import os

from app.statistics import (
    calculate_mode, 
    calculate_all_stats,
    StatisticsError
)

app = FastAPI(title="Statistical Mode Toolkit API")

# Define request/response models
class DataInput(BaseModel):
    data: List[Any]

class ModeOutput(BaseModel):
    modes: List[Any]
    count: int

class QueryInput(BaseModel):
    data: List[Any]
    prompt: str

class QueryOutput(BaseModel):
    answer: str

class StatsOutput(BaseModel):
    size: int
    unique_count: int
    modes: List[Any] = None
    mean: float = None
    median: float = None
    variance: float = None
    std_dev: float = None
    min: float = None
    max: float = None
    q1: float = None
    q3: float = None
    iqr: float = None

@app.post("/api/mode", response_model=ModeOutput)
async def get_mode(input_data: DataInput):
    try:
        modes = calculate_mode(input_data.data)
        return ModeOutput(modes=modes, count=len(modes))
    except (StatisticsError, TypeError) as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        raise HTTPException(status_code=500, detail="An internal server error occurred.")

@app.post("/api/stats", response_model=StatsOutput)
async def get_all_stats(input_data: DataInput):
    try:
        return calculate_all_stats(input_data.data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to calculate stats: {str(e)}")

@app.post("/api/query", response_model=QueryOutput)
async def query_dataset(input_data: QueryInput):
    try:
        from app.statistics import process_prompt
        answer = process_prompt(input_data.data, input_data.prompt)
        return QueryOutput(answer=answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail="An error occurred while processing your query.")

# Serve the UI
# We'll create the 'static' directory and put 'index.html' there
@app.get("/")
async def read_index():
    return FileResponse("static/index.html")

# Mount static files (for css/js if separated)
if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
