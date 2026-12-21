# Exemplo de configuração do VS Code

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Configure um servidor local para o Copilot no VS Code e, em seguida, compare o formato de configuração legado gerenciado pelo
editor.

## O que você vai aprender

Adicionar um servidor stdio e verificar o resultado de uma chamada de ferramenta.

## Pré-requisitos

Use o VS Code com o Copilot e o [primeiro servidor TypeScript](../../01-first-server/solution/typescript/README.md)
criado em um clone completo do repositório.

## Configuração atual do Copilot

Crie o [primeiro servidor TypeScript](../../01-first-server/solution/typescript/README.md).
Em uma sessão do Copilot, execute **MCP: Adicionar servidor**, e escolha **Comando (stdio)**,
e insira `node` seguido do caminho absoluto para o `build/index.js`.
Dê o nome `hello-mcp` e escolha **Global** > **Copilot Global**. Peça ao Copilot
para usar sua `add` ferramenta e verifique o resultado. Consulte a [lição](../README.md)
para ver as etapas completas.

## Exemplo de configuração legada

A configuração abaixo é um exemplo antigo, gerenciado pelo editor, para o
Local Harness, obsoleto. As entradas elegíveis podem ser encaminhadas ao Copilot, mas o
prompt de entrada específico do Local no exemplo .NET não pode. Consulte a
[referência de configuração](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
antes de reutilizá-la.

### mcp.json legado gerenciado pelo editor

Veja um arquivo para usar como referência, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Copie-o para uma `.vscode` pasta no espaço de trabalho que você abrir no VS Code.

Altere a entrada do servidor conforme necessário para apontar para o seu servidor, incluindo o comando completo para executá-lo. Use um caminho absoluto ou `${workspaceFolder}`: um caminho relativo, como `build/index.js` só funciona quando o espaço de trabalho aberto é a própria pasta do servidor.

No arquivo de exemplo mencionado acima, a entrada do servidor é assim. Ela pressupõe que você abriu este repositório como espaço de trabalho e inicia o servidor TypeScript a partir de [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), então compile esse servidor primeiro:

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

Talvez seja necessário informar a raiz do repositório do GitHub, que pode ser obtida pelo comando, `git rev-parse --show-toplevel`.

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

A entrada node.js corresponde à execução de `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. A entrada .NET também funciona com `${workspaceFolder}` no lugar de `${input:repository-root}` quando você abriu o repositório como espaço de trabalho.

- Altere esta entrada do servidor de acordo com a localização do arquivo do servidor ou com o que for necessário para iniciá-lo, dependendo do runtime escolhido e da localização do servidor.

## Usar os recursos do servidor legado

- Clique no ícone `play` depois de adicionar *mcp.json* à pasta *.vscode* ,

    Observe que o ícone de ferramentas muda para indicar o aumento do número de ferramentas disponíveis. O ícone de ferramentas fica logo acima do campo de chat no GitHub Copilot.

## Executar uma ferramenta na interface legada

- Digite na janela de chat um prompt que corresponda à descrição da sua ferramenta. Por exemplo, para acionar a ferramenta `add` digite algo como "add 3 to 20".

    Você deverá ver uma ferramenta exibida acima da caixa de texto do chat, indicando que você pode selecioná-la para executá-la, como nesta imagem:

    ![Interface de chat antiga solicitando aprovação para executar a ferramenta de adição.](../../../../../translated_images/pt-BR/vscode-agent.d5a0e0b897331060.webp)

    Selecionar a ferramenta deve produzir um resultado numérico igual a "23" se o seu prompt for semelhante ao mencionado anteriormente.

## Solução de problemas

Se o Copilot não conseguir iniciar o servidor, verifique se ele foi compilado e se o
caminho absoluto configurado aponta para `build/index.js`.

## Verifique o que você aprendeu

A que `${workspaceFolder}` se refere no exemplo gerenciado pelo editor? É a
pasta que você abriu no VS Code, portanto o caminho do servidor deve ser relativo a essa
pasta. A configuração nativa do Copilot usa um formato diferente.

## Resumo

A configuração atual do Copilot e a configuração legada gerenciada pelo editor usam
formatos diferentes para registrar um servidor.

## Próximos passos

Continue com o [transporte stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->