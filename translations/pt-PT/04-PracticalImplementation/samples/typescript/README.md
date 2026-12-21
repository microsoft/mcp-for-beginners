# Servidor prático em TypeScript

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, e Zod
`4.6.7`. Esta é uma opção na
[lição prática de implementação](../../README.md), com uma duração estimada de 60–120
minutos, excluindo a configuração e as transferências. São necessários conhecimentos básicos de TypeScript e ferramentas MCP.
Vai criar e executar o servidor, testar a ferramenta e o recurso tipados e
identificar quais as respostas simuladas.
O SDK é a biblioteca utilizada para criar o servidor. Um modelo de recurso define
endereços com uma parte variável, e a validação verifica os tipos dos argumentos da ferramenta.
Os eventos de monitorização são mensagens emitidas pelo programa para registar o que aconteceu.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) demonstra o registo de ferramentas tipadas, a validação,
os eventos de monitorização e o `test://{query}` modelo de recurso. Os seus `demo-model`
resultados de conclusão e pesquisa são simulados; não são necessárias credenciais de fornecedor.
As opções de conclusão não constituem uma implementação real de transmissão em fluxo ou de geração
de modelos.

## Instalar, compilar e executar

A partir deste diretório:

```powershell
npm ci
npm run build
npm start
```

O servidor aguarda por um cliente através da entrada padrão/saída padrão (stdio). Utiliza
`serveStdio` para iniciar o protocolo atual e rejeitar ligações de versões anteriores
aberturas. Os registos são enviados para o erro padrão (stderr), não para a saída padrão (stdout),
, que transporta as mensagens do protocolo.
Prima Ctrl+C para o parar. Para o testar sem o Inspector, pare-o e execute
os testes partilhados abaixo; estes iniciam o seu próprio servidor.

## Testar ambas as implementações Node

O conjunto de testes partilhado está em
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Instale também a dependência do cliente:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

A descoberta permite que um cliente saiba o que o servidor suporta. As quatro verificações iniciam
ambos os servidores e abrangem a descoberta, operações de ferramentas e recursos, modelos inválidos,
e versões não suportadas. Também inspecionam os metadados do
resultado e da cache: os metadados da cache descrevem se um resultado pode ser
armazenado e reutilizado.
Espere quatro testes aprovados e nenhuma falha. Se faltar uma dependência, verifique
se `npm ci` a instalação foi bem-sucedida em ambos os diretórios. Se a compilação estiver em falta, volte a executar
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

O exemplo não tem um listener HTTP nem uma implementação OAuth. OAuth é uma
estrutura para conceder acesso a serviços. Não exponha este transporte de subprocesso
como um serviço remoto sem autenticação.

## Verificar e continuar

Encontre o registo tipado `completion` em [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
O que devolve sem contactar um modelo?

O servidor utiliza o registo tipado de ferramentas e valida as entradas. Os seus resultados de conclusão
e do recurso são simulados; não é contactado nenhum fornecedor. Volte ao
[exercício da lição](../../README.md#exercise) ou experimente a
[paginação](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->