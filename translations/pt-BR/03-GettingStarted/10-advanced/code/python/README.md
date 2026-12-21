# Registrar ferramentas Python com esquemas

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor Python de baixo nível que descreve e valida os argumentos de uma ferramenta.
Um esquema descreve os nomes e tipos de argumentos esperados.

## O que você vai aprender

Registre uma ferramenta com um esquema e chame-a de um cliente MCP.

## Pré-requisitos

Use o CPython **3.13.17** e **mcp==2.3.0**.

## Configurar e executar

A partir deste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

No macOS ou Linux, ative com `source .venv/bin/activate`.
O cliente inicia o servidor stdio de baixo nível e chama `add(5, 3)`.
A saída lista a `add` ferramenta e o conteúdo do resultado contém `8.0`.

## O que você aprende

`tools/schema.py` define o modelo de entrada usando Pydantic, uma biblioteca Python de
validação;
`tools/add.py` associa o esquema ao seu manipulador. O servidor anuncia a
completa `model_json_schema()` em vez de reconstruir manualmente um esquema com perda de informação.
Ele registra manipuladores do SDK com `on_*` e retorna erros de ferramenta para entradas inválidas.

Execute os [testes Python compartilhados](../../../tests/python/README.md) a partir da
raiz do repositório. Eles verificam a descoberta, chamadas corretas e inválidas, estabilidade da listagem
e execução do cliente fora deste diretório.

Padrão de origem: [guia oficial de servidor de baixo nível](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Solução de problemas

Se o Python não conseguir importar `mcp` ou `pydantic`, ative o ambiente virtual e
execute novamente `python -m pip install -r requirements.txt` a partir deste diretório.

## Verifique sua compreensão

Por que fornecer um esquema de entrada completo? Ele informa aos clientes quais argumentos a ferramenta
aceita e permite a validação.

## Resumo

O servidor valida os argumentos da ferramenta em relação a um esquema e trata cada chamada.

## Próximos passos

Volte à lição sobre o servidor [avançado](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->