# Ideário — plano de evolução do gerador de protótipos de ideias

**Data:** 2026-11-29  
**Status:** PLANO, NÃO IMPLEMENTAÇÃO. Compatível com o escopo PI43–PI60 aprovado como propostas, com ressalva de reconstrução documental em `DECISOES_PI43_PI60.md`.

## 1. Norte do produto

**Entrada:** uma ideia, problema/hipótese, fontes autorizadas e restrições.  
**Saída:** representação concreta que ajuda a tomar uma decisão, com declaração de fidelidade, premissas, estado do artefato, possibilidade de revisão e método de verificação.  
**Não é:** fábrica universal de HTML, validador científico automático, gerador 3D garantido, plataforma própria de deploy ou substituto do acervo de ideias.

O produto continua generalista (PI01/PI20); **a pergunta que se quer testar escolhe a mídia**, e não o inverso. Prototipagem é sob demanda no MVP (PI02/PI10) e deve apoiar, não substituir, a autoria do usuário.

## 2. Contrato conceitual de uma execução

Campos conceituais, não schema implementado:
- `source_idea_ids` (quando disponíveis e autorizados), `source_refs`, `question_to_test`, `domain`, `constraints`.
- `approved_requirements`, `assumptions`, `unresolved_questions`; preferir fonte/trecho autorizado por afirmação material.
- `modality`, `requested_depth`, `delivered_depth`, `runtime_verified`.
- `output_kind` (`outline`, `wireframe`, `static_mock`, `interactive_demo`, `generated_code`, `executed_test`) **como categorias candidatas, não API publicada**.
- `limitations`, `acceptance_checks`, `observed_results`, `relation_to_original`, `version_label`.
- `consent_export`, `consent_save`, `destination`, `artifact_version` somente quando a ação específica for aprovada.

Distinguir quatro eixos em UI e metadados:
1. **Maturação da ideia**: descoberta/exploração/validação/execução/arquivamento (PI23).
2. **Autoridade**: hipótese/proposta/aprovada/desconhecida.
3. **Evidência da implementação real**: ausente/parcial/testada/validada em uso.
4. **Profundidade do protótipo**: conceito/visual/interativo/código executável validado.

Exemplo: uma ideia aprovada pode ter **apenas um mock visual não testado**. Nunca marcá-la como implementada por existir o mock.

## 3. Matriz de modalidades candidatas

| Domínio/pergunta | Saída mínima | Evolução possível | Prova de que funciona |
|---|---|---|---|
| Aplicação/serviço digital | Jornada ou wireframe | Protótipo navegável no host, HTML ou outro formato adequado | Controle funciona em ambiente real; fluxo manual conferido |
| Educação/aprendizagem | Atividade, roteiro, material, rubrica | Interação didática contextual | Revisão pedagógica e piloto autorizado; não inferir aprendizado |
| Narrativa/jogos | Fluxo de escolha, cena, mecânica em papel | Demo interativa ou cena no motor disponível | Decisões de jogo executadas ou protótipo jogado; não equivale ao mod final |
| Objeto/arquitetura/espaço | Esquema, vistas ortogonais, escala conceitual | Modelo 3D/Three.js **condicional** | Render e controles verificados, limites físicos declarados |
| Física/engenharia/hardware | Diagrama de blocos, parâmetros e tolerâncias declaradas | Simulação específica se mecanismo adequado existir | Comparação independente, unidade e modelo validados; sem certificação automática |
| Pesquisa/ciência | Desenho experimental e matriz de hipóteses | Simulação paramétrica rotulada como exploratória | Dados reais/validação independente, quando requerido |
| Filosofia/processos/comunidade | Mapa argumentativo, fluxo de serviço, encenação | Cenário de decisões e trade-offs | Revisão lógica e teste contextual, sem depender de software |

### Trilha 3D/Three.js — prova de capacidade antes de promessa

1. Verificar se o host atual suporta **renderização 3D executável** (e se Three.js pode ser realmente carregado) sem rede/instalações proibidas; não inferir suporte por possibilidade teórica de HTML.
2. Preparar *proof-of-concept* neutra, sem dados privados: cena pequena, câmera orbitável, seleção por toque e mouse, estados e fallback.
3. Registrar ambiente, versão, sucesso/falha de carregamento, interação real, desempenho e acessibilidade móvel.
4. Se Three.js não estiver disponível: representar a ideia por imagem estática, diagrama, vistas ou modelo de arquivo compatível, rotulados como **não interativos**.
5. Não prometer simulação física, exportação glTF, WebGPU, VR, animação ou importação de bibliotecas até teste e decisão separada.

## 4. Portões incrementais de desenvolvimento

### P0 — Canonização da proposta (este documento)
**Entrega:** requisitos, conflitos, alternativas, critérios de aceite e status de evidência.  
**Permitido:** documentação e revisão.  
**Bloqueado:** alegação de gerador completo ou execução 3D validada.

### P1 — Prototipagem manual sob demanda, sem backend
**Objetivo:** usar capacidades reais do host para produzir somente uma representação útil quando o usuário pedir.  
**Aceite:** ao menos cinco casos de campos distintos; cada caso traz pergunta, fontes, suposições, modalidade, classificação do resultado, limites e próximo passo; nenhuma gravação automática.  
**Risco:** gerar mock convincente sem conseguir executá-lo. Reportar honestamente.

### P2 — Navegação interativa e teste de UX
**Objetivo:** provar que uma seleção controla detalhes e vínculos sem navegação duplicada, quando controles reais estão presentes.  
**Aceite:** foco único; 1–3 itens simples, 4–12 agrupados quando útil, acervo grande com recorte informado; teclado/touch acessíveis; teste de tarefas no celular.  
**Bloqueado:** chamar layout de chat de painel MCP persistente.

### P3 — Laboratório de modalidades, incluindo 3D
**Objetivo:** verificar viabilidade de HTML/JS e de uma cena Three.js (ou alternativa) em um runtime realmente disponível.  
**Aceite:** demonstração reproduzível com evidência de execução, controles funcionais, limites, fallback acessível e avaliação de segurança.  
**Bloqueado:** usar CDNs, APIs externas, GPU/servidor pagos ou carregamento arbitrário de código como requisito do MVP.

### P4 — Revisão, versões e exportação autorizada
**Objetivo:** mostrar diff entre protótipo e ficha sem sobrescrever decisões; exportar um artefato separadamente, quando capacidade confirmada.  
**Aceite:** versão e origem; rollback de mudanças locais quando aplicável; prévia de nome/caminho/conteúdo; confirmação específica de **cada** arquivo/anexo; leitura de retorno do destino aprovado.  
**Bloqueado:** gravação tácita no GitHub/Drive, publicação externa, criação automática de pasta.

### P5 — Integração real e distribuição (futura, dependente de prova)
**Objetivo:** testar experiência com duas contas distintas, ambos os provedores e isolamento real (PI42-A).  
**Aceite:** protocolo documentado de concessão/recusa e recuperação; erros e falhas parciais; UX acessível; nenhum vazamento cruzado; avaliação independente do grau de maturidade.  
**Adicional:** painel MCP, autenticação própria e serviços persistentes são uma linha futura que exige decisões e infraestrutura separadas, não parte implícita de PI43–PI60.

## 5. Testes de aceitação e métricas possíveis

**Funcionais e de segurança:** formato realmente aberto/executado; ausência de gravação sem consentimento; conflito de fontes identificado; comandos sem suporte não prometidos; chave/segredo nunca incorporado; limites de simulação destacados; falha de runtime com fallback.

**UX/carga cognitiva:** conclusão da tarefa sem tutorial, tempo para encontrar o protótipo principal, interpretações incorretas de estado, número de ações para abrir uma evidência, navegação por toque/teclado, percepção de redundância. Não chamar isso de escore psicométrico; obter consentimento para eventual estudo com usuários.

**Qualidade de domínio:** adequação da representação à pergunta, fidelidade à origem e clareza de premissas. Exigir avaliação humana/externa para afirmar correção técnica, física, científica ou pedagógica.

## 6. Dependências, riscos e contingências

- **Ambiente do ChatGPT:** ferramentas/formatos variam; suportar fallback em vez de simular interatividade.
- **Custo operacional zero:** risco de limites e indisponibilidade de host; não assumir quotas ilimitadas.
- **Bibliotecas e CDN:** dependências externas não comprovadas; não inventar Three.js instalado.
- **Privacidade/isolamento:** não importar conversas ou usar contas de terceiros sem autorização; protótipos são um novo tipo de artefato com consentimento próprio.
- **Escopo:** nenhuma ficha ou ideia é convertida em projeto de software por padrão; evitar proliferar formatos que não respondem ao problema.
- **Rastreamento:** se a formulação literal PI43–PI60 for recuperada, revisar a matriz de correspondência sem assumir equivalência prévia.

## 7. Próximo passo realmente permitido

Preparar **um piloto documental**, sem salvar no acervo, com exemplos de três domínios: narrativa/jogo, educação e objeto/3D. Cada protótipo deve explicitar formato, hipótese, relação à ideia, evidências disponíveis, o que não foi testado e qual ação humana falta. Isso serve para escolher o primeiro portão técnico sem falsa declaração de capacidades.


## 8. Subtrilha E1–E6 de compreensão explorável (v0.5.3)
**Não substitui P0–P5 nem libera portões já bloqueados.** A mudança de escopo foi autorizada para documentação e comportamento do plugin, não para alegar resultados com usuários.

- **E1 — Tradução sem perda de precisão:** português natural primeiro; identificadores no modo técnico. Verificar tradução com fonte.
- **E2 — Cenário e escolha significativa:** começar por contexto; só chamar de experimento quando as ações alterarem resultados válidos.
- **E3 — Contrato de fidelidade:** separar regras verificadas, decisões aprovadas, hipóteses e premissas criadas para simulação; rastrear proveniência.
- **E4 — Roteamento multimodal por compreensão:** usar narrativa/educação/argumento/UI/modelo 3D somente quando responder à pergunta; P3 continua sendo bloqueador do Three.js.
- **E5 — Explicação e contraprova:** relatar causa e limite; caso novo, falha, divergência e revisão sem atualizar ficha automaticamente.
- **E6 — Validação A/B/C:** técnico original vs linguagem traduzida vs exploração orientada; comparação de desempenho e compreensão com participantes autorizados. Nenhum desempenho medido ainda.

**Status atual:** E1–E5 descritos em contrato e passíveis de execução manual pontual com host; E6 planejado. Pilotagem G5 observou entendimento/utilidade parciais no formato anterior. Ver `TESTES_IDEARIO_LAB_V053.md`.
