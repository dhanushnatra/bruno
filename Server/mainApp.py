from fastapi import FastAPI
from .routers import build,ask,cvr_ltr
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(build.router)
app.include_router(ask.router)
app.include_router(cvr_ltr.router)
@app.get("/")
async def read_root():
    return {"Hello": "World"}