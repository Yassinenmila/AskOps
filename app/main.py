from fastapi import FastAPI

app = FastAPI(
    title="AskOps API",
    description="Assistant IT intelligent",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {"message": "Welcome to AskOps API"}