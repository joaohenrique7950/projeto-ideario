# Decisão de produto — Sugestões autossuficientes e mapa de relações

**Data:** 2026-11-29  
**Autoridade:** aprovação explícita do proprietário em conversa com o Ideário  
**Status:** Aprovada para atualização de habilidades e documentos (não é atestado de implementação de painel próprio)  
**Versão introduzida:** 0.5.0  
**Contexto:** versão anterior 0.4.1, plugin privado skills-only.

## Problema
As ideias eram apresentadas principalmente como fichas isoladas, reduzindo a visibilidade de dependências entre projetos, divergências, conexões e evolução de decisões. O usuário também precisava de um resumo inicial que quase dispensasse o restante da leitura ao solicitar sugestões.

## Alterações aprovadas
1. **`/sugerir`** como alias textual de **`/ideario-sugerir`**, com linguagem natural equivalente e sem prometer slash command nativo.
2. Toda resposta estruturada a esses comandos começa por **“TL;DR (Too Long; Didn't Read — ‘longo demais; não li’): resumo explicativo das ideias sugeridas”**, com conteúdo autossuficiente sobre as ideias, seus motivos, conexões, status, riscos e próximo passo.
3. Passar de fichas isoladas a **rede contextual de ideias**, com vínculos demonstráveis, dependências, divergências e evolução (quando houver dados).
4. Disponibilizar **mapas sob demanda** a partir do contexto autorizado, distinguindo explicitamente hipóteses, propostas, ideias/decisões aprovadas e implementações verificadas, com links quando existirem.
5. Preservar aprovação específica antes de gravações, atualizações, criação de pastas, vínculos persistidos e anexos.
6. **Não** introduzir backend novo no MVP, nem declarar painel persistente como já implementado.

## Invariantes preservadas
- PI01–PI42 continuam em vigor; PI40-A mantém comandos existentes e linguagem natural (o alias `/sugerir` aponta para o mesmo fluxo).
- Estado da proposta e estado de execução são dimensões separadas. Evitar números psicométricos não validados.
- GitHub/Google Drive por pessoa; nenhum dado de outras contas.
- A própria atualização da documentação não altera dados dos usuários e não concede autorização de escrita.

## Evidências técnicas
- Atualizados: roteador de comandos, visualização, detecção e revisão.
- Novo: `skills/ideario-sugerir/SKILL.md` e `references/SUGESTOES_TLDR_E_MAPAS.md`.
- Apenas skills/docs; nenhum endpoint MCP, banco, painel persistente ou teste multiusuário foi criado como parte desta decisão.
