# ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಸುಧಾರಿತ MCP ಉದಾಹರಣೆಗಳು

ಈ ಮಾದರಿಗಳು ಗುರಿಯಾಗಿಸಿಕೊಂಡಿರುವುದು [MCP ನಿರ್ದಿಷ್ಟೀಕರಣ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python ಬಳಸಿ **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, ಮತ್ತು
`azure-ai-ml` **1.35.2**, ಇವುಗಳಲ್ಲಿನ ಸಂಪೂರ್ಣ ಆವೃತ್ತಿ ಪಿನ್‌ಗಳೊಂದಿಗೆ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). ಪರೀಕ್ಷೆಗಳು ಬಳಸುವುದು `pytest` **9.2.0**.
ಬಹು ಸುತ್ತಿನ ವಿನಂತಿಗಳು (MRTR) ಕ್ಲೈಂಟ್ ಪ್ರತಿಕ್ರಿಯೆಯೊಂದಿಗೆ ಕಾರ್ಯಾಚರಣೆಯನ್ನು ಮರುಪ್ರಯತ್ನಿಸುವ ಮೊದಲು ಸರ್ವರ್ ಇನ್‌ಪುಟ್ ಕೇಳಲು ಅವಕಾಶ ಮಾಡುತ್ತದೆ
ಪ್ರತಿಕ್ರಿಯೆಯೊಂದಿಗೆ ಕಾರ್ಯಾಚರಣೆಯನ್ನು ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ.

ಇದನ್ನು ಅನುಸರಿಸಿ [ಮಾಡ್ಯೂಲ್ ಸೆಟಪ್](../README.md#run-and-validate) ರಚಿಸಲು ಮತ್ತು ಸಕ್ರಿಯಗೊಳಿಸಲು
ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು. ಇದರಿಂದ `05-AdvancedTopics`ಚಲಾಯಿಸಿ:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| ಮೂಲ | ಪಾಠ | ಬಾಹ್ಯ ಸೇವೆ |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) ಮತ್ತು [ಕ್ಲೈಂಟ್](../../../../05-AdvancedTopics/samples/advanced_client.py) | ಸಂದರ್ಭ ಹ್ಯಾಂಡಲ್‌ಗಳು, ರೂಟಿಂಗ್, ಮಾಧ್ಯಮ, ಪ್ರಗತಿ, ಸಂಪನ್ಮೂಲಗಳು, ಪ್ರಾಂಪ್ಟ್‌ಗಳು, MRTR | ಯಾವುದೂ ಇಲ್ಲ; ಸಾರ್ವಜನಿಕ ಕೃತಕ ಪರೀಕ್ಷಾ ದತ್ತಾಂಶಗಳು |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | ಸ್ಥಿತಿರಹಿತ Streamable HTTP, Host/Origin ಪರಿಶೀಲನೆಗಳು | ಯಾವುದೂ ಇಲ್ಲ; ಅಂಕಗಣಿತ ಮಾತ್ರ, ಸ್ಥಳೀಯ ಮತ್ತು ದೃಢೀಕರಣವಿಲ್ಲದ |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | ಮಿತಿಗೊಳಿಸಿದ ಸ್ಟ್ರೀಮ್ ಅಡಾಪ್ಟರ್ ಮತ್ತು ಕ್ಲೀನ್‌ಅಪ್ | ಯಾವುದೂ ಇಲ್ಲ; ಪ್ರಕ್ರಿಯೆಯೊಳಗಿನ SDK ಸರತಿ ಸಾಲುಗಳು |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling ಗಾಗಿ ನೇರ ಪೂರೈಕೆದಾರ ಬದಲಿ | ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ Foundry ಮಾದರಿ ನಿಯೋಜನೆ |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | ಪರಿಶೀಲಿಸಲಾದ Azure ML ಕೆಲಸ ಮತ್ತು ನೋಂದಾಯಿತ-ಮಾದರಿ ಸಾಧನ | ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ ವರ್ಕ್‌ಸ್ಪೇಸ್, ಕೆಲಸ ಮತ್ತು ಮಾದರಿ |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | ಹಂಚಿಕೊಂಡ MCP ಸಾಕ್ಷ್ಯವನ್ನು ಬಳಸುವ ಇಬ್ಬರು ಎದುರಾಳಿ ಏಜೆಂಟ್‌ಗಳು ಮತ್ತು ತೀರ್ಪುಗಾರ | ಒಳಸೇರಿಸಿದ ಪೂರೈಕೆದಾರ ಕ್ಲೈಂಟ್ |
| [ಹುಡುಕಾಟ ಸರ್ವರ್](../../../../05-AdvancedTopics/web-search-mcp/server.py) | ನಾಲ್ಕು SerpAPI ಸಾಧನಗಳು | ನೇರ ಕಾರ್ಯಗತಗೊಳಿಸಲು SerpAPI ಕೀ |
| [Foundry ಸೇತುವೆ](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | ಆಧುನಿಕ MCP ಮೂಲಕ ಅನುಮೋದಿತ ಏಜೆಂಟ್ ಕಾರ್ಯ ಕರೆಗಳು | ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ Foundry ಪ್ರಾಜೆಕ್ಟ್ |

ಪರೀಕ್ಷೆಗಳು ಪಾವತಿಸಬೇಕಾದ/ಕ್ಲೌಡ್ ಪೂರೈಕೆದಾರರನ್ನು ಅವುಗಳ ಗಡಿಯಲ್ಲೇ ನಕಲಿಸುತ್ತವೆ; ಉತ್ಪಾದನಾ
ಪರ್ಯಾಯವಾಗಿ ಎಂದಿಗೂ ಅಲ್ಲ. ಸ್ಥಳೀಯ ಪರೀಕ್ಷೆಗಳು ನೇರ Azure/Foundry, SerpAPI ಅಥವಾ
ವಿತರಿತ ಬ್ರೋಕರ್‌ಗಳನ್ನು ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ; ಅವುಗಳಿಗೆ ಒದಗಿಸಲಾದ ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ರುಜುವಾತುಗಳು ಬೇಕಾಗುತ್ತವೆ. ಯಾವುದೇ
ಸ್ಥಳೀಯ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಉತ್ತೀರ್ಣವಾಗುವುದರಿಂದ ಕ್ಲೌಡ್ ಅನುಮತಿ ಅಥವಾ ಸಾಮರ್ಥ್ಯದ ಭರವಸೆ ಸಿಗುವುದಿಲ್ಲ.

ಸಂದರ್ಭ ಸರ್ವರ್‌ನ ಗುರುತು ಬಂಧನವು ಅದನ್ನು ಪ್ರಾರಂಭಿಸುವ OS ಬಳಕೆದಾರರಿಗೆ ಸಂಬಂಧಿಸಿದೆ; ಇದು ಸೂಕ್ತವಾಗಿರುವುದು
ಸ್ಥಳೀಯ stdio ಬಳಕೆಗೆ ಮಾತ್ರ. ಅದನ್ನು ಹಂಚಿಕೊಂಡ HTTP ಸೇವೆಯಾಗಿ ಬಹಿರಂಗಪಡಿಸಬೇಡಿ. ಇದನ್ನು ಬಳಸಿ
[OAuth ಉದಾಹರಣೆ](../mcp-oauth2-demo/README.md) ಮತ್ತು
[ಭದ್ರತಾ ಮಾರ್ಗದರ್ಶನ](../mcp-security/README.md) ರಕ್ಷಿತ ದೂರಸ್ಥ ಸಂಪನ್ಮೂಲಗಳಿಗಾಗಿ.

ಆಧಾರವಾಗಿರುವ SDK APIಗಳಿಗಾಗಿ, ನೋಡಿ
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry ಫಂಕ್ಷನ್ ಕರೆ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
ಮತ್ತು [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

ಹಿಂದಿರುಗಿ [ಮಾಡ್ಯೂಲ್ ಸೂಚ್ಯಂಕಕ್ಕೆ](../README.md) ಪಾಠ ಮತ್ತು ಅದರ ಅಭ್ಯಾಸವನ್ನು ಆಯ್ಕೆಮಾಡಲು.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->