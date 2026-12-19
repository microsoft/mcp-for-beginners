# Entrada de várias idas e voltas em TypeScript

Esta lição tem como alvo a especificação [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda a usar auxiliares tipados de elicitação, estado assinado, entrada explícita do usuário e uma nova tentativa
com um novo ID. Leia sobre os [limites de identidade e repetição](../../README.md#protect-continuation-state).

## Pré-requisitos e configuração

Use Node.js 26.14.0 e Python 3.13.17 para o executor de testes da biblioteca padrão.
Neste diretório:

```powershell
npm ci
npm run build
```

Pacotes modulares de cliente/servidor/e core estão fixados na versão 2.4.0, o adaptador Node na versão
2.1.2, Zod na versão 4.6.7 e TypeScript na versão 6.0.3. O nível mínimo de suporte do SDK modular
é 2.0.0; este exemplo usa o destino mais recente do repositório.

A `cross-spawn` fixação da versão substitui a versão upstream 7.1.1 pela confirmação de lançamento
`f408280b07671b1c24d22c7282259016da80403a`, seguindo a convenção do repositório
para a dependência corrigida de criação de processos no Windows. O npm verifica a
integridade do arquivo do lockfile; não é necessário contornar o TLS.

## Execute

```powershell
npm run client
```

Espere `input_required: original request has ended`. Digite `brief` quando
solicitado. O `complete:` array de conteúdo contém `brief note about MCP`.
Repita com `decline` ou `cancel`; espere um resultado de erro sem observação.

Para HTTP, mantenha este servidor em execução:

```powershell
npm start -- --http
```

Em outro terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

A interação é a mesma. Pare o servidor com Ctrl+C.

## Verifique

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Espere cinco testes aprovados e a ferramenta `preview_note` . Os testes iniciam e encerram
seus próprios servidores. O Inspector verifica a descoberta; os testes do cliente do SDK exercitam
a ida e volta completa. Consulte [as fontes da API e as evidências](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->