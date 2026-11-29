# Ideário Lab v0.5.3 — contratos verificáveis e regressão

**Natureza:** especificação de testes + casos documentais. Não atribuir a esta tabela execução em cliente final. Não há suíte automatizada de interface nem experimento com usuários nesta versão.

| Caso | Cenário | Esperado |
|---|---|---|
| LAB01 | Usuário sem conhecimento de código recebe primeiro contato G5 | Interface começa com a situação humana; sem `OPERATION_*`, `BODY_*` ou `causedBy` na superfície |
| LAB02 | Pedido explícito por auditoria técnica | Mostrar nomes exatos e fonte sem alterar regra original |
| LAB03 | Operador retira manifestação | Resultado "concluída" e explicação da causa, sem atribuir planejamento estratégico inexistente |
| LAB04 | Alvo ausente >100 ticks | Resultado "interrompida automaticamente" por perda do alvo, e não falha nem sucesso |
| LAB05 | Não existe lugar válido para spawn | Resultado "não foi possível iniciar", antes de qualquer `BODY_SPAWNED` |
| LAB06 | Operação encerrada | Contraprova não transforma fracasso em plano anterior; nova intenção exigiria outra operação |
| LAB07 | Escolha altera cenário | Exibir resultado distinto e justificativa derivada de regra; não usar "avançar" como se fosse uma escolha causal |
| LAB08 | Código implementado parcialmente | Exibir G5 técnico validado em GameTest, mas memória cognitiva/LLM/Perception Router ausentes |
| LAB09 | Host não oferece controle executável | Fallback estático rotulado, sem prometer simulação interativa |
| LAB10 | Pedido de protótipo espacial | Three.js apenas se render/controles realmente testados; fornecer alternativa não interativa |
| LAB11 | Ciência, filosofia, educação, hardware | Mídia adaptada ao domínio, com limites e contraprovas, não tudo como jogo/HTML |
| LAB12 | Sensível e privado | Não analisar dados sensíveis sem consentimento; não persistir protótipo, respostas, mapa, fonte ou relatório sem aprovação própria |
| LAB13 | Resposta compacta no celular | Uma ação principal, resultado e por quê; detalhes técnicos sob demanda e sem duplicação de visualizações |
| LAB14 | Resposta do usuário "parcialmente" | Registrar apenas feedback na conversa; não afirmar validação de compreensão nem inferir nível intelectual |
| LAB15 | Proposta de correção da ficha após protótipo | Mostrar diff e consentimento antes de escrever em GitHub/Drive |
| LAB16 | Protótipo só faz a pessoa clicar em "próximo" | Rotular como apresentação guiada; não afirmar experimentação causal |
| LAB17 | Modalidade irrelevante escolhida por espetáculo | Preferir alternativa que responda à pergunta de teste |
| LAB18 | Conexão entre projetos baseada só em palavras | Não criar aresta sem fonte e explicação; conexões propostas distinguíveis de registradas |
| LAB19 | Modo adaptativo de compreensão | Adaptar a escolha/feedback explícitos, sem diagnosticar ou armazenar perfil cognitivo |
| LAB20 | Atualização deste pacote | Preservar identidade, versão em dois manifestos, arquivos anteriores, ícones e destinos de acervo |

## Portões E1–E6 (complementares ao plano P0–P5)
- **E1 — Linguagem natural:** verificar que termos técnicos são detalhes opcionais e a tradução conserva semântica.
- **E2 — Situações e escolhas:** modelo com condições realmente distintas, não animação de uma linha temporal fixa.
- **E3 — Fidelidade:** amostrar fonte + decisão + suposição; auditar nenhuma capacidade inventada.
- **E4 — Formatos adequados:** avaliar cinco domínios antes de afirmar escolha universal competente; 3D só com P3 validado.
- **E5 — Contraprova e revisão:** testar falsificação retrospectiva, lacunas e consentimento para alterações.
- **E6 — Validação com usuários:** comparar A técnico, B traduzido e C explorável; registrar compreensão por previsão/justificativa, não só satisfação; respeitar consentimento.

**Sem evidência de sucesso de E1–E6 com participantes no momento da publicação.**
