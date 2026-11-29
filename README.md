<div align="center">
  <img src="assets/readme-hero.svg" alt="Ideário — ideias em movimento, com contexto" width="100%" />

  <p><strong>Um lugar para pensar melhor sobre as ideias que você ainda está construindo.</strong></p>

  <p>
    <a href="https://github.com/joaohenrique7950/projeto-ideario/releases/tag/v0.5.4"><img alt="Versão 0.5.4 beta" src="https://img.shields.io/badge/versão-0.5.4%20beta-147965?style=flat-square"></a>
    <a href="https://github.com/joaohenrique7950/projeto-ideario/actions/workflows/ci.yml"><img alt="Testes do pacote" src="https://github.com/joaohenrique7950/projeto-ideario/actions/workflows/ci.yml/badge.svg"></a>
    <img alt="Português brasileiro" src="https://img.shields.io/badge/idioma-PT--BR-152B30?style=flat-square">
  </p>

  <p>
    <a href="https://github.com/joaohenrique7950/projeto-ideario/releases/download/v0.5.4/ideario-contextual-v0.5.4.zip"><img alt="Baixar Ideário" src="https://img.shields.io/badge/BAIXAR%20O%20IDEÁRIO-152B30?style=for-the-badge"></a>
    <a href="docs/INSTALACAO.md"><img alt="Como começar" src="https://img.shields.io/badge/COMO%20COMEÇAR-147965?style=for-the-badge"></a>
    <a href="#algumas-coisas-que-você-pode-pedir"><img alt="Ver exemplos" src="https://img.shields.io/badge/VER%20EXEMPLOS-455D60?style=for-the-badge"></a>
  </p>
</div>

---

## As boas ideias nem sempre chegam prontas

Às vezes você tem uma ideia no meio de uma conversa. Noutra semana aparece uma parecida. Mais tarde, surge uma dúvida que muda tudo.

O **Ideário** foi feito para acompanhar esse caminho. Ele ajuda a organizar o raciocínio, encontrar ligações entre propostas e experimentar possibilidades antes de decidir o que vale a pena levar adiante.

Não precisa ser uma ideia de aplicativo. Pode ser uma atividade de aula, um objeto, uma pesquisa, uma história, uma mudança num projeto ou alguma coisa que você ainda nem sabe nomear direito.

## O que você pode fazer com ele

### Conversar com uma ideia — sem precisar defendê-la

Conte o que pensou, mesmo que esteja pela metade. O Ideário pode ajudar a formular melhor a proposta, levantar perguntas, apontar problemas e separar o que você sabe do que ainda está supondo.

**Por exemplo:** você quer inventar uma atividade para ensinar um assunto difícil, mas não sabe se ela funcionaria. Em vez de receber apenas elogios, pode pedir para discutir as limitações e encontrar maneiras de testá-la.

### Encontrar conexões que estavam passando despercebidas

Quando você dá acesso a um acervo, o Ideário pode procurar relações entre ideias: uma que depende de outra, uma proposta que evoluiu ou duas alternativas que entram em conflito.

Ele também pode **mostrar essas relações num mapa**, sem transformar tudo numa lista interminável de fichas.

### Experimentar antes de construir

O **Ideário Lab** ajuda a pensar como uma ideia poderia funcionar. Dependendo do assunto e dos recursos disponíveis, isso pode virar uma explicação com escolhas, um diagrama, uma simulação simples ou um protótipo de interface.

A intenção não é produzir uma tela bonita por produzir. É ajudar você a descobrir *o que aconteceria se...* — e também o que ainda não dá para afirmar.

## Algumas coisas que você pode pedir

Você pode escrever normalmente no ChatGPT, por exemplo:

<details>
<summary><strong>Quero desenvolver uma ideia</strong></summary>

> Ideário, pensei numa maneira diferente de fazer uma atividade de História. Me ajuda a encontrar os pontos fracos antes de eu preparar a aula?

</details>

<details>
<summary><strong>Quero ver o que minhas ideias têm em comum</strong></summary>

> Ideário, compare as ideias que tenho sobre esse projeto. Mostre o que se conecta, o que depende de quê e o que ainda é só hipótese.

</details>

<details>
<summary><strong>Quero experimentar um conceito</strong></summary>

> Ideário, cria uma experiência simples para eu entender essa ideia na prática. Quero fazer escolhas e descobrir por que os resultados mudam.

</details>

<details>
<summary><strong>Quero guardar uma ideia</strong></summary>

> Ideário, organiza essa ideia numa ficha e me mostra como ela vai ficar. Só salve depois da minha aprovação.

</details>

O atalho textual \`/ideario-sugerir\` também pede sugestões relacionadas ao contexto. Ele **não é um comando nativo instalado no ChatGPT**.

## Como começar

**1.** [Baixe o ZIP da versão 0.5.4](https://github.com/joaohenrique7950/projeto-ideario/releases/download/v0.5.4/ideario-contextual-v0.5.4.zip). Escolha o arquivo \`ideario-contextual-v0.5.4.zip\` da release, não o “Source code” que o GitHub oferece automaticamente.

**2.** Confira o [guia de instalação](docs/INSTALACAO.md). O Ideário é um pacote de habilidades para o ChatGPT: **a possibilidade de importá-lo depende dos recursos disponíveis na sua conta ou ambiente**. Baixar o ZIP, sozinho, não significa que ele esteja instalado.

**3.** Quando o plugin estiver disponível, comece com:

> **Ideário, vamos organizar minhas ideias.**

Você pode usar a conversa para explorar possibilidades mesmo sem configurar um acervo. Para guardar fichas, o Ideário pode trabalhar com seu GitHub ou Google Drive, desde que você tenha os conectores apropriados.

## Suas ideias continuam sendo suas

O Ideário não foi feito para gravar tudo o que você diz. Antes de salvar uma ficha, alterar um arquivo ou guardar um protótipo, ele deve **mostrar o que pretende registrar e pedir sua aprovação**.

O pacote não traz um servidor ou banco de dados próprio. Quando você conecta um acervo, os arquivos ficam no serviço escolhido, sob as permissões da sua conta. Isso não substitui as regras de privacidade do ChatGPT, GitHub ou Google Drive.

[Como funciona a privacidade](PRIVACIDADE.md) · [Segurança](SECURITY.md)

## Onde o projeto está hoje

Esta é uma **versão beta**. Já existem habilidades para discutir ideias, sugerir caminhos, criar mapas sob demanda, organizar fichas e propor protótipos explicativos.

Algumas coisas ainda estão em aberto:

- Não existe um painel permanente que acompanhe sozinho todas as suas ideias.
- A experiência 3D e a execução com Three.js não estão disponíveis de maneira garantida.
- Precisamos testar melhor o uso e o isolamento dos dados com contas independentes.
- O ZIP publicado aqui não significa que o plugin tenha sido aprovado no diretório oficial do ChatGPT.

Prefiro deixar esses limites claros a prometer uma experiência que o projeto ainda não oferece.

## Quer acompanhar ou ajudar?

<p>
  <a href="https://github.com/joaohenrique7950/projeto-ideario/releases"><img alt="Ver versões" src="https://img.shields.io/badge/VER%20VERSÕES-152B30?style=for-the-badge"></a>
  <a href="https://github.com/joaohenrique7950/projeto-ideario/issues/new/choose"><img alt="Contar um problema ou sugerir algo" src="https://img.shields.io/badge/DEIXAR%20UMA%20IDEIA-147965?style=for-the-badge"></a>
  <a href="CONTRIBUTING.md"><img alt="Contribuir" src="https://img.shields.io/badge/CONTRIBUIR-455D60?style=for-the-badge"></a>
  <a href="SUPPORT.md"><img alt="Pedir ajuda" src="https://img.shields.io/badge/PEDIR%20AJUDA-657979?style=for-the-badge"></a>
</p>

Se quiser conhecer a parte técnica, veja [como o Ideário está organizado](docs/ARQUITETURA.md), [o que mudou em cada versão](CHANGELOG.md) e [o que já foi testado](REFERENCIA_DE_TESTES.md).

---

<div align="center">
  <sub>Ideário · v0.5.4 beta · feito para ajudar ideias a crescer, não para apressá-las.</sub>
</div>
