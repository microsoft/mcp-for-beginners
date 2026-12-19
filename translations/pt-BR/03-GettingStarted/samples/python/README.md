# Amostra de calculadora Python com MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** e **mcp==2.3.0**.

Esta amostra opcional acompanha [seu primeiro servidor](../../01-first-server/README.md).
Ela expõe quatro ferramentas aritméticas por meio de uma conexão stdio local; não
exige um serviço de IA nem uma chave de API.

## O que você vai aprender

Execute uma calculadora local e identifique como ela informa uma divisão inválida.

## Pré-requisitos

Revise a lição do primeiro servidor acima e use CPython 3.13.17 com o MCP
SDK do Python.

## Configurar e executar

Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

No macOS ou Linux, ative com `source .venv/bin/activate`.
O servidor aguarda JSON-RPC em stdin. Configure um host MCP moderno com
o executável Python deste ambiente e o caminho absoluto do script.
É normal que o processo aguarde um cliente em vez de exibir uma página da web.
Pressione Ctrl+C para pará-lo.

## O que você vai aprender e verificar

O SDK gera esquemas para `add`, `subtract`, `multiply`e `divide`.
Cada esquema descreve as entradas esperadas pela ferramenta. Stdio significa que o cliente e o
servidor se comunicam por meio da entrada e saída padrão.
A divisão por zero produz `isError: true`; não é uma string com aparência de sucesso.
A amostra usa descoberta e metadados nativos do SDK, não wrappers de fluxo personalizados
que injetam versões ou reescrevem respostas de erro.

Na raiz do repositório:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Consulte a [matriz de testes compartilhada](../../tests/python/README.md) para cobertura do protocolo
Execute `test_calculator.py` independentemente.

## Solução de problemas

Se o Python não conseguir importar `mcp`, ative o ambiente virtual e instale
`requirements.txt` neste diretório de amostra. Se `pytest` estiver ausente, instale
os requisitos de teste mostrados acima. Um host deve iniciar o servidor como um subprocesso stdio, em vez de se conectar a uma porta HTTP.
Padrão de código-fonte:

ferramentas oficiais do SDK [Verifique sua compreensão](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## O que acontece quando o divisor é zero? A ferramenta retorna um resultado de erro.

Resumo

## O servidor local expõe quatro ferramentas aritméticas e rejeita a divisão por zero.

Próximos passos

## Continue com

seu primeiro cliente [seu primeiro cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->