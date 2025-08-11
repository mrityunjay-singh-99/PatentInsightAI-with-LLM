# app.py
from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from summarizer import summarize_by_ucid


app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Patent summarizer is running."}

@app.get("/summarize")
def summarize(ucid: str = Query(..., description="Enter the patent UCID")):
    try:
        summary = summarize_by_ucid(ucid)
        return JSONResponse(content={"ucid": ucid, "summary": summary})
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)},
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
