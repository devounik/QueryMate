from fastapi import FastAPI

app = FastAPI(title="QueryMate")


@app.get("/health")
def health():
    return {"status": "ok"}
