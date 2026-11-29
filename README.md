# Ideário — ideias conectadas e protótipos exploráveis

![Marca do Ideário](assets/ideario-mark.svg)

**MVP beta · v0.5.3 · Português · Plugin de habilidades para ChatGPT**

O **Ideário** ajuda a descobrir, analisar, organizar, relacionar e explorar ideias de qualquer área. Seu **Ideário Lab** transforma conceitos em experiências de compreensão, escolhas e contraprovas, usando os recursos efetivamente disponíveis no ambiente.

[![Validação](https://github.com/joaohenrique7950/projeto-ideario/actions/workflows/ci.yml/badge.svg)](https://github.com/joaohenrique7950/projeto-ideario/actions/workflows/ci.yml)
[![Primeira versão](https://img.shields.io/badge/release-v0.5.3--beta-orange)](https://github.com/joaohenrique7950/projeto-ideario/releases/tag/v0.5.3)

## 📦 Download e instalação

**[Baixar a versão v0.5.3 (ZIP do plugin)](https://github.com/joaohenrique7950/projeto-ideario/releases/download/v0.5.3/ideario-contextual-v0.5.3.zip)** · [Notas da versão](https://github.com/joaohenrique7950/projeto-ideario/releases/tag/v0.5.3)

1. Entre em **Releases** e obtenha `ideario-contextual-v0.5.3.zip` (não o ZIP de código-fonte automático do GitHub).
2. Importe o pacote **somente se seu ambiente ChatGPT oferecer instalação/importação compatível**. O download sozinho não instala o plugin. Consulte [instalação e requisitos](docs/INSTALACAO.md).
3. No ChatGPT, solicite: **“Ideário, configure meu acervo”**.

> **Atenção:** este repositório distribui o pacote de habilidades em **beta**, não uma aplicação independente ou plugin listado/aprovado no diretório público do ChatGPT. A instalação pode não estar disponível em todas as contas.

## ✨ Funcionalidades

| Recurso | O que faz |
|---|---|
| **Ideias contextuais** | Analisa propostas e sugere relações sustentadas por evidência |
| **`/sugerir`** | TL;DR explicativo e recomendações conectadas |
| **Mapas de ideias** | Mostra dependências, vínculos e estados, com foco mobile-first |
| **Ideário Lab** | Demonstra conceitos com linguagem natural, escolhas e contraprovas |
| **Organização** | Propõe projetos e categorias; grava somente com consentimento |
| **Acervo próprio** | GitHub (Markdown) ou Google Drive (Docs nativos) quando conectados |

Os comandos `/sugerir` e `/ideario-*` são **aliases textuais de conversa**, não comandos globais instalados no cliente.

### Exemplo de uso

> “Ideário, analise esta ideia de uma atividade didática para explicar causalidade. Mostre como ela se conecta às minhas outras propostas e crie um protótipo que eu consiga experimentar.”

## 🔐 Privacidade e consentimento

O Ideário **não inclui servidor, banco, telemetria ou credenciais próprias**. Cada pessoa utiliza seu próprio GitHub ou Google Drive, quando disponível. Leitura de dados privados depende de conectores autorizados. **Nenhum mapa, ficha ou protótipo é salvo automaticamente**: prévia e aprovação são exigidas por operação e destino. Dados pessoais sensíveis requerem permissão específica.

O repositório **não contém acervos de ideias de usuários**. Confira [Privacidade](PRIVACIDADE.md) e [Consentimento](references/FLUXOS_DE_CONSENTIMENTO.md).

## 🧪 Limitações do beta

- Funciona como **plugin de habilidades (skills-only)**, sem painel MCP persistente, backend ou grafo gravado em segundo plano.
- Three.js, execução de código e experiências 3D **não são garantidos**: dependem do ambiente e devem ser verificadas.
- Não fornece avaliação psicométrica validada nem comprova experimentalmente ideias.
- Testes completos com duas contas independentes e GitHub/Drive ainda são necessários antes de declarar maturidade para publicação geral.
- O código-fonte ainda **não tem licença de código aberto definida**; confira [Licenciamento](docs/LICENCIAMENTO.md).

## 🛠️ Desenvolvimento

```bash
python scripts/verify_package.py
python scripts/package_plugin.py --tag v0.5.3 --output ideario-contextual-v0.5.3.zip
```

Versão da distribuição: `0.5.3` nos manifestos, tag `v0.5.3` e **pré-release (beta)** no GitHub.

Consulte [Arquitetura](docs/ARQUITETURA.md), [Contribuição](CONTRIBUTING.md), [Segurança](SECURITY.md), [Suporte](SUPPORT.md), [Changelog](CHANGELOG.md) e [Release notes](RELEASE_NOTES.md).

**Repositório público para o pacote, não para o acervo pessoal.**
