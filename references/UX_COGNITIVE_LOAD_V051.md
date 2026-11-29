# UX v0.5.1 — mapa relacional com baixa carga cognitiva

**Estado:** contrato aprovado para comportamento de habilidades, baseado no teste real do mapa com três ideias em 2026-11-29. **Não comprova painel MCP nem backend próprio.**

## Objetivo e critério
Uma ação principal por resposta. O usuário deve conseguir **ver a ideia → entender uma relação → aprofundar se desejar** sem repetir o conteúdo em mapa, abas, justificativas e tabela. Adaptar à tarefa, não a uma grade rígida. Preservar explicações profundas sob demanda, não eliminá-las.

## Regras de apresentação
1. Para mapa de relações, usar **um único visual primário**. Não mostrar diagrama + abas independentes + tabela completa do mesmo grafo. Lista de fichas com links deve ser curta e substitutiva quando os nós não forem clicáveis, não repetição de toda a análise.
2. Interativo real: **o mesmo estado de seleção** controla destaque do nó, detalhes e conexões. Não inventar dois mecanismos de seleção desacoplados. Quando a seleção do diagrama não puder ser ligada aos controles disponíveis, substitua o diagrama por **nós clicáveis + painel único de detalhe**, ou por um diagrama estático e links reais, rotulando como estático.
3. Visão inicial: ideia e estado em **uma frase curta**, até duas relações imediatas de maior relevância por foco; detalhes de origem e evidências sob demanda. Em tarefas de auditoria, permitir modo completo explicitamente pedido.
4. Recorte por tamanho: **1–3 ideias**: seleção simples (cartões/segmentos); **4–12**: foco e vizinhança local, agrupamentos opcionais; **13+**: agrupar por projeto/categoria e permitir busca/filtros apenas se os controles disponíveis forem funcionais. Nunca truncar silenciosamente: mostrar quantidade total examinada e nós ocultos.
5. Mobilidade: evitar grafo com texto minúsculo, zoom obrigatório, diagramas muito largos ou tabelas com várias colunas; preferir disposição vertical; manter botão/link de acesso à ficha. Sem hover-only, cor como único sinal ou contraste insuficiente.
6. Evidências e proveniência: vínculos têm tipo, justificativa e fonte concreta; vínculo sugerido (não registrado/aprovado) recebe marca de incerteza. Falta de fonte → não inventar aresta.
7. Dimensões de estado distintas:
   - **maturação da ficha**: descoberta / exploração / validação / execução / arquivamento;
   - **autoridade da decisão**: hipótese / proposta / aprovada / desconhecida;
   - **evidência de implementação**: não verificada / parcial / implementada e testada / validada em uso.
   Não comprimir em um badge enganoso como “ideia implementada” quando só um subsistema está implementado.
8. Modo default: **compacto**. Perguntas de auditoria, metodologia ou análise extensa permitem modo detalhado. Um comando de sugestões preserva TL;DR autossuficiente primeiro, mas evita repetir o resumo em todas as seções seguintes.
9. Não anexar tabela de testes / legenda extensa / relatório metodológico à exploração comum. Mostrar estado de execução só quando for relevante à pergunta ou para evitar alegação falsa.
10. Núcleo da resposta: **por que estão conectadas**, não apenas desenhar linhas. Fatos distintos de proposta editorial.

## Representação progressiva
- **Nível 0**: resumo contextual de 1–3 frases; em `/sugerir`, TL;DR explicativo obrigatório.
- **Nível 1**: mapa/nós selecionáveis ou fallback estático, com nome, estado relevante, duas relações.
- **Nível 2 (expansão)**: justificativa de cada relação, fonte e confiança qualitativa.
- **Nível 3 (pedido explícito)**: matriz completa, evolução temporal auditável, detalhes técnicos e anexos.
- Evite colapsar informação importante de segurança/consentimento.

## Anti-padrões
- Quatro representações do mesmo trio de ideias; gráfico Mermaid estático apresentado como clicável; estado de implementação atribuído à ideia toda; repetir tabelas de seis dimensões numa navegação simples; filtros decorativos; badges redundantes; gráfico sem dados; pontuação psicométrica não validada.

## Testes verificáveis
1. Três ideias → um foco selecionável e detalhe sincronizado, ou fallback estático com links; sem tabela redundante.
2. Nó implementado parcialmente → exibir claramente **qual parte** foi testada e qual continua proposta.
3. Conexão sem evidência → omitir ou marcar como hipótese, jamais "apoiado" categoricamente.
4. 25 ideias → agrupamentos e contagem do recorte; sem “mapa completo” de três nós.
5. Sem UI interativa real → estático honesto, links verificáveis; não simular painel MCP.
6. Sem gravação pedida → nenhuma escrita, mapa nem relação persistidos.
7. Resposta `/sugerir` → TL;DR sempre primeiro, sem perder sentido quando não se lê o restante.
8. Reprodução em tela pequena → textos legíveis, controle sem hover, apresentação vertical.
9. Fonte privada não acessível → lacuna explícita, sem revelar outras contas.
10. Conteúdo duplicado → mesclagem sugerida com revisão, nunca automática.
