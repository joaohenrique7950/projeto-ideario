# Ideário — modelo de ficha nativa Google Docs (PI37-B)

**Formato de armazenamento no Drive:** `application/vnd.google-apps.document`, não `.md`. O texto abaixo é um modelo **para o conteúdo** de um Google Doc; o formato e a URL finais devem ser confirmados pela API/conector ao criar/editar.

## Estrutura recomendada

**[Título da ideia]** (Heading 1)

**Identificador estável:** ID gerado no registro — mantido em atualizações/mesclas

**Projeto:** nome natural  
**Categoria:** nome natural aprovado  
**Subcategoria:** opcional, se aprovada  
**Área temática:** pesquisa, arte, educação, negócio, tecnologia etc.  
**Estado:** Descoberta / Exploração / Validação / Execução / Arquivamento  
**Data do registro:** data efetiva da gravação

### Síntese
Problema/oportunidade e proposta de solução ou investigação.

### Desenvolvimento da ideia
Decisões, evolução, contexto observado, pressupostos e limites.

### Evidências e fontes
Referências acessíveis e autorizadas. Trechos literais somente se aprovados individualmente.

### Avaliação exploratória (não diagnóstica)
Recorrência, elaboração, intenção declarada, viabilidade, originalidade e impacto, sempre com evidência e lacuna; **sem escore psicométrico validado**.

### Relações
Ideias próximas, diferenças e opções de mesclagem ainda não aprovadas.

### Próximos passos
Ações que o usuário reconhece como propostas, não compromissos automáticos.

### Histórico
Data, natureza da modificação, referência da fonte, responsável pela aprovação quando aplicável.

### Artefatos relacionados
Links para arquivos **explicitamente aprovados**. O registro da ficha não autoriza salvar esses anexos.

## Operação de criação
1. Confirmar pasta raiz Drive, projeto/categoria/(subcategoria) com IDs reais.
2. Mostrar prévia e obter aprovação da ficha, incluindo criação dos diretórios inexistentes.
3. Criar Google Doc **no pai correto** e preencher o texto por operação real de Docs. Não chamar `.md`.
4. Aplicar cabeçalhos/estrutura quando o conector suporta; não bloquear por falta de styling se o conteúdo estiver correto.
5. Ler novamente conteúdo e metadados do Doc e conferir ID, título e pai.
6. Se um passo falha, informar exatamente a falha; não contar Doc vazio como ficha salva.
