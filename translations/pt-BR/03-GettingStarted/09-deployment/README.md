# Implantação de servidores MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Estimativa de planejamento:** 60–120 minutos, sem contar a configuração
e o provisionamento. **Pré-requisito:** [Testes](../08-testing/README.md) e a
etapa de segurança descrita no [roteiro de aprendizagem](../README.md#your-learning-path).

**Jornada:** [Anterior: Testes](../08-testing/README.md) |
[Próximo: Implementação prática](../../04-PracticalImplementation/README.md).

Empacote um servidor MCP atual antes de escolher uma plataforma de hospedagem. Um pacote
atualizado, por si só, não basta: os clientes implantados precisam usar descoberta moderna e
enviar metadados de solicitação e cabeçalhos de roteamento HTTP em cada chamada.

## Objetivos de aprendizagem

- Escolher entre um subprocesso local e um serviço de rede.
- Empacotar em um contêiner um servidor atual incluído no repositório.
- Identificar os controles de autorização e de rede necessários antes da implantação na nuvem.

## Subprocessos locais

Um host stdio inicia o próprio servidor. Compile o
[primeiro servidor em TypeScript](../01-first-server/solution/typescript/README.md)
com Node.js 26.14.0 LTS:
Execute estes comandos a partir de `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Configure o host para iniciar `node` com o caminho absoluto para `build/index.js`.
Use um host compatível com `2026-07-28`; clientes personalizados devem fixar essa revisão.
Não envie diagnósticos de inicialização para stdout.

## Contêineres HTTP locais

Use o [calculador Java](../samples/java/calculator/README.md),
incluído no repositório, que implementa o MCP moderno em vez de um servidor de clima legado sem relação com o exemplo.
O Dockerfile usa Java 25 e Maven 3.9.16 na compilação.

A partir de `03-GettingStarted/samples/java/calculator`, execute:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

A substituição de endereço permite que o serviço receba tráfego **dentro do contêiner**.
A porta do host permanece vinculada somente à interface de loopback. Não altere o vínculo da porta do host para
`0.0.0.0` nem a publique na internet: esta calculadora local não é um
serviço remoto autenticado.

Conecte-se ao Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

O HTTP Streamable moderno usa solicitações POST autocontidas, não `/sse`,
`initialize`IDs de sessão nem um fluxo GET de notificações independente. O SDK
define `MCP-Protocol-Version`, `Mcp-Method`e, para operações nomeadas,
`Mcp-Name`de forma consistente com o corpo JSON-RPC.

## Implantação na nuvem

Serviços de contêiner, Kubernetes e plataformas serverless adequadas podem hospedar
o mesmo protocolo. Antes de expor este exemplo local, implemente e verifique:

1. HTTPS e autorização de acordo com os
   [requisitos de autorização atuais](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Políticas exatas de confiança para Host e Origin no endpoint implantado.
1. Armazenamento de segredos, validação do público-alvo do token e autorização em cada operação.
1. Limites de solicitações, cancelamento, tempos limite, verificações de integridade e registro em stderr ou por telemetria.
1. Armazenamento durável compartilhado para identificadores explícitos da aplicação quando necessário, com
   vinculação ao solicitante, prazo de expiração e autorização por operação.

Não use sessões de protocolo como identidade ou autorização. Configure o
cliente para o `/mcp` endpoint implantado e verifique a descoberta, cada
ferramenta exposta, a rejeição de cabeçalhos de roteamento e o erro de versão não compatível `-32022`.

**Limites de validação:** Os testes locais do protocolo Java são executados sem recursos de nuvem.
A compilação da imagem Docker, o provisionamento da plataforma, a entrada pública e a autorização
ativa na nuvem ainda precisam ser verificados no seu ambiente.
Este exercício não inclui implantação na nuvem nem criação de recursos pagos.

## Solução de problemas

Se o contêiner local não iniciar, verifique a saída do Docker e se a porta
8080 já está em uso. Se o Inspector não conseguir se conectar, verifique se o contêiner
está em execução e se a porta do host está vinculada à interface de loopback.

## Teste sua compreensão

1. Por que o exemplo de contêiner vincula a porta do host a `127.0.0.1`?
2. Uma sessão de protocolo MCP é um mecanismo de autenticação?

O vínculo à interface de loopback limita o acesso de outros hosts. Sessões de protocolo não são
um mecanismo de autenticação; aplique autorização a cada operação.

## Resumo

Execute servidores locais com exposição limitada e verifique os controles de transporte e autorização
antes de implantar um servidor para acesso remoto.

## Recursos adicionais

- [Visão geral do Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Requisitos de transporte do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Práticas recomendadas de segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Próximos passos

Continue para a [implementação prática](../../04-PracticalImplementation/README.md).
Para um aprofundamento opcional, explore os [tópicos avançados sobre servidores](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->