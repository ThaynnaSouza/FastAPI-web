# main.py
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
import database
import uuid

app = FastAPI()
templates = Jinja2Templates(directory="paginas")
sessions = {}

@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/login")
async def fazer_login(usuario: str = Form(...), senha: str = Form(...)):
    if database.Verifica_login(usuario, senha):
        session_id = str(uuid.uuid4())
        sessions[session_id] = {"usuario": usuario}

        response = RedirectResponse(url="/sucesso", status_code=303)  # ← CORRIGIDO
        response.set_cookie(key="session_id", value=session_id)
        return response
    else:
        return RedirectResponse(url="/falha", status_code=303)

@app.get("/sucesso", response_class=HTMLResponse)  # ← CORRIGIDO
async def login_sucesso(request: Request):  # ← CORRIGIDO
    session_id = request.cookies.get("session_id")
    if not session_id or session_id not in sessions:
        return RedirectResponse(url="/")

    return templates.TemplateResponse("sucesso.html", {  # ← CORRIGIDO
        "request": request,
        "usuario": sessions[session_id]["usuario"]
    })

@app.get("/falha", response_class=HTMLResponse)
async def login_falha(request: Request):
    return templates.TemplateResponse("falha.html", {"request": request})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)


