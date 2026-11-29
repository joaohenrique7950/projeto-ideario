# Piloto G5 — diagnóstico e revisão exploratória de compreensibilidade

**Data:** 2026-11-29  
**Ideia de origem:** `IDEA-2026-003 — Memória causal e inteligência estratégica falível`, acervo privado `Ideias` (referência de leitura; NÃO editado).  
**Código de referência:** projeto Minecraft Entidade Cognitiva, G5 ledger volátil + comportamento G3.  
**Estado:** piloto inicial com feedback do proprietário e plano de reteste; **não** experimento independente nem validação de UX em população.

## Observação do piloto anterior
- O usuário respondeu **"parcialmente"** à pergunta sobre compreender a cadeia causal.
- O usuário respondeu **"parcialmente"** à utilidade do formato.
- Comentário: **"Ele usa termos em inglês e nao é intuitivo."**
- O artefato original mostrava enumerações de código e sequência passo a passo, com pouca escolha substantiva.
- Conclusão **heurística**, não causal comprovada: a estrutura foi excessivamente técnica e não partiu da experiência do jogador. Não afirmar que esse feedback prova efeito de uma abordagem alternativa.

## Modelo de protótipo revisto (não implementação de Minecraft)
**Pergunta:** Quando uma figura estranha aparece e deixa o mundo, por que a retirada é concluída, abortada ou falha? E por que não se pode reescrever um fracasso como plano anterior?

**Situar:** "Uma figura aparece perto de você no Minecraft. Ela observa e, dependendo da distância, passa a seguir."

**Demonstrar:** um exemplo curto mostra que o servidor registra o surgimento antes de registrar o desaparecimento; o registro não é a própria inteligência.

**Experimentar:** oferecer **três condições mutuamente exclusivas**:
- O operador manda retirar a figura → registra remoção por comando e operação `COMPLETED`; texto comum "concluída por comando".
- O jogador deixa o mundo/área e a figura perde o alvo por mais de cinco segundos → remoção por regra e operação `ABORTED`; texto comum "interrompida automaticamente". *Observação:* as regras exatas são >100 ticks sem alvo, com taxa padrão 20 ticks/s.
- O servidor não encontra local válido para a figura aparecer → operação `FAILED`; texto comum "não foi possível iniciar".

**Explicar:** para cada resultado, texto curto "o que aconteceu / por que / limite da demonstração". Abrir "Ver detalhes técnicos" apenas sob demanda: `OPERATION_PROPOSED`, `BODY_DESPAWNED`, `COMPLETED`, `ABORTED`, `FAILED`, códigos e fonte. Não alegar que a simulação foi rodada no mod.

**Questionar:** exibir contraprova "É permitido dizer depois que o fracasso foi planejado?" e apresentar contrato causal do G5; uma intenção tardia deve originar outra operação. A interface permite voltar, mudar condição e comparar desfechos sem coleta persistente.

## Contratos observáveis do projeto
- `src/main/java/dev/cognitiveentity/body/Manifestations.java`: proposição antes da tentativa de spawn, registro de falha se posição não existe.
- `src/main/java/dev/cognitiveentity/body/ManifestationEntity.java`: `despawnByCommand` conclui, `despawnByRule` aborta.
- `src/main/java/dev/cognitiveentity/body/EncounterBehavior.java`: ausência do alvo por >100 ticks causa `TARGET_LOST`; distância >64 blocos e vida >12000 ticks são outras regras.
- `src/main/java/dev/cognitiveentity/ledger/OperationState.java`: operações só avançam; conclusão/falha/aborto são estados terminais para novos fatos (alguns admitem rollback nos termos do código).
- `docs/PROGRESS.md`: G5 em memória, sem LLM, Perception Router, memory entre sessões nem validação do comando em gameplay.

Fontes: repositório privado `usuario-exemplo/projeto-exemplo`, consultado na conversa; URLs no repo do usuário, não copiar conteúdo privado para provedores externos.

## Comparação de três condições para próximo estudo
- **A — Técnico:** sequência de estados e enums de forma parecida ao teste anterior.
- **B — Tradução:** mesma estrutura com linguagem natural e contexto mínimo.
- **C — Exploração orientada:** situação concreta + regra orientada + escolha causal + explicação + contraprova.

Se B e C melhorarem, não atribuir automaticamente à exploração um benefício que possa vir somente da tradução. O estudo deve comparar compreensão (previsão em novo caso e justificativa), tempo/erros de navegação e utilidade percebida. Em ambiente pessoal, esse feedback é diagnóstico; eventual estudo com terceiros requer consentimento, amostra e critérios adequados.

## Status e próximos portões
- **P1 demonstrado pontualmente:** um protótipo de conversa foi produzido; a compreensão **não foi validada**.
- **v0.5.3:** contrato de resposta revisado + cenários e testes **documentais**, não suite de testes UI com usuários.
- **P1 pendente:** comparação A/B/C; replicação com pelo menos cinco domínios; avaliação de eficácia com pessoas autorizadas.
- **P2/P3 pendentes:** ensaio mobile/controle interativo real no host e teste separado de renderização Three.js.
- **P4/P5 pendentes:** gravação consentida real e isolamento multiusuário.

Nenhum resultado do piloto autoriza alteração automática da ficha original ou gravação do protótipo.
