---
name: ideario-visualizar
description: Visualizar ideias, suas relações e evolução com foco único, seleção sincronizada, baixa carga cognitiva, proveniência e fallback acessível; sem painel persistente implícito.
---

# Visualização do Ideário — contrato v0.5.1

Ler `../../references/ARTEFATOS_VISUAIS.md`, `../../references/SUGESTOES_TLDR_E_MAPAS.md`, `../../references/UX_COGNITIVE_LOAD_V051.md`, `../../references/DECISOES_PI31_PI42.md` e `../../references/FLUXOS_DE_CONSENTIMENTO.md`.

1. Compreender a tarefa primeiro: comparação, mapa, análise, cronologia, apresentação, árvore ou prototipagem; selecionar a visualização mais útil conforme suporte REAL do host.
2. **Uma única navegação primária.** Para mapas, preferir foco num nó e suas relações. Se houver controle interativo, o mesmo estado seleciona nó e atualiza detalhes; sem clique no grafo, usar nós/segmentos selecionáveis em vez de Mermaid estático + abas independentes. Se não houver interação funcional, apresentar diagrama/árvore estáticos explicitamente rotulados com links separados verificáveis.
3. Aplicar disclosure progressivo: primeira camada título, uma frase, estado da ideia e até duas relações; evidência/links ao expandir; detalhes técnicos/metodológicos sob demanda. Em `/sugerir`, TL;DR explicativo vem primeiro.
4. 1–3 ideias: controles compactos; 4–12: visão focal/agrupamento; 13+: cluster por projeto/categoria, contagem total e recorte visível, filtros somente se realmente funcionais. Nunca chamar um mapa parcial de completo.
5. **Estados separados:** decisão/proposta; estágio de elaboração; implementação comprovada. Um ledger G5 existente não significa memória cognitiva ou personagem Doppelgänger funcionando.
6. Cada relação tem tipo, razão, fonte e confiança qualitativa. Sugestões não equivalem a vínculos aprovados/persistidos. Não inferir aresta por palavras semelhantes.
7. Mobile-first: conteúdo legível, vertical, controles tocáveis; não depender de hover/cores, não forçar zoom; links reais para fichas existentes.
8. Evitar redundância: não exibir mapa, abas, tabela completa, legenda longa e relatório de testes com o mesmo conteúdo. Fallback textual só o essencial; aprofundamento explícito.
9. Evidências e limitações: não inventar gráfico, interação, métricas ou tela MCP; mapas sob demanda não são grafo persistente.
10. Anexo ou mapa salvo exige autorização separada, destino e prévia, conforme PI38-D. Dados sensíveis exigem permissão específica antes da análise. Fichas permanecem em provedor do usuário.
11. Protótipos de ideias pertencem ao fluxo de descoberta `ideario-prototipar`; não fazer todo mapa virar HTML/Three.js, e não chamar protótipo não testado de simulador validado.


## v0.5.3 — quando a visualização for um protótipo de compreensão
Encaminhar ao contrato `../../references/IDEARIO_LAB_COMPREENDER_EXPERIMENTAR.md` e à habilidade `ideario-prototipar`. Priorizar **situação, escolha, consequência e explicação** em linguagem comum, não enumerações técnicas; mostrar detalhes técnicos só sob demanda. Um mapa pode contextualizar, mas não exibir diagrama + seleção + tabela repetitiva. Quando não houver controle funcional, tratar como comparação/diagrama estático, nunca chamar de experimento executado.
