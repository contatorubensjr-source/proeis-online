from __future__ import annotations

import asyncio
from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.services.worker import fake_runner
from app.storage.jobs import create_job, get_job, list_jobs

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(title="PROEIS Online")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "title": "PROEIS Online",
        },
    )


@app.post("/jobs")
async def create_new_job(
    convenio: str = Form(...),
    cpa: str = Form(...),
    evento: str = Form(...),
    horario_evento: str = Form(...),
    horario_disparo: str = Form(""),
    data1: str = Form(""),
    data2: str = Form(""),
    data3: str = Form(""),
    data4: str = Form(""),
):
    datas = [d for d in [data1, data2, data3, data4] if d.strip()]
    job = create_job(
        {
            "convenio": convenio,
            "cpa": cpa,
            "evento": evento,
            "horario_evento": horario_evento,
            "horario_disparo": horario_disparo,
            "datas": datas,
        }
    )
    asyncio.create_task(fake_runner(job.id))
    return JSONResponse({"ok": True, "job": job.to_dict()})


@app.get("/jobs")
async def jobs_list():
    return JSONResponse({"jobs": list_jobs()})


@app.get("/jobs/{job_id}")
async def job_detail(job_id: str):
    job = get_job(job_id)
    if not job:
        return JSONResponse({"ok": False, "error": "Job não encontrado."}, status_code=404)
    return JSONResponse({"ok": True, "job": job.to_dict()})
