# Servidor prático em JavaScript

Esta lição visa a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize Node.js `26.14.0`, `@modelcontextprotocol/server` e um cliente de teste `2.4.0`,
e Zod `4.6.7`. Esta é uma opção na
[lição de implementação prática](../../README.md), estimada em 60–120
minutos, sem contar a configuração e as transferências. Conheça o JavaScript básico e as ferramentas MCP.
Vai executar o servidor, testar uma ferramenta e um recurso e identificar quais
respostas são simuladas.
O SDK é a biblioteca utilizada para criar o servidor. Um modelo de recurso define
endereços com uma parte variável; a validação do esquema verifica se os argumentos da ferramenta
têm o formato esperado. Um evento de monitorização é uma mensagem emitida pelo programa
para registar o que aconteceu.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) demonstra uma ferramenta de conclusão, um recurso com modelo
`search://{query}` de URI, validação do esquema e eventos locais de monitorização.
O identificador do modelo é `demo-model`: as respostas, as contagens de tokens e os atrasos são
simulados. Não é contactado qualquer fornecedor de IA ou de pesquisa, e este não é um exemplo de geração
em fluxo. Os tokens são segmentos de texto utilizados por um modelo; as contagens de tokens deste exemplo
são simuladas, não são medições da utilização de um modelo.

## Instalar e executar

A partir deste diretório:

```powershell
npm ci
npm start
```

O servidor aguarda a ligação de um cliente através da entrada/e saída (padrão). Não introduza
comandos da shell. Os registos são enviados para o erro padrão (stderr); a saída padrão
(stdout) está reservada para mensagens MCP.
Prima Ctrl+C para parar o servidor. Para o testar sem o Inspector, pare-o
e execute o conjunto de testes partilhado abaixo; o conjunto inicia o seu próprio servidor.

A implementação utiliza os métodos do SDK `registerTool` e `registerResource`
métodos. `serveStdio` inicia a comunicação utilizando o protocolo atual e
rejeita aberturas de ligação mais antigas. Uma lista das versões suportadas, por si só,
não determina como as mensagens são enviadas.

## Executar os testes de protocolo partilhados

O conjunto inicia este servidor e a variante compilada em TypeScript:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

A descoberta permite que um cliente saiba o que o servidor suporta. Os quatro testes
testam a descoberta efetiva, a ferramenta de conclusão, uma entrada de modelo
inválida, os modelos de recursos e as respetivas leituras, a listagem coerente de ferramentas, os metadados do pedido e da
cache, as versões não suportadas e a ausência de handshakes mais antigos. Os metadados da cache
descrevem se um resultado pode ser armazenado e reutilizado.
Utilizam o SDK oficial real e mensagens stdio em bruto, não um protocolo simulado.
Conte com quatro testes aprovados e nenhuma falha. Se `npm ci` falhar, verifique a versão do Node e a ligação ao registo de pacotes. Se o conjunto não conseguir encontrar a
compilação de TypeScript, repita os passos de instalação e compilação antes de executar
o conjunto. `npm test`.

## Inspecionar o servidor

Siga primeiro as [instruções de configuração da CLI do Inspector](../../README.md#inspector-cli-setup) .
A partir deste diretório:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Caso contrário, os comandos ad hoc do Inspector utilizam por predefinição a era do protocolo legado.
Este exemplo não tem um serviço de escuta remoto nem uma implementação de OAuth. OAuth é uma
estrutura para conceder acesso a serviços; neste caso, o limite de confiança é o
processo local que inicia o servidor.

## Verificar e continuar

Localize o registo da `completion` ferramenta em [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). O que é que devolve
sem contactar um modelo?

O servidor valida as entradas da ferramenta e disponibiliza um modelo de recurso; tanto as respostas de
conclusão como as de pesquisa são simuladas. Regresse ao exercício da
[lição](../../README.md#exercise) ou experimente a
[paginação](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->