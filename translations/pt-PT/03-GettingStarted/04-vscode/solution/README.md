# Exemplo de configuração do VS Code

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Configure um servidor local para o Copilot no VS Code e, em seguida, compare o formato de configuração legado
gerido pelo editor.

## O que vai aprender

Adicione um servidor stdio e verifique o resultado de uma chamada de ferramenta.

## Pré-requisitos

Utilize o VS Code com o Copilot e o [primeiro servidor TypeScript](../../01-first-server/solution/typescript/README.md)
criado num clone completo do repositório.

## Configuração atual do Copilot

Crie o [primeiro servidor TypeScript](../../01-first-server/solution/typescript/README.md).
Numa sessão do Copilot, execute **MCP: Add Server**, escolha **Command (stdio)**,
e introduza `node` seguido do caminho absoluto para o `build/index.js`.
Dê-lhe o nome `hello-mcp` e escolha **Global** > **Copilot Global**. Peça ao Copilot
para utilizar a sua `add` ferramenta e verifique o resultado da ferramenta. Consulte a [lição](../README.md)
para ver os passos completos.

## Exemplo de configuração legada

A configuração abaixo é um exemplo antigo gerido pelo editor para o obsoleto
Local harness. As entradas elegíveis podem ser encaminhadas para o Copilot, mas o
pedido de entrada específico do Local no exemplo .NET não pode. Consulte a
[referência de configuração](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
antes de a reutilizar.

### mcp.json legado gerido pelo editor

Eis um ficheiro que pode utilizar como referência, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Copie-o para uma `.vscode` pasta no espaço de trabalho que abrir no VS Code.

Altere a entrada do servidor conforme necessário para apontar para o seu servidor, incluindo o comando completo para o executar. Utilize um caminho absoluto ou `${workspaceFolder}`: um caminho relativo, como `build/index.js` só funciona quando o espaço de trabalho aberto é a própria pasta do servidor.

No ficheiro de exemplo referido acima, a entrada do servidor é semelhante à seguinte. Parte do princípio de que abriu este repositório como espaço de trabalho e inicia o servidor TypeScript a partir de [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), por isso compile primeiro esse servidor:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Poderá ter de introduzir a raiz do repositório GitHub, que pode ser obtida através do comando, `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

A entrada node.js corresponde à execução de `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. A entrada .NET também funciona com `${workspaceFolder}` em vez de `${input:repository-root}` quando abriu o repositório como espaço de trabalho.

- Altere esta entrada do servidor para corresponder à localização do ficheiro do seu servidor ou ao que for necessário para iniciar o servidor, consoante o ambiente de execução escolhido e a localização do servidor.

## Utilizar as funcionalidades do servidor legado

- Clique no `play` ícone, depois de adicionar *mcp.json* à pasta *.vscode* ,

    Repare que o ícone das ferramentas muda para indicar o aumento do número de ferramentas disponíveis. O ícone das ferramentas encontra-se imediatamente acima do campo de chat no GitHub Copilot.

## Executar uma ferramenta na interface legada

- Escreva uma instrução na janela de chat que corresponda à descrição da sua ferramenta. Por exemplo, para acionar a ferramenta `add` escreva algo como «adiciona 3 a 20».

    Deverá ver uma ferramenta apresentada acima da caixa de texto do chat, para selecionar e executar a ferramenta, como nesta imagem:

    ![Interface de chat anterior a pedir aprovação para executar a ferramenta de adição.](../../../../../translated_images/pt-PT/vscode-agent.d5a0e0b897331060.webp)

    Selecionar a ferramenta deverá produzir um resultado numérico «23» se a sua instrução for semelhante à que mencionámos anteriormente.

## Resolução de problemas

Se o Copilot não conseguir iniciar o servidor, verifique se o servidor foi compilado e se o
caminho absoluto configurado aponta para `build/index.js`.

## Verifique a sua compreensão

A que se refere `${workspaceFolder}` no exemplo gerido pelo editor? É a
pasta que abriu no VS Code, pelo que o caminho do servidor tem de ser relativo a essa
pasta. A configuração nativa do Copilot utiliza um formato diferente.

## Resumo

A configuração atual do Copilot e a configuração legada gerida pelo editor utilizam
formatos diferentes para registar um servidor.

## O que se segue

Continue com o transporte [stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->