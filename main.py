from fastapi import FastAPI
from lawyers import router
app = FastAPI()
app.include_router(router)