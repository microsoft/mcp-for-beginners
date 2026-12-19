# Cliente de calculadora em Rust

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este exemplo utiliza o SDK oficial de Rust `rmcp` 3.12.1.

Execute um cliente que inicia um servidor local de calculadora em Rust.

## O que vai aprender

Descubra o servidor e chame a respetiva ferramenta de adição através de stdio.

## Pré-requisitos

Utilize Rust 1.100.1 (edição 2024). Este cliente inicia o
[primeiro servidor Rust](../../../01-first-server/solution/rust/README.md) com
`cargo run --quiet --locked`; não é necessária nenhuma instalação do .NET.
Utilize uma clonagem completa do repositório e execute os comandos a partir deste diretório.
Consulte a [primeira lição sobre o cliente](../../README.md).

## -1- Instalar as dependências e compilar o projeto

```bash
cargo build --locked
```

## -2- Executar o exemplo

```bash
cargo run --locked
```

Não precisa de iniciar o servidor manualmente. O cliente apresenta a lista da `add` ferramenta
e indica `Result: 5`; os registos do servidor também surgem em stderr. Outros detalhes da descoberta
dependem do servidor.

O cliente seleciona explicitamente o modo de descoberta, em vez do modo legado de
inicialização do SDK. Cada pedido inclui a respetiva versão e as capacidades do cliente;
o servidor rejeita versões não suportadas.

## -3- Testar o exemplo

```bash
cargo test --locked
```

O teste rápido inicia este cliente, que descobre o servidor Rust real e lista
as ferramentas e chama `add`.

## O que aprendeu

Iniciar um servidor como processo filho e utilizar a descoberta, a listagem de ferramentas e as chamadas de ferramentas
através de stdio.

## Resolução de problemas

Se o cliente não conseguir iniciar o servidor, verifique se Rust e Cargo estão disponíveis
e se a solução first-server associada existe na clonagem do repositório.

## Verifique a sua compreensão

Inicia o servidor separadamente? Não. O cliente inicia-o como processo
filho.

## Resumo

O cliente inicia um servidor Rust e chama a respetiva ferramenta de adição.

## O que se segue

Continue com a [lição sobre o cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->