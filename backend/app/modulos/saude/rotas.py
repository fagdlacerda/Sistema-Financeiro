"""Rota de saúde: responde se a API está no ar.

Usada pelo frontend (tarefa 0.6) e pelo Render, que chama esta rota para saber
se o backend subiu direito antes de mandar tráfego para ele.
"""

from fastapi import APIRouter

router = APIRouter(tags=["saude"])


@router.get("/saude")
def verificar_saude() -> dict[str, str]:
    return {"status": "ok"}
