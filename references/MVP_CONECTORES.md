# Ideário — MVP ChatGPT, sem backend próprio, GitHub ou Google Drive

## Estado real
Esta versão instala **habilidades e instruções**, não servidor próprio, banco de dados, OAuth próprio, painel MCP persistente nem conector novo. GitHub e Google Drive dependem das **ferramentas nativas/conectores disponíveis e autorizados no ChatGPT de cada usuário**. Custo de infraestrutura adicional pretendido: R$ 0; planos, cotas e cobrança dos provedores não são garantidos como gratuitos.

## Setup por usuário
1. Identificar sessão/conta corrente sem assumir que é a conta do criador ou de outra pessoa.
2. Perguntar **provedor de armazenamento preferido: GitHub ou Google Drive**; verificar ferramenta e sua autorização antes de acessar.
3. GitHub: confirmar repositório privado **do próprio usuário**, branch e permissão de escrita. Não inventar URL de repositório; se a ferramenta não cria repositórios, instruir a criação na UI GitHub e aguardar conexão. Nenhum token no chat.
4. Drive: confirmar **pasta raiz privada do Ideário do usuário**, link/ID; não criar em `root` sem consentimento específico e inspeção. Criar pastas sob essa raiz apenas quando a gravação e a hierarquia forem aprovadas.
5. Configuração não sensível deve ser armazenada no acervo autorizado quando possível; se faltar arquivo/conector, confirmar preferências na sessão e não alegar persistência.
6. Privacidade: nenhuma preferência, repositório, Drive, histórico ou credencial do autor é parte da instalação de outros usuários.

## Fichas e formatos por provedor
| Aspecto | GitHub | Google Drive |
|---|---|---|
| Primeira hierarquia lógica | Projeto slug (ex.: `ideias-avulsas`) | Pasta do projeto com nome natural (ex.: `Ideias avulsas`) |
| Segunda | Categoria slug | Categoria nome natural |
| Terceira | Subcategoria slug, se aprovada | Subcategoria nome natural, se aprovada |
| Ficha de ideia | **Arquivo Markdown `.md`** | **Google Docs nativo**, não `.md` |
| Criação | Escrever arquivo por caminho em repositório autorizado | Criar pastas por ID real e criar/editar Docs nativo via conector suportado |
| Evidência de sucesso | Commit, caminho, link e leitura de retorno | ID/URL, pai correto e leitura do conteúdo de retorno |
| Configurações | `_ideario/configuracao.*` sem segredo | Pasta de manutenção `_ideario` ou documento privado sem segredo |

### Contrato de escrita — ambas as rotas
1. Identificar pasta/arquivo existente e candidatos semelhantes **antes** de criar, quando a fonte permite leitura.
2. Formar ficha com identificador estável, domínio, título, evidências verificadas, dimensões exploratórias, relacionamento e etapa do ciclo de vida.
3. Exibir o **conteúdo exato e o caminho/árvore**. Categoria é sugestão do agente, mas a pessoa aprova. Subcategoria exige justificativa e aprovação.
4. **Consentimento de gravação** de ficha + hierarquia, distinto de consentimento para consulta histórica, trechos literais e dados sensíveis. Para cada artefato adicional, pedir autorização separada.
5. GitHub: gravar `.md`, conferir commit/arquivo. Drive: criar pastas individualmente por ID; criar **Google Docs nativo**, inserir texto formatado via ferramenta compatível e **ler o documento para confirmar conteúdo**.
6. Se a ferramenta não puder realmente criar e preencher Docs, **não criar um Doc vazio** e alegar sucesso; oferecer conteúdo copiável ou exportável com limitação declarada.
7. Se falhar parcialmente, listar pastas eventualmente criadas, não reportar ficha como salva e pedir direção sobre limpeza (não apagar sem autorização).
8. Nenhum upload ou escrita quando houver somente intenção de visualizar/analisar ou quando consentimento faltar.

## Modelagem de configurações — PI39-D
Salvar apenas preferências não sensíveis **mediante consentimento** no acervo do próprio usuário: provedor, link/ID autorizado de destino, áreas excluídas, padrão de profundidade visual, limite de sugestões e versão de taxonomia. Nunca gravar tokens, detalhes íntimos, histórico integral ou autorização presumida para futuros trechos. Em nova sessão, confirmar versão/fonte. Com destino inacessível, solicitar preferências necessárias de modo contextual.

## Testes antes de publicação pública — PI42-A
No mínimo duas contas reais independentes e **ambos os provedores**: usuário A salva/recupera a própria ficha no GitHub, usuário B no Drive, cada um sem acesso ao destino do outro; idealmente testar cada provedor com ambas as contas. Testar recusa de gravação, criação de pastas, mescla não autorizada, conteúdo sensível, versão conflitante e readback de Google Docs. **Nenhum desses testes está concluído só porque o conector existe.**
