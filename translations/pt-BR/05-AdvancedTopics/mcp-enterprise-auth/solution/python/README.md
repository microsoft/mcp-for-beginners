# Autenticação empresarial em Python

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execução da delegação de usuário, da extensão de credenciais do cliente e da Autorização
Gerenciada pela Empresa contra um IdP local, um servidor de autorização MCP local e dois
servidores MCP locais. Leia a [visão geral da lição](../../README.md) primeiro.

> [!CAUTION]
> Estes são recursos didáticos, não código de produção. Eles assinam tokens com
> chaves ES256 descartáveis geradas em memória, usam um relógio fixo e encaminham
> solicitações "HTTP" por meio de chamadas de função. Eles não publicam um JWKS, não alternam
> chaves, não armazenam segredos com segurança nem abrem um socket. Em implantações reais, use seu provedor de identidade e
> o suporte OAuth do SDK do MCP.

## Pré-requisitos e configuração

Use Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/Linux, ative com `source .venv/bin/activate` em vez disso.
A única versão fixada é a 2.3.0 do SDK do MCP. Ele também instala PyJWT e `cryptography`, que
os recursos didáticos usam para assinar tokens. Para executar os testes com pytest, instale também
`"pytest>=9.2.0,<10"`. O executor da biblioteca padrão `unittest` também funciona.

## Executar

```powershell
python -W error demo.py
```

A demonstração executa oito cenários e imprime um relatório JSON. O relatório nunca
contém um token. Compare-o com a
[saída esperada](../../README.md#expected-output).

Para gerar novamente as transcrições HTTP em `../../transcripts`, execute:

```powershell
python -W error demo.py --write-transcripts
```

Um teste compara as transcrições salvas com a saída recém-gerada; portanto, gere-as novamente
sempre que alterar um recurso didático.

## Verificar

```powershell
python -W error -m pytest -q
```

Ou, sem pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Espere 33 testes aprovados. Eles não precisam de rede: um teste desativa os sockets e
executa todos os cenários. Cada teste termina com uma auditoria que verifica cada token emitido ou
aceito em relação aos limites definidos na configuração; assim, se um fluxo ampliar
o acesso, o teste que o executou falha. Consulte
[Verificar o comportamento](../../README.md#verify-the-behavior) para ver os testes associados
a cada critério.

## Conteúdo deste diretório

| Arquivo | O que faz |
| --- | --- |
| `idp.py` | IdP empresarial. Autentica usuários e, em seguida, troca um token de ID por um ID-JAG (RFC 8693) sob a política de grupos. |
| `authorization_server.py` | Servidor de autorização MCP com um emissor que inclui um caminho. Oferece suporte a `authorization_code` com PKCE, `refresh_token`, `client_credentials`e à concessão JWT bearer para ID-JAGs. Não aceita tokens de atualização, a menos que isso seja configurado. |
| `resource_server.py` | Camada HTTP do servidor MCP. Verifica `typ`, `iss`, `aud`, o escopo e os `Mcp-Method` e `Mcp-Name` cabeçalhos, além de fornecer metadados de recursos protegidos. |
| `discovery.py` | Cria URLs de metadados na ordem SEP-2351 e verifica os metadados `issuer`. |
| `client.py` | Os três clientes: delegação de usuário, serviço e agente EMA. Também inclui a verificação RFC 9207, a negociação de extensão, o fallback e credenciais associadas ao emissor. |
| `world.py` | Conecta as partes em um único ambiente em memória, encaminha solicitações por host e caminho e recusa qualquer host que não seja de sua propriedade. |
| `tokens.py` | Auxiliares didáticos de assinatura e verificação de JWT. |
| `wire.py` | Tipos simples de solicitação e resposta no formato HTTP. |
| `asgi.py` | Um adaptador ASGI para que os provedores OAuth do SDK do MCP possam chamar os recursos didáticos no mesmo processo. |
| `demo.py` | Executa os cenários, imprime o relatório e gera as transcrições. |
| `test_enterprise_auth.py` | Os testes. |

## Experimente uma configuração diferente dos recursos didáticos

`world.build_world()` aceita argumentos nomeados que alteram uma coisa de cada vez.
Por exemplo, desative o perfil ID-JAG nos metadados do servidor de autorização
e forneça um cliente de fallback ao agente EMA. Neste diretório:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Saída esperada:

```text
200 ['fallback:authorization_code']
```

Sem `fallback=`, o agente gera um erro `ExtensionUnavailable` antes de enviar
qualquer solicitação de token. Leia `build_world` em `world.py` para ver as outras configurações, como
como `metadata_location`, `issue_refresh_tokens`, `include_iss`, e
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->