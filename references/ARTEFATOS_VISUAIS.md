# Ideário — política de visualização e artefatos (PI31-D, PI32-C, PI38-D, PI40-A)

## Princípio
Escolher a visualização **mais útil ao objetivo atual**. O Ideário pode utilizar, quando de fato disponíveis no host do ChatGPT: **componentes visuais de conversa**, **artefatos/arquivos gerados** e **experiências interativas**. Não chamar um layout de chat de painel MCP próprio; não presumir que o host suporta todas as modalidades. O termo “Artifactory do ChatGPT” designa aqui **recursos e artefatos de criação/presentação do ChatGPT**, não um serviço conectado com esse nome.

## Escolha de representação
| Objetivo | Visual primário recomendado | Alternativa legível |
|---|---|---|
| Revisar uma ideia | Cartão de síntese: propósito, evidências, risco e próximo passo | Ficha em Markdown |
| Conhecer o acervo | Árvore do projeto → categoria → subcategoria opcional | Lista hierárquica textual |
| Perceber conexões | Mapa de conceitos com relações sustentadas por fontes | Relações em tabela |
| Ver evolução | Cronologia das versões e decisões datadas | Lista temporal |
| Comparar opções | Matriz de decisão com critérios explícitos | Tabela simples |
| Examinar evidências | Matriz de construtos observados, lacunas e confiança | Parecer qualitativo |
| Apresentar a terceiros | Documento ou apresentação quando solicitado | Resumo copiável |
| Explorar um conjunto grande | Painel interativo **somente se componente real disponível** | Tabela + filtros descritos |

## Regras contra artefatos vazios
- Não produzir gráficos sem dados. Não gerar imagem ilustrativa quando texto/tabela melhor responder.
- Distinguir dado **observado** de interpretação e hipótese; não fabricar pontuação psicométrica validada.
- Usar etiquetas discretas (ideia, fase, data, fonte, desconhecido) e números somente se sustentados por fontes.
- Evitar coleções gigantes de visualizações, manter um visual principal e aprofundamento opcional, acessível em celular.
- Ao salvar, **perguntar por cada artefato relevante individualmente**: “Deseja salvar este mapa/conjunto de slides/diagrama? Em qual destino?”. A aprovação de uma ficha não autoriza anexos.
- Arquivo gerado não implica que esteja no GitHub ou Drive. Usar ferramenta real e verificar a escrita antes de declarar persistência.
- Artefatos de temas sensíveis só após autorização específica, sem expor dados pessoais de terceiros.

## Blocos de interface recomendados (não implementação de MCP App)
1. **Visão da ideia:** título legível, descrição curta, maturidade descritiva, evidências clicáveis e decisão a tomar.
2. **Mapa do acervo:** projeto principal, categorias agrupadas, subcategorias existentes, relação entre ideias distinta de relação de pasta.
3. **Resumo do percurso:** o que foi acrescentado, alterado, rejeitado, pendências e datas comprovadas.
4. **Quadro de pesquisa:** eixos de recorrência, profundidade, intenção, viabilidade, novidade e impacto, com valores **qualitativos** e indicadores de insuficiência de dados.
5. **Prévia de gravação:** árvore de destino com novas pastas destacadas, conteúdo e permissão solicitada.

## Como exibir
- Formatos suportados por uma sessão específica (cartões, gráficos, diagramas, tabelas, arquivos, interfaces interativas) devem ser usados conforme suas próprias ferramentas; **habilidades não podem adicionar componentes inexistentes ao host**.
- Textos acessíveis e links verificáveis complementam elementos visuais.
- Painel persistente próprio, backend MCP e hooks de navegação **não estão implementados** neste plugin skill-only; permanecem itens de arquitetura futura.

## Nova prioridade: rede de ideias e mapas sob demanda (v0.5.0)
Não limitar a recuperação a fichas isoladas. Quando o conteúdo justificar, mostrar um **mapa de relações de ideias/projetos** com vínculos tipados `depende de`, `apoia`, `diverge de`, `evolui de`, `relacionada a`; fontes e incerteza por vínculo; estados `hipótese`, `proposta`, `aprovada`, `implementada`, `desconhecida`, distintos do ciclo de vida PI23-A. Usar legenda e versão textual acessível; se links não funcionarem no diagrama, oferecer links reais fora dele. Mapas são **gerados sob demanda** no contexto acessível e NÃO significam backend, grafo persistente ou painel MCP lançado. **Em `/sugerir`, o TL;DR expandido deve sempre vir ANTES do mapa.** Detalhes: `SUGESTOES_TLDR_E_MAPAS.md`.
