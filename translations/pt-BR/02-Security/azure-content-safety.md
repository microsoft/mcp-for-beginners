# Segurança avançada de MCP com Azure Content Safety

Esta lição aborda [a especificação do MCP 2026-07-28][mcp-spec].
Aplique os atuais [requisitos de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e [práticas recomendadas de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
antes de adicionar a inspeção de conteúdo. A filtragem de conteúdo é uma camada de defesa,
não uma prova de que uma operação está autorizada ou de que a saída da ferramenta é segura.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nível:** Conceito de iniciante a intermediário. **Tempo estimado:** 20 minutos,
sem contar a configuração.

**Pré-requisitos:** Conclua primeiro a [lição de segurança](./README.md) primeiro. Uma
**tentativa de jailbreak** tenta fazer com que um sistema de IA ignore suas proteções.
A inspeção de conteúdo verifica se há riscos no texto; ela não determina se quem faz a solicitação
tem permissão. Este conceito não exige uma conta ou implantação do Azure.

## Objetivos de aprendizagem

Após ler este conceito, você será capaz de:

- Descrever como a inspeção de conteúdo pode ajudar a identificar textos arriscados.
- Explicar por que um resultado aprovado na inspeção não substitui a autorização.

Para JWT e MRTR, consulte os [termos avançados](./README.md#terms-for-the-advanced-references).

> **Risco do MCP abordado pelo OWASP**: [MCP06 - Subversão do fluxo de intenção](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

O Azure Content Safety oferece várias ferramentas poderosas que podem reforçar a segurança das suas implementações de MCP. Para ter experiência prática de implementação, consulte o [Workshop do MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Prompt Shields

As proteções de prompt de IA da Microsoft ajudam a detectar tentativas diretas e indiretas de injeção de prompt
por meio de:

1. **Detecção avançada**: Usa aprendizado de máquina para identificar instruções maliciosas incorporadas ao conteúdo.
2. **Destaque**: Transforma o texto de entrada para ajudar os sistemas de IA a distinguir instruções válidas de entradas externas.
3. **Delimitadores e marcação de dados**: Marca limites entre dados confiáveis e não confiáveis.
4. **Integração com Content Safety**: Funciona com o Azure AI Content Safety para detectar tentativas de jailbreak e conteúdo nocivo.
5. **Atualizações contínuas**: A Microsoft atualiza regularmente os mecanismos de proteção contra ameaças emergentes.

## Implementação do Azure Content Safety com MCP

Um aplicativo pode combinar vários controles:
- Verificar as entradas antes do processamento
- Validar as saídas antes de retorná-las
- Usar listas de bloqueio para padrões nocivos conhecidos
- Aproveitar os modelos de segurança de conteúdo do Azure, atualizados continuamente

## Preserve os limites de solicitação e de confiança

Autorize cada solicitação de forma independente. Valide os `_meta` campos
e o HTTP `MCP-Protocol-Version`, `Mcp-Method`e os `Mcp-Name`
cabeçalhos aplicáveis antes do envio. Não há handshake MCP nem sessão de protocolo.
Use `server/discover`, argumentos explícitos da ferramenta e estado vinculado à entidade principal
identificadores, conforme descrito na [lista de verificação do módulo](./README.md#secure-the-current-request-model).

Trate documentos recuperados e saídas de ferramentas como dados não confiáveis, mesmo depois que um
classificador os aprovar. Restrinja as permissões das ferramentas, confine o acesso ao sistema de arquivos
e exija aprovação para ações confidenciais. Um detector pode não identificar uma injeção;
ele nunca deve conceder novas permissões nem substituir a validação do escopo do/JWT.
Repetições de MRTR exigem nova autorização e verificações de conteúdo.

## Verifique sua compreensão

Uma pessoa autorizada solicita um resumo de um documento recuperado. Um serviço de
inspeção de conteúdo não sinaliza o documento, mas ele contém uma instrução
para enviar outros arquivos para outro lugar. O assistente deve enviá-los?

**Resposta:** Não. Um detector pode não identificar um ataque, e um resultado aprovado não
concede permissão para enviar arquivos. Trate o documento como não confiável e autorize separadamente
e, quando apropriado, solicite aprovação para a ação proposta.

## Recursos do Azure Content Safety

Para saber mais sobre como implementar o Azure Content Safety com seus servidores MCP, consulte estes recursos oficiais:

1. [Documentação do Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Documentação oficial do Azure Content Safety.
2. [Documentação do Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Saiba como prevenir ataques de injeção de prompt.
3. [Referência da API do Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Referência detalhada da API para implementar o Content Safety.
4. [Início rápido: Azure Content Safety com C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Guia de implementação rápida usando C#.
5. [Bibliotecas cliente do Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Bibliotecas cliente para várias linguagens de programação.
6. [Detectar tentativas de jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Orientações específicas para detectar e prevenir tentativas de jailbreak.
7. [Práticas recomendadas de segurança do Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Orientações de defesa em profundidade, incluindo filtragem de conteúdo e Prompt Shields.

Para uma implementação mais aprofundada, consulte nosso [guia de implementação do Azure Content Safety](./azure-content-safety-implementation.md).

## Conclusão

A inspeção de conteúdo ajuda a identificar textos arriscados, mas não transforma conteúdo não confiável
em uma instrução autorizada.

## O que vem a seguir

- Anterior: [Lição de segurança](./README.md)
- Próxima etapa opcional: [Padrão de implementação do Azure Content Safety](./azure-content-safety-implementation.md)
- Voltar para: [Visão geral do módulo de segurança](./README.md)
- Continue a jornada principal: [Autenticação simples](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->