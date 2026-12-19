# Primeiro servidor Rust

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este exemplo usa o SDK oficial do Rust `rmcp` 3.12.1.

Execute um servidor Rust local que expõe uma ferramenta de adição.

## O que você vai aprender

Inicie o servidor por stdio e inspecione sua ferramenta.

## Pré-requisitos

Use Rust 1.100.1 (edição 2024); consulte [rustup](https://rustup.rs/). O Inspector
também exige [Node.js](https://nodejs.org/).
Execute os comandos abaixo neste diretório.
Consulte a [lição do primeiro servidor](../../README.md).

## -1- Instale as dependências e compile o projeto

```bash
cargo build --locked
```

## -2- Execute o exemplo

```bash
cargo run --locked
```

O servidor usa o transporte stdio e aguarda um cliente na entrada padrão. O Cargo pode
exibir informações de compilação. Pressione `Ctrl+C` para encerrá-lo.

## -3- Teste o exemplo

Execute os testes de aritmética, do cliente do SDK oficial e do protocolo bruto:

```bash
cargo test --locked
```

O cliente usa `server/discover`, depois envia a versão e os recursos em cada
da solicitação `_meta`. Não é necessário um handshake de inicialização. Os testes também verificam
`resultType`, dicas de cache de listagem e a rejeição de uma versão de protocolo não compatível.

### Prepare o MCP Inspector 2.18.0

Os comandos abaixo usam a CLI compilada a partir do
[código-fonte oficial do Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Se o pacote npm correspondente não estiver disponível no seu registro, compile-o a partir do código-fonte.
Em um diretório separado para ferramentas, execute:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

No PowerShell, use o [guia de compilação a partir do código-fonte](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
em seguida, defina `$env:INSPECTOR_CLI = $inspector`. Use `$env:INSPECTOR_CLI` no lugar
de `"$INSPECTOR_CLI"` abaixo e substitua cada trecho final `\` por uma crase.
Volte ao diretório do exemplo Rust antes de executar os comandos do Inspector.
O Inspector filtra o ambiente do servidor. Para uma instalação do Rust
instalação, encaminhe `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, e
`CARGO_TARGET_DIR` explicitamente com opções repetidas `-e KEY=VALUE` antes de `--`.

O Inspector inicia sua própria cópia do servidor, portanto não é necessário manter em execução o servidor
da etapa 2.

Para listar as ferramentas, execute:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Você deverá ver a ferramenta `add` com seus parâmetros `a` e `b` numéricos.

Para chamar a ferramenta, execute:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

O conteúdo retornado pela ferramenta deverá incluir `3` e indicar que não houve erro na ferramenta.

O Inspector exibe o conteúdo da ferramenta, não o envelope completo da comunicação. Os testes de protocolo bruto verificam separadamente
as `resultType: "complete"`. A opção
`--protocol-era modern` seleciona o protocolo baseado em descoberta.

## O que você aprendeu

Exponha uma ferramenta de calculadora tipada por stdio e descubra-a com uma
solicitação MCP independente.

## Solução de problemas

Se o Inspector não conseguir iniciar o servidor, verifique se Rust e Cargo estão instalados
e se `cargo build --locked` é executado com sucesso neste diretório.

## Verifique sua compreensão

O Inspector precisa que o servidor da etapa 2 continue em execução? Não. Os comandos do Inspector mostrados
iniciam seu próprio servidor.

## Resumo

O Inspector inicia o servidor e chama sua ferramenta de adição por stdio.

## Próximos passos

Continue com [seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->