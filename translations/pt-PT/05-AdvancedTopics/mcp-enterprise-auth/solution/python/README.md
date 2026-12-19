# Autenticação empresarial em Python

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute a delegação de utilizador, a extensão de credenciais de cliente e a Autorização Gerida pela
Empresa contra um IdP local, um servidor de autorização MCP local e dois
servidores MCP locais. Leia a [visão geral da lição](../../README.md) primeiro.

> [!CAUTION]
> Estes são elementos de teste didáticos, não código de produção. Assinam tokens com
> chaves ES256 descartáveis geradas em memória, utilizam um relógio fixo e encaminham
> pedidos «HTTP» através de chamadas de função. Não publicam um JWKS, não rodam
> chaves, não armazenam segredos de forma segura nem abrem um socket. Utilize o seu fornecedor de identidade e
> o suporte OAuth do SDK MCP em implementações reais.

## Pré-requisitos e configuração

Utilize Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Em macOS/Linux, ative com `source .venv/bin/activate` em vez disso.
A única versão fixada é MCP SDK 2.3.0. Também instala PyJWT e `cryptography`, que
os elementos de teste utilizam para assinar tokens. Para executar os testes com pytest, instale também
`"pytest>=9.2.0,<10"`. A ferramenta `unittest` runner da biblioteca padrão também funciona.

## Execute

```powershell
python -W error demo.py
```

A demonstração executa oito cenários e apresenta um relatório JSON. O relatório nunca
contém um token. Compare-o com o
[resultado esperado](../../README.md#expected-output).

Para regenerar as transcrições HTTP em `../../transcripts`, execute:

```powershell
python -W error demo.py --write-transcripts
```

Um teste compara as transcrições submetidas com o resultado gerado novamente, por isso regenere-as
sempre que alterar um elemento de teste.

## Verificar

```powershell
python -W error -m pytest -q
```

Ou, sem pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Espere 33 testes aprovados. Não precisam de rede: um teste desativa os sockets e
executa todos os cenários. Cada teste termina com uma auditoria que verifica cada token emitido ou
aceite face aos limites definidos na configuração, pelo que um fluxo que alargue
o acesso faz falhar o teste que o executou. Consulte
[Verificar o comportamento](../../README.md#verify-the-behavior) para ver os testes associados
a cada critério.

## Conteúdo deste diretório

| Ficheiro | Função |
| --- | --- |
| `idp.py` | IdP empresarial. Autentica utilizadores e, em seguida, troca um token de ID por um ID-JAG ((RFC 8693)) ao abrigo da política de grupos. |
| `authorization_server.py` | Servidor de autorização MCP com um emissor que inclui um caminho. Suporta `authorization_code` com PKCE, `refresh_token`, `client_credentials`, e a concessão JWT bearer para ID-JAGs. Recusa tokens de atualização, salvo se configurado. |
| `resource_server.py` | Camada HTTP do servidor MCP. Verifica `typ`, `iss`, `aud`, o âmbito e os `Mcp-Method` e `Mcp-Name` cabeçalhos, e disponibiliza metadados de recursos protegidos. |
| `discovery.py` | Cria URLs de metadados pela ordem SEP-2351 e verifica os metadados `issuer`. |
| `client.py` | Os três clientes: delegação de utilizador, serviço e agente EMA. Também a verificação RFC 9207, a negociação da extensão, a alternativa e as credenciais indexadas pelo emissor. |
| `world.py` | Liga as partes num único ambiente em memória, encaminha pedidos por anfitrião e caminho e recusa qualquer anfitrião que não possua. |
| `tokens.py` | Auxiliares de assinatura e verificação JWT apenas para fins didáticos. |
| `wire.py` | Tipos de pedido e resposta semelhantes a HTTP, de pequena dimensão. |
| `asgi.py` | Um adaptador ASGI para que os fornecedores OAuth do SDK MCP possam chamar os elementos de teste no mesmo processo. |
| `demo.py` | Executa os cenários, apresenta o relatório e gera as transcrições. |
| `test_enterprise_auth.py` | Os testes. |

## Experimente uma definição de elemento de teste diferente

`world.build_world()` aceita argumentos nomeados que alteram uma coisa de cada vez.
Por exemplo, desative o perfil ID-JAG nos metadados do servidor de autorização
e atribua ao agente EMA um cliente alternativo. Neste diretório:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Resultado esperado:

```text
200 ['fallback:authorization_code']
```

Sem `fallback=`gera `ExtensionUnavailable` antes de enviar
qualquer pedido de token. Leia `build_world` em `world.py` para ver as outras definições, como
por exemplo `metadata_location`, `issue_refresh_tokens`, `include_iss`, e
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->