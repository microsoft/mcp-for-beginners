# Servidor e cliente práticos em Python

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython `3.13.17`, o `mcp` SDK `2.3.0`oficial, e pytest `9.2.0`.
Esta é uma opção na [lição de implementação prática](../../README.md):
reserve 60–120 minutos para a lição, sem contar a configuração e as transferências. Deve
sentir-se à vontade a executar Python e compreender ferramentas e recursos.
Vai executar o cliente, acompanhar uma chamada de ferramenta e distinguir um prompt de uma
resposta do modelo.
Um SDK é uma biblioteca para criar uma aplicação MCP. Um modelo de recurso
descreve uma família de endereços de recursos, como `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) expõe estas funcionalidades:

| Tipo | Nome ou URI | Finalidade |
| --- | --- | --- |
| Ferramenta | `completion` | Devolver uma resposta simulada de `demo-model` |
| Ferramenta | `add` | Somar dois números inteiros |
| Recurso | `models://` | Descrever o modelo de demonstração local |
| Modelo de recurso | `greeting://{name}` | Devolver uma saudação personalizada |
| Prompt | `review_code` | Criar um prompt para revisão de código |

Não é contactado nenhum fornecedor de modelos. Os parâmetros de temperatura e de tokens são
valores ilustrativos, não evidências de geração ou utilização reais de um modelo.
Os tokens são partes de texto utilizadas por um modelo; normalmente, a temperatura influencia
a variedade das respostas de um modelo. Nenhuma destas definições altera esta simulação.

## Instalar e executar

A partir deste diretório, utilizando o interpretador Python pretendido:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) inicia e encerra o seu próprio subprocesso de servidor, utilizando o
mesmo interpretador Python. Não inicie outro servidor num terminal separado.
Imprime JSON com a versão detetada, os nomes das ferramentas, a soma, a `12`,
conclusão simulada, a descrição do modelo, a saudação e o prompt de revisão.
Por exemplo, procure `"sum": "12"` e `"greeting": "Hello, MCP Explorer!"`.

Se a ativação estiver bloqueada, execute
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
e depois `.\.venv\Scripts\python.exe client.py` sem ativar o ambiente. Utilize esse
mesmo interpretador para os testes abaixo. Se uma importação falhar, verifique se a
instalação foi concluída para o interpretador que executa o cliente.

**Limitação no Windows:** A deteção excedeu o tempo limite durante os testes com Python
`3.13.14` e `mcp` `2.3.0`. A definição acima desativa o buffering no cliente, mas o
SDK não encaminha `PYTHONUNBUFFERED` para o subprocesso do servidor. Para desativar o buffering nesse
processo, configure explicitamente `env={"PYTHONUNBUFFERED": "1"}` em
`StdioServerParameters` ou adicione `-u` antes do script do servidor nos argumentos do Python.
Nenhuma das alterações é uma solução comprovada para os tempos limite de paginação.

Para permitir que outro cliente stdio inicie o servidor, configure `python server.py`.
Iniciar esse comando diretamente aguarda mensagens MCP através da entrada
padrão/saída (stdio). Os registos do servidor são enviados para o erro padrão (stderr), nunca para a
saída padrão (stdout), que transporta mensagens do protocolo. Este exemplo não tem qualquer serviço de
escuta remota nem OAuth. O OAuth é uma estrutura para conceder acesso a
serviços.

## Compreender a deteção do protocolo atual

A deteção permite que um cliente saiba o que o servidor suporta. O cliente seleciona
`mode="2026-07-28"` para não poder utilizar silenciosamente uma versão mais antiga. No SDK
, selecionar uma versão também pré-preenche um resultado de deteção `2.3.0`local. No SDK
, chamar `session.discover()` por si só pode devolver esse resultado guardado
sem consultar o servidor. Para verificar o servidor real, o cliente envia
`session.send_discover`, valida a resposta, verifica a versão oferecida,
e, em seguida, utiliza essa resposta.

Os pedidos subsequentes incluem a versão do protocolo e os metadados do cliente,
informações que identificam o cliente. Neste fluxo moderno, não há `initialize` /
`notifications/initialized` troca.

## Executar os testes

```powershell
python -m pytest -q tests
```

As cinco verificações iniciam servidores SDK reais, exercitam todas as funcionalidades, rejeitam
modelos não suportados e argumentos malformados, executam os dois clientes documentados
e verificam os metadados brutos dos resultados stdio e os erros de versão não suportada.
A suite também abrange o
[servidor e cliente de paginação](../../pagination/README.md), incluindo todas as
páginas, cursores desatualizados e inválidos e recursos em falta.

## Inspecionar o servidor

Siga a [configuração da CLI do Inspector](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Mantenha o ambiente virtual ativo para que o Inspector inicie o mesmo interpretador
e o SDK instalado.

## Verificar e prosseguir

Encontre `add` em [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) e a respetiva chamada em [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Porque é que `review_code` por si só não é uma revisão de código? Devolve um prompt; não
chama um modelo.

O cliente deteta o servidor e utiliza as respetivas ferramentas, recursos e prompt.
A resposta da conclusão é simulada, não gerada por um modelo. Regresse ao
exercício da [lição](../../README.md#exercise) ou experimente a
[paginação](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->