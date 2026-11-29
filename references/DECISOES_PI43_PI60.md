# Ideário — consolidação de escopo PI43–PI60 (gerador de protótipos)

**Data:** 2026-11-29  
**Autoridade:** aprovação do proprietário das recomendações PI43–PI60 **como propostas de escopo**, não autorização de implementar ou declarar funcionalidades prontas.  
**Versão documental:** 0.5.2.  
**Proveniência e limite:** a formulação literal das 18 perguntas, alternativas e respectivas recomendações não foi localizada nos arquivos atuais do plugin nem no histórico acessível da sessão. Este quadro é uma **reconstrução temática rastreável** a partir de `PROTOTIPOS_IDEIAS_DESCOBERTA.md`, `UX_COGNITIVE_LOAD_V051.md` e do pedido explícito do proprietário. **Não é transcrição das alternativas PI43–PI60, não atribui letras de escolhas e não altera decisões PI01–PI42.** Caso o texto original seja recuperado, reconciliar cada linha antes de fixar alternativas ou implementar.

## Estado da aprovação

**Aprovado:** explorar e planejar um gerador de protótipos de **ideias de qualquer domínio**, não apenas aplicações web/HTML; uso condicional de recursos visuais do ChatGPT, inclusive Three.js/3D quando o ambiente suportar; fidelidade à ideia, classificação honesta dos níveis de validação, UX acessível e consentimento separado por artefato.  
**Não aprovado por esta decisão:** backend, orçamento externo, execução irrestrita de código, importação arbitrária, publicação, persistência automática, substituição do acervo, autenticação compartilhada, testes inexistentes ou garantia de renderização Three.js no host.

## PI43–PI60 — quadro de trabalho (interpretação de escopo, não texto literal)

| Código | Eixo proposto para explorar | Direção candidata compatível com decisões anteriores | Pendência de validação |
|---|---|---|---|
| PI43 | Objetivo do protótipo | Começar pela dúvida ou hipótese que a ideia precisa testar, não pelo formato | Critérios de adequação por domínio |
| PI44 | Fontes de entrada | Usar texto da conversa, ficha existente ou conjunto explicitamente selecionado de ideias e fontes autorizadas | Testar contexto incompleto e conflito entre fontes |
| PI45 | Seleção da modalidade | Recomendar automaticamente a representação adequada, permitindo pedido/override explícito | Comparar escolha sugerida com preferência do usuário |
| PI46 | Profundidade da primeira versão | Escalonar conceito → visual → interativo → funcional quando possível, sem prometer saltos | Limites e nomenclatura de cada nível |
| PI47 | Etiquetas de evidência | Mostrar claramente mock, simulação, código gerado, execução demonstrada e teste real | Instrumentar verificação real antes de declarar testes |
| PI48 | Prototipagem 3D | Considerar Three.js ou outro meio 3D **somente se executável no host**, com fallback | Prova de renderização, controles, desempenho e isolamento |
| PI49 | Fidelidade às decisões | Separar requisitos aprovados, hipóteses e escolhas provisórias feitas para demonstrar | Conferência de proveniência e divergências |
| PI50 | Variantes | Até poucas alternativas somente quando a comparação responder uma pergunta; não multiplicar artefatos | Testar custo de leitura e critérios de escolha |
| PI51 | UX do protótipo | Mobile-first, progressive disclosure, uma navegação principal, sem detalhes redundantes | Testes reais de compreensão e acessibilidade |
| PI52 | Código executável | Gerar/executar código apenas quando houver runtime adequado, ambiente e permissões; nunca execução arbitrária ou acesso a segredos | Segurança, testes e compatibilidade de formatos |
| PI53 | Simulações científicas e técnicas | Rotular premissas, limitações e ausência de validação empírica; não confundir visual com engenharia aprovada | Validação por domínio quando requerida |
| PI54 | Critérios de sucesso | Cada protótipo deve formular a pergunta, critérios verificáveis e o que o teste não demonstra | Pilotar com exemplos reais consentidos |
| PI55 | Relação com o grafo de ideias | Mostrar que ideia originou o protótipo e quais decisões/relações o motivaram | IDs e vínculos persistentes apenas após contrato e consentimento |
| PI56 | Revisões e versões | Comparar revisões e preservar a ficha original; protótipo não altera automaticamente decisões | Diff, reversão e trilha de proveniência |
| PI57 | Exportação | Oferecer formato realmente suportado; exportação de protótipo distinta da ficha de ideia | Testes reais de leitura/abertura do arquivo exportado |
| PI58 | Gravação no acervo | Aprovação explícita do arquivo exato e destino; projeto/categoria conforme PI33–PI38 | Integração GitHub e Google Drive separadamente validada |
| PI59 | Privacidade e colaboração | Isolamento por pessoa, fontes autorizadas, consentimento granular para dados sensíveis e colaboração | Teste de permissões multiusuário antes de qualquer lançamento |
| PI60 | Gate de lançamento | Uso sob demanda no MVP de custo adicional zero; testes por modalidade, dispositivo e provedor antes de declarar capacidade funcional | Requisitos PI24-D/PI42-A permanecem bloqueadores |

**Interpretação normativa:** todas as 18 linhas acima permanecem **propostas de escopo aprovadas para investigação e planejamento**; nenhuma é, isoladamente, comando de implementação, decisão de biblioteca, anúncio de integração ou resultado de teste. A numeração é índice de trabalho para reconciliar futuramente com as AskQuestions literais.

## Conflitos e tensões com PI01–PI42

| Tensão | Decisões existentes | Conciliação obrigatória |
|---|---|---|
| Gerador vira construtor de app HTML por padrão | PI01, PI20, PI31, PI32 | Não. A representação depende da pergunta/domínio: experiência pedagógica, fluxo narrativo, processo, 3D, simulação ou UI. HTML é apenas uma opção. |
| Geração espontânea de protótipos a cada sugestão | PI02, PI10, PI14, v0.5.1 | Não. Prototipagem é **sob demanda** ou proposta discreta, sem criação automática, evitando excesso de atenção e custo. |
| Aparência de rigor científico ou nota de criatividade | PI03, PI04, PI25 | Nunca apresentar mock, simulação ou comparação como validação psicométrica/científica sem método próprio. |
| Buscar fichas históricas e dados privados sem autorização | PI05, PI06, PI07, PI21, PI41 | Usar somente contexto acessível e permitido; conteúdo pessoal sensível exige autorização específica antes de analisar; citações literais exigem autorização para guardar. |
| Código/3D depende de serviços externos, CDN ou gasto | PI27 e adendo de MVP zero custo | Não impor CDN, GPU, backend, API paga ou servidor próprio. Executar somente com ferramentas presentes; fornecer fallback. Custos externos exigiriam decisão posterior. |
| Protótipo anexado ao registro sem revisão | PI11, PI12, PI22, PI26, PI37, PI38 | Ficha e protótipo são **artefatos distintos**. Mudança, exportação e gravação devem mostrar prévia, destino, impacto e autorização independentes. |
| Painel interativo = backend/MCP já pronto | PI13, PI24, PI31 | Distinguir visual temporário do host de painel próprio persistente. O segundo **não existe** neste pacote. |
| Dois modelos de estado confundidos | PI23 e UX v0.5.1 | Separar maturação da ideia, autoridade da decisão, evidência da implementação **e** maturidade do protótipo. |
| Publicar automaticamente ou partilhar protótipos | PI28, PI29, PI30, PI42 | Não publicar; respeitar acervo e identidade por usuário; validar isolamento e ambos os provedores com duas contas antes de lançamento público. |
| Caminhos/formatos inventados no Drive ou GitHub | PI08, PI11, PI16, PI33–PI37 | Hierarquia projeto/categoria, slugs GitHub, nomes naturais Drive, ficha Markdown/Doc; artefatos complementares seguem contrato próprio e prova de suporte. Não migrar repositórios. |
| Interface com quatro apresentações redundantes | PI14, PI31, PI32, UX v0.5.1 | Uma visualização primária + aprofundamento opcional; sem mapa + abas + tabela paralelos. |
| Comando /ideario-prototipar suposto nativo | PI18, PI40 | Linguagem natural e eventual alias textual são suficientes; **não** anunciar novo comando nativo ou ferramenta automática. |

## Restrições invioláveis

- Não alterar o repositório de ideias, fichas, mapas, anexos ou usuários em decorrência da mera aprovação de escopo.
- Não adicionar dependências obrigatórias, login próprio, servidor, cobrança ou serviços externos no MVP zero custo.
- Não executar código não confiável, credenciais, acesso remoto ou testes em dados alheios.
- Não afirmar compatibilidade Three.js, execução de simulações físicas ou 3D interativo sem prova no host corrente.
- Não deduzir letras AQ/PI ou alegar que estas 18 linhas reproduzem perguntas originais inacessíveis.
- Próximo passo: plano faseado em `ROADMAP_GERADOR_PROTOTIPOS.md`; qualquer desenvolvimento novo requer revisão dos gates e validação objetiva.


## Adendo posterior — evolução de compreensão explorável (29/11/2026)
Após o piloto da IDEA-2026-003, o proprietário solicitou expressamente a **execução das mudanças sugeridas pela exploração profunda**, incluindo linguagem humana, situação orientada, escolhas consequentes, contrato de fidelidade, contraprova e avaliação de compreensão. O adendo **autoriza incorporar esses comportamentos ao plugin skill-only**, sem converter as propostas de PI43–PI60 em decisões literais recuperadas ou autorização para sistemas externos.

**Precedência e limites:** adiciona contrato comportamental `IDEARIO_LAB_COMPREENDER_EXPERIMENTAR.md` e critérios `TESTES_IDEARIO_LAB_V053.md`. Mantém PI03/PI25 (sem escore psicométrico), PI07/PI41 (sensíveis só com autorização), PI13/PI24 (sem painel persistente alegado), PI28/PI42 (distribuição apenas após validação) e PI38 (artefato separado exige consentimento). Sem alteração do acervo, sem inferir expertise pessoal, sem Three.js garantido.
