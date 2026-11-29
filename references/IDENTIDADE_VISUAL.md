# Ideário — favicon e ícone do plugin

**Versão:** 0.4.1 — somente identidade visual. Nenhum comportamento ou autorização de acesso foi alterado.

## Significado
O glifo tem um ponto de origem e três ramificações: uma ideia torna-se uma rede de possibilidades, categorias e relações. A estrutura evoca a organização por projeto → categoria → eventual subcategoria, sem recorrer ao ícone genérico de lâmpada.

## Especificações
- Fundo azul-petróleo: `#172A36`.
- Linhas e nós laterais em marfim: `#F7F8F0`.
- Pontos de início/fim em verde-claro: `#C5EF8C`.
- Símbolo vetorial `assets/ideario-mark.svg`, quadrado, cantos arredondados.
- Logo principal `assets/ideario-logo-512.png` usado na listagem do plugin.
- Ícone compacto `assets/ideario-composer-128.png` usado pelo compositor, quando suportado.
- Favicon de navegador `assets/favicon.ico`, além de `assets/favicon-16.png` e `assets/favicon-32.png` para integração futura com site próprio.

As versões de favicon são **recursos empacotados**. O pacote de habilidades não tem site próprio: um `favicon.ico` só será mostrado na aba de navegador quando um website hospedar esse recurso. A lista de plugins pode exibir `logo`/`composerIcon` conforme suporte do cliente.
