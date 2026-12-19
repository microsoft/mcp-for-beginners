# Núcleo sem estado em TypeScript

Esta lição visa a especificação [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda a negociação moderna, os metadados por chamada, os handles explícitos e o encaminhamento round-robin
encaminhamento. Leia a [lição e o aviso de identidade apenas local](../../README.md)
antes de executar o modo HTTP.

## Pré-requisitos e configuração

Utilize Node.js 26.14.0 e Python 3.13.17 para executar o executor de testes da biblioteca padrão.
Neste diretório:

```powershell
npm ci
npm run build
```

Pacotes do cliente modular/servidor/core estão fixados na versão 2.4.0; o adaptador Node está fixado na versão
2.1.2, Zod na versão 4.6.7 e TypeScript na versão 6.0.3. O limite mínimo de suporte do SDK modular
é 2.0.0; o exemplo utiliza o destino mais recente do repositório.

A `cross-spawn` substituição fixa o commit da versão 7.1.1 a montante
`f408280b07671b1c24d22c7282259016da80403a`, seguindo a convenção do repositório
para a dependência corrigida de criação de processos no Windows. O npm verifica a
integridade do arquivo de arquivo do lockfile; não é necessário contornar o TLS.

## Executar

```powershell
npm run client
```

O cliente testa um servidor STDIO real com negociação automática apenas para versões modernas.
Espere a descoberta, os dois nomes das ferramentas e um resultado que contenha `guide`.

Para HTTP, mantenha este servidor em execução:

```powershell
npm start -- --http
```

Noutro terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Espere `guide` no resultado. Os testes verificam que a réplica devolvida é diferente
da réplica criada. Pare o servidor com Ctrl+C.

## Verificar

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Espere cinco testes aprovados de `test_protocol.py`e, em seguida, um teste aprovado de
partilhado `test_transcript.py`e duas ferramentas listadas. Os testes iniciam e param
os seus próprios servidores. A proveniência da API e os limites das evidências estão na [lição](../../README.md#inspector-and-source-provenance).

## Porque é que o servidor envolve o transporte STDIO

A especificação diz que um servidor **MUST** responda a um pedido cuja versão do protocolo
não implementa: `UnsupportedProtocolVersionError` (`-32022`), e que
aceita ou rejeita cada pedido de forma independente
([Negociação da versão do protocolo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
O método `serveStdio` do SDK 2.4.0 só verifica a versão quando a ligação é estabelecida.
Depois do primeiro pedido moderno, encaminha os pedidos seguintes sem os verificar.

`server.ts` por isso, passa um pequeno `VersionCheckedStdio` transporte para
`serveStdio`. Devolve `-32022` para qualquer pedido que indique uma versão não suportada
e encaminha tudo o resto. A etapa da transcrição partilhada
`unsupported-version` falha sem ele. O processador HTTP já verifica todos os pedidos, pelo que não precisa de um wrapper. O
cartão de migração de
[TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
contém os detalhes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->