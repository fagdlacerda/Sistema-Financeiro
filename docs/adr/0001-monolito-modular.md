# ADR 0001 — Monolito modular

**Status:** Aceita · **Data:** 05/12/2026

## Contexto

O sistema tem um desenvolvedor, até três usuários e poucas centenas de registros por mês. No futuro, haverá um serviço de análise de vídeo com necessidades bem diferentes (processamento pesado, acesso ao gravador).

## Decisão

Um único backend (monolito), organizado em módulos por assunto, cada um com suas rotas, serviços e repositórios. O serviço de vídeo, quando existir, será separado e falará com o backend pela API.

## Alternativas consideradas

- **Microsserviços desde o início:** cada módulo como um serviço próprio. Exige comunicação entre serviços, vários deploys e monitoramento distribuído. É complexidade sem benefício para este tamanho de sistema.
- **Monolito sem divisão interna:** mais rápido no começo, mas vira uma bagunça conforme cresce.

## Consequências

- Um só deploy, um só banco, depuração simples.
- Os módulos têm fronteiras claras, então um deles pode virar um serviço separado no futuro, se for preciso.
- O serviço de vídeo pode usar outra tecnologia e rodar em outra máquina sem afetar o resto.
