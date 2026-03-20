from __future__ import annotations

import asyncio
from datetime import datetime

from app.storage.jobs import add_log, set_status


async def fake_runner(job_id: str) -> None:
    """
    Este runner é só a base web.
    Aqui depois entra a lógica real portada do seu projeto.
    """
    set_status(job_id, "executando")
    add_log(job_id, "Abrindo sessão de automação no servidor...")
    await asyncio.sleep(2)
    add_log(job_id, "Acessando página do serviço...")
    await asyncio.sleep(2)
    add_log(job_id, "Preenchendo filtros iniciais...")
    await asyncio.sleep(2)
    add_log(job_id, f"Horário do servidor: {datetime.now().strftime('%H:%M:%S')}")
    await asyncio.sleep(2)
    add_log(job_id, "Ponto de integração: aqui entra o login e a automação real.")
    set_status(job_id, "aguardando integração real")
