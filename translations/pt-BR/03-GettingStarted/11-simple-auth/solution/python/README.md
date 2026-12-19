# Verificar tokens de acesso OAuth com escopo

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor MCP local que aceite tokens com escopo de um emissor confiável.

## O que você vai aprender

Verificar a assinatura e as declarações de um token e exigir um escopo específico.

## Pré-requisitos

Use CPython **3.13.17**, **mcp==2.3.0**, e **PyJWT==2.15.1**.
Você precisa de um emissor confiável que possa emitir um token de acesso para este recurso local.
Para entender a terminologia JWT, RS256 e JWKS, consulte o
[laboratório de JWT](../../code/jwt-lab/python/README.md).

## Configurar e executar

Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

No macOS ou Linux, use `source .venv/bin/activate` e
`[ -e .env ] || cp .env.example .env`. A etapa de cópia preserva um arquivo
`.env` arquivo.
Defina `OAUTH_ISSUER`, `OAUTH_JWKS_URL`e `MCP_RESOURCE` para seu servidor de autorização confiável e endpoint local. O recurso precisa ser
para este comando de inicialização.
`http://127.0.0.1:8000/mcp` Obtenha um token de acesso com esse recurso
com esse recurso/audiência e o escopo exato
`Admin.Write`; defina `MCP_ACCESS_TOKEN`. O verificador exige `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`e uma string delimitada por espaços `scope` string.
Mantenha a configuração do emissor consistente com a URL exata do emissor do token.
Use HTTPS para o emissor e o JWKS fora do ambiente de desenvolvimento local.

```powershell
python server.py
```

Em outro terminal com o mesmo ambiente, execute `python client.py`.
O resultado contém a hora atual com um deslocamento `+00:00` UTC.
Nunca faça commit de `.env`. `util.py` verifica tokens; ele não gera mais
tokens nem grava credenciais em `.env`.

## O que você vai aprender e verificar

O servidor valida assinaturas RS256 por meio da URL JWKS configurada,
emissor, audiência, expiração, declarações de identidade e correspondência exata do escopo.
SDK `AuthSettings(validate_token_resource=True)` adiciona a vinculação ao recurso.
O SDK fornece metadados de recurso protegido RFC 9728 e desafios 401;
a RFC 8707 vincula os tokens emitidos a este recurso.
O servidor não encaminha tokens de acesso para outro serviço.

A [etapa básica](../../code/basic/python/README.md) usa este mesmo verificador, mas
exige `mcp:read`; esta etapa demonstra uma política de autorização diferente.
O [laboratório de JWT](../../code/jwt-lab/python/README.md) explica as assinaturas, não a
emissão de OAuth. Nenhuma das etapas substitui um servidor de autorização real.

Execute os [testes Python compartilhados](../../../tests/python/README.md) na
raiz do repositório. Eles exercitam um listener HTTP real e um JWKS exclusivo para testes
emissor, cabeçalhos Bearer malformados, assinaturas inválidas, emissor/audiência/expiração
falhas, verificações de escopo exato, metadados, carimbos de data/hora UTC e verificações de Host/Origin
Esses testes offline não comprovam a integração com um emissor externo nem o login interativo
login/PKCE; esses recursos exigem um servidor de autorização configurado separadamente.

Padrão de referência: [autorização do SDK oficial](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Teste seus conhecimentos

Este servidor emite tokens? Não. Ele valida tokens de acesso de um servidor de autorização
configurado.

## Solução de problemas

Se o cliente não conseguir se conectar, verifique se o servidor está em execução na porta 8000.
Para um erro 401 ou 403, confirme o emissor, a audiência e a expiração do token, e se o
`Admin.Write` escopo corresponde às configurações. Não compartilhe o token nem registros que o contenham
ele.

## Resumo

O servidor valida tokens fornecidos pelo emissor e exige o escopo necessário.

## Próximos passos

Continue para [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->