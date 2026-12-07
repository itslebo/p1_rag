from fastapi import FastAPI

app = FastAPI(title="IT Knowledge Assistant")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}