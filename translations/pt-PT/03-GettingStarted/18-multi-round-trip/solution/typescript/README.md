# Entrada de múltiplas rondas em TypeScript

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda a usar auxiliares de elicitação tipados, estado assinado, entrada explícita do utilizador e uma nova tentativa
com um novo ID. Leia os [limites de identidade e de repetição](../../README.md#protect-continuation-state).

## Pré-requisitos e configuração

Use Node.js 26.14.0 e Python 3.13.17 para o executor de testes da biblioteca padrão.
Neste diretório:

```powershell
npm ci
npm run build
```

cliente modular/servidor/os pacotes principais estão fixados na versão 2.4.0, o adaptador Node na versão
2.1.2, o Zod na versão 4.6.7 e o TypeScript na versão 6.0.3. A versão mínima suportada pelo SDK modular
é a 2.0.0; este exemplo usa o alvo mais recente do repositório.

A configuração `cross-spawn` fixa o commit da versão 7.1.1 a montante
`f408280b07671b1c24d22c7282259016da80403a`, seguindo a convenção do repositório
para a dependência corrigida de criação de processos do Windows. O npm verifica a
integridade do arquivo de lock; não é necessário contornar o TLS.

## Execute

```powershell
npm run client
```

Espere `input_required: original request has ended`. Escreva `brief` quando for
solicitado. O `complete:` array de conteúdo contém `brief note about MCP`.
Repita com `decline` ou `cancel`; espere um resultado de erro sem nota.

Para HTTP, mantenha este servidor em execução:

```powershell
npm start -- --http
```

Noutro terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

A interação é a mesma. Pare o servidor com Ctrl+C.

## Verificar

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Espere cinco testes aprovados e a `preview_note` . Os testes iniciam e param
os seus próprios servidores. O Inspector verifica a descoberta; os testes do cliente SDK exercitam
o ciclo completo de ida e volta. Consulte [as fontes da API e as evidências](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->