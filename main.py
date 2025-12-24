from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import uuid
import requests

app = FastAPI()

# Templates & static files
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

N8N_WEBHOOK_URL = "https://mamunur66.app.n8n.cloud/webhook-test/9efd598e-439f-4c91-a35a-923ae995a038"

@app.get("/", response_class=HTMLResponse)
def read_form(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/submit", response_class=HTMLResponse)
def submit_form(
    request: Request,
    email: str = Form(...),
    article_url: str = Form(...)
):
    session_id = str(uuid.uuid4())

    payload = {
        "email": email,
        "article_url": article_url,
        "session_id": session_id
    }

    try:
        requests.post(N8N_WEBHOOK_URL, json=payload, timeout=10)
        message = "✅ Article submitted successfully! Check your email soon."
    except Exception:
        message = "❌ Failed to send article to processing pipeline."

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "message": message
        }
    )
