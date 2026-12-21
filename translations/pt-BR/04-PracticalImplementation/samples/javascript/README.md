# Servidor prático em JavaScript

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use Node.js `26.14.0`, `@modelcontextprotocol/server` e o cliente de teste `2.4.0`,
e Zod `4.6.7`. Esta é uma opção na
[lição de implementação prática](../../README.md), com duração estimada de 60 a 120
minutos, sem contar a configuração e os downloads. Tenha conhecimentos básicos de JavaScript e ferramentas MCP.
Você executará o servidor, testará uma ferramenta e um recurso e identificará quais
respostas são simuladas.
O SDK é a biblioteca usada para criar o servidor. Um modelo de recurso define
endereços com uma parte variável; a validação de esquema verifica se os argumentos da ferramenta
têm o formato esperado. Um evento de monitoramento é uma mensagem emitida pelo programa
para registrar o que aconteceu.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) demonstra uma ferramenta de conclusão, um recurso
`search://{query}` com modelo, validação de esquema e eventos locais de monitoramento.
O identificador do modelo é `demo-model`: as respostas, as contagens de tokens e os atrasos são
simulados. Nenhum provedor de IA ou de busca é contatado, e este não é um exemplo de geração
em streaming. Tokens são partes de texto usadas por um modelo; as contagens de tokens deste exemplo
são simuladas, não são medições do uso de um modelo.

## Instalar e executar

Neste diretório:

```powershell
npm ci
npm start
```

O servidor aguarda um cliente pela entrada/saída padrão (stdio). Não digite
comandos do shell nele. Os registros são enviados para o erro padrão (stderr); a saída padrão
(stdout) é reservada para mensagens MCP.
Pressione Ctrl+C para parar o servidor. Para testá-lo sem o Inspector, pare-o
e execute abaixo o conjunto de testes compartilhado; o conjunto inicia seu próprio servidor.

A implementação usa os métodos `registerTool` e `registerResource`
. `serveStdio` inicia a comunicação usando o protocolo atual e
rejeita conexões iniciadas por versões mais antigas. Uma lista das versões compatíveis, por si só,
não seleciona como as mensagens são enviadas.

## Executar os testes de protocolo compartilhados

O conjunto inicia este servidor e a variante em TypeScript compilada:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

A descoberta permite que um cliente saiba o que o servidor oferece. Os quatro testes
testam a descoberta real, a ferramenta de conclusão, a entrada inválida do modelo,
os modelos e as leituras de recursos, a listagem consistente de ferramentas, os metadados de solicitação e
de cache, as versões sem suporte e a ausência de handshakes antigos. Os metadados de cache
descrevem se um resultado pode ser armazenado e reutilizado.
Eles usam o SDK oficial real e mensagens stdio brutas, não um protocolo simulado.
Espere quatro testes aprovados e nenhuma falha. Se `npm ci` falhar, verifique a versão do Node e a conexão com o registro de pacotes. Se o conjunto não encontrar a
versão do Node e a conexão com o registro de pacotes. Se o conjunto não encontrar a compilação TypeScript,
repita as etapas de instalação e compilação antes de executar `npm test`.

## Inspecionar o servidor

Siga primeiro a [configuração da CLI do Inspector](../../README.md#inspector-cli-setup) .
Neste diretório:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Caso contrário, os comandos ad hoc do Inspector usam como padrão a era do protocolo legado.
Este exemplo não tem listener remoto nem implementação de OAuth. OAuth é uma
estrutura para conceder acesso a serviços; aqui, o limite de confiança é o
processo local que inicia o servidor.

## Verificar e continuar

Encontre o registro de `completion` em [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). O que ele
retorna sem contatar um modelo?

O servidor valida as entradas da ferramenta e fornece um modelo de recurso; tanto as respostas
de conclusão quanto as de busca são simuladas. Volte ao exercício da
[lição](../../README.md#exercise) ou experimente
[a paginação](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->