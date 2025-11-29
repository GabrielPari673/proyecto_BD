from fastapi import FastAPI, Request, Form, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from auth import auth_system
from database import db
import create_test_users
import webbrowser
import threading
import time
import uvicorn

app = FastAPI(title="Fast Food System")

# Montar archivos estáticos y templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Sesiones simples (en memoria)
sessions = {}

def get_current_user(request: Request):
    session_id = request.cookies.get("session_id")
    if session_id and session_id in sessions:
        return sessions[session_id]
    return None

def open_browser():
    """Función para abrir el navegador automáticamente"""
    def _open():
        time.sleep(2)  # Esperar 2 segundos para que el servidor arranque
        webbrowser.open("http://localhost:8000")
    
    threading.Thread(target=_open, daemon=True).start()

@app.on_event("startup")
async def startup_event():
    print("🍔 Iniciando Fast Food System...")
    print("📊 Creando usuarios de prueba...")
    create_test_users.create_test_users()
    print("✅ Sistema listo!")
    print("🌐 Abriendo navegador automáticamente...")
    open_browser()

@app.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
async def login(request: Request, username: str = Form(...), password: str = Form(...)):
    success, message, user_info = auth_system.authenticate(username, password)
    
    if success:
        import uuid
        session_id = str(uuid.uuid4())
        sessions[session_id] = user_info
        
        response = RedirectResponse(url="/dashboard", status_code=303)
        response.set_cookie(key="session_id", value=session_id)
        return response
    else:
        return templates.TemplateResponse("login.html", {
            "request": request, 
            "error": message
        })

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request, user: dict = Depends(get_current_user)):
    if not user:
        return RedirectResponse(url="/")
    
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "user": user
    })

@app.get("/admin")
async def admin_panel(request: Request, user: dict = Depends(get_current_user)):
    if not user or user['rol'] != 'administrador':
        raise HTTPException(status_code=403, detail="Acceso denegado")
    
    return templates.TemplateResponse("admin.html", {
        "request": request,
        "user": user
    })

@app.get("/cajero")
async def cajero_panel(request: Request, user: dict = Depends(get_current_user)):
    if not user or user['rol'] != 'cajero':
        raise HTTPException(status_code=403, detail="Acceso denegado")
    
    return templates.TemplateResponse("cajero.html", {
        "request": request,
        "user": user
    })

@app.get("/cocinero")
async def cocinero_panel(request: Request, user: dict = Depends(get_current_user)):
    if not user or user['rol'] != 'cocinero':
        raise HTTPException(status_code=403, detail="Acceso denegado")
    
    return templates.TemplateResponse("cocinero.html", {
        "request": request,
        "user": user
    })

@app.get("/cliente")
async def cliente_panel(request: Request, user: dict = Depends(get_current_user)):
    if not user or user['rol'] != 'cliente':
        raise HTTPException(status_code=403, detail="Acceso denegado")
    
    return templates.TemplateResponse("cliente.html", {
        "request": request,
        "user": user
    })

@app.post("/logout")
async def logout(request: Request):
    session_id = request.cookies.get("session_id")
    if session_id in sessions:
        del sessions[session_id]
    
    response = RedirectResponse(url="/")
    response.delete_cookie("session_id")
    return response

# Crear templates básicos para los paneles
@app.get("/admin.html", response_class=HTMLResponse)
async def admin_template(request: Request, user: dict = Depends(get_current_user)):
    if not user or user['rol'] != 'administrador':
        raise HTTPException(status_code=403, detail="Acceso denegado")
    
    return templates.TemplateResponse("admin.html", {
        "request": request,
        "user": user
    })

@app.get("/cajero.html", response_class=HTMLResponse)
async def cajero_template(request: Request, user: dict = Depends(get_current_user)):
    if not user or user['rol'] != 'cajero':
        raise HTTPException(status_code=403, detail="Acceso denegado")
    
    return templates.TemplateResponse("cajero.html", {
        "request": request,
        "user": user
    })

@app.get("/cocinero.html", response_class=HTMLResponse)
async def cocinero_template(request: Request, user: dict = Depends(get_current_user)):
    if not user or user['rol'] != 'cocinero':
        raise HTTPException(status_code=403, detail="Acceso denegado")
    
    return templates.TemplateResponse("cocinero.html", {
        "request": request,
        "user": user
    })

@app.get("/cliente.html", response_class=HTMLResponse)
async def cliente_template(request: Request, user: dict = Depends(get_current_user)):
    if not user or user['rol'] != 'cliente':
        raise HTTPException(status_code=403, detail="Acceso denegado")
    
    return templates.TemplateResponse("cliente.html", {
        "request": request,
        "user": user
    })

if __name__ == "__main__":
    print("🚀 Iniciando servidor FastAPI...")
    print("📢 El sistema se abrirá automáticamente en tu navegador")
    print("⏳ Por favor espera unos segundos...")
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")