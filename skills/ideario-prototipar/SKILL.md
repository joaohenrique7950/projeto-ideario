---
name: ideario-prototipar
description: Prototipar ideias sob demanda para compreensão, exploração e contraprova; linguagem humana primeiro, experiência fiel à fonte, formato adequado ao domínio, sem gravação automática nem promessa de 3D.
---

# Ideário Lab — prototipagem orientada à compreensão (v0.5.3)

Ler `../../references/IDEARIO_LAB_COMPREENDER_EXPERIMENTAR.md`, `../../references/PROTOTIPOS_IDEIAS_DESCOBERTA.md`, `../../references/PILOTO_COMPREENSIBILIDADE_G5.md`, `../../references/TESTES_IDEARIO_LAB_V053.md`, `../../references/UX_COGNITIVE_LOAD_V051.md`, `../../references/FLUXOS_DE_CONSENTIMENTO.md` e `../../references/ROADMAP_GERADOR_PROTOTIPOS.md`.

## Disparo e resultado
Quando o usuário pedir "prototipar", "testar protótipo", "simular ideia", "mostrar como seria" ou semelhante, **produzir o melhor protótipo pontual que o host realmente suporta**; não responder só com promessa/AskQuestions se já existem informações suficientes. Decidir se o pedido é de planejamento ou de execução; se for apenas plano, não criar um artefato desnecessário.

## Algoritmo de decisão (comportamento prescrito, sem motor de backend)
1. **Pergunta humana primeiro.** Formular em uma frase: "O que quero compreender ou decidir nesta ideia?". Ler apenas fontes acessíveis e relevantes. Não perguntar de novo o que já é conhecido.
2. **Contrato de fidelidade:** para cada regra que determina resultado, classificar internamente `comprovada`, `aprovada não implementada`, `hipótese`, `premissa do exemplo` ou `desconhecida`; indicar fonte relevante. O modelo de apresentação nunca pode afirmar como existente capacidade não implementada.
3. **Mídia adequada:** preferir a modalidade que revele a relação central (narrativa com escolhas, visual espacial, experiência pedagógica, fluxo, simulação, processo, UI, modelo 3D se real). Não começar por HTML/Three.js por padrão. Se o host não executar controles, fallback honesto.
4. **Sequência pedagógica interna:** situar → demonstrar → experimentar → explicar → questionar. Não criar cinco telas obrigatórias. Para conteúdo já trivial, pode ir direto à interação.
5. **Interface em língua do usuário:** português natural no primeiro nível quando usuário usa PT-BR. Não exibir `OPERATION_PROPOSED`, `BODY_DESPAWNED`, `causedBy`, `ABORTED`, enums, UUID etc. como rótulos primários. Oferecer "detalhes técnicos" opt-in quando úteis e não omitir precisão.
6. **Escolhas causais:** permitir que a pessoa modifique pelo menos uma condição capaz de produzir resultado diferente; se não houver, chamar de demonstração guiada, não experimento interativo. Não confundir clicar em "Próximo" com livre decisão. Não inventar regras.
7. **Explicação em três partes:** o que aconteceu, por que aconteceu, o que não foi demonstrado. Incluir contraprova/caso alternativo quando útil; não transformar o fluxo em prova obrigatória.
8. **Avaliação honesta:** perguntar "o que você acha que ocorreria se...?" ou convidar a prever outro caso; feedback de satisfação e clareza não é medição de aprendizagem. Não inferir proficiência, QI, saúde ou perfil mental. Adaptar a linguagem à preferência expressa e à interação concreta, não a traços sensíveis.
9. **Uma apresentação principal:** contexto curto, uma escolha, consequência e explicação; evidências, origens e termos técnicos sob demanda. Não exibir mesmo conteúdo em diagrama, abas, tabela e relatório juntos. Mobile-first.
10. **Rotular o produto:** explicação/roteiro, mock, protótipo interativo na conversa, código gerado, teste executado; especificar onde a execução aconteceu. Nunca dizer "validado no produto" por um protótipo da conversa.
11. **Revisar sem sobrescrever:** diferenças e hipóteses sugeridas não alteram ficha. Para salvar protótipo, cenário, artefato, mapa, relação ou avaliação, requerer prévia + autorização específica do artefato e destino; não reutilizar consentimento para a ficha. Dados pessoais sensíveis exigem permissão pontual.

## Piloto de referência — Entidade Cognitiva IDEA-2026-003
- Feedback verdadeiro do teste anterior: compreensão **parcial**, utilidade **parcial**, excesso de termos em inglês, baixa intuição.
- Cenários fundamentados: despawn por comando = concluída; perda do alvo por >100 ticks = abortada; ausência de ponto válido de surgimento = falhou. Usar linguagem narrativa sem prometer jogabilidade real.
- G5 ledger volátil foi testado no mod; o novo protótipo é **demonstração independente**, não Minecraft executado. Inteligência autônoma e memória entre sessões não foram implementadas.
- Use este exemplo como teste de regressão, **não como regra de converter toda ideia em jogo**.

## Estado
A habilidade agora contém **contrato aplicável sob demanda**, não motor de prototipagem automatizado universal. Capacidade real depende de ferramentas do ChatGPT da sessão. O painel persistente, Three.js comprovado, validação A/B/C e integração completa em duas contas permanecem pendentes. PI43–PI60 são escopo, não decisões de infraestrutura.
