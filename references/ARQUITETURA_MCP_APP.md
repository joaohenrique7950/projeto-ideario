# Arquitetura do Ideário: MVP zero backend e futuro MCP App

## Fase 1 — plugin ChatGPT (atual, **não operacional completo**)
- Plugin de **habilidades/instruções** com identidade preservada.
- Utilizar ferramentas do ChatGPT e conectores GitHub/Google Drive *que estejam efetivamente disponíveis e conectados para o usuário*, sem servidor do plugin, segredos, APIs pagas ou banco próprio.
- Armazenamento **por usuário e por provedor escolhido**. GitHub privado ou pasta raiz Drive privada. Sem acervo global, sem credenciais de terceiros.
- Renderizar **artefatos visuais do host** sob disponibilidade: cartões, árvores, comparações, timelines, documentos e gráficos fundamentados. Não chamar isto de painel persistente MCP App.
- Observar eventos apenas dentro do contexto realmente acessível da conversa: sem varredura autônoma de todos os chats, sem atividade invisível em segundo plano.
- Identidade de sessão e permissões do host. Não implementar login próprio fictício no MVP.

## Fase 2 — pesquisa de hospedagem e MCP real (PI27-C)
- Comparar opções e custos **antes** de fixar um provedor. PI30-B pede identidade independente de serviço com GitHub opcional em versão posterior.
- Servidor MCP autenticado e painel MCP App com ações revisáveis, árvore visual, comparação de ideias, linha do tempo e autorização granular; cada pessoa com dados segregados.
- Controles de acesso reais no servidor, tokens OAuth próprios dos respectivos usuários, política de dados e proteção contra acesso cruzado.
- Publicação pública apenas **depois de testes** (PI28-B), não ao simplesmente salvar skills.

## Contratos alvo futuros (não ferramentas existentes)
`get_status`, `get_preferences`, `get_tree`, `analyze_idea`, `render_portfolio`, `propose_save`, `confirm_save`, `propose_merge`, `confirm_merge`, `delete_request`. Estas são **propostas de API**, não ferramentas já disponíveis.

## Gate PI24-D
**Não declarar produto plenamente operacional** até implementação e testes ponta a ponta de: (a) experiência visual integrada real conforme escopo aprovado, (b) configuração e leitura/escrita com cada provedor anunciado, (c) consentimento para sensíveis e evidências, (d) controle de isolamento de usuários, (e) persistência e recuperação verificada, (f) publicação/conexão real nos hosts alvo. O instrumento psicométrico permanece pesquisa e deve ser rotulado como tal até validação própria.

## Limitações verificadas nesta etapa
Ferramenta GitHub atual não expõe criação de repositórios; Google Drive permite operações de pasta/arquivos sob conector disponível, mas nenhum arquivo/pasta do usuário foi criado sem destino aprovado. O plugin atual não contém servidor MCP/painel. A publicação de plugins públicos depende de procedimentos próprios. Não inventar suporte de outro usuário por uma sessão de teste do criador.


## Nota de versão 0.4.0
PI31-D ampliou artefatos visuais nativos do ChatGPT, mas **não autoriza declarar a MCP App como implementada**. A exigência PI24-D de painel persistente real continua pendente; esta versão entrega apenas instruções e documentos. PI42-A exige testes reais com duas contas e GitHub+Drive antes da divulgação pública.
