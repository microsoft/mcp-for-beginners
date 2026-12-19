# Cliente de calculadora em Rust

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este exemplo usa o SDK oficial de Rust `rmcp` 3.12.1.

Execute um cliente que inicia um servidor local de calculadora em Rust.

## O que você aprenderá

Descubra o servidor e chame sua ferramenta de adição via stdio.

## Pré-requisitos

Use Rust 1.100.1 (edição 2024). Este cliente inicia o
[primeiro servidor Rust](../../../01-first-server/solution/rust/README.md) com
`cargo run --quiet --locked`; não é necessário instalar o .NET.
Use um clone completo do repositório e execute os comandos a partir deste diretório.
Consulte a [primeira lição do cliente](../../README.md).

## -1- Instale as dependências e compile o projeto

```bash
cargo build --locked
```

## -2- Execute o exemplo

```bash
cargo run --locked
```

Você não precisa iniciar o servidor por conta própria. O cliente lista a `add` ferramenta
e informa `Result: 5`; os logs do servidor também aparecem em stderr. Outros detalhes de descoberta
dependem do servidor.

O cliente seleciona explicitamente o modo de descoberta, em vez do modo legado de
inicialização do SDK. Cada solicitação inclui sua versão e os recursos do cliente;
o servidor rejeita versões sem suporte.

## -3- Teste o exemplo

```bash
cargo test --locked
```

O teste de fumaça inicia este cliente, que descobre o servidor Rust real, lista
suas ferramentas e chama `add`.

## O que você aprendeu

Inicie um servidor em processo filho e use a descoberta, a listagem de ferramentas e as chamadas de ferramentas
via stdio.

## Solução de problemas

Se o cliente não conseguir iniciar o servidor, verifique se Rust e Cargo estão disponíveis
e se a solução vinculada do primeiro servidor existe no clone do repositório.

## Verifique sua compreensão

Você inicia o servidor separadamente? Não. O cliente o inicia como um processo
filho.

## Resumo

O cliente inicia um servidor Rust e chama sua ferramenta de adição.

## Próximos passos

Continue com a [lição de cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->