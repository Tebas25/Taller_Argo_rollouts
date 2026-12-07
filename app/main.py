import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

VERSION = os.getenv("APP_VERSION", "v1")
COLOR = os.getenv("APP_COLOR", "blue")


@app.get("/", response_class=HTMLResponse)
def home():
    return f"""
    <html>
      <body style="background:{COLOR}; color:white; font-family:sans-serif;
                   display:flex; align-items:center; justify-content:center; height:100vh;">
        <h1>Demo Argo Rollouts - Versión {VERSION}</h1>
      </body>
    </html>
    """


@app.get("/version")
def version():
    return {"version": VERSION}


@app.get("/health")
def health():
    return {"status": "ok"}
