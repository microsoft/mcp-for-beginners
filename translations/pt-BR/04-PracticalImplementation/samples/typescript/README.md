# Servidor prático em TypeScript

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, e Zod
`4.6.7`. Esta é uma opção dentro da
[lição prática de implementação](../../README.md), estimada em 60–120
minutos, sem incluir configuração e downloads. Tenha conhecimentos básicos de TypeScript e ferramentas MCP.
Você criará e executará o servidor, testará sua ferramenta e seu recurso tipados e
identificará quais respostas são simuladas.
O SDK é a biblioteca usada para criar o servidor. Um modelo de recurso define
endereços com uma parte variável, e a validação verifica os tipos dos argumentos da ferramenta.
Eventos de monitoramento são mensagens emitidas pelo programa para registrar o que aconteceu.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) demonstra o registro de ferramentas tipadas, a validação,
os eventos de monitoramento e o `test://{query}` modelo de recurso. Seus `demo-model`
resultados de conclusão e pesquisa são simulados; não são necessárias credenciais de
provedor. As opções de conclusão não constituem uma implementação real de geração de
modelos ou de transmissão em tempo real.

## Instalar, compilar e executar

Neste diretório:

```powershell
npm ci
npm run build
npm start
```

O servidor aguarda um cliente pela entrada//saída padrão (stdio). Ele usa
`serveStdio` para iniciar o protocolo atual e rejeitar tentativas de conexão de versões
anteriores. Os registros são enviados para a saída de erro padrão (stderr), não para a saída padrão (stdout),
que transporta as mensagens do protocolo.
Pressione Ctrl+C para interrompê-lo. Para testá-lo sem o Inspector, pare-o e execute
os testes compartilhados abaixo; eles iniciam seu próprio servidor.

## Testar as duas implementações Node

O conjunto de testes compartilhado está em
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Instale também a dependência de cliente:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

A descoberta permite que um cliente saiba o que o servidor oferece. As quatro verificações iniciam
os dois servidores e abrangem descoberta, operações de ferramenta e recurso, modelos inválidos
e versões sem suporte. Elas também verificam
os metadados de resultado e de cache: os metadados de cache descrevem se um resultado pode ser
armazenado e reutilizado.
Espere quatro testes aprovados e nenhuma falha. Se estiver faltando uma dependência, verifique se
o comando `npm ci` foi concluído com sucesso nos dois diretórios. Se a compilação estiver faltando, execute novamente
`npm run build` neste diretório.

## Inspecionar o servidor compilado

Siga primeiro a [configuração da CLI do Inspector](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

O exemplo não tem um listener HTTP nem uma implementação de OAuth. OAuth é uma
estrutura para conceder acesso a serviços. Não exponha esse transporte de subprocesso
como um serviço remoto sem autenticação.

## Verificar e continuar

Encontre o registro tipado da `completion` ferramenta em [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
O que ele retorna sem entrar em contato com um modelo?

O servidor usa registro de ferramentas tipadas e valida as entradas. Os resultados de conclusão
e de recurso são simulados; nenhum provedor é contatado. Volte ao exercício da
[lição](../../README.md#exercise) ou experimente
[a paginação](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->