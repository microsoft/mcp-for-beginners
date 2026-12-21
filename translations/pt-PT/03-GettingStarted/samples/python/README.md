# Exemplo de MCP de calculadora em Python

Esta lição tem como referência a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize CPython **3.13.17** e **mcp==2.3.0**.

Este exemplo opcional acompanha [o seu primeiro servidor](../../01-first-server/README.md).
Expõe quatro ferramentas aritméticas através de uma ligação stdio local; não
requer um serviço de IA nem uma chave de API.

## O que vai aprender

Execute uma calculadora local e identifique como comunica uma divisão inválida.

## Pré-requisitos

Reveja a lição sobre o primeiro servidor acima e utilize CPython 3.13.17 com o
SDK Python do MCP.

## Configurar e executar

A partir deste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

No macOS ou Linux, ative com `source .venv/bin/activate`.
O servidor aguarda pedidos JSON-RPC no stdin. Configure um anfitrião MCP moderno com
o executável Python deste ambiente e o caminho absoluto do script.
É normal que o processo aguarde um cliente em vez de apresentar uma página Web.
Prima Ctrl+C para o parar.

## O que aprende e verifica

O SDK gera esquemas para `add`, `subtract`, `multiply`, e `divide`.
Cada esquema descreve as entradas esperadas pela ferramenta. Com stdio, o cliente e o
servidor comunicam através da entrada e saída padrão.
A divisão por zero produz `isError: true`; não é uma cadeia de caracteres com aspeto de sucesso.
O exemplo utiliza a descoberta e os metadados nativos do SDK, não invólucros de fluxo
personalizados que injetam versões ou reescrevem respostas de erro.

A partir da raiz do repositório:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Consulte a [matriz de testes partilhada](../../tests/python/README.md) para obter cobertura do protocolo
e limitações. `test_calculator.py` também é executado de forma independente com pytest.

## Resolução de problemas

Se o Python não conseguir importar `mcp`, ative o ambiente virtual e instale
`requirements.txt` a partir deste diretório de exemplo. Se `pytest` estiver em falta, instale
os requisitos de teste apresentados acima. Um anfitrião deve iniciar o servidor como um subprocesso stdio
em vez de se ligar a uma porta HTTP.

Padrão de origem: [ferramentas do SDK oficial](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Verifique o que aprendeu

O que acontece quando o divisor é zero? A ferramenta devolve um resultado de erro.

## Resumo

O servidor local expõe quatro ferramentas aritméticas e rejeita a divisão por zero.

## O que se segue

Prossiga com [o seu primeiro cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->