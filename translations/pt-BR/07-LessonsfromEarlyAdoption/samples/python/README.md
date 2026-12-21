# Execute os cenários ilustrativos

Esta aplicação local exercita a recuperação de referências de suporte ao cliente,
a recuperação de casos de treinamento em saúde e operações aritméticas financeiras usando o
SDK oficial do MCP para Python. Todos os dados de exemplo são fictícios. Ela não chama um modelo,
envia um chamado, acessa um prontuário eletrônico (EHR), toma uma
decisão financeira nem usa um serviço externo.

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este é o exercício local de [Lições das primeiras adoções](../../README.md).
Reserve de 10 a 15 minutos para executá-lo e analisá-lo, sem contar a instalação do Python e o
download das dependências.

A lição principal explica stdio, JSON-RPC, esquemas e outros termos do MCP.
Em Python, um decorador registra uma função no servidor, e um modelo Pydantic
descreve e valida dados estruturados.

## Objetivos de aprendizagem

- Execute o cliente e identifique os resultados das três ferramentas sintéticas.
- Explique por que o prompt recuperado não impõe, por si só, a revisão humana.

## Requisitos

- Python 3.10 ou posterior; a versão de referência do exemplo é CPython `3.13.17`.
- `mcp==2.3.0`, fixada em `requirements.txt`.
- `pytest==9.2.0` para os testes, fixada em `requirements-test.txt`.

As versões do SDK e do protocolo são separadas.

## Instalar e executar

Abra um terminal na raiz do repositório e, em seguida, acesse o diretório de exemplo:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

No PowerShell do Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

No macOS ou Linux, acesse `07-LessonsfromEarlyAdoption/samples/python`,
use `python3` para criar o ambiente, execute `export PYTHONUNBUFFERED=1`e
substitua `.\.venv\Scripts\python.exe` por `./.venv/bin/python`.
Não são necessárias credenciais. O cliente inicia e encerra um subprocesso stdio;
ele não deixa um serviço de rede aguardando conexões.

Quando a execução é bem-sucedida, o cliente emite um JSON com estes valores, entre
outros campos:

| Campo | Valor esperado |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

O comando de teste deve terminar com um número diferente de zero de testes aprovados e sem
falhas. Em uma única execução, o cliente chama as três ferramentas, lê o recurso e recupera
o prompt de revisão; ele não invoca um modelo.

Execute `server.py` diretamente apenas ao conectar um cliente MCP stdio. Ele aguarda
JSON-RPC em stdin; não é um aplicativo de terminal interativo. Nunca imprima
diagnósticos em stdout, pois esse fluxo transporta mensagens do protocolo.

## Solução de problemas

- **Python não foi encontrado:** Instale o Python e reabra o terminal; use
  `python --version` (ou `python3 --version` no macOS/Linux) para verificar.
- **Não foi possível instalar uma dependência:** Verifique o acesso à rede e a
  disponibilidade do pacote e, em seguida, execute novamente o comando de instalação no diretório de exemplo. Os
  arquivos de requisitos fixam as dependências diretas, mas não todos os pacotes transitivos.
- **Um módulo não foi encontrado:** Execute os comandos de instalação e do cliente com o Python do
  ambiente virtual, não com o interpretador do sistema.
- **O servidor parece estar aguardando:** Interrompa uma execução direta de `server.py` com
  Ctrl+C e execute `client.py` em vez disso. O servidor espera mensagens do protocolo em
  stdin, não comandos digitados.
- **`server/discover` atinge o tempo limite:** Confirme que `PYTHONUNBUFFERED=1` está definido no
  terminal e tente executar o cliente novamente. Não se sabe se isso ajuda: o SDK não
  passa essa variável ao subprocesso do servidor, e já ocorreram tempos limite mesmo
  com ela definida. Se o problema persistir, registre o erro completo, a versão do Python
  e as versões dos pacotes instalados. As dependências transitivas sem versão fixada podem variar
  entre instalações.
- **Um teste falha ou a saída é diferente:** Verifique as versões do Python e do SDK
  instalado e leia o erro informado.

## Leia a implementação

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registra ferramentas, um recurso e um prompt com
`MCPServer` decoradores. Os modelos Pydantic geram esquemas estruturados de saída das ferramentas.
Os tipos do `Literal` Python restringem as entradas de suporte e de saúde a valores específicos; os esquemas de cadeias decimais limitam as entradas financeiras. O servidor retorna
erros explícitos de ferramenta para entradas inválidas. As anotações das ferramentas descrevem seu comportamento,
mas não concedem nem impõem permissões.
As anotações das ferramentas descrevem seu comportamento, mas não concedem nem impõem permissões.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) usa o próprio ambiente `sys.executable` para o
subprocesso. Neste SDK, somente o modo de cliente com versões fixadas fornece descoberta sintética,
por isso ele envia explicitamente `server/discover`, valida as versões retornadas
e adota o resultado real. Nenhuma descoberta em cache é aceita como evidência.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) abrange os dois tópicos de suporte,
o caso de saúde, todas as primitivas anunciadas, os limites exatos de perda e arredondamento,
argumentos inválidos, recurso ausente `-32602`, cliente documentado,
metadados brutos de resultados modernos e versão não compatível `-32022`.

## Procedência e limitações

O registro segue a fonte oficial em
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Exemplo de ferramenta e recurso](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Exemplo de prompt](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementação do cliente](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementação da descoberta e adoção](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Os dados de domínio e os exemplos de aritmética são originais e didáticos, não foram copiados de
implementações de clientes nem de modelos clínicos ou/financeiros. Apenas o stdio local foi
testado. HTTP, autenticação, implantação, roteamento de modelos, conformidade, servidores externos
e execução fora do Windows não foram testados. A compatibilidade legada do SDK
não está desativada nem é coberta por estes testes.

## Resumo e próximos passos

Volte aos [três cenários](../../README.md#three-illustrative-scenarios)
e compare as descrições com a saída. O exemplo recupera dados sintéticos
e um prompt de revisão; ele não impõe aprovação nem chama um modelo. Em seguida,
experimente a verificação de conhecimentos na lição principal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->