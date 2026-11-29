---
name: ideias-setup
description: Configurar o Ideário para cada pessoa, escolhendo GitHub ou Google Drive, pastas e privacidade, capacidades visuais, convenções de comando e preferências consentidas, sem backend próprio.
---

# Setup do Ideário — PI01–PI42

Ler `../../references/SETUP.md`, `../../references/DECISOES_PI31_PI42.md`, `../../references/MVP_CONECTORES.md`, `../../references/FLUXOS_DE_CONSENTIMENTO.md`.

1. Identificar que o plugin é **skills-only** sem MCP App ou banco próprio e confirmar as capacidades do ChatGPT realmente disponíveis nesta sessão.
2. Perguntar só o indispensável, pois as decisões PI01–PI42 já estão fechadas. O usuário escolhe **GitHub ou Google Drive**, com repositório ou pasta privada da própria pessoa. Não solicitar segredo em chat.
3. Confirmar conexão e o destino por ID/URL real; se faltar repositório, orientar criação na interface apropriada, sem inventar ferramenta de criação.
4. Configurar áreas excluídas (padrão: qualquer tema pode ser ideia) mas **pedir consentimento específico antes de analisar algo sensível**.
5. Explicar e demonstrar escolha automática do melhor visual, se o host suportar. Não chamar isso de painel integrado persistente.
6. Ao salvar, apresentar árvore com projeto padrão **Ideias avulsas** se não houver projeto; categoria sugerida + subcategoria opcional aprovada.
7. Aplicar GitHub: slugs e `.md`; Drive: nomes naturais e Google Docs nativo.
8. Perguntar se a pessoa aprova armazenar **configuração não sensível** no destino. Se não, perguntar novamente apenas quando necessário (PI39-D).
9. Explicar comandos textuais `/ideario-*` + linguagem natural; não declarar slash commands nativos do cliente.
10. Antes de publicar, solicitar evidências de testes **de duas contas distintas e ambos os conectores** (PI42-A); não supor sucesso.
