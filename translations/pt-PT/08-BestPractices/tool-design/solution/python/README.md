# Conceção de ferramentas em Python

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Crie um balcão de encomendas com ferramentas entre as quais um modelo possa escolher e que um cliente possa
verificar antes de confiar nelas. Leia o [resumo da lição](../../README.md) primeiro.

## Pré-requisitos e configuração

Utilize Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/Linux, ative com `source .venv/bin/activate` em vez disso.
`requirements.txt` fixa o MCP SDK 2.3.0, bem como as versões do Pydantic e do `jsonschema`
que resolve, para que os esquemas gerados e os hashes em
`tool_pins.json` se mantenham estáveis.

## Executar

```powershell
python -W error demo.py
python pin_tools.py --check
```

A demonstração liga-se a `server.py` e a `untrusted_server.py` em processo e imprime
um relatório JSON. Compare-o com o [resultado esperado](../../README.md#run-the-lab).
A verificação das versões fixadas imprime `All 4 tool definitions match their pins.` e termina com o código de saída
0. Termina com o código de saída 1 se alguma definição de ferramenta ou a ordem das ferramentas tiver sido alterada.

Para executar o balcão de encomendas através de stdio, por exemplo, com o MCP Inspector, utilize:

```powershell
python server.py
```

Se alterar intencionalmente o nome, o título, a descrição, os esquemas ou as anotações de uma ferramenta, reveja a nova definição e, em seguida, execute
para reescrever `python pin_tools.py` para reescrever
`tool_pins.json`.

## Verificar

```powershell
python -W error -m unittest -v test_tool_design
```

Espere 37 testes aprovados. A maioria liga-se diretamente a um servidor em processo. Um
inicia `server.py` duas vezes como subprocesso stdio para verificar se a lista de ferramentas é
a mesma após um reinício. O teste de rede bloqueia pesquisas DNS, ligações de socket que não sejam de loopback
e pedidos a URLs enquanto verifica os `$ref` valores remotos.

Se tiver `pytest` instalado, executa o mesmo conjunto de testes:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->