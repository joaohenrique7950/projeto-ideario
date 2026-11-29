# Arquitetura do Ideário MVP

Atualmente um conjunto de **12 habilidades e referências** interpretadas pelo ChatGPT. Não há servidor MCP, API do Ideário, cache universal, indexador, banco, tela persistente nem varredura em segundo plano.

Fluxo: contexto autorizado → análise → mapa ou protótipo adequado → proposta de artefato → prévia → consentimento específico → conector do usuário (GitHub ou Google Drive) → verificação de leitura.

Apenas componentes de UI que o host realmente suporta podem ser chamados de interativos. Three.js/3D exige validação de execução; a apresentação de mock não equivale a teste real. Os estados de ideia, aprovação, implementação e profundidade do protótipo são distintos.
