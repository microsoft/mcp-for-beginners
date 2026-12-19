# Projeto de ferramentas em Python

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Crie um balcão de pedidos cujas ferramentas um modelo possa escolher e que um cliente possa
verificar antes de confiar nelas. Leia o [resumo da lição](../../README.md) primeiro.

## Pré-requisitos e configuração

Use Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS//Linux, ative com `source .venv/bin/activate` em vez disso.
`requirements.txt` fixa o MCP SDK 2.3.0, além das versões do Pydantic e do `jsonschema`
que ele resolve, para que os esquemas gerados e os hashes em
`tool_pins.json` permaneçam estáveis.

## Execute

```powershell
python -W error demo.py
python pin_tools.py --check
```

A demonstração se conecta a `server.py` e `untrusted_server.py` em processo e imprime
um relatório JSON. Compare-o com a [saída esperada](../../README.md#run-the-lab).
A verificação das versões fixadas imprime `All 4 tool definitions match their pins.` e termina com o código
0. Ela termina com o código 1 se alguma definição de ferramenta ou a ordem das ferramentas tiver mudado.

Para executar o balcão de pedidos por stdio, por exemplo com o MCP Inspector, use:

```powershell
python server.py
```

Se você alterar de propósito o nome, o título, a descrição, os esquemas ou as anotações de uma ferramenta
por propósito, revise a nova definição e execute `python pin_tools.py` para reescrever
`tool_pins.json`.

## Verifique

```powershell
python -W error -m unittest -v test_tool_design
```

Espere 37 testes aprovados. A maioria se conecta diretamente a um servidor em processo. Um
inicia `server.py` duas vezes como um subprocesso stdio para verificar se a lista de ferramentas é
a mesma após uma reinicialização. O teste de rede bloqueia consultas DNS e conexões de soquete que não
sejam de loopback, além de buscas de URLs enquanto verifica valores `$ref` remotos.

Se você tiver `pytest` instalado, ele executará a mesma suíte:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->