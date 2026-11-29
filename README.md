<div align="center">
  <img src="assets/readme-hero.svg" alt="Ideário — ideias em movimento, com contexto" width="100%" />
</div>

<div align="center">
  <a href="https://github.com/joaohenrique7950/projeto-ideario/releases/tag/v0.5.4"><img alt="MVP beta v0.5.4" src="https://img.shields.io/badge/versão-v0.5.4%20beta-147965?style=flat-square" /></a>
  <a href="https://github.com/joaohenrique7950/projeto-ideario/actions/workflows/ci.yml"><img alt="CI do Ideário" src="https://github.com/joaohenrique7950/projeto-ideario/actions/workflows/ci.yml/badge.svg" /></a>
  <a href="docs/INSTALACAO.md"><img alt="Português" src="https://img.shields.io/badge/idioma-PT--BR-152B30?style=flat-square" /></a>
  <a href="docs/LICENCIAMENTO.md"><img alt="Licenciamento pendente" src="https://img.shields.io/badge/licença-pendente-657979?style=flat-square" /></a>
</div>

<div align="center">
  <strong>Descubra ideias. Entenda conexões. Explore possibilidades.</strong><br />
  Um plugin de habilidades para analisar, organizar e prototipar ideias com fontes, contexto e consentimento.
</div>

<p align="center">
  <a href="https://github.com/joaohenrique7950/projeto-ideario/releases/download/v0.5.4/ideario-contextual-v0.5.4.zip"><img alt="Baixar Ideário" src="https://img.shields.io/badge/BAIXAR%20IDEÁRIO-152B30?style=for-the-badge" /></a>
  <a href="docs/INSTALACAO.md"><img alt="Guia de instalação" src="https://img.shields.io/badge/COMO%20USAR-455D60?style=for-the-badge" /></a>
</p>

<p align="center">
  <a href="#três-movimentos-uma-ideia">Funcionalidades</a> ·
  <a href="#instalação-e-primeiros-passos">Primeiros passos</a> ·
  <a href="docs/ARQUITETURA.md">Arquitetura</a> ·
  <a href="SUPPORT.md">Suporte</a>
</p>

---

## Três movimentos, uma ideia

| Explorar | Conectar | Experimentar |
|:--|:--|:--|
| **Ideias com contexto.** Investiga problemas, hipóteses e alternativas sem inventar evidências. | **Mapas de relações.** Mostra como propostas, decisões e projetos se relacionam, com fontes e estados separados. | **Ideário Lab.** Transforma conceitos em demonstrações compreensíveis, escolhas e contraprovas quando o ambiente permite. |
| Sugestões com TL;DR explicativo, comparação e rastreabilidade. | Organização por projeto/categoria no próprio acervo. | Texto, diagramas, experiências interativas ou formatos visuais adequados à ideia. |

O Ideário não transforma ideias automaticamente em produtos prontos: os protótipos distinguem **conceito, hipótese, código gerado, teste executado e implementação real**.

## Instalação e primeiros passos

**1. Baixe o plugin beta:** [ideario-contextual-v0.5.4.zip](https://github.com/joaohenrique7950/projeto-ideario/releases/download/v0.5.4/ideario-contextual-v0.5.4.zip). O ZIP da release é diferente do ZIP de código-fonte gerado automaticamente pelo GitHub.

**2. Confira compatibilidade:** a importação depende de um ambiente ChatGPT com suporte a pacotes de habilidades. Baixar um ZIP **não instala automaticamente** o plugin. Leia o [guia de instalação](docs/INSTALACAO.md).

**3. Inicie o uso:** peça **“Ideário, configure meu acervo”**. O GitHub ou o Google Drive são opcionais para começar a explorar; para salvar, é necessária conexão da sua própria conta e confirmação explícita de cada gravação.

**4. Experimente:**

```text
Ideário, analise esta ideia e identifique suas relações com outras propostas.
Ideário, mostre um mapa compacto das conexões que possuem evidência.
Ideário, crie um protótipo para eu compreender e experimentar esta ideia.
/ideario-sugerir
```

Os comandos com `/` são **atalhos textuais**, não comandos globais nativos da interface.

## Privacidade não é uma opção extra

O Ideário não traz backend, banco de dados ou telemetria próprios. Usa fontes e conectores **realmente disponíveis** ao usuário; nenhum mapa, ficha ou protótipo é gravado sem prévia e autorização do artefato e destino. Dados sensíveis exigem cuidado e consentimento específicos.

[Política de privacidade](PRIVACIDADE.md) · [Fluxos de consentimento](references/FLUXOS_DE_CONSENTIMENTO.md) · [Segurança](SECURITY.md)

## O que está pronto — e o que ainda não está

| Disponível | Em desenvolvimento / não validado |
|:--|:--|
| Skills de análise, sugestão, organização e prototipagem contextual | Painel persistente e backend independente |
| Mapas sob demanda com fontes e limites declarados | Execução Three.js universal / 3D garantido |
| Fluxos consentidos para GitHub ou Drive, quando conectados | Testes de instalação e isolamento entre duas contas |
| Primeiro lançamento distribuído como **beta** | Publicação aprovada no diretório oficial do ChatGPT |

Não apresentamos métricas ou validações de aprendizagem que não tenham sido realizadas. Confira [critérios e evidências](REFERENCIA_DE_TESTES.md).

## Código, documentação e comunidade

<p>
  <a href="https://github.com/joaohenrique7950/projeto-ideario/releases"><img alt="Releases" src="https://img.shields.io/badge/RELEASES-152B30?style=for-the-badge" /></a>
  <a href="https://github.com/joaohenrique7950/projeto-ideario/issues/new/choose"><img alt="Reportar problema" src="https://img.shields.io/badge/REPORTAR%20BUG-455D60?style=for-the-badge" /></a>
  <a href="CONTRIBUTING.md"><img alt="Contribuir" src="https://img.shields.io/badge/CONTRIBUIR-147965?style=for-the-badge" /></a>
  <a href="CHANGELOG.md"><img alt="Changelog" src="https://img.shields.io/badge/CHANGELOG-657979?style=for-the-badge" /></a>
</p>

**Desenvolvimento local** (com Python e os requisitos do pacote):

```bash
python scripts/verify_package.py
python scripts/package_plugin.py --tag v0.5.4 --output ideario-contextual-v0.5.4.zip
```

> O código do projeto ainda não possui licença open source definida. Publicação no GitHub não equivale a permissão geral de redistribuição comercial. Consulte [Licenciamento](docs/LICENCIAMENTO.md).

---

<div align="center">
  <sub>Ideário · ideias em movimento, com contexto · MVP beta v0.5.4</sub>
</div>