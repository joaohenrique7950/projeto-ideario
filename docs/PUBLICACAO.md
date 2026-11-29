# Publicação de versões

1. Atualize as duas versões nos manifestos e `CHANGELOG.md`.
2. Execute `python scripts/verify_package.py`.
3. Publique a mudança no `main`; a CI verifica habilidades, pacote e segurança básica.
4. Para a **primeira publicação beta**, a workflow `.github/workflows/release.yml` é acionada em `main`: verifica o pacote e, se ainda não houver release, cria a tag `v0.5.3` e a pré-release com ZIP e SHA-256. Essa automação tenta agir apenas para a primeira versão.
5. Confira [Releases](https://github.com/joaohenrique7950/projeto-ideario/releases). Se falhar por permissões, habilite **Settings → Actions → General → Workflow permissions → Read and write** e execute `workflow_dispatch` de novo. Aponte o erro específico se houver outras políticas.
6. Em versões seguintes, atualize o workflow e use uma tag compatível com o manifest, com revisão de semver.

Uma GitHub Release **não equivale** à publicação no diretório do ChatGPT. Não marque como estável antes dos testes independentes e da decisão de licenciamento.
