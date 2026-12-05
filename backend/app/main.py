"""Ponto de entrada do backend: cria a aplicação e registra as rotas de cada módulo."""

from fastapi import FastAPI

from app.modulos.saude.rotas import router as saude_router

app = FastAPI(title="Sistema da Draga")

# Toda a API fica sob /api (docs/06-arquitetura.md).
app.include_router(saude_router, prefix="/api")
