# Contrato de sugestões e mapa de relações — Ideário v0.5.0

**Origem:** aprovação explícita do proprietário em 29/11/2026 (ver `DECISAO_SUGESTOES_CONECTADAS.md`). Complementa PI31-D, PI32-C, PI38-D e PI40-A. **Status:** comportamento de habilidades atualizado; não é prova de UI persistente nem integração ponta a ponta.

## 1. O primeiro bloco de `/sugerir` é sempre TL;DR autossuficiente

Iniciar **sem preâmbulo** com:

> **TL;DR (Too Long; Didn't Read — “longo demais; não li”): resumo explicativo das ideias sugeridas**

O TL;DR deve cobrir suficientemente o pedido para quase dispensar a leitura da análise detalhada. Seu conteúdo mínimo é:
- **Ideias:** uma descrição compreensível de cada sugestão relevante — não somente nome e tema.
- **Necessidade:** problema, oportunidade ou contradição que motivou a sugestão.
- **Por quê:** fato, decisão ou contexto observado que sustenta a recomendação, incluindo limitações.
- **Conexões:** vínculos importantes com outros projetos/ideias e, quando significativo, dependências, divergências ou sequência lógica.
- **Fase:** indicar se cada item é hipótese, sugestão, aprovado, implementação comprovada ou desconhecido; não confundir aprovação com código.
- **Ação:** recomendação/próximo passo e o que depende de confirmação humana.

Tamanho **adaptativo**: suficientemente conciso para leitura rápida, suficientemente explicativo para compreensão independente. Pode usar um parágrafo e uma tabela curta com 3–5 colunas se houver várias ideias. Os detalhes posteriores só adicionam fundamentação e alternativas. Mesmo quando nenhuma sugestão é justificável, iniciar pelo TL;DR explicando a ausência de evidência e o próximo passo sensato.

### Exemplo ilustrativo, nunca atribuir ao acervo real

**TL;DR (Too Long; Didn't Read — “longo demais; não li”): resumo explicativo das ideias sugeridas**

Duas ideias merecem revisão: **Mapa de decisões** (proposta ainda não aprovada), para conectar decisões dispersas, e **Histórico de hipóteses** (hipótese), para explicar como cada proposta mudou. A segunda complementa a primeira, mas ambas dependem de registros datados; o material da sessão ainda não demonstra implementação. Recomendo primeiro revisar os documentos existentes e testar um mapa temporário com dados reais, antes de salvar qualquer ficha. **Nada foi gravado.**

## 2. Grafo contextual do acervo

O grafo contém **nós** de ideias (com ID/fonte e estado), projetos (quando relevantes) e decisões confirmadas; **arestas** de tipo e proveniência explícitos. Relações não são sinônimos de pastas. Uma ideia pode estar em `Projeto/Categoria` e relacionar-se a outro projeto sem ser movida.

**Tipos mínimos de relação:** `depende de`, `apoia`, `diverge de`, `evolui de`, `relacionada a`. Evitar arestas arbitrárias geradas por semelhança lexical. Informar qual fonte confirma/justifica a ligação; marcar relações apenas sugeridas e não aprovadas como provisórias.

**Estado de nós:**
- `HIPÓTESE`: afirmação ou alternativa a testar, não fato.
- `PROPOSTA`: sugestão ainda não aprovada para registro/execução.
- `APROVADA`: decisão do usuário ou ficha explicitamente aprovada; não implica execução.
- `IMPLEMENTADA`: implementação auditada em código/artefato/teste, com evidência.
- `DESCONHECIDO`: informação insuficiente para classificar.

**Observação:** o ciclo de vida PI23-A (`descoberta, exploração, validação, execução, arquivamento`) é **outro eixo**; não usar `APROVADA` como substituto de “validação” nem `IMPLEMENTADA` como equivalente a “execução” sem evidência.

## 3. Visual sob demanda (sem backend novo)

A partir de dados acessíveis e autorizados na conversa/acervo, oferecer (ou gerar quando solicitado) um mapa das ideias e projetos. Usar somente mecanismos reais disponíveis no host: diagramas (Mermaid), árvores de navegação, tabelas com referências, visuais interativos **somente onde disponíveis** e arquivos renderizados quando cabíveis. Se o host não permitir clicar/abrir nós, mostrar **link textual verificável** para as fichas reais e não dizer que o mapa é interativo. Se houver componentes de interface com seleção/filtros, não persistir seleção sem backend e não confundir com MCP App publicado.

**Legenda visual obrigatória:** estados diferenciados por rótulos + cor/formato quando possível; conexões identificadas por tipo (não só linhas iguais). Sempre oferecer versão textual acessível que descreva nós, arestas, status, evidência e incerteza. A ausência de evidências sobre evolução impede inventar uma linha do tempo.

**Mapas parciais:** se nem todas as fontes estiverem acessíveis, informar escopo da consulta e não retratar o mapa como total do acervo. Relacionamentos inferidos devem ser classificados como *propostos*.

## 4. Controle de escrita

`/sugerir` e `/ideario-sugerir` **somente analisam e sugerem**. Salvar nova ideia/ficha, criar diretório, registrar relação ou guardar mapa requer confirmação do conteúdo e destino. PI38-D: cada artefato adicional tem consentimento individual. Não registrar trechos literais de chats sem consentimento para os trechos; dados pessoais sensíveis só entram após autorização específica.

## 5. Escopo técnico e limites

MVP skills-only, R$ 0 de infraestrutura própria, sem novos servidores. **Não há** inventário/indexador em background, cache universal, grafo persistente, UI de painel MCP, navegação que sobreviva à sessão nem monitoramento automático. O painel de grafo persistente fica como etapa futura, avaliada independentemente da geração de mapas sob demanda. A psicometria proposta permanece **instrumento em pesquisa, não validado**.
