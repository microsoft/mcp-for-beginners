# Proteja um endpoint MCP

Esta lição tem como alvo [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ligue um cliente MCP local a um servidor protegido por um token fornecido por um emissor.

## O que vai aprender

Configure a verificação de tokens e distinga a autenticação da emissão de tokens.

## Pré-requisitos

Utilize CPython **3.13.17**, **mcp==2.3.0**, e **PyJWT==2.15.1**.
Precisa de um emissor de confiança que possa emitir um token de acesso para este recurso local.
Para conhecer a terminologia JWT, RS256 e JWKS, consulte o [laboratório JWT](../../jwt-lab/python/README.md).

## Configuração e execução

A partir deste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

No macOS ou Linux, utilize `source .venv/bin/activate` e
`[ -e .env ] || cp .env.example .env`. O passo de cópia preserva um ficheiro
`.env` existente.
Defina `OAUTH_ISSUER` e `OAUTH_JWKS_URL` como o emissor de confiança e o respetivo conjunto de chaves públicas
URL, e defina
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Obtenha um token de acesso RS256 desse emissor com o público-alvo/igual ao recurso
a `MCP_RESOURCE` e o âmbito exato `mcp:read`. Coloque-o em `MCP_ACCESS_TOKEN`.
Utilize HTTPS para o emissor e o JWKS fora do desenvolvimento local.

```powershell
python server.py
```

Execute `python client.py` num segundo terminal, utilizando o mesmo ambiente.
O cliente deteta o servidor moderno e chama `get_time`, que devolve
um carimbo temporal UTC com fuso horário. Nunca submeta `.env` nem utilize uma chave de API de um fornecedor como token de acesso
MCP.

## O que vai aprender

O SDK oficial `TokenVerifier` e `AuthSettings` impõem a autenticação,
os âmbitos exatos e a associação ao recurso. Esta etapa utiliza o elemento partilhado
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), que verifica as
assinaturas em relação ao JWKS, ao emissor, ao público-alvo, às declarações de identidade obrigatórias e à
expiração. A etapa da solução requer `Admin.Write` em vez de `mcp:read`.
Não resta nenhum token fixo nem middleware personalizado para analisar cabeçalhos.

O SDK publica `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
As chamadas não autenticadas recebem 401 com `WWW-Authenticate` e um apontador para os metadados.
Os tokens válidos sem o âmbito obrigatório recebem 403.
Pedir um token para o recurso exato segue a RFC 8707.
Este exemplo utiliza um token existente; não demonstra o início de
sessão, o consentimento nem o PKCE.

Execute os [testes Python partilhados](../../../../tests/python/README.md) a partir da raiz do
repositório. Utilizam um emissor JWKS local, exclusivo para testes, com assinaturas RSA reais,
e não um verificador que contorne a validação. A integração com um emissor externo requer
credenciais e um emissor de confiança.

Padrão de origem: [autorização do SDK oficial](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verifique a sua compreensão

Este exemplo emite tokens de acesso? Não. Valida tokens de um emissor de confiança,
que os emite.

## Resolução de problemas

Se o cliente não conseguir estabelecer ligação, confirme que o servidor está a funcionar na porta 8000.
Para um erro 401 ou 403, confirme se o emissor, o público-alvo, a validade e o `mcp:read`
âmbito do token correspondem às definições. Não partilhe o token nem registos que o contenham.

## Resumo

O servidor valida um token fornecido por um emissor antes de processar o pedido.

## O que se segue

Continue com a [solução de autenticação](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->