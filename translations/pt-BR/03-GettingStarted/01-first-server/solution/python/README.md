# Primeiro servidor MCP em Python

Esta lição tem como alvo a [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Crie um servidor local que ofereça ferramentas aritméticas e um recurso de saudação.
O servidor usa entrada e saída padrão (stdio) para trocar mensagens estruturadas
JSON-RPC com um cliente.

## O que você vai aprender

Inicie um servidor stdio e conecte um cliente às ferramentas e ao recurso dele.

## Pré-requisitos

Use o CPython **3.13.17** e o SDK oficial do Python **mcp==2.3.0**.

## Configurar e executar

Neste diretório, crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

No macOS ou Linux, ative com `source .venv/bin/activate` em vez disso.
O servidor aguarda mensagens JSON-RPC em stdin; é esperado que o terminal fique ocioso.
Pressione Ctrl+C para pará-lo. Para testar o cliente de exemplo, abra um segundo terminal,
ative o mesmo ambiente virtual e execute neste diretório:

```sh
python ../../../02-client/client_example_python.py
```

O cliente inicia seu próprio servidor, descobre-o, chama `add` e `subtract`,
e lê `greeting://World`. A saída inclui resultados `8` e `6` e a
saudação `Hello, World!`. Ele resolve o caminho do servidor independentemente do seu
diretório atual. Quando terminar, pare o primeiro servidor separadamente.

## O que você aprende

`MCPServer` deriva os esquemas das ferramentas a partir das dicas de tipo e registra um
template de recurso dinâmico. Um esquema descreve as entradas esperadas de uma ferramenta; um recurso
template inclui uma variável, como `{name}` em `greeting://{name}`. Uma dica de tipo
como `a: int`, declara o tipo de valor Python esperado. O SDK cuida da
descoberta, dos metadados da solicitação (informações que acompanham uma solicitação)e dos erros.
Não é necessário um adaptador personalizado para fluxo de protocolo nem uma negociação de inicialização.

Na raiz do repositório, siga as
[instruções compartilhadas para testes em Python](../../../tests/python/README.md).
Elas exercitam o servidor stdio real, as duas ferramentas, o template de recurso,
argumentos inválidos, listas determinísticas, dicas de cache e versões sem suporte.

Padrão de código: [primeiros passos com o SDK oficial](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Solução de problemas

Se o cliente não conseguir importar `mcp`, ative o ambiente em que você instalou
os requisitos. Se o servidor parecer ocioso, isso é esperado até que um cliente
envie uma solicitação por stdio.

## Teste sua compreensão

O cliente de exemplo precisa do servidor que você iniciou no primeiro terminal?
Não. Ele inicia seu próprio processo de servidor.

## Resumo

O servidor oferece ferramentas aritméticas e um recurso de saudação por stdio.

## Próximos passos

Continue com [seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->