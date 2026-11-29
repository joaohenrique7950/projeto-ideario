# Ideário — comandos textuais e linguagem natural (PI18-B, PI40-A)

Comandos são **convenções textuais**, não hooks, botões ou slash commands nativos garantidos no ChatGPT. Não criar comandos dedicados a mapas/painel nesta rodada.

| Comando existente | Ação esperada | Expressão natural equivalente |
|---|---|---|
| `/ideario-setup` | Verificar provedor, pasta/repositório, preferências e autorização | “Configure meu Ideário no Drive” |
| `/ideario-analisar` | Investigar ideia autorizada e oferecer parecer contextual | “Analise minha ideia sobre ...” |
| `/sugerir` ou `/ideario-sugerir` | **Começar sempre por TL;DR expandido (“Too Long; Didn’t Read — longo demais; não li”)**, sugerir e relacionar ideias com status e próximo passo | “Que ideias nossas valem guardar?” |
| `/ideario-revisar` | Comparar, corrigir e propor mesclagem | “Esta ideia se repete em outra?” |
| `/ideario-salvar` | Mostrar ficha/árvore, solicitar aprovação e gravar | “Salve esta ideia em ...” |
| `/ideario-lembrar` | Ler acervo autorizado e apresentar síntese | “Mostre minhas ideias de História” |
| `/ideario-metodo` | Explicar rubricas e validade | “Como foi feita essa avaliação?” |
| `/ideario-status` | Separar capacidades habilitadas e pendentes | “O que já funciona?” |

**Visualizar por linguagem natural**: “Mostre um mapa conceitual”, “Faça uma cronologia da evolução”, “Abra uma árvore do acervo”, “Gere um quadro comparativo”, “Prepare um arquivo com a ideia”. Escolher representação útil e suportada. Não criar artefato sem finalidade, e **não salvar anexos automaticamente**.

Comandos de salvar são intenção de registro; preparar prévia e pedir aprovação explícita do **conteúdo final + provedor + destino**. Ideias e anexos devem ser aprovações separadas; trechos literais e dados sensíveis também.

## Alteração aprovada — v0.5.0
`/sugerir` é **alias textual simples** de `/ideario-sugerir`. O primeiro bloco da resposta é **TL;DR (Too Long; Didn't Read — “longo demais; não li”): resumo explicativo das ideias sugeridas**, autossuficiente. Não anteceder esse bloco por saudações, preâmbulos ou mapas. Depois, opcionalmente exibir uma rede contextual de ideias, decisões, dependências e divergências com fontes. Ver `SUGESTOES_TLDR_E_MAPAS.md`. A regra PI40-A de não proliferar comandos de visualização permanece; mapas são solicitados em linguagem natural.
