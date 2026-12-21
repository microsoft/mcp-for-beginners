# Implementar servidores MCP

Esta lição tem como alvo a especificação [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Estimativa de planeamento:** 60–120 minutos, sem contar a configuração
e o aprovisionamento. **Pré-requisito:** [Testes](../08-testing/README.md) e a
etapa de segurança descrita no [percurso de aprendizagem](../README.md#your-learning-path).

**Percurso:** [Anterior: Testes](../08-testing/README.md) |
[Seguinte: Implementação prática](../../04-PracticalImplementation/README.md).

Empacote um servidor MCP atual antes de escolher uma plataforma de alojamento. Uma atualização do pacote
por si só não é suficiente: os clientes implementados têm de utilizar mecanismos modernos de descoberta e
enviar metadados do pedido e cabeçalhos de encaminhamento HTTP em todas as chamadas.

## Objetivos de aprendizagem

- Escolher entre um subprocesso local e um serviço de rede.
- Empacotar num contentor um servidor atual incluído no repositório.
- Identificar os controlos de autorização e de rede necessários antes da implementação na cloud.

## Subprocessos locais

Um anfitrião stdio inicia o próprio servidor. Comece por criar o
[primeiro servidor TypeScript](../01-first-server/solution/typescript/README.md)
com Node.js 26.14.0 LTS:
Execute estes comandos a partir de `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Configure o anfitrião para iniciar `node` com o caminho absoluto para `build/index.js`.
Utilize um anfitrião compatível com `2026-07-28`; os clientes personalizados têm de fixar essa revisão.
Não escreva diagnósticos de arranque em stdout.

## Contentores HTTP locais

Utilize o [calculador Java](../samples/java/calculator/README.md),
incluído no repositório, que implementa MCP moderno e não um servidor meteorológico legado sem relação.
O respetivo Dockerfile é compilado com Java 25 e Maven 3.9.16.

A partir de `03-GettingStarted/samples/java/calculator`, execute:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

A substituição do endereço permite que o serviço receba tráfego **dentro do contentor**.
A porta do anfitrião continua limitada à interface de loopback. Não altere a associação da porta do anfitrião para
`0.0.0.0` nem a publique na Internet: este calculador local não é um
serviço remoto autenticado.

Ligue-se ao Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

O Streamable HTTP moderno utiliza pedidos POST autónomos, não `/sse`,
`initialize`nem IDs de sessão nem um fluxo autónomo de notificações GET. O SDK
define `MCP-Protocol-Version`, `Mcp-Method`, e, para operações identificadas por nome,
`Mcp-Name`, de forma consistente com o corpo JSON-RPC.

## Implementação na cloud

Os serviços de contentores, o Kubernetes e as plataformas serverless adequadas podem alojar
o mesmo protocolo. Antes de expor este exemplo local, implemente e verifique:

1. HTTPS e autorização de acordo com os
   [requisitos de autorização atuais](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Políticas exatas de confiança para Host e Origin no ponto final implementado.
1. Armazenamento de segredos, validação do público-alvo do token e autorização em todas as operações.
1. Limites de pedidos, cancelamento, tempos limite, verificações de estado e registos stderr ou de telemetria.
1. Armazenamento partilhado e duradouro para identificadores explícitos da aplicação, quando necessário, com
   associação ao autor da chamada, expiração e autorização por operação.

Não utilize sessões de protocolo como identidade ou mecanismo de autorização. Configure o
cliente para o `/mcp` implementado e verifique a descoberta e todas as
ferramentas expostas, a rejeição de cabeçalhos de encaminhamento e o erro de versão não suportada `-32022`.

**Limites da validação:** os testes locais do protocolo Java podem ser executados sem recursos na cloud.
A criação de imagens Docker, o aprovisionamento da plataforma, o acesso público e a autorização ativa na cloud
continuam a ter de ser verificados no seu ambiente.
Este exercício não inclui a implementação na cloud nem a criação de recursos sujeitos a custos.

## Resolução de problemas

Se o contentor local não arrancar, verifique a saída do Docker e se a porta
8080 já está a ser utilizada. Se o Inspector não conseguir estabelecer ligação, verifique se o contentor
está em execução e se a porta do anfitrião está associada à interface de loopback.

## Teste os seus conhecimentos

1. Porque é que o exemplo do contentor associa a porta do anfitrião a `127.0.0.1`?
2. Uma sessão de protocolo MCP é um mecanismo de autenticação?

A associação à interface de loopback limita o acesso a partir de outros anfitriões. As sessões de protocolo não são
um mecanismo de autenticação; em vez disso, aplique autorização a todas as operações.

## Resumo

Execute servidores locais com exposição limitada e verifique os controlos de transporte e de autorização
antes de implementar um servidor para acesso remoto.

## Recursos adicionais

- [Descrição geral do Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Requisitos de transporte do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Práticas recomendadas de segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## O que se segue

Continue para a [implementação prática](../../04-PracticalImplementation/README.md).
Para uma exploração mais aprofundada opcional, consulte os [tópicos avançados sobre servidores](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->