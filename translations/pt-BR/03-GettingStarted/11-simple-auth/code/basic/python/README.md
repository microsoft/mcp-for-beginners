# Proteja um endpoint MCP

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Conecte um cliente MCP local a um servidor protegido por um token fornecido por um emissor.

## O que você vai aprender

Configure a verificação de tokens e diferencie a autenticação da emissão de tokens.

## Pré-requisitos

Use CPython **3.13.17**, **mcp==2.3.0**, e **PyJWT==2.15.1**.
Você precisa de um emissor confiável que possa emitir um token de acesso para este recurso local.
Para conhecer a terminologia de JWT, RS256 e JWKS, consulte o [laboratório de JWT](../../jwt-lab/python/README.md).

## Configuração e execução

Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

No macOS ou Linux, use `source .venv/bin/activate` e
`[ -e .env ] || cp .env.example .env`. A etapa de cópia preserva um arquivo
`.env` existente.
Defina `OAUTH_ISSUER` e `OAUTH_JWKS_URL` como o emissor confiável e a URL do conjunto de chaves públicas
dele, e defina
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Obtenha desse emissor um token de acesso RS256 com o público-alvo/do recurso igual a
e o escopo exato `MCP_RESOURCE` como `mcp:read`. Coloque-o em `MCP_ACCESS_TOKEN`.
Use HTTPS para o emissor e o JWKS fora do ambiente de desenvolvimento local.

```powershell
python server.py
```

Execute `python client.py` em um segundo terminal usando o mesmo ambiente.
O cliente descobre o servidor moderno e chama `get_time`, que retorna
um timestamp UTC com informação de fuso horário. Nunca faça commit de `.env` nem use uma chave de API de provedor como token de acesso
MCP.

## O que você vai aprender

O SDK oficial `TokenVerifier` e `AuthSettings` impõem autenticação,
escopos exatos e vinculação ao recurso. Esta etapa usa o
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), que verifica as assinaturas RS256
com base no JWKS, no emissor, no público-alvo, nas declarações de identidade obrigatórias e na
expiração. A etapa da solução exige `Admin.Write` em vez de `mcp:read`.
Não há token fixo nem middleware personalizado para analisar cabeçalhos.

O SDK publica `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Chamadas não autenticadas recebem 401 com `WWW-Authenticate` e um ponteiro para os metadados
. Tokens válidos sem o escopo obrigatório recebem 403.
Solicitar um token para o recurso exato segue a RFC 8707.
Este exemplo consome um token existente; não demonstra o
login, o consentimento nem o PKCE interativos.

Execute os [testes compartilhados de Python](../../../../tests/python/README.md) a partir da raiz do
repositório. Eles usam um emissor JWKS local exclusivo para testes, com assinaturas RSA reais,
não um verificador que ignora a validação. A integração com um emissor externo exige
credenciais e um emissor confiável.

Padrão de referência: [autorização do SDK oficial](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verifique o que você aprendeu

Este exemplo emite tokens de acesso? Não. Ele valida tokens de um emissor
confiável.

## Solução de problemas

Se o cliente não conseguir se conectar, verifique se o servidor está em execução na porta 8000.
Em caso de erro 401 ou 403, confirme se o emissor, o público-alvo, a expiração e o `mcp:read`
escopo do token correspondem às configurações. Não compartilhe o token nem registros que o contenham.

## Resumo

O servidor valida um token fornecido por um emissor antes de atender à solicitação.

## Próximos passos

Continue com a [solução de autenticação](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->