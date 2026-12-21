# Primeiro servidor MCP em Python

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Crie um servidor local que disponibiliza ferramentas aritméticas e um recurso de saudação.
O servidor utiliza a entrada e saída padrão (stdio) para trocar mensagens estruturadas
JSON-RPC com um cliente.

## O que vai aprender

Iniciar um servidor stdio e ligar um cliente às respetivas ferramentas e recurso.

## Pré-requisitos

Utilize CPython **3.13.17** e o SDK oficial de Python **mcp==2.3.0**.

## Configurar e executar

Neste diretório, crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

No macOS ou Linux, ative-o com `source .venv/bin/activate` em vez disso.
O servidor aguarda JSON-RPC em stdin; é de esperar que o terminal fique inativo.
Prima Ctrl+C para o parar. Para experimentar o cliente de exemplo, abra um segundo terminal,
ative o mesmo ambiente virtual e execute a partir deste diretório:

```sh
python ../../../02-client/client_example_python.py
```

O cliente inicia o seu próprio servidor, localiza-o, chama `add` e `subtract`,
e lê `greeting://World`. O resultado inclui resultados `8` e `6` e a
saudação `Hello, World!`. Resolve o caminho do servidor independentemente do seu
diretório atual. Quando terminar, pare o primeiro servidor separadamente.

## O que vai aprender

`MCPServer` deriva esquemas de ferramentas a partir de anotações de tipo e regista um modelo de
recurso. Um esquema descreve as entradas esperadas de uma ferramenta; um modelo de recurso
inclui uma variável, como `{name}` em `greeting://{name}`. Uma anotação de tipo
como `a: int`, declara o tipo de valor Python esperado. O SDK trata da
descoberta, dos metadados do pedido (informações que acompanham um pedido), e dos erros.
Não é necessário um adaptador personalizado de fluxo de protocolo nem um handshake de inicialização.

A partir da raiz do repositório, siga as
[instruções partilhadas para testar em Python](../../../tests/python/README.md).
Estas testam o servidor stdio real, ambas as ferramentas, o modelo de recurso,
argumentos inválidos, listas determinísticas, indicações de cache e versões não suportadas.

Padrão de código: [primeiros passos do SDK oficial](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Resolução de problemas

Se o cliente não conseguir importar `mcp`, ative o ambiente onde instalou
os requisitos. Se o servidor parecer inativo, é esperado até que um cliente
envie um pedido através de stdio.

## Verifique o que aprendeu

O cliente de exemplo precisa do servidor que iniciou no primeiro terminal?
Não. Inicia o seu próprio processo de servidor.

## Resumo

O servidor disponibiliza ferramentas aritméticas e um recurso de saudação através de stdio.

## O que se segue

Continue com [o seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->