from fastapi import FastAPI

app = FastAPI(
  title = "AstraRisk Financial API",
  version = "1.0.0",
  description = "API for AstraRisk Financial services"
)

@app.get("/health")
async def health_check():
  return {
    "status": "ok",
    "service": "astrarisk-financial-api"
  }