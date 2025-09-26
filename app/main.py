import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.exceptions import HTTPException
import os

from app.router import authRouter, customerRouter

app = FastAPI()

app.include_router(authRouter.router, prefix="/auth", tags=["Auth"])
app.include_router(customerRouter.router, prefix="/customers", tags=["Customers"])

app.mount("/static", StaticFiles(directory="./frontend/static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def login_page():
    index_html_path = "./frontend/login.html"
    if not os.path.exists(index_html_path):
        raise HTTPException(status_code=404, detail="login.html not found")
    with open(index_html_path, "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True, workers=1)