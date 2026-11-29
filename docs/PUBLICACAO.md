# Publicação de versões

1. Altere as versões de `plugin.json` e `.codex-plugin/plugin.json` para o mesmo SemVer.
2. Registre a mudança em `CHANGELOG.md` e `RELEASE_NOTES.md`, sem prometer recursos não testados.
3. Execute `python scripts/verify_package.py` e `python scripts/package_plugin.py --tag v<versão> --output <arquivo>.zip`.
4. Ao atualizar `main`, a CI valida o pacote e a automação `.github/workflows/release.yml` consulta o manifest, cria tag e **pré-release beta somente se a tag ainda não estiver publicada**.
5. Confira [Releases](https://github.com/joaohenrique7950/projeto-ideario/releases). Se houver bloqueio de permissão, habilite **Settings → Actions → General → Workflow permissions → Read and write** e execute `workflow_dispatch` novamente.
6. Nunca sobrescreva assets de uma release histórica. Avance a versão para publicar uma distribuição nova.

**Histórico:** primeira beta `v0.5.3`; atualização visual/distribuição `v0.5.4`. Identidade visual independente `1.0.0`.

Uma GitHub Release não equivale a publicação no diretório ChatGPT. Instalação e isolamento entre duas contas e dois provedores continuam sem validação completa.
