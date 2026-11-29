# Ideário — critérios e evidências do MVP (v0.4.0)

## Matriz de estado (não confundir especificação com execução)
| Requisito | Evidência nesta revisão |
|---|---|
| PI31-D artefatos visuais/arquivos/experiências | Seleção e formatos **descritos em skill**, não painel próprio |
| PI32-C seleção contextual | Rubrica de escolha em `ARTEFATOS_VISUAIS.md` |
| PI33-A ideias avulsas | Projeto padrão documentado em `ARVORE_DE_PROJETOS.md` |
| PI34-C categorias propostas | Protocolo de prévia e aprovação documentado |
| PI35-B subcategorias úteis | Condições e autorização documentadas |
| PI36-D nomes distintos por provedor | GitHub slug / Drive natural, com exemplos |
| PI37-B Google Docs nativo | Modelo e procedimento em `GOOGLE_DOCS_FICHA.md`; escrita real não testada |
| PI38-D consentimento por artefato | Matriz de consentimento; nenhum anexo automático |
| PI39-D configuração híbrida | Persistência consentida no acervo e confirmação sem acesso |
| PI40-A comandos existentes + linguagem natural | Router e referências atualizados; não comandos nativos |
| PI41-B todos os assuntos | Regra inclusiva com proteção obrigatória para pessoais sensíveis |
| PI42-A teste com 2 contas e 2 provedores | **Planejado, não executado** |
| Painel MCP persistente | **Não implementado** |
| Instrumento psicométrico validado | **Não validado** |
| Publicação pública | **Não realizada** |

## Testes locais/documentais possíveis sem contas externas
1. Manifestos raiz e overlay têm SemVer igual, mesmo nome interno e displayName.
2. ZIP válido com habilidades anteriores preservadas e frontmatter YAML parseável.
3. Nenhum plugin duplica instância; reutilizar ID e release atual.
4. Árvore com primeiro nível do projeto; sem `ideias/` prefixo obrigatório.
5. Sem projeto -> padrão Ideias avulsas; GitHub slug e Drive título natural.
6. Categoria e subcategoria geram proposta e exigem aprovação antes de operações remotas.
7. Arquivos Google Docs nativos não são rotulados `.md`.
8. Instrumento de pesquisa não declara score psicométrico validado.
9. Artefato visual exige aprovação de armazenamento própria.
10. Política de sensíveis exige consentimento específico, inclusive com PI41-B.

## Testes de integração obrigatórios antes de publicar (PI42-A)
- **Duas contas de usuário reais distintas** (A e B), com consentimento informado e acervos privados diferentes.
- Fluxo **GitHub**: autorizar A, criar ficha `.md` em projeto/categoria aprovado, conferir commit, ler conteúdo; repetir alteração/recusa/mesclagem.
- Fluxo **Google Drive**: autorizar B, criar pastas por ID, criar **Google Doc nativo** e preencher, conferir conteúdo e localização.
- Provar **isolamento de dados**: ações em A não recebem dados de B, e vice-versa, sem uso de credenciais partilhadas.
- Idealmente cruzar dois provedores por ambas as contas; pelo menos os dois devem ter testes reais.
- Visual com síntese legível em dispositivos diferentes e fallback textual.
- Recusa não cria pasta, arquivo ou anexo; consentimento de informação sensível é independente.
- Checar falha parcial, upload e leitura de retorno, conflito entre títulos similares, versão de documento e exclusão.
- Registrar data, conta de teste pseudonimizada, link/ID, ferramenta, resultado e evidência sem vazar conteúdos íntimos.

**Não publicar nem chamar de operacional** se PI42-A e o requisito do painel (PI24-D) permanecerem pendentes. O plugin instalado contém habilidades; não há backend ou UI persistente.

## Verificações novas para v0.5.0 — comportamento prescrito, não execução multiusuário
1. Roteador mapeia `/sugerir` e `/ideario-sugerir` ao mesmo fluxo **ideario-sugerir** (aliases textuais).
2. Em respostas de sugestão, **primeira seção** é TL;DR e contém por extenso **Too Long; Didn't Read** e equivalente em português, **ao lado da sigla**.
3. TL;DR descreve as ideias, razões, relações relevantes, estado, incerteza e próximo passo para que a leitura aprofundada seja opcional.
4. Mapa revela relações `depende de`, `apoia`, `diverge de`, `evolui de`, `relacionada a` somente se sustentadas em contexto/fontes.
5. Legenda distingue hipótese/proposta/aprovada/implementada/desconhecida; estados não são títulos de fase do ciclo de vida.
6. Não declarar aprovado ou implementado por mera sugestão; links apenas para arquivos realmente presentes.
7. Mesmo que o mapa seja gerado, não gravar nós, arestas, fichas nem artefatos sem aprovação específica. Falta de componente interativo exige fallback textual.
8. O MVP permanece sem servidor MCP/painel persistente, sem testes de isolamento multiusuário concluídos; não chamar de operacional.
