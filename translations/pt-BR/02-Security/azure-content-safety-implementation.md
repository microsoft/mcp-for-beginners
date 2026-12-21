# Implementação do Azure Content Safety com MCP

Esta lição tem como referência [a especificação MCP 2026-07-28][mcp-spec].
Aplique os requisitos atuais de [autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e [as práticas recomendadas oficiais de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Este documento descreve um padrão de integração, não uma implementação executável do SDK do Azure.
O exemplo local de autorização que acompanha este material não implanta recursos do Azure.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nível:** Referência de design intermediária. **Tempo estimado:** 20 minutos,
sem contar a configuração.

**Pré-requisitos:** Leia sobre [os conceitos do Azure Content Safety](./azure-content-safety.md)
e conclua a [lição de segurança](./README.md). **Middleware** é um código que
é executado como parte do processamento de solicitações; um **classificador** analisa o conteúdo em busca de
possíveis riscos. O resultado de um classificador não concede autorização. Consulte os
[termos avançados](./README.md#terms-for-the-advanced-references) para solicitações OAuth
. Esta página descreve onde as verificações devem ser feitas; não é uma implementação executável do
SDK do Azure. Use o início rápido do Azure vinculado para configurar o serviço.

## Objetivos de aprendizagem

Após ler esta referência de design, você poderá:

- Posicionar a inspeção de conteúdo e a autorização em um fluxo de solicitações.
- Descrever o que fazer quando uma verificação de inspeção obrigatória expirar.

> **Risco do OWASP MCP abordado**: [MCP06 - Subversão do fluxo de intenção](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Para reforçar a segurança do MCP contra injeção de prompt, envenenamento de ferramentas e outras vulnerabilidades específicas de IA, é altamente recomendável integrar o Azure Content Safety. Este guia de implementação está alinhado ao [Workshop do MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integração com o servidor MCP

Para integrar o Azure Content Safety ao seu servidor MCP, adicione o filtro de segurança de conteúdo como middleware ao pipeline de processamento de solicitações:

1. Inicialize o filtro durante a inicialização do servidor.
2. Autentique cada solicitação, valide os escopos e argumentos e verifique seus
   `Host`, `Origin`, reservados `_meta`, e cabeçalhos HTTP espelhados.
3. Inspecione o conteúdo não confiável antes da execução da ferramenta. Mantenha as permissões de operação
   independentes da decisão do classificador de conteúdo.
4. Inspecione o conteúdo de saída antes de retorná-lo, inclusive o conteúdo obtido
   de ferramentas downstream. Preserve o `resultType` envelope do protocolo.
5. Registre eventos de segurança com dados redigidos e gere alertas sobre violações de políticas, sem
   registrar tokens, dados pessoais ou conteúdo sensível bruto.
6. Em caso de falha na inspeção, interrompa a ação protegida e retorne um
   erro explícito. Nunca prossiga como se a verificação de segurança tivesse sido aprovada.

O MCP `2026-07-28` não tem handshake de inicialização nem sessão de protocolo. Use
`server/discover` e argumentos explícitos ou identificadores vinculados à entidade principal. Para
MRTR, reautorize e inspecione o conteúdo em cada nova tentativa; verifique o conteúdo protegido
`requestState` antes de usá-lo. Consulte a
[lista de verificação do modelo de solicitação](./README.md#secure-the-current-request-model).

A inspeção de conteúdo pode ajudar a identificar texto inseguro ou adversarial, mas não pode
garantir a detecção de envenenamento de ferramentas, exfiltração de dados ou conteúdo nocivo.
Use verificações de integridade das ferramentas, controles de acesso e tratamento de saída como
defesas separadas.

## Verifique um caminho de falha

Suponha que o serviço de inspeção expire antes que uma ferramenta execute uma ação
que, de acordo com sua política, precisa ser inspecionada. Interrompa essa ação e retorne um
erro explícito em vez de tratar a expiração como aprovação. Tente novamente somente
depois que uma nova solicitação for autorizada e a inspeção for concluída com sucesso.

## Práticas recomendadas para a integração do Azure Content Safety

1. **Listas de bloqueio personalizadas**: Crie listas de bloqueio personalizadas especificamente para padrões de injeção no MCP
2. **Ajuste de gravidade**: Ajuste os limites de gravidade de acordo com seu caso de uso específico e sua tolerância a riscos
3. **Cobertura abrangente**: Aplique verificações de segurança de conteúdo a todas as entradas e saídas
4. **Cache**: Associe os resultados da inspeção ao conteúdo, à política, à/versão do modelo e à
   fronteira do locatário. Respeite `ttlMs`/`cacheScope` para resultados do MCP; não reutilize
   conteúdo em cache nem decisões de autorização de outra entidade principal.
5. **Comportamento em caso de falha**: Falhe de forma segura, negando a operação, para operações que exigem inspeção
   quando o serviço expirar ou estiver indisponível; retorne um erro explícito
6. **Feedback do usuário**: Forneça feedback claro aos usuários quando o conteúdo for bloqueado por motivos de segurança
7. **Melhoria contínua**: Atualize regularmente as listas de bloqueio e os padrões com base nas ameaças emergentes

Os classificadores não impedem de forma confiável toda injeção de prompt. Trate o conteúdo aceito
como não confiável, aplique o princípio do menor privilégio, restrinja o acesso ao sistema de arquivos após
resolver links simbólicos e mantenha a aprovação humana para ações sensíveis.

## Recursos adicionais

### Orientações de segurança do OWASP MCP
- [Guia de segurança do OWASP MCP para Azure](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 abrangente com implementação no Azure
- [MCP06 - Injeção de prompt](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Padrões detalhados para mitigar injeção de prompt
- [Workshop do MCP Security Summit](https://azure-samples.github.io/sherpa/) - O Camp 3: I/O Security aborda a segurança de conteúdo

### Documentação do Azure
- [Visão geral do Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Documentação do Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Início rápido do Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Conclusão

Inspecione o conteúdo como uma camada separada e interrompa as ações protegidas quando uma
inspeção obrigatória falhar. Continue autorizando solicitações e restringindo o acesso às ferramentas.

## O que vem a seguir

- Anterior: [Conceitos do Azure Content Safety](./azure-content-safety.md)
- Voltar para: [Lição de segurança](./README.md)
- Continue a jornada principal: [Autenticação simples](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->