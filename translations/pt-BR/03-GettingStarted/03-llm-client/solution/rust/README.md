# Executar este exemplo

Esta lição tem como alvo a [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este exemplo usa o SDK oficial do Rust `rmcp` 3.12.1.

Execute um cliente que conecta um modelo a um servidor de calculadora local.

## O que você vai aprender

Permitir que um modelo selecione uma ferramenta e retorne o resultado dela para fornecer uma resposta final.

## Pré-requisitos

Use o Rust 1.100.1 (edição 2024); consulte o [guia oficial de instalação](https://www.rust-lang.org/tools/install).
Use um clone completo do repositório que inclua o servidor Rust irmão e uma implantação de modelo do Microsoft
Foundry. Execute os comandos neste diretório. As solicitações ao provedor
podem gerar cobranças.
O prompt fixo de aritmética e as definições das ferramentas são enviados ao provedor, assim como
o resultado da ferramenta quando o modelo seleciona uma ferramenta. Use exemplos não confidenciais
se você alterar o prompt.

O cliente chama um modelo implantado no Microsoft Foundry por meio do endpoint
v1 do Azure OpenAI.

> [!NOTE]
> O valor passado como `model` é o nome da sua implantação no Foundry, não necessariamente
> o nome do modelo subjacente.

## -0- Configurar o Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Compilar o exemplo

```bash
cargo build --locked
```

## -2- Executar o exemplo

```bash
cargo run --locked
```

O cliente inicia o servidor MCP da calculadora a partir de `01-first-server/solution/rust`
por conta própria (com `cargo run`), busca a lista de ferramentas e pede ao modelo implantado que
some dois números. Se o modelo selecionar `add`, o cliente exibe o
nome e os argumentos propostos para aprovação. Digite `y` para executar
; qualquer outra resposta, ou executar sem um terminal interativo, nega a
chamada. A aprovação não garante que uma ferramenta seja segura. Se aprovada, o cliente
envia o resultado de volta ao modelo e imprime a resposta final. A redação e o comportamento do modelo
podem variar. A saída pode ser semelhante a:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

A conexão MCP usa `server/discover` sem uma negociação de inicialização.
O SDK anexa a versão e os recursos do cliente a cada solicitação.

## -3- Testar sem credenciais de nuvem

```bash
cargo test --locked
```

O teste usa uma simulação local do endpoint do modelo e o servidor MCP real em Rust.
Ele verifica que uma ferramenta selecionada pelo modelo é negada quando a entrada não é interativa.
O auxiliar de aprovação também é testado com respostas de aprovação, rejeição e vazias.
Ele não chama o Azure nem exige uma chave. Uma execução ao vivo no Foundry
exige uma implantação e credenciais próprias.

## O que você aprendeu

Converter esquemas de ferramentas MCP em definições de funções do modelo e retornar os resultados das ferramentas ao modelo.

## Solução de problemas

Se o servidor não iniciar, verifique se o clone completo inclui o servidor Rust
irmão. Em caso de erros do provedor, verifique o endpoint, a implantação e a chave no
mesmo terminal, sem compartilhar a chave.

## Verifique sua compreensão

O `cargo test` entra em contato com o modelo na nuvem? Não. Ele usa uma simulação local do modelo.

## Resumo

O cliente executa a ferramenta selecionada pelo modelo e retorna o resultado ao modelo.

## Próximos passos

Continue com [usando um servidor no VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->