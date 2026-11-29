# Ideário — decisões aprovadas PI31–PI42

**Origem:** respostas explícitas do proprietário à Rodada 4, em 29/11/2026. **Estado:** APROVADAS. As decisões anteriores permanecem vigentes nos arquivos `DECISOES_PI01_PI14.md`, `DECISOES_PI15_PI26.md` e `DECISOES_PI27_PI30.md`.

| ID | Resposta | Regra executável do MVP |
|---|---|---|
| PI31 | D | Artefatos abrangem **componentes visuais, arquivos produzidos pelo ChatGPT e experiências interativas**, conforme capacidade real do host e utilidade. |
| PI32 | C | Escolher **automaticamente o tipo de visualização mais útil** para a análise; não enfeitar respostas. |
| PI33 | A | Para ideia sem projeto, propor **`Ideias avulsas`** como projeto padrão; criar apenas quando a gravação for autorizada. |
| PI34 | C | **Sugerir categorias contextuais**, mostrar racional e solicitar aprovação do destino antes de persistir. |
| PI35 | B | Subcategoria na 3ª hierarquia **somente se agregar organização**, com prévia/explicação e aprovação explícita. |
| PI36 | D | **Google Drive com nomes naturais**, incluindo acentos/espaços; **GitHub com slugs** estáveis e legíveis. |
| PI37 | B | **Google Docs nativo** como ficha padrão no Drive; **Markdown `.md`** no GitHub. O conteúdo semântico é equivalente, mas não o formato do arquivo. |
| PI38 | D | Perguntar **individualmente** se cada artefato visual relevante deve ser salvo; jamais guardar todos automaticamente. |
| PI39 | D | Configuração não sensível **no acervo privado** quando possível e consentido; confirmar com usuário quando faltar acesso ou dados. |
| PI40 | A | Manter **comandos `/ideario-*` existentes**; visualização também por **linguagem natural**, sem criar novos comandos obrigatórios. |
| PI41 | B | Considerar ideias em **todas as áreas**, inclusive temas delicados, **mas exigir autorização específica antes de qualquer análise sensível ou registro**. Não fazer inferência clínica, de traços ou perfil íntimo. |
| PI42 | A | Antes de **publicação pública**, exigir **teste real com duas contas diferentes e ambos os provedores GitHub + Google Drive**, incluindo isolamento, consentimento e leitura após gravação. |

## Conciliação das decisões

- **PI31 + PI24-D:** artefatos visuais já possíveis no ChatGPT não comprovam que um painel MCP persistente tenha sido implementado. O status global continua **em desenvolvimento**.
- **PI41-B + PI07-B + PI06-C:** amplidão temática não autoriza extrair dados sensíveis sem pedido/consentimento específico; trechos literais exigem aprovação própria para armazenamento.
- **PI37-B + PI11-A:** a ideia tem **ficha Markdown no GitHub**; no Drive, uma **ficha equivalente em Google Docs nativo**, por decisão posterior explícita. Não converter automaticamente em `.md` nem alterar o formato de documentos existentes.
- **PI33-A + PI36-D:** o mesmo projeto aparece como `ideias-avulsas` no GitHub e `Ideias avulsas` no Drive. Preservar identificador estável no metadado da ideia para evitar duplicação ao mover.
- **PI39-D + PI26-A:** configurações ficam no destino do próprio usuário (quando autorizado), sem credenciais; conservar até solicitação de correção ou exclusão, explicando limites de versionamento.
- **PI42-A:** a escolha pública PI28-B continua sendo **intenção futura**, não autorização para alegar lançamento/testes realizados.

Próximas AskQuestions, apenas se surgirem bloqueios reais: **PI43+**.
