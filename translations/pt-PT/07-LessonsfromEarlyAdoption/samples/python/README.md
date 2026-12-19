# Executar os cenários ilustrativos

Esta aplicação local testa a recuperação de referências de apoio ao cliente,
a recuperação de casos de formação em saúde e cálculos financeiros através do
SDK oficial de Python do MCP. Todos os dados de exemplo são inventados. Não chama um modelo,
envia um pedido de suporte, acede a um registo de saúde eletrónico (EHR), toma uma
decisão financeira nem utiliza um serviço externo.

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este é o exercício local de [Lições da adoção inicial](../../README.md).
Reserve 10–15 minutos para o executar e analisar, sem contar com a instalação do Python e a
transferência das dependências.

A lição principal explica stdio, JSON-RPC, esquemas e outros termos do MCP.
Em Python, um decorador regista uma função no servidor e um modelo Pydantic
descreve e valida dados estruturados.

## Objetivos de aprendizagem

- Execute o cliente e identifique os resultados das três ferramentas sintéticas.
- Explique por que motivo o pedido de revisão obtido não impõe, por si só, uma revisão humana.

## Requisitos

- Python 3.10 ou posterior; a versão de referência do exemplo é CPython `3.13.17`.
- `mcp==2.3.0`, fixado em `requirements.txt`.
- `pytest==9.2.0` para os testes, fixado em `requirements-test.txt`.

As versões do SDK e do protocolo são distintas.

## Instalar e executar

Abra um terminal na raiz do repositório e, em seguida, aceda ao diretório do exemplo:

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

No macOS ou Linux, aceda a `07-LessonsfromEarlyAdoption/samples/python`,
utilize `python3` para criar o ambiente, execute `export PYTHONUNBUFFERED=1`e
substitua `.\.venv\Scripts\python.exe` por `./.venv/bin/python`.
Não são necessárias credenciais. O cliente inicia e fecha um subprocesso stdio; não deixa um serviço de rede à escuta.
Não deixa um serviço de rede à escuta.

Se a execução for bem-sucedida, o cliente produz JSON com estes valores, entre
outros campos:

| Campo | Valor esperado |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

O comando de teste deverá terminar com um número não nulo de testes aprovados e sem
falhas. Numa única execução, o cliente chama as três ferramentas, lê o recurso e obtém
o pedido de revisão; não invoca um modelo.

Execute `server.py` diretamente apenas quando associar um cliente MCP stdio. Aguarda
JSON-RPC em stdin; não é uma aplicação de terminal interativa. Nunca escreva
diagnósticos em stdout, pois esse fluxo transporta mensagens do protocolo.

## Resolução de problemas

- **O Python não é encontrado:** Instale o Python e volte a abrir o terminal; utilize
  `python --version` (ou `python3 --version` no macOS/e Linux) para verificar.
- **Não é possível instalar uma dependência:** Verifique o acesso à rede e a
  disponibilidade dos pacotes e, em seguida, volte a executar o comando de instalação no diretório do exemplo. Os
  ficheiros de requisitos fixam as dependências diretas, mas não todas as dependências transitivas.
- **Não é possível encontrar um módulo:** Execute os comandos de instalação e do cliente com o Python do
  ambiente virtual, e não com o interpretador do sistema.
- **O servidor parece estar à espera:** Interrompa um `server.py` iniciado diretamente com
  Ctrl+C e execute `client.py` em vez disso. O servidor espera mensagens do protocolo em
  stdin, não comandos escritos.
- **`server/discover` expira:** Confirme que `PYTHONUNBUFFERED=1` está definido no
  terminal e volte a tentar executar o cliente. Não se sabe se isto ajuda: o SDK não
  transmite essa variável ao subprocesso do servidor e já ocorreram tempos limite mesmo
  com a variável definida. Se o problema persistir, registe o erro completo, a versão do Python
  e as versões dos pacotes instalados. As dependências transitivas não fixadas podem diferir
  entre instalações.
- **Um teste falha ou o resultado é diferente:** Verifique as versões do Python e do SDK
  instalado e leia o erro apresentado.

## Analisar a implementação

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) regista ferramentas, um recurso e um pedido com
`MCPServer` decoradores. Os modelos Pydantic geram esquemas estruturados de saída das ferramentas.
Os tipos de `Literal` Python limitam as entradas de apoio ao cliente e de saúde a valores específicos; os esquemas de cadeias decimais limitam as entradas financeiras. O servidor devolve
erros explícitos das ferramentas para entradas inválidas. As anotações das ferramentas descrevem o comportamento,
mas não concedem nem impõem permissões.
As anotações das ferramentas descrevem o comportamento, mas não concedem nem impõem permissões.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) utiliza o seu próprio ambiente `sys.executable` para o subprocesso.
Neste SDK, apenas o modo de cliente fixado fornece descoberta sintética; por isso,
envia explicitamente `server/discover`, valida as versões devolvidas
e adota o resultado real. Nenhuma descoberta em cache é aceite como prova.

[testes/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) abrange ambos os tópicos de apoio ao cliente,
o caso de saúde, todas as primitivas anunciadas, os limites exatos de perdas e arredondamento,
argumentos inválidos, recurso em falta `-32602`, o cliente documentado
metadados de resultados modernos em bruto e versões não suportadas `-32022`.

## Proveniência e limitações

O registo segue o código-fonte oficial em
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Exemplo de ferramenta e recurso](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Exemplo de pedido](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementação do cliente](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementação da descoberta e adoção](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Os dados de domínio e os cálculos são exemplos originais para fins didáticos, não foram copiados de
implementações de clientes nem de modelos clínicos ou/financeiros. Apenas o stdio local foi
testado. HTTP, autenticação, implementação, encaminhamento de modelos, conformidade, servidores externos
e execução fora do Windows não foram testados. A compatibilidade legada do SDK
não está desativada nem é abrangida por estes testes.

## Resumo e próximos passos

Volte aos [três cenários](../../README.md#three-illustrative-scenarios)
e compare as respetivas descrições com o resultado. O exemplo obtém dados sintéticos
e um pedido de revisão; não impõe uma aprovação nem chama um modelo. Em seguida,
experimente o teste de conhecimentos da lição principal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->