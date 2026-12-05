# ADR 0002 — Backend em Python com FastAPI

**Status:** Aceita · **Data:** 04/12/2026

## Contexto

O backend concentra as regras de negócio. A etapa futura de vídeo vai usar visão computacional, cujo ecossistema (OpenCV, YOLO) é em Python. O desenvolvedor domina C++ e quer aprender uma stack usada no mercado.

## Decisão

Python com FastAPI. SQLAlchemy para acessar o banco, Alembic para as migrações e Pydantic para validar os dados que entram e saem.

## Alternativas consideradas

- **Node.js com TypeScript:** uma linguagem só no frontend e no backend. Mas a parte de vídeo ficaria numa linguagem diferente.
- **Java com Spring ou C# com .NET:** muito usados em empresas grandes, porém mais verbosos para aprender agora.
- **Django:** completo, mas traz muita coisa pronta que esconde como as peças funcionam, o que vai contra o objetivo de aprender.

## Consequências

- Uma linguagem para o backend e para a futura IA.
- O FastAPI gera sozinho a documentação interativa da API em `/docs`.
- Python é mais lento que C++, o que não importa neste volume de dados.
