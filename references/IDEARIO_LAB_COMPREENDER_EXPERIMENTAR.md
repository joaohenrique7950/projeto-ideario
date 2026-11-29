# Ideário Lab — contrato de compreensão, experimentação e contraprova (v0.5.3)

**Decisão:** desenvolvimento conceitual de 29/11/2026 aprovado pelo proprietário para ser incorporado às habilidades e testado com os recursos já disponíveis. **Estado:** contrato comportamental de plugin skills-only, não implementação de motor multimodal universal, painel próprio, interpretação adaptativa validada, biblioteca Three.js ou backend.

## Tese e definição
O gerador não deve se limitar a "mostrar uma ideia funcionando". Sua tarefa é entregar **uma experiência adequada à pergunta**, que permita compreender o sentido da ideia, manipular condições relevantes e examinar criticamente o resultado, preservando proveniência e limitações. Uma experiência bonita não prova uma hipótese. Não converter tudo em jogo, aula ou HTML.

## Perguntas que orientam qualquer execução
1. **O que a pessoa precisa entender ou decidir?** Formular a questão central em uma frase inteligível.
2. **O que está estabelecido?** Separar fatos/código verificados, decisões aprovadas, hipóteses e premissas demonstrativas criadas pelo protótipo. Comprovar com fontes reais acessíveis.
3. **Qual ação tem consequências diferentes e fundamentadas?** Se não houver alternativa causal válida, usar exemplo orientado/comparação em vez de escolha falsa.
4. **Como explicar o resultado sem pressupor jargão?** Explicação "o que aconteceu → por que → o que não demonstra"; termo especializado em detalhes técnicos opcionais.
5. **Como distinguir compreensão de satisfação?** Propor uma previsão/explicação em cenário novo quando conveniente; não fingir que feedback de gosto prova compreensão ou aprendizagem.

## Cinco momentos lógicos, não cinco páginas obrigatórias
- **Situar:** apresentar situação, objetivo e condições com linguagem familiar.
- **Demonstrar:** exemplo resolvido e curto, quando a complexidade exigir orientação inicial; não prender especialistas a tutoriais.
- **Experimentar:** uma escolha ou alteração substantiva por vez, com consequências derivadas de regras observáveis; permitir reversão e comparação quando viável. Não confundir "próximo evento" com experimento.
- **Explicar:** relatar consequência, causa e limitação; distinguir resultado demonstrado de hipótese. Se fonte não sustentar causa, explicitar incerteza.
- **Questionar:** oferecer contraprova, situação alternativa, previsão ou explicação própria; não adicionar quiz obrigatório nem inferir perfil cognitivo.

## Seis responsabilidades semânticas, NÃO seis microsserviços
1. **Modelo de compreensão:** questão central, conceitos indispensáveis, confusões prováveis e evidências.
2. **Contrato de fidelidade:** para cada afirmação material, classificar `verificado`, `aprovado não implementado`, `hipótese`, `suposição da demonstração`, `desconhecido`, com fonte e escopo. Se simplificar, não eliminar relações essenciais.
3. **Roteamento de modalidade:** narrativa, UI, diagrama, protótipo de objeto, educação, simulação, análise de argumento, Three.js condicional. Escolher por adequação, não espetáculo.
4. **Motor de exploração:** controles apenas se têm efeito verificável no modelo; caminhos fundamentados. Sem controle funcional, apresentar comparação estática honesta.
5. **Explicação contextual:** usar português brasileiro natural para usuário em PT-BR; tradução sem perda técnica. Identificadores como `BODY_DESPAWNED` ficam em modo técnico/glossário, não no primeiro plano.
6. **Avaliação da compreensão:** sondar uma previsão, contraprova ou transferência de caso com linguagem não punitiva; comparar com hipótese; não declarar eficácia pedagógica sem estudo apropriado.

Essas seis responsabilidades podem ser feitas manualmente na própria resposta enquanto não houver runtime específico. **Nunca nomeá-las como módulos instalados ou endpoints implementados.**

## Vocabulário de interface e acessibilidade
- Em português: "Operação proposta", "A entidade desapareceu", "Retirada automática", "Por que isso ocorreu?". Somente detalhes técnicos opt-in expõem enum, UUID, evento causal e commit.
- Usar exemplos narrativos/visuais somente onde uma imagem ou contexto realmente esclarece. Não usar visualização decorativa ou pseudo-jogo; imagens não substituem lógica nem prova.
- Uma ação primária por tela, instruções sucintas, escolha reversível, texto de leitura móvel, sem hover obrigatório, acessibilidade de toque/teclado quando controles reais existirem.
- Linguagem natural padrão na língua do pedido. Respeitar desejo explícito de exame técnico; oferecer alternância de profundidade sem adivinhar expertise.
- Não sobrecarregar com cinco seções, três modos, seis badges, tabela + diagrama + abas simultaneamente. O contrato é interno; na UI expor só o necessário.

## Interatividade substancial versus decorativa
Uma escolha só é válida quando A e B produzem diferenças fundamentadas. Cenários de comparação devem reutilizar o mesmo conjunto inicial de regras. A aparência de uma bifurcação não comprova execução do motor original.
- **Válido:** na Entidade Cognitiva, remover por comando → encerramento concluído; perder o alvo por tempo limite → operação abortada; nenhuma posição de spawn → falha.
- **Inválido:** "clicar para avançar" como se fosse uma escolha; afirmar que um resultado foi causado por evento anterior só porque os identificadores estão ordenados; inventar a percepção de um jogador quando G5 registra apenas fatos do servidor.
- **Contraprova:** após evento terminal, tentar atribuir a mesma intenção retrospectivamente deve ser rejeitado pelo contrato; representar isso como regra do modelo, sem afirmar que um botão nesta conversa executou Java do mod.

## Níveis de evidência (sempre distintos)
1. **Narrativa/diagrama:** apenas explicação ou planejamento.
2. **Mock estático:** visual, sem controle funcional.
3. **Demonstração interativa da conversa:** ações funcionam na interface exibida, mas são uma simulação construída aqui; não prova integração com software original.
4. **Código gerado / teste unitário local:** dizer exatamente o que rodou e em qual ambiente; não equivale ao produto.
5. **Teste no produto com usuários:** só afirmar se efetivamente executado e documentado.

Não misturar maturidade da ficha, aprovação da ideia, status de implementação no projeto e grau de verificação do protótipo.

## Adaptação sem perfilamento
A experiência pode responder a **ações ou preferências explicitadas** (ex.: "explicar", "experimentar", "ver detalhes"). Não inferir automaticamente capacidade intelectual, personalidade, saúde, neurodivergência, nível de expertise ou outras características sensíveis; não armazenar respostas ou padrões sem consentimento. Não exigir autoavaliações de compreensão como teste psicológico.

## Fidelidade e decisão humana
- Não atualizar fichas, projeto, grafo, protótipos, links ou avaliações automaticamente. Diferenciar conversa transitória de persistência.
- Para revisão: apresentar diferenças, fonte, impacto, caminho e pedir confirmação específica por artefato, conforme PI38-D, PI22-A e PI06/PI07.
- Quando a ideia é engenharia, educação, ciência, hardware ou segurança: simulação ilustrativa não substitui ensaio empírico, validação humana nem autorização.

## Aderência ao roteiro anterior
Compatível com PI01–PI42 e com PI43–PI60 (escopo, não escolhas literais), `UX_COGNITIVE_LOAD_V051.md`, `DECISOES_PI43_PI60.md` e `ROADMAP_GERADOR_PROTOTIPOS.md`. **Não substitui P0–P5.** Introduz experimento de UX E1–E6 como subtrilha incremental documentada em `PILOTO_COMPREENSIBILIDADE_G5.md`.
