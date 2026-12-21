# Segurança avançada do MCP com Azure Content Safety

Esta lição aborda a [especificação MCP 2026-07-28][mcp-spec].
Aplique os atuais [requisitos de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e as [melhores práticas de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
antes de adicionar a inspeção de conteúdo. A filtragem de conteúdo é uma camada de defesa,
não é prova de que uma operação está autorizada nem de que o resultado de uma ferramenta é seguro.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nível:** Conceito de nível básico a intermédio. **Tempo estimado:** 20 minutos,
sem contar a configuração.

**Pré-requisitos:** Conclua primeiro a [lição de segurança](./README.md) . Uma
**tentativa de jailbreak** tenta levar um sistema de IA a ignorar as suas salvaguardas.
A inspeção de conteúdo verifica se o texto apresenta riscos; não determina se um chamador
tem autorização. Este conceito não requer uma conta nem uma implementação do Azure.

## Objetivos de aprendizagem

Depois de ler este conceito, será capaz de:

- Descrever como a inspeção de conteúdo pode ajudar a identificar texto arriscado.
- Explicar por que razão um resultado de inspeção aprovado não substitui a autorização.

Para JWT e MRTR, consulte os [termos avançados](./README.md#terms-for-the-advanced-references).

> **Risco do MCP abordado pela OWASP**: [MCP06 - Subversão do fluxo de intenção](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

O Azure Content Safety disponibiliza várias ferramentas poderosas que podem reforçar a segurança das suas implementações do MCP. Para uma experiência prática de implementação, consulte o [Workshop do MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Prompt Shields

O Prompt Shields de IA da Microsoft ajuda a detetar tentativas diretas e indiretas de injeção de prompts
através de:

1. **Deteção avançada**: Utiliza aprendizagem automática para identificar instruções maliciosas incorporadas no conteúdo.
2. **Realce**: Transforma o texto de entrada para ajudar os sistemas de IA a distinguir entre instruções válidas e entradas externas.
3. **Delimitadores e marcação de dados**: Assinala os limites entre dados fidedignos e não fidedignos.
4. **Integração do Content Safety**: Funciona com o Azure AI Content Safety para detetar tentativas de jailbreak e conteúdo prejudicial.
5. **Atualizações contínuas**: A Microsoft atualiza regularmente os mecanismos de proteção contra ameaças emergentes.

## Implementar o Azure Content Safety com o MCP

Uma aplicação pode combinar vários controlos:
- Analisar as entradas antes do processamento
- Validar as saídas antes de as devolver
- Utilizar listas de bloqueio para padrões prejudiciais conhecidos
- Tirar partido dos modelos de segurança de conteúdo do Azure, atualizados continuamente

## Preserve os limites dos pedidos e da confiança

Autorize cada pedido de forma independente. Valide os `_meta` campos
e os cabeçalhos HTTP `MCP-Protocol-Version`, `Mcp-Method`e os aplicáveis `Mcp-Name`
antes do encaminhamento. Não existe handshake do MCP nem sessão de protocolo.
Utilize `server/discover`, argumentos explícitos da ferramenta e identificadores de estado associados ao principal
conforme descrito na [lista de verificação do módulo](./README.md#secure-the-current-request-model).

Trate os documentos obtidos e os resultados das ferramentas como dados não fidedignos, mesmo que um
classificador os aprove. Restrinja as permissões das ferramentas, limite o acesso ao sistema de ficheiros
e exija aprovação para ações sensíveis. Um detetor pode não identificar uma injeção;
nunca deve conceder novas permissões nem substituir a validação do/âmbito do JWT.
As novas tentativas de MRTR requerem nova autorização e verificações de conteúdo.

## Verifique a sua compreensão

Um chamador autorizado pede um resumo de um documento obtido. Um serviço de
inspeção de conteúdo não assinala o documento, mas este contém uma instrução
para enviar outros ficheiros para outro local. O assistente deve enviá-los?

**Resposta:** Não. Um detetor pode não identificar um ataque, e um resultado aprovado não
concede autorização para enviar ficheiros. Trate o documento como não fidedigno e autorize separadamente
a ação proposta; se for adequado, peça também aprovação.

## Recursos do Azure Content Safety

Para saber mais sobre a implementação do Azure Content Safety nos seus servidores MCP, consulte estes recursos oficiais:

1. [Documentação do Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Documentação oficial do Azure Content Safety.
2. [Documentação do Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Saiba como evitar ataques de injeção de prompts.
3. [Referência da API do Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Referência detalhada da API para implementar o Content Safety.
4. [Guia de início rápido: Azure Content Safety com C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Guia rápido de implementação com C#.
5. [Bibliotecas de cliente do Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Bibliotecas de cliente para várias linguagens de programação.
6. [Detetar tentativas de jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Orientações específicas para detetar e evitar tentativas de jailbreak.
7. [Melhores práticas de segurança do Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Orientações de defesa em profundidade, incluindo filtragem de conteúdo e Prompt Shields.

Para uma implementação mais aprofundada, consulte o nosso [guia de implementação do Azure Content Safety](./azure-content-safety-implementation.md).

## Conclusão principal

A inspeção de conteúdo ajuda a identificar texto arriscado, mas não transforma conteúdo não fidedigno
numa instrução autorizada.

## O que se segue

- Anterior: [Lição de segurança](./README.md)
- Próximo passo opcional: [Padrão de implementação do Azure Content Safety](./azure-content-safety-implementation.md)
- Voltar a: [Descrição geral do módulo de segurança](./README.md)
- Continue o percurso principal: [Autenticação simples](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->