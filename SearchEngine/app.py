from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from search.engine import build_index, SearchEngine

# Build/load the search engine
search_engine: SearchEngine = build_index("data/train.csv")

app = FastAPI(title="Semantic Search Engine")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", include_in_schema=False)
def root():
    from fastapi.responses import FileResponse
    return FileResponse("static/index.html")

@app.get("/search")
def api_search(q: str = Query(..., description="Search query")):
    # Use the length of the full index to get all results
    results = search_engine.search(q, top_k=len(search_engine.index))
    response = [{"text": r["text"], "score": float(r["score"])} for _, r in results.iterrows()]
    return JSONResponse(content=response)
