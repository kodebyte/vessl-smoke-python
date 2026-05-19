import os
import sys
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"app": "vessl-smoke-python", "python": sys.version.split()[0], "db_host": os.getenv("DB_HOST", "(unset)")}

@app.get("/up")
def up():
    return "ok"
