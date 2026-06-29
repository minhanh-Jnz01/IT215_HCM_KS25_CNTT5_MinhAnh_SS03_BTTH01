from common.lib import *
from fastapi import FastAPI


app = FastAPI()

@app.get("/health")
def get_health():
    return {
            "message": "Library API is running"
            }

@app.get("/books")
def get_books():
    return books