# Implementar o Azure Content Safety com MCP

Esta lição tem como referência [a especificação MCP 2026-07-28][mcp-spec].
Aplique os atuais [requisitos de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e [as melhores práticas oficiais de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Descreve um padrão de integração, não uma implementação executável do SDK do Azure.
O exemplo de autorização local que o acompanha não implementa recursos do Azure.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nível:** Referência de conceção intermédia. **Tempo estimado:** 20 minutos,
sem contar com a configuração.

**Pré-requisitos:** Leia os [conceitos do Azure Content Safety](./azure-content-safety.md)
e conclua a [lição de segurança](./README.md). **Middleware** é código que
é executado como parte do processamento de pedidos; um **classificador** analisa o conteúdo para detetar
riscos potenciais. O resultado de um classificador não concede autorização. Consulte os
[termos avançados](./README.md#terms-for-the-advanced-references) para os
termos de pedido OAuth. Esta página descreve onde devem ser efetuadas as verificações; não é uma implementação executável do
SDK do Azure. Utilize o início rápido do Azure associado para configurar o serviço.

## Objetivos de aprendizagem

Depois de ler esta referência de conceção, será capaz de:

- Posicionar a inspeção de conteúdo e a autorização num fluxo de pedidos.
- Descrever o que fazer quando uma verificação de inspeção obrigatória excede o tempo limite.

> **Risco do MCP abordado pela OWASP**: [MCP06 - Subversão do fluxo de intenção](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Para reforçar a segurança do MCP contra a injeção de pedidos, o envenenamento de ferramentas e outras vulnerabilidades específicas da IA, é altamente recomendável integrar o Azure Content Safety. Este guia de implementação está alinhado com o [Workshop do MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: E/S Segurança.

## Integração com o servidor MCP

Para integrar o Azure Content Safety com o servidor MCP, adicione o filtro de segurança de conteúdo como middleware no pipeline de processamento de pedidos:

1. Inicialize o filtro durante o arranque do servidor.
2. Autentique cada pedido, valide os âmbitos e os argumentos e verifique os respetivos
   `Host`, `Origin`, reservados `_meta`e cabeçalhos HTTP espelhados.
3. Inspecione o conteúdo não fidedigno antes da execução da ferramenta. Mantenha as permissões das operações
   independentes da decisão do classificador de conteúdo.
4. Inspecione o conteúdo de saída antes de o devolver, incluindo o conteúdo obtido
   de ferramentas a jusante. Preserve o `resultType` envelope do protocolo.
5. Registe eventos de segurança com dados ocultados e alerte para violações de políticas sem
   registar tokens, dados pessoais ou conteúdo sensível em bruto.
6. Se a inspeção falhar, interrompa a ação protegida e devolva um
   erro explícito. Nunca prossiga como se a verificação de segurança tivesse sido aprovada.

O MCP `2026-07-28` não tem um handshake de inicialização nem uma sessão de protocolo. Utilize
`server/discover` e argumentos explícitos ou identificadores associados ao principal. Para
MRTR, volte a autorizar e a inspecionar o conteúdo em cada repetição; verifique os dados protegidos
`requestState` antes de os utilizar. Consulte a
[lista de verificação do modelo de pedidos](./README.md#secure-the-current-request-model).

A inspeção de conteúdo pode ajudar a identificar texto inseguro ou adversarial, mas não pode
garantir a deteção do envenenamento de ferramentas, da exfiltração de dados ou de conteúdo nocivo.
Utilize verificações de integridade das ferramentas, controlos de acesso e tratamento de resultados como
defesas distintas.

## Verificar um cenário de falha

Suponha que o serviço de inspeção excede o tempo limite antes de uma ferramenta executar uma ação
que, segundo a sua política, tem de ser inspecionada. Interrompa essa ação e devolva um
erro explícito, em vez de considerar o tempo limite como um resultado aprovado. Só tente novamente
depois de um novo pedido ser autorizado e de a inspeção ser bem-sucedida.

## Melhores práticas para a integração do Azure Content Safety

1. **Listas de bloqueio personalizadas**: Crie listas de bloqueio personalizadas especificamente para padrões de injeção no MCP
2. **Ajuste da gravidade**: Ajuste os limiares de gravidade de acordo com o seu caso de utilização específico e a sua tolerância ao risco
3. **Cobertura abrangente**: Aplique verificações de segurança de conteúdo a todas as entradas e saídas
4. **Colocação em cache**: Indexe os resultados da inspeção por conteúdo, política,/versão do modelo e
   limite do inquilino. Respeite `ttlMs`/`cacheScope` nos resultados do MCP; não reutilize
   conteúdo em cache nem decisões de autorização de outro principal.
5. **Comportamento em caso de falha**: Falhe em modo fechado nas operações que exigem inspeção
   quando o serviço exceder o tempo limite ou estiver indisponível; devolva um erro explícito
6. **Comentários dos utilizadores**: Forneça comentários claros aos utilizadores quando o conteúdo for bloqueado por motivos de segurança
7. **Melhoria contínua**: Atualize regularmente as listas de bloqueio e os padrões com base nas ameaças emergentes

Os classificadores não impedem de forma fiável todos os casos de injeção de pedidos. Trate o conteúdo aceite
como não fidedigno, aplique o princípio do menor privilégio, restrinja o acesso ao sistema de ficheiros depois de
resolver ligações simbólicas e exija aprovação humana para ações sensíveis.

## Recursos adicionais

### Orientações de segurança do MCP da OWASP
- [Guia de segurança do MCP da OWASP para Azure](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 abrangente com implementação no Azure
- [MCP06 - Injeção de pedidos](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Padrões detalhados para mitigar a injeção de pedidos
- [Workshop do MCP Security Summit](https://azure-samples.github.io/sherpa/) - Sessão prática Camp 3: E/S Segurança de conteúdo

### Documentação do Azure
- [Descrição geral do Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Documentação do Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Início rápido do Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Conclusão

Inspecione o conteúdo como uma camada separada e interrompa as ações protegidas quando uma
inspeção obrigatória falhar. Continue a autorizar pedidos e a restringir o acesso às ferramentas.

## O que se segue

- Anterior: [Conceitos do Azure Content Safety](./azure-content-safety.md)
- Voltar a: [Lição de segurança](./README.md)
- Prosseguir com o percurso principal: [Autenticação simples](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->