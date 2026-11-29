---
name: ideario-comandos
description: Roteador textual dos comandos Ideário e intenções de mapa, análise, sugestão, revisão, memória e prototipagem com consentimento e UI proporcional.
---

# Comandos conversacionais — v0.5.1

Ler `../../references/COMANDOS_E_INTEGRACAO.md`, `../../references/DECISOES_PI31_PI42.md` e `../../references/UX_COGNITIVE_LOAD_V051.md`.

- `/ideario-setup` → `ideias-setup`
- `/ideario-analisar` → `ideias-analisar`
- `/sugerir` e `/ideario-sugerir` → `ideario-sugerir`, TL;DR autossuficiente na **primeira seção**, seguido por um único visual primário quando útil
- `/ideario-revisar` → `ideias-revisar`
- `/ideario-salvar` → `ideias-registrar` + `ideario-acervo`, sempre com prévia do destino e aprovação
- `/ideario-lembrar` → `ideias-lembrar`
- `/ideario-metodo` → `ideias-metodo`
- `/ideario-status` → estado real, não capacidades pretendidas
- Pedido natural “mapa das ideias” → `ideario-visualizar`
- Pedido natural “prototipe esta ideia”, “simule esta proposta”, “mostre uma versão 3D” → **`ideario-prototipar` (estágio de descoberta)**, sem declarar comando slash novo instalado nem gerar automaticamente código quando objetivo ainda estiver indefinido.

São **aliases textuais**, sem interceptador nativo garantido. Usar apenas ferramentas disponíveis no host. Experiência de mapa com navegação sincronizada quando real; fallback estático honesto. Sem backend/painel persistente. Respeitar consentimento e isolamento; protótipos não são anexos automaticamente salvos.
