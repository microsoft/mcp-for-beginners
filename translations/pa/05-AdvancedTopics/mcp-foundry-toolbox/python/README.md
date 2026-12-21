# Python ਨਮੂਨਾ: Foundry Toolbox ਵਾਲਾ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ

**ਵਿਕਲਪਿਕ – ਕਲਾਉਡ ਲੋੜੀਂਦਾ.** ਇਹ ਨਮੂਨਾ ਇਸ ਦਾ ਹਿੱਸਾ ਹੈ
[ਪਾਠ 5.18](../README.md), ਜੋ ਮੁਫ਼ਤ ਸ਼ੁਰੂਆਤੀ ਟ੍ਰੈਕ ਤੋਂ ਬਾਹਰ ਹੈ।

> [!WARNING]
> **Azure ਲੋੜੀਂਦਾ (ਭੁਗਤਾਨਯੋਗ ਸਰੋਤ).** ਤੁਹਾਨੂੰ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਇੱਕ
> Microsoft Foundry ਪ੍ਰੋਜੈਕਟ, ਇੱਕ ਟੂਲਬਾਕਸ ਅਤੇ ਤੈਨਾਤ ਕੀਤਾ ਮਾਡਲ ਚਾਹੀਦਾ ਹੈ। ਇਹ
> ਸਰੋਤ ਵਰਤੋਂ ਵਿੱਚ ਰਹਿਣ ਦੌਰਾਨ ਪੈਸੇ ਖ਼ਰਚ ਕਰ ਸਕਦੇ ਹਨ। ਪਾਲਣਾ ਕਰੋ
> [ਸਰੋਤ ਹਟਾਓ](#clean-up) ਜਦੋਂ ਤੁਸੀਂ ਮੁਕੰਮਲ ਕਰ ਲਓ।

<!-- Separate callouts. -->

> ਇਸ ਪਾਠ ਦਾ ਟੀਚਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਹੋਸਟ ਕੀਤੇ ਐਂਡਪੌਇੰਟ ਬਾਰੇ ਸਾਵਧਾਨੀ:** ਇਹ ਟੀਚਾ ਇਸ ਕੋਰਸ ਦੇ ਸਥਾਨਕ ਕੋਡ
ਅਤੇ ਟੂਲਿੰਗ 'ਤੇ ਲਾਗੂ ਹੁੰਦਾ ਹੈ, ਹੋਸਟ ਕੀਤੇ Foundry Toolbox ਐਂਡਪੌਇੰਟ 'ਤੇ ਨਹੀਂ। ਇਹ ਨਮੂਨਾ ਇਹ
ਤਸਦੀਕ ਨਹੀਂ ਕਰਦਾ ਕਿ ਉਹ ਐਂਡਪੌਇੰਟ MCP ਦਾ ਕਿਹੜਾ ਰੀਵਿਜ਼ਨ ਵਰਤਦਾ ਹੈ। ਇਸ ਸਾਵਧਾਨੀ ਬਾਰੇ ਪੜ੍ਹੋ
[ਪਾਠ 5.18](../README.md) ਕਿਸੇ ਵੀ `2026-07-28` ਵਿਹਾਰ 'ਤੇ ਭਰੋਸਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਅਤੇ
ਵਿੱਚ ਤਰੱਕੀ ਟ੍ਰੈਕ ਕਰੋ [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ਇੱਥੇ ਕੀ ਹੈ

| ਫ਼ਾਈਲ | ਮਕਸਦ |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | ਇਸ 'ਤੇ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ `http://localhost:8088`। ਇਸਨੂੰ ਆਪਣੇ ਟੂਲ ਉਸ ਟੂਲਬਾਕਸ ਤੋਂ ਮਿਲਦੇ ਹਨ ਜਿਸ ਵਿੱਚ `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | ਏਜੰਟ ਨੂੰ ਸਵਾਲ ਭੇਜਦਾ ਹੈ ਅਤੇ ਮਨਜ਼ੂਰੀ ਦੀ ਲੋੜ ਵਾਲੇ ਕਿਸੇ ਵੀ ਟੂਲ ਦੇ ਚੱਲਣ ਤੋਂ ਪਹਿਲਾਂ ਤੁਹਾਨੂੰ ਪੁੱਛਦਾ ਹੈ। |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | ਮਨਜ਼ੂਰੀ ਦੀ ਜਾਂਚ: ਸਿਰਫ਼ ਸਟੈਂਡਰਡ ਲਾਇਬ੍ਰੇਰੀ, ਇਸ ਲਈ ਜਾਂਚਣਾ ਆਸਾਨ ਹੈ। |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | ਮਨਜ਼ੂਰੀ ਦੀ ਜਾਂਚ ਲਈ ਔਫ਼ਲਾਈਨ ਟੈਸਟ। Azure ਦੀ ਲੋੜ ਨਹੀਂ। |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | ਤੁਹਾਡੀਆਂ ਸੈਟਿੰਗਾਂ ਲਈ ਟੈਮਪਲੇਟ। ਇਸਨੂੰ ਕਾਪੀ ਕਰੋ `.env`; ਇਸਨੂੰ ਕਦੇ ਵੀ ਕਮਿਟ ਨਾ ਕਰੋ `.env`. |

## ਪੂਰਵ-ਲੋੜਾਂ

- Python 3.13 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ।
- ਇੱਕ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਇੱਕ Foundry ਪ੍ਰੋਜੈਕਟ, ਤੈਨਾਤ ਕੀਤਾ ਚੈਟ ਮਾਡਲ ਅਤੇ ਇੱਕ
  ਟੂਲਬਾਕਸ। ਮਨਜ਼ੂਰੀ ਦੇ ਡੈਮੋ ਲਈ, ਟੂਲਬਾਕਸ ਦੇ ਇੱਕ ਟੂਲ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਚਿੰਨ੍ਹਿਤ ਕਰੋ
  `require_approval=always`। ਵੇਖੋ
  [ਟੂਲਬਾਕਸ ਐਂਡਪੌਇੰਟ ਪ੍ਰਾਪਤ ਕਰੋ](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- ਇਸ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ਨਾਲ ਸਾਈਨ ਇਨ ਕੀਤਾ ਹੋਇਆ `az login`, ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਤੱਕ ਪਹੁੰਚ ਵਾਲਾ।

## ਸੈੱਟਅੱਪ

ਇਹ ਕਮਾਂਡਾਂ ਇਸ `python` ਫੋਲਡਰ ਤੋਂ ਚਲਾਓ:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ਸੋਧੋ `.env` ਅਤੇ ਇਹ ਸੈੱਟ ਕਰੋ:

- `FOUNDRY_PROJECT_ENDPOINT`: ਤੁਹਾਡਾ ਪ੍ਰੋਜੈਕਟ ਐਂਡਪੌਇੰਟ,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: ਤੁਹਾਡੇ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਨਾਮ।
- `TOOLBOX_NAME`: ਤੁਹਾਡੇ ਟੂਲਬਾਕਸ ਦਾ ਨਾਮ। ਏਜੰਟ ਟੂਲਬਾਕਸ ਦਾ ਡਿਫ਼ਾਲਟ
  ਸੰਸਕਰਣ ਵਰਤਦਾ ਹੈ।
- ਵਿਕਲਪਿਕ `TOOLBOX_ENDPOINT`: ਇਸਨੂੰ ਸੰਸਕਰਣ ਵਾਲੇ ਐਂਡਪੌਇੰਟ 'ਤੇ ਸੈੱਟ ਕਰੋ
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) ਇੱਕ ਸੰਸਕਰਣ ਨੂੰ ਪੱਕਾ ਕਰਨ ਲਈ
  ਸੰਸਕਰਣ। ਇਸਨੂੰ ਇਸ ਤੋਂ ਤਰਜੀਹ ਮਿਲਦੀ ਹੈ `TOOLBOX_NAME`.

## ਔਫ਼ਲਾਈਨ ਟੈਸਟ ਚਲਾਓ

ਇਹ ਟੈਸਟ Azure ਤੋਂ ਬਿਨਾਂ ਮਨਜ਼ੂਰੀ ਦੇ ਨਿਯਮਾਂ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ:

```bash
python -m pytest -q
```

## ਏਜੰਟ ਅਤੇ ਕਾਲਰ ਚਲਾਓ

1. ਇੱਕ ਟਰਮੀਨਲ ਵਿੱਚ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਸ਼ੁਰੂ ਕਰੋ:

   ```bash
   python main.py
   ```

2. ਦੂਜੇ ਟਰਮੀਨਲ ਵਿੱਚ (ਉਹੀ ਵਰਚੁਅਲ ਇਨਵਾਇਰਨਮੈਂਟ ਸਰਗਰਮ ਰੱਖ ਕੇ), ਇੱਕ
   ਅਜਿਹਾ ਸਵਾਲ ਪੁੱਛੋ ਜਿਸ ਲਈ ਤੁਹਾਡੇ ਮਨਜ਼ੂਰੀ ਵਾਲੇ ਟੂਲ ਦੀ ਲੋੜ ਹੋਵੇ:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. ਜਦੋਂ ਏਜੰਟ ਮਨਜ਼ੂਰੀ ਦੀ ਲੋੜ ਵਾਲਾ ਟੂਲ ਵਰਤਣਾ ਚਾਹੁੰਦਾ ਹੈ, ਤਾਂ ਕਾਲਰ ਟੂਲ ਦਾ
   ਨਾਮ ਅਤੇ ਆਰਗੂਮੈਂਟ ਦਿਖਾਉਂਦਾ ਹੈ ਅਤੇ ਪੁੱਛਦਾ ਹੈ `Approve this MCP tool call? (y/N):`। ਟਾਈਪ ਕਰੋ `n`
   (ਜਾਂ Enter ਦਬਾਓ) ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਟੂਲ ਨਹੀਂ ਚੱਲਦਾ। ਕਾਲਰ ਨੂੰ
   ਦੁਬਾਰਾ ਚਲਾਓ ਅਤੇ ਟਾਈਪ ਕਰੋ `y` ਇਸਨੂੰ ਚੱਲਣ ਦੇਣ ਲਈ।

ਜੇ ਤੁਸੀਂ ਕਾਲਰ ਵਿੱਚ ਇਨਪੁੱਟ ਪਾਈਪ ਕਰਦੇ ਹੋ ਜਾਂ ਇਸਨੂੰ ਟਰਮੀਨਲ ਤੋਂ ਬਿਨਾਂ ਚਲਾਉਂਦੇ ਹੋ, ਤਾਂ ਇਹ ਹਰ
ਮਨਜ਼ੂਰੀ ਬੇਨਤੀ ਨੂੰ ਬਿਨਾਂ ਪੁੱਛੇ ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ। ਕਾਲਰ ਕਦੇ ਵੀ ਨਹੀਂ ਭੇਜਦਾ `"store": false`,
ਕਿਉਂਕਿ ਹੋਸਟ ਨੂੰ ਤੁਹਾਡੇ ਜਵਾਬ ਨੂੰ ਆਪਣੀ ਬੇਨਤੀ ਨਾਲ ਮਿਲਾਉਣ ਲਈ ਸੰਭਾਲੀ ਹੋਈ ਸਥਿਤੀ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। ਵੇਖੋ
[ਮਨਜ਼ੂਰੀ ਦੇਣਾ ਤੁਹਾਡੇ ਕੋਡ ਦਾ ਕੰਮ ਹੈ](../README.md#approval-is-your-codes-job).

## ਸਰੋਤ ਹਟਾਓ

1. ਏਜੰਟ ਨੂੰ Ctrl+C ਨਾਲ ਰੋਕੋ, ਮਿਟਾਓ `.env`, ਅਤੇ
   ਜੇ ਲੋੜ ਨਾ ਹੋਵੇ ਤਾਂ ਅਕਿਰਿਆਸ਼ੀਲ ਕਰਕੇ ਮਿਟਾਓ `.venv` ।
2. ਟੂਲਬਾਕਸ ਅਤੇ ਤੁਹਾਡੇ ਵੱਲੋਂ ਬਣਾਏ ਹੋਰ ਸਰੋਤ ਮਿਟਾਓ। ਪਾਲਣਾ ਕਰੋ
   [ਮੁਕੰਮਲ ਕਰਨ 'ਤੇ ਸਰੋਤ ਹਟਾਓ](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->