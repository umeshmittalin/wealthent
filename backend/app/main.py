from fastapi import FastAPI
from .db import init_db
from .routers import clients, recommendations

app = FastAPI(title="WealthGPT Enterprise API")

@app.on_event("startup")
def startup():
    init_db()

app.include_router(clients.router)
app.include_router(recommendations.router)
