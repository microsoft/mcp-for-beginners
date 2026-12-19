# Executar este exemplo

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este exemplo utiliza o SDK oficial de Rust `rmcp` 3.12.1.

Execute um cliente que liga um modelo a um servidor de calculadora local.

## O que vai aprender

Permitir que um modelo selecione uma ferramenta e devolva o resultado da ferramenta para uma resposta final.

## Pré-requisitos

Utilize Rust 1.100.1 (edição 2024); consulte o [guia de instalação oficial](https://www.rust-lang.org/tools/install).
Utilize uma clonagem completa do repositório que inclua o servidor Rust adjacente e uma implementação de modelo do Microsoft
Foundry. Execute os comandos a partir deste diretório. Os pedidos ao fornecedor
podem implicar custos.
O pedido de aritmética fixo e as definições das ferramentas são enviados ao fornecedor, tal como
o resultado da ferramenta quando o modelo seleciona uma ferramenta. Utilize exemplos
sem dados sensíveis se alterar o pedido.

O cliente chama um modelo implementado no Microsoft Foundry através do ponto final
v1 do Azure OpenAI.

> [!NOTE]
> O valor transmitido como `model` é o nome da implementação do Foundry, não necessariamente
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

O cliente inicia o servidor MCP de calculadora a partir de `01-first-server/solution/rust`
si próprio (com `cargo run`), obtém a respetiva lista de ferramentas e pede ao modelo implementado que
some dois números. Se o modelo selecionar `add`, o cliente apresenta o
nome e os argumentos propostos para aprovação. Introduza `y` para executar
a chamada; qualquer outra resposta, ou a execução sem um terminal interativo, nega a
chamada. A aprovação não garante que uma ferramenta seja segura. Se for aprovada, o cliente
envia o resultado de volta ao modelo e apresenta a resposta final. A formulação e o comportamento do modelo
podem variar. O resultado pode ser semelhante a:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

A ligação MCP utiliza `server/discover` sem um handshake de inicialização.
O SDK associa a versão e as capacidades do cliente a cada pedido.

## -3- Testar sem credenciais da cloud

```bash
cargo test --locked
```

O teste utiliza uma simulação local do ponto final do modelo e o servidor MCP real em Rust.
Verifica que uma ferramenta selecionada pelo modelo é recusada quando a entrada não é interativa.
O auxiliar de aprovação também é testado com respostas de aprovação, rejeição e vazias.
Não chama o Azure nem requer uma chave. Uma execução em direto do Foundry
requer a sua própria implementação e credenciais.

## O que aprendeu

Converta esquemas de ferramentas MCP em definições de funções do modelo e devolva os resultados das ferramentas ao modelo.

## Resolução de problemas

Se o servidor não iniciar, verifique se a clonagem completa inclui o servidor Rust
adjacente. Em caso de erros do fornecedor, verifique o ponto final, a implementação e a chave no
mesmo terminal, sem partilhar a chave.

## Verifique a sua compreensão

O `cargo test` contacta o modelo cloud? Não. Utiliza uma simulação local do modelo.

## Resumo

O cliente executa a ferramenta selecionada pelo modelo e devolve o resultado ao modelo.

## O que se segue

Continue com [utilizando um servidor no VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->