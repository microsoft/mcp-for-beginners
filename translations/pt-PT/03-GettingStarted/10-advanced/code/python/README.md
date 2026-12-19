# Registar ferramentas Python com esquemas

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor Python de baixo nível que descreve e valida os argumentos de uma ferramenta.
Um esquema descreve os nomes e os tipos de argumentos esperados.

## O que vai aprender

Registe uma ferramenta com um esquema e chame-a a partir de um cliente MCP.

## Pré-requisitos

Utilize CPython **3.13.17** e **mcp==2.3.0**.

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
O resultado apresenta a `add` ferramenta e o conteúdo do resultado contém `8.0`.

## O que aprende

`tools/schema.py` define o modelo de entrada com Pydantic, uma biblioteca Python de validação de
dados;
`tools/add.py` associa o esquema ao respetivo handler. O servidor anuncia o
completo `model_json_schema()` em vez de reconstruir manualmente um esquema com perda de informação.
Regista manipuladores do SDK e devolve erros da ferramenta para entradas inválidas. `on_*` e devolve erros da ferramenta para entradas inválidas.

Execute os [testes Python partilhados](../../../tests/python/README.md) a partir da
raiz do repositório. Os testes verificam a descoberta, chamadas válidas e inválidas, a estabilidade da lista
e a execução do cliente fora deste diretório.

Padrão de origem: [guia oficial do servidor de baixo nível](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Resolução de problemas

Se o Python não conseguir importar `mcp` ou `pydantic`, ative o ambiente virtual e
execute novamente `python -m pip install -r requirements.txt` a partir deste diretório.

## Verifique a sua compreensão

Porquê fornecer um esquema de entrada completo? Indica aos clientes que argumentos a ferramenta
aceita e permite a validação.

## Resumo

O servidor valida os argumentos da ferramenta com base num esquema e processa cada chamada.

## O que se segue

Volte à [lição avançada sobre servidores](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->