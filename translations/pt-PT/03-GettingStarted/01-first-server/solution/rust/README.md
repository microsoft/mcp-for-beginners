# Primeiro servidor Rust

Esta lição tem como alvo a especificação [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta amostra utiliza o SDK oficial de Rust `rmcp` 3.12.1.

Execute um servidor Rust local que disponibiliza uma ferramenta de adição.

## O que vai aprender

Inicie o servidor através de stdio e inspecione a respetiva ferramenta.

## Pré-requisitos

Utilize Rust 1.100.1 (edition 2024); consulte [rustup](https://rustup.rs/). O Inspector
os comandos também requerem [Node.js](https://nodejs.org/).
Execute os comandos abaixo a partir deste diretório.
Consulte a [lição do primeiro servidor](../../README.md).

## -1- Instale as dependências e compile o projeto

```bash
cargo build --locked
```

## -2- Execute a amostra

```bash
cargo run --locked
```

O servidor utiliza o transporte stdio e aguarda um cliente em stdin. O Cargo poderá
apresentar informações de compilação. Prima `Ctrl+C` para o parar.

## -3- Teste a amostra

Execute os testes aritméticos, do cliente SDK oficial e do protocolo em bruto:

```bash
cargo test --locked
```

O cliente utiliza `server/discover`, e depois envia a versão e as capacidades em cada
pedido `_meta`. Não é necessário qualquer handshake de inicialização. Os testes também verificam
`resultType`, dicas de cache da lista e a rejeição de uma versão de protocolo não suportada.

### Prepare o MCP Inspector 2.18.0

Os comandos abaixo utilizam a CLI compilada a partir do
[código-fonte oficial do Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Se o pacote npm correspondente não estiver disponível no seu registo, compile a partir do código-fonte.
Num diretório de ferramentas separado, execute:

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

No PowerShell, utilize o [guia de compilação a partir do código-fonte](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
e, em seguida, defina `$env:INSPECTOR_CLI = $inspector`. Utilize `$env:INSPECTOR_CLI` em vez de
de `"$INSPECTOR_CLI"` abaixo e substitua cada elemento final `\` por um acento grave.
Regresse ao diretório da amostra Rust antes de executar os comandos do Inspector.
O Inspector filtra o ambiente do servidor. Para uma instalação Rust local à sessão,
encaminhe `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`e
`CARGO_TARGET_DIR` explicitamente com opções repetidas `-e KEY=VALUE` antes de `--`.

O Inspector inicia a sua própria cópia do servidor, pelo que não precisa de manter o que
está em execução desde o passo 2.

Para listar as ferramentas, execute:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Deverá ver a ferramenta `add` com os parâmetros `a` e `b` numéricos.

Para invocar a ferramenta, execute:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

O conteúdo devolvido pela ferramenta deverá incluir `3` e indicar que não ocorreu qualquer erro da ferramenta.

O Inspector apresenta o conteúdo da ferramenta, não o envelope completo da mensagem. Os testes do protocolo em bruto verificam separadamente
a `resultType: "complete"`. A opção
`--protocol-era modern` seleciona o protocolo baseado na descoberta.

## O que aprendeu

Disponibilize uma ferramenta de calculadora tipada através de stdio e descubra-a com um
pedido MCP autónomo.

## Resolução de problemas

Se o Inspector não conseguir iniciar o servidor, verifique se Rust e Cargo estão instalados
e se `cargo build --locked` é executado com êxito neste diretório.

## Verifique a sua compreensão

O Inspector precisa que o servidor do passo 2 continue em execução? Não. Os comandos do Inspector apresentados
iniciam o seu próprio servidor.

## Resumo

O Inspector inicia o servidor e chama a respetiva ferramenta de adição através de stdio.

## O que se segue

Continue com [o seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->