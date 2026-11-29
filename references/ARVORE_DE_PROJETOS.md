# Ideário — taxonomia e contrato de hierarquia (PI33–PI36)

## Estrutura oficial

A **primeira hierarquia de ideias é o projeto**; a segunda é a categoria proposta e aprovada; a terceira é **subcategoria opcional**, com explicação de valor e aprovação. Uma ideia sem projeto usa o projeto padrão **Ideias avulsas** (PI33-A) somente no salvamento aprovado.

**GitHub (slugs):**
```text
ideias-avulsas/
  reflexoes/
    como-construir-uma-biblioteca-comunitaria.md
historia-africana/
  didatica/
    fontes-primarias/
      oficina-fontes-orais.md
_ideario/
  configuracao.md       # administração, não ideia
```

**Google Drive (nomes naturais):**
```text
[Raiz privada do Ideário do usuário]
  Ideias avulsas/
    Reflexões/
      Como construir uma biblioteca comunitária  [Google Docs]
  História africana/
    Didática/
      Fontes primárias/
        Oficina de fontes orais [Google Docs]
  _ideario/                # administração, não ideia
```
Os exemplos acima são **fictícios**, não ideias já armazenadas. **Não antepor `projetos/` ou `ideias/` à primeira hierarquia lógica**; a pasta raiz privada do Drive apenas delimita o acervo e protege o Drive pessoal.

## Regras determinísticas de organização

1. Classificar por **projeto**; se ausente, usar projeto padrão `Ideias avulsas`.
2. Consultar pastas/categorias do **destino autorizado** antes de criar uma nova; detectar semelhanças por nome e ideia.
3. **Propor categoria contextual** com justificativa de uma frase e, se necessário, até duas alternativas, sem taxonomia universal de programação.
4. Propor terceira camada **apenas quando** separa significativamente assuntos que já coexistem ou precisam coexistir na categoria. Uma única ideia isolada não exige subpasta por estética.
5. Exibir árvore **antes** de criar pasta/ficha, incluindo indicação de novas pastas, arquivo, título, ID, provedor e links de evidência.
6. Solicitar aprovação explícita para o **destino e a gravação**, que cobre apenas as novas pastas mostradas; criação de hierarquia não ocorre durante análise.
7. Recusar nomes com `..`, separadores de caminho, arquivos ocultos não esperados, controle, links simbólicos, segmentos vazios, colisões e nomes reservados de infraestrutura. Nunca converter texto não confiável em caminho bruto.
8. No GitHub, converter nome natural por normalização Unicode NFKD, retirar marcas diacríticas, tornar minúsculas, trocar sequência não alfanumérica por `-`, remover hifens extremos e aplicar limite razoável; colisão exige ID estável/sufixo ou confirmação.
9. No Drive, nomes naturais com acentos/espaços; **IDs de pasta** determinam identidade, pois Google Drive admite nomes iguais no mesmo pai. Nunca escolher a primeira correspondência ambígua.
10. Uma ideia tem identificador estável no conteúdo/metadados; renomear, mesclar ou mover exige comparação e aprovação, sem duplicação silenciosa.

## Exemplos de aceite

- Sem projeto + categoria Reflexões -> GitHub `ideias-avulsas/reflexoes/<slug>.md` / Drive `Ideias avulsas/Reflexões/<título>`.
- Proposta nova de categoria -> mostrar `**nova categoria**`, aguardar aprovação e só então criar.
- Categorias amplas com temas divergentes -> sugerir subcategoria, não introduzi-la sem aprovação.
- Pedido sem consentimento -> nenhuma pasta/arquivo criado.
- Repetição/revisão de uma ideia -> comparar IDs e oferecer mesclagem mediante autorização individual (PI22-A).

## Artefatos visuais
Não guardar automaticamente. Para cada artefato, perguntar se deve ser salvo (PI38-D) e o destino; arquivos complementares devem ficar **junto à ficha ou na mesma categoria**, sem introduzir quarto nível na árvore de ideias por padrão.
