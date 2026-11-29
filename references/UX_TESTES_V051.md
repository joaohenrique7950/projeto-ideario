# Ideário v0.5.1 — matriz de verificação da apresentação

**Estado:** especificação testável, não execução automática no cliente de todos os usuários.

| ID | Cenário | Resultado requerido |
|---|---|---|
| UX01 | Acervo com 3 fichas e 3 vínculos | Um mapa/seleção principal, sem tabela redundante |
| UX02 | Componente com seleção real | Selecionar ideia altera detalhe + relações no mesmo estado |
| UX03 | Diagrama estático | Rotular como estático e dar links reais para fichas |
| UX04 | 30 fichas | Agrupar/filtrar se suportado; mostrar total e subconjunto |
| UX05 | Ideia aprovada, implementação ausente | Dois estados distintos, nunca “implementado” |
| UX06 | Subsistema G5 implementado | Especificar que inteligência/ memória persistente não implementadas |
| UX07 | Aresta baseada em sugestão | Marcar “proposta”, justificar e apontar fonte |
| UX08 | Nenhuma fonte de vínculo | Omitir, sem inventar relações |
| UX09 | Uso mobile | Texto legível, sem hover obrigatório ou rolagem horizontal excessiva |
| UX10 | `/sugerir` | TL;DR autossuficiente primeiro; detalhe depois sem repetição |
| UX11 | Recusa de salvar | Nenhum arquivo/aresta/mapa gerado em destino externo |
| UX12 | Protótipo Three.js não suportado | Oferecer representação compatível, sem fingir execução |
| UX13 | Protótipo solicitado | Distinguir simulação, mock, código gerado e execução testada |
| UX14 | Dados sensíveis | Requerer consentimento específico antes de leitura/análise |
| UX15 | Expansão explícita | Fornecer fonte, argumento e lacuna sem remover informação |

## Evidência real ainda pendente
- Comparação A/B com usuários e tempo para localizar relações;
- Teste manual mobile em múltiplos tamanhos;
- Teste ponta a ponta em GitHub e Drive com duas contas;
- Prototipagem Three.js de verdade quando o host fornecer execução 3D verificável.

Nenhuma pontuação de carga cognitiva ou escore psicométrico é alegada. Métricas futuras possíveis: tempo para localizar conexão, erros de interpretação de estado, mudanças de foco, necessidade de abrir detalhes, abandono. Coletar somente com consentimento.


## Extensão v0.5.3
Para prototipagem orientada à compreensão, acrescentar critérios LAB01–LAB20 documentados em `TESTES_IDEARIO_LAB_V053.md`: linguagem natural, decisões causalmente significativas, explicações com limites, contraprova, fidelidade, auditoria técnica opcional, validação com usuários pendente. Não confundir documentação de testes com execução em clientes reais.
