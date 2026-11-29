# Ideário — Gerador de protótipos de ideias (descoberta e planejamento)

**Estado:** o proprietário aprovou as recomendações PI43–PI60 **como propostas de escopo** em 29/11/2026. Isso **não aprova uma arquitetura definitiva nem prova ferramentas implementadas**. Ver `DECISOES_PI43_PI60.md` (inclusive ressalva de indisponibilidade do texto literal das perguntas) e `ROADMAP_GERADOR_PROTOTIPOS.md`.

## Objetivo
Converter uma ideia e seu estágio em uma representação concreta **adequada ao domínio**, para testar compreensão, interação, suposições, fluxo e viabilidade preliminar. Não confundir protótipo convincente com validação científica, engenharia homologada ou produto pronto.

## Modalidades candidatas
- **App / UX:** wireframe, fluxo, protótipo navegável, HTML/JS, React, componente interativo do host, quando suportados.
- **Espacial / 3D / produto:** mockup 3D, cena Three.js ou visualização disponível, manipulação de parâmetros só se controles efetivamente funcionarem; fallback de vistas estáticas/imagens/diagramas.
- **Educação:** atividade, estudo de caso, simulação de diálogo, plano e rubrica; sem exigir código.
- **Jogo / narrativa:** fluxos, cenas, regras, roleplay e testes de decisões; mock não é gameplay executável.
- **Pesquisa / ciência:** desenho experimental, simulação exploratória **com hipóteses declaradas**; sem afirmar validade empírica.
- **Filosofia / processos / comunidade:** mapa argumentativo, blueprint de serviço ou encenação de processo.
- **Hardware:** esquema, modelo 3D, montagem lógica e parâmetros; testes de materiais/circuitos só com mecanismo adequado.

## Contrato mínimo preservado
1. Identificar a pergunta que o protótipo procura responder, fontes autorizadas e decisões já aprovadas.
2. Escolher a modalidade por finalidade; Three.js é **possibilidade condicional** e exige comprovação do runtime atual.
3. Diferenciar requisitos, suposições, mocks, interatividade demonstrada, código gerado e testes efetivamente executados.
4. Evitar execução de código não confiável, chamadas remotas não aprovadas, segredos e dados de terceiros; respeitar isolamento.
5. Não sobrescrever fichas/decisões com suposições produzidas pelo protótipo.
6. Protótipos e arquivos relacionados exigem aprovação **separada** de gravação, exportação, compartilhamento e destino (PI38-D).
7. Custo operacional adicional zero permanece objetivo do MVP; sem backend/MCP próprio funcional.
8. Na falta de runtime ou suporte a 3D, fornecer representação alternativa e declarar limitações.

## Estado técnico

**Atualmente disponível:** modo de descoberta/preparação em skill, uso pontual de ferramentas do host quando efetivamente presentes.  
**Somente planejado:** roteador multimodal automatizado universal, editor/painel persistente de protótipos, execução 3D Three.js validada, pipeline de avaliação, versionamento persistente, colaboração sincronizada e exportação ponta a ponta verificada.  
**Próximo passo:** seguir os portões P0–P5 de `ROADMAP_GERADOR_PROTOTIPOS.md`, sem iniciar implementação não validada.


## Evolução v0.5.3 — compreensão orientada, não só representação
O feedback real da IDEA-2026-003 demonstrou clareza/utilidade apenas parciais e excesso de jargão. A proposta aprovada para as habilidades incorpora **situar → demonstrar → experimentar → explicar → questionar**, contratos de fidelidade, decisões de verdade com consequências diferentes, tradução de termos técnicos e contraprova contextual. Veja `IDEARIO_LAB_COMPREENDER_EXPERIMENTAR.md` e `PILOTO_COMPREENSIBILIDADE_G5.md`.

Essa evolução **não altera** o status técnico: apenas regras de resposta e pilotos manuais sob demanda; nenhuma UI, runtime 3D, backend ou ferramenta proprietária de simulação foi implementada.
