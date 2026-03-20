from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime
from threading import Lock
from typing import Dict, List
from uuid import uuid4


@dataclass
class Job:
    id: str
    created_at: str
    status: str
    convenio: str
    cpa: str
    evento: str
    horario_evento: str
    horario_disparo: str
    datas: List[str] = field(default_factory=list)
    logs: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)


_lock = Lock()
_jobs: Dict[str, Job] = {}


def create_job(payload: dict) -> Job:
    job = Job(
        id=str(uuid4())[:8],
        created_at=datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        status="na fila",
        convenio=payload.get("convenio", ""),
        cpa=payload.get("cpa", ""),
        evento=payload.get("evento", ""),
        horario_evento=payload.get("horario_evento", ""),
        horario_disparo=payload.get("horario_disparo", ""),
        datas=payload.get("datas", []),
        logs=["Job criado."]
    )
    with _lock:
        _jobs[job.id] = job
    return job


def get_job(job_id: str) -> Job | None:
    with _lock:
        return _jobs.get(job_id)


def list_jobs() -> list[dict]:
    with _lock:
        return [job.to_dict() for job in _jobs.values()]


def add_log(job_id: str, message: str) -> None:
    with _lock:
        job = _jobs.get(job_id)
        if not job:
            return
        job.logs.append(message)


def set_status(job_id: str, status: str) -> None:
    with _lock:
        job = _jobs.get(job_id)
        if not job:
            return
        job.status = status
