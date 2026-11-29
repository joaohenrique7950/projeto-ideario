# Modelo de ficha de ideia (Markdown)

> Esta é a especificação de formato; o conteúdo abaixo é exemplo de estrutura, **não uma ideia do usuário**.

```markdown
---
id: IDEA-AAAA-NNN
titulo: "Título"
dominio: "Pesquisa | Educação | Arte | Produto | ..."
estado: "descoberta | exploração | validação | execução | arquivada"
criada_em: AAAA-MM-DD
atualizada_em: AAAA-MM-DD
privacidade: "privado"
---

# Título da ideia

## Resumo e problema
## Proposta e contribuição
## Contexto e histórico de evolução
## Evidências e fontes consultadas
## Observações por dimensão
| Dimensão | Evidência observada | Contraprova ou incerteza | Leitura qualitativa |
|---|---|---|---|
| Recorrência | ... | ... | ... |
| Elaboração | ... | ... | ... |
| Intenção explícita | ... | ... | ... |
| Viabilidade | ... | ... | ... |
| Originalidade / conexões | ... | ... | ... |
| Impacto | ... | ... | ... |

## Projetos e ideias relacionados
## Hipóteses, limitações e riscos
## Recursos e próximos experimentos
## Decisões aprovadas
## Histórico de versões
## Aprovação de registro e citações (sem guardar segredo)
```

- Nenhuma nota numérica pode ser chamada de **psicométrica** até validação.
- A proveniência de trechos exige consentimento específico.
- O ID e caminho final são escolhidos no setup; nunca inventar vínculo a outro repo.

## Regras aprovadas de ciclo de vida
**PI23-A:** `descoberta → exploração → validação → execução → arquivamento`. Etapas não são julgamento de qualidade humana e podem retroceder quando a ideia é reformulada. **PI22-A:** ao encontrar ficha semelhante, propor mesclagem com prévia e exigir aprovação antes de sobrescrever/arquivar qualquer ficha. **PI26-A:** manter até pedido de retirada/correção e informar limitação do histórico Git.

## Uso multiusuário
O `repo_full_name` de cada ficha deve pertencer ao usuário autenticado/configurado; não usar `usuario-exemplo/*` como padrão global. Cada gravação exige mostrar o caminho final, a prévia exata e as citações literais a serem armazenadas. Resumos sem trechos literais também exigem aprovação para salvar.

## Localização da ficha (atualização v0.3.0)
Local obrigatório e aprovado: `<Projeto>/<Categoria>/<slug>.md` ou `<Projeto>/<Categoria>/<Subcategoria>/<slug>.md`, sem diretório `ideias/` anterior ao projeto. O provedor é GitHub ou Google Drive; no Drive, Markdown literal depende da capacidade de upload confirmada, caso contrário solicitar escolha entre exportação e conversão para Google Doc. Ver `ARVORE_DE_PROJETOS.md` e `MVP_CONECTORES.md`. A origem de evidências e artefatos só é registrada mediante consentimento específico.
