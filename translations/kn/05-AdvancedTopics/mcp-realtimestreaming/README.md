# MCP ಮೂಲಕ ನೈಜ-ಸಮಯದ ಡೇಟಾವನ್ನು ಸಂಸ್ಕರಿಸಿ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿಕೊಳ್ಳುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಚಲಾಯಿಸಬಹುದಾದ ಉದಾಹರಣೆಗಳು Python **3.13.17** ಮತ್ತು `mcp` **2.3.0** ಅನ್ನು ಬಳಸುತ್ತವೆ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ಹಂತ 5 · ಮುಂದುವರಿದ · ಅಂದಾಜು 60–120 ನಿಮಿಷಗಳು**, ಸೆಟಪ್, ಡೌನ್‌ಲೋಡ್‌ಗಳು,
ಮತ್ತು ಕ್ಲೌಡ್ ಒದಗಿಸುವಿಕೆಯನ್ನು ಹೊರತುಪಡಿಸಿ. ಪೂರ್ಣಗೊಳಿಸಿ [Module 09](../../09-CaseStudy/README.md)
ಮತ್ತು ಸಿದ್ಧಪಡಿಸಿ [ಸ್ಥಳೀಯ ಪರೀಕ್ಷಾ ಪರಿಸರವನ್ನು](../README.md#run-and-validate).
ಬ್ರೋಕರ್ ಎನ್ನುವುದು ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ನಡುವೆ ಈವೆಂಟ್‌ಗಳನ್ನು ಸ್ವೀಕರಿಸಿ ವಿತರಿಸುವ ಸೇವೆಯಾಗಿದೆ.
Pulsar subscription ಗ್ರಾಹಕರು ಸಂದೇಶಗಳನ್ನು ಹೇಗೆ ಹಂಚಿಕೊಳ್ಳುತ್ತಾರೆ ಮತ್ತು ದೃಢೀಕರಿಸುತ್ತಾರೆ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ.
ಸರ್ವರ್-ಕಳುಹಿಸಿದ ಈವೆಂಟ್‌ಗಳು (SSE) ಸರ್ವರ್ HTTP ಮೂಲಕ ಈವೆಂಟ್‌ಗಳನ್ನು ಕಳುಹಿಸುವ ವಿಧಾನವಾಗಿದೆ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

- ಬ್ರೋಕರ್ ಡೇಟಾ ಸ್ಟ್ರೀಮಿಂಗ್ ಮತ್ತು MCP ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮಿಂಗ್ ನಡುವಿನ ವ್ಯತ್ಯಾಸವನ್ನು ಗುರುತಿಸಿ.
- ವಿನಂತಿಗೆ ನಿರ್ದಿಷ್ಟವಾದ ಪ್ರಗತಿಯೊಂದಿಗೆ ಸೀಮಿತ ಈವೆಂಟ್ ಬ್ಯಾಚ್ ಅನ್ನು ಸಂಸ್ಕರಿಸಿ.
- ಬ್ಯಾಕ್‌ಪ್ರೆಶರ್, ರದ್ದತಿ, ಕ್ರಮ, ಮತ್ತು ಮರುಚಲಾವಣೆ ನೀತಿಗಳನ್ನು ಅನ್ವಯಿಸಿ.
- ಟಾಸ್ಕ್ ಹ್ಯಾಂಡಲ್, ಸಬ್‌ಸ್ಕ್ರಿಪ್ಷನ್, ಮತ್ತು ವಿನಂತಿ ಪ್ರಗತಿಯ ನಡುವಿನಿಂದ ಆಯ್ಕೆಮಾಡಿ, ಹಾಗೆಯೇ
  ಪ್ರತಿಯೊಂದರ ವೈಫಲ್ಯದಿಂದ ಚೇತರಿಸಿಕೊಳ್ಳಿ.
- Kafka/Pulsar ಏಕೀಕರಣವನ್ನು ಪರಸ್ಪರ ಕಾರ್ಯನಿರ್ವಹಿಸಬಲ್ಲ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನ ಹಿಂದೆ ವಿನ್ಯಾಸಗೊಳಿಸಿ.

## ಉದಾಹರಣೆಯನ್ನು ಚಲಾಯಿಸಿ

ಇದರಿಂದ ಪ್ರಾರಂಭಿಸಿ `stream_observations` ನಲ್ಲಿ
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). ಇದು 1-10
ಕೃತಕ ಅವಲೋಕನಗಳನ್ನು ಸಂಸ್ಕರಿಸಿ, ಪ್ರತಿಯೊಂದರ ನಂತರ ಪ್ರಗತಿಯನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ ಮತ್ತು ಅಂತಿಮ
ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶವನ್ನು ನೀಡುತ್ತದೆ. ಕೃತಕ ಮೌಲ್ಯಗಳು ಸ್ಪಷ್ಟವಾದ ಪರೀಕ್ಷಾ ದತ್ತಾಂಶವಾಗಿವೆ; ಅವು
ಬ್ರೋಕರ್ ವಿಫಲವಾದಾಗ ಬಳಸುವ ಉತ್ಪಾದನಾ ಪರ್ಯಾಯವಲ್ಲ.

ಇದರಿಂದ `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

ಪರೀಕ್ಷೆಯು ಅಧಿಕೃತ SDK ಮೂಲಕ ಕರೆಮಾಡುತ್ತದೆ, ಅವಲೋಕನಗಳ ಕ್ರಮ ಮತ್ತು
ಮೂರು ಪ್ರಗತಿ ನವೀಕರಣಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ ಮತ್ತು ಅಂತಿಮವನ್ನು ದೃಢೀಕರಿಸುತ್ತದೆ `resultType: "complete"`.
ಕ್ಲೈಂಟ್ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ, ಮೂರು ಅವಲೋಕನಗಳನ್ನು ಒಳಗೊಂಡಿರುವ ಫಲಿತಾಂಶವನ್ನು ನೋಡಿ; ಅದರ
ಕ್ರಮಸಂಖ್ಯೆಯ ಮೌಲ್ಯಗಳು `0`, `1`, ಮತ್ತು `2`. Python ಆಮದು ವಿಫಲವಾದರೆ, ಸಕ್ರಿಯಗೊಳಿಸಿ
ಇದರಿಂದ ಪರಿಸರವನ್ನು [ಮಾಡ್ಯೂಲ್ ಸೆಟಪ್](../README.md#run-and-validate).
ಈ [ಕ್ಯೂ ಅಡಾಪ್ಟರ್](../../../../05-AdvancedTopics/samples/queue_transport.py) ಸೀಮಿತವಾದ
ಒಂದು-ಸಂದೇಶದ ಕ್ಯೂಗಳು ಮತ್ತು ನಿರ್ಣಾಯಕ ಸಾರಿಗೆ ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆಯನ್ನು ತೋರಿಸುತ್ತದೆ.

## ಮೂರು ವಿಭಿನ್ನ ಸ್ಟ್ರೀಮ್‌ಗಳು

| ಸ್ಟ್ರೀಮ್ | ಉದ್ದೇಶ | ಅವಧಿ |
| --- | --- | --- |
| ಬ್ರೋಕರ್ ಟಾಪಿಕ್ | ಶಾಶ್ವತ ಈವೆಂಟ್‌ಗಳು ಮತ್ತು ಚೆಕ್‌ಪಾಯಿಂಟ್‌ಗಳು | MCP‌ನಿಂದ ಸ್ವತಂತ್ರ |
| ಟೂಲ್ ಪ್ರತಿಕ್ರಿಯೆ/ಪ್ರಗತಿ | ಒಂದು ಕಾರ್ಯಾಚರಣೆಯ ಕೆಲಸವನ್ನು ವರದಿ ಮಾಡಿ | ಆ ವಿನಂತಿ |
| `subscriptions/listen` | ಆಯ್ಕೆಮಾಡಿದ ಬದಲಾವಣೆ ಅಧಿಸೂಚನೆಗಳು | ಒಂದು POST ಸ್ಟ್ರೀಮ್ |

ಯಾದೃಚ್ಛಿಕ ಟೆಲಿಮೆಟ್ರಿಯನ್ನು MCP ಸಂಪನ್ಮೂಲ-ಬದಲಾವಣೆ ಅಧಿಸೂಚನೆಗಳಂತೆ ಕಳುಹಿಸಬೇಡಿ; ಅಥವಾ
ಸಾಮಾನ್ಯ ಬ್ರೋಕರ್ ಸಬ್‌ಸ್ಕ್ರಿಪ್ಷನ್‌ನಂತೆ ಟೂಲ್ ವಿನಂತಿಯನ್ನು ಅನಿರ್ದಿಷ್ಟಾವಧಿಗೆ ತೆರೆದಿಡಬೇಡಿ. ಸೀಮಿತವಾದ
ಪ್ರಶ್ನೆಗಳು, ಸ್ನ್ಯಾಪ್‌ಶಾಟ್‌ಗಳು, ಅಥವಾ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸೂಕ್ತವಾದ ಸರ್ವರ್ ನೀಡುವ ಕರ್ಸರ್ ಹ್ಯಾಂಡಲ್‌ಗಳನ್ನು ಬಹಿರಂಗಪಡಿಸಿ.
ಹ್ಯಾಂಡಲ್‌ಗಳ ಅವಧಿ ಮುಗಿಯಬೇಕು, ಅವನ್ನು ಹಿಂಪಡೆಯಲು ಸಾಧ್ಯವಾಗಬೇಕು ಮತ್ತು ಪ್ರತಿ ಬಳಕೆಯಲ್ಲೂ ಅನುಮತಿ ಪರಿಶೀಲಿಸಬೇಕು.

MCP‌ನಲ್ಲಿ ಎಲ್ಲ ಸಂಪರ್ಕಗಳಿಗೂ ಅನ್ವಯಿಸುವ ಆರಂಭೀಕರಣ ಅಥವಾ ಪ್ರೋಟೋಕಾಲ್ ಸೆಷನ್ ಇಲ್ಲ. ಮುರಿದ
ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್ ತನ್ನೊಳಗಿನ ವಿನಂತಿಯನ್ನು ಕಳೆದುಕೊಳ್ಳುತ್ತದೆ; ಪ್ರಸ್ತುತ Streamable HTTP
SSE ಈವೆಂಟ್ IDಗಳ ಮೂಲಕ ಪುನರಾರಂಭಿಸುವುದಿಲ್ಲ ಅಥವಾ `Last-Event-ID`ಮಾಡುವುದಿಲ್ಲ. ಅಪ್ಲಿಕೇಶನ್ ಕರ್ಸರ್ ಉದ್ದೇಶಪೂರ್ವಕ ಮರುಚಲಾವಣೆಗೆ
ಬೆಂಬಲ ನೀಡಬಹುದು; ಆದರೆ ಅದು ಸಾರಿಗೆಯ ಪುನರಾರಂಭ ಸಾಮರ್ಥ್ಯವಲ್ಲ.

## ನಂತರ ಮತ್ತೆ ಕೇಳಿ, ಬದಲಾದಾಗ ತಿಳಿಸಿ, ಅಥವಾ ಅದರ ಪ್ರಗತಿಯನ್ನು ತಿಳಿಸಿ

ಕ್ಲೈಂಟ್ ಉತ್ತರಕ್ಕಾಗಿ ಸರಳವಾಗಿ ಕಾಯಲು ಸಾಧ್ಯವಾಗದಿದ್ದಾಗ, ಅದು ಮೂರು ಪ್ರಶ್ನೆಗಳಲ್ಲಿ ಒಂದನ್ನು
ಕೇಳುತ್ತಿದೆ. MCP 2026-07-28 ಪ್ರತಿಯೊಂದಕ್ಕೂ ವಿಭಿನ್ನ ಕಾರ್ಯವಿಧಾನದಿಂದ ಉತ್ತರಿಸುತ್ತದೆ; ಮತ್ತು ಅವುಗಳ
ವೈಫಲ್ಯವೂ ವಿಭಿನ್ನವಾಗಿರುತ್ತದೆ. “ಸ್ಟ್ರೀಮಿಂಗ್” ಎಂಬ ಪದದ ಆಧಾರದ ಮೇಲೆ ಅಲ್ಲ, ನೀವು ಕೇಳುವ
ಪ್ರಶ್ನೆಯ ಆಧಾರದ ಮೇಲೆ ಆಯ್ಕೆಮಾಡಿ:

| ವಿನ್ಯಾಸ | MCP ಕಾರ್ಯವಿಧಾನ | ಅದು ಬಳಸುವ ಸ್ಟ್ರೀಮ್ | ಅದನ್ನು ಆರಂಭಿಸುವವರು | ವೈಫಲ್ಯವಾದಾಗ ಏನಾಗುತ್ತದೆ | ಕ್ಲೈಂಟ್ ಮುಂದೇನು ಮಾಡುತ್ತದೆ | ಪ್ರಯೋಗ |
| --- | --- | --- | --- | --- | --- | --- |
| **ನಂತರ ಮತ್ತೆ ಕೇಳಿ** | Tasks ವಿಸ್ತರಣೆ, `io.modelcontextprotocol/tasks`. ಇದು ನೀವು ಆಯ್ಕೆಮಾಡಿ ಸಕ್ರಿಯಗೊಳಿಸುವ Beta ವಿಸ್ತರಣೆ; ಮೂಲ ಪ್ರೋಟೋಕಾಲ್‌ನ ಭಾಗವಲ್ಲ. ಒಂದು ಕರೆ ಟಾಸ್ಕ್ ಹ್ಯಾಂಡಲ್ ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ನಂತರ ನೀವು ಬಳಸುವುದು `tasks/get`, `tasks/update`, ಮತ್ತು `tasks/cancel`. | ಯಾವುದನ್ನೂ ತೆರೆದಿಡುವುದಿಲ್ಲ. ಪ್ರತಿಯೊಂದು ಪೋಲ್ ತನ್ನದೇ ಪ್ರತಿಕ್ರಿಯೆಯಿರುವ ಚಿಕ್ಕ ವಿನಂತಿಯಾಗಿದೆ. | ಕ್ಲೈಂಟ್ ವಿಸ್ತರಣೆಯನ್ನು ಘೋಷಿಸುತ್ತದೆ. ಪ್ರತಿ ವಿನಂತಿಗೂ ಹ್ಯಾಂಡಲ್ ಹಿಂತಿರುಗಿಸಬೇಕೇ ಎಂದು ಸರ್ವರ್ ನಿರ್ಧರಿಸುತ್ತದೆ. | ಇನ್ನೊಬ್ಬ ಕರೆದಾರನ `tasks/get` ಗೆ `-32602`ಸಿಗುತ್ತದೆ. ಒಂದು `tasks/cancel` ಟಾಸ್ಕ್ ಇನ್ನೂ `working`. | ಸ್ಥಿತಿಯನ್ನು ತಲುಪುವವರೆಗೆ ಟಾಸ್ಕ್ IDಯನ್ನು ಶಾಶ್ವತ ಸಂಗ್ರಹಣೆಯಲ್ಲಿ ಇಟ್ಟು, ಈ ಮಧ್ಯಂತರದಲ್ಲಿ ಪೋಲ್ ಮಾಡಿ `pollIntervalMs` ಅಂತಿಮ ಸ್ಥಿತಿಯನ್ನು ತಲುಪುವವರೆಗೆ. | [Tasks ಪ್ರಯೋಗ](../mcp-tasks/README.md#run-the-lab) |
| **ಕ್ಯಾಟಲಾಗ್ ಬದಲಾದಾಗ ತಿಳಿಸಿ** | ಮೂಲಭೂತ `subscriptions/listen`, ಉದಾಹರಣೆಗೆ `toolsListChanged` ಅಥವಾ `resourceSubscriptions`ಹಾಗೂ ದೃಢೀಕರಣ ಮತ್ತು ಸಬ್‌ಸ್ಕ್ರಿಪ್ಷನ್ ID ಟ್ಯಾಗ್ ಮಾಡಿರುವ ಅಧಿಸೂಚನೆಗಳೊಂದಿಗೆ. | ಕೇಳುವ ವಿನಂತಿಯದ್ದೇ ದೀರ್ಘಕಾಲ ತೆರೆದಿರುವ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್. | ಕ್ಲೈಂಟ್, ತನಗೆ ಬೇಕಾದ ಅಧಿಸೂಚನೆ ಪ್ರಕಾರಗಳನ್ನು ಹೆಸರಿಸುವ ಮೂಲಕ. | ಸ್ಟ್ರೀಮ್ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ; ಆದರೆ `subscriptions/listen` ಫಲಿತಾಂಶವಿಲ್ಲ. ಅದು ಸ್ಥಗಿತವಾಗಿದ್ದಾಗ ಸಂಭವಿಸಿದ ಬದಲಾವಣೆ ಮರುಹಂಚಿಕೆಯಾಗುವುದಿಲ್ಲ. | ಹೊಸ ವಿನಂತಿ IDಯೊಂದಿಗೆ ಮತ್ತೆ ಕೇಳಿ, ಹೊಸ ದೃಢೀಕರಣಕ್ಕಾಗಿ ಕಾಯಿರಿ, ನಂತರ ಅವಲಂಬಿಸಿರುವುದನ್ನು ಮತ್ತೆ ಓದಿ. | [Subscriptions ಪ್ರಯೋಗ](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **ಈ ವಿನಂತಿಯ ಪ್ರಗತಿಯನ್ನು ತಿಳಿಸಿ** | ಮೂಲಭೂತ `notifications/progress`, ವಿನಂತಿ ಕಳುಹಿಸಿದ `progressToken` ನೊಂದಿಗೆ ಹೊಂದಿಸಲ್ಪಟ್ಟಿದ್ದು, ಅದು `_meta`. | ಆ ಒಂದೇ ವಿನಂತಿಯ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್. | ಕ್ಲೈಂಟ್, ಒಂದು `progressToken`ಕಳುಹಿಸುವ ಮೂಲಕ. ವರದಿ ಮಾಡಬೇಕೇ ಎಂದು ಸರ್ವರ್ ಆಯ್ಕೆಮಾಡುತ್ತದೆ. | ಪ್ರಗತಿ 2ರಲ್ಲಿ 2 ತಲುಪಿದ ನಂತರ ಉತ್ತರ ಕಳೆದುಹೋಗುತ್ತದೆ. ಸ್ಟ್ರೀಮ್ ಅನ್ನು ಪುನರಾರಂಭಿಸುವುದಾಗಲಿ ಉತ್ತರವನ್ನು ಮರುತಲುಪಿಸುವುದಾಗಲಿ ಯಾವುದೂ ಇಲ್ಲ. | ಫಲಿತಾಂಶ ತಿಳಿಯಲು ಮತ್ತೆ ಓದಿ, ಅಥವಾ ಹೊಸ ವಿನಂತಿ IDಯೊಂದಿಗೆ ಹೊಸ ವಿನಂತಿ ಕಳುಹಿಸಿ. ಬರೆಯುವಾಗ ಕಾರ್ಯಾಚರಣೆ ಕೀಲಿಯನ್ನು ಕಳುಹಿಸಿ. | [Subscriptions ಪ್ರಯೋಗ, ಕರೆ ಸ್ಟ್ರೀಮ್](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

ಇವೆರಡನ್ನೂ ಒಟ್ಟಿಗೆ ಬಳಸಬಹುದು. Subscriptions ಪ್ರಯೋಗವು ಕೇಳುವ ಸ್ಟ್ರೀಮ್ ಅನ್ನು ತೆರೆದಿಟ್ಟುಕೊಂಡು
ಪ್ರಗತಿ ವರದಿ ಮಾಡುವ ಟೂಲ್‌ಗೆ ಕರೆಮಾಡುತ್ತದೆ; ಕ್ಲೈಂಟ್ ಈ ಎರಡರ ವ್ಯತ್ಯಾಸವನ್ನು ಗುರುತಿಸುವುದು
ಇವುಗಳ ಮೂಲಕ `subscriptionId` ಮತ್ತು `progressToken`.

### ಟ್ರೇಸ್‌ಗಳನ್ನು ಸೆರೆಹಿಡಿದು ಪರಿಶೀಲಿಸಿ

ಕೆಳಗಿನ ಪ್ರತಿಯೊಂದು ವೈಫಲ್ಯ ಟ್ರೇಸ್ ಪ್ರಯೋಗಗಳ ಸ್ವಂತ ಸರ್ವರ್ ಕೋಡ್‌ನ ನೈಜ ಚಲಾವಣೆಯಿಂದ ಬಂದಿದೆ;
ಕೈಯಾರೆ ಬರೆದ ಉದಾಹರಣೆಯಲ್ಲ. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) ಪ್ರತಿ ಸನ್ನಿವೇಶವನ್ನು ಪ್ರತ್ಯೇಕ Python ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ ಚಲಾಯಿಸುತ್ತದೆ, ಪ್ರತಿಯೊಂದು ಸಂದೇಶವನ್ನೂ ದಾಖಲಿಸುತ್ತದೆ ಮತ್ತು
ಒಂದು ವೈಫಲ್ಯವನ್ನು ಉಂಟುಮಾಡುತ್ತದೆ.
ಇದರಿಂದ `05-AdvancedTopics/mcp-realtimestreaming/traces`ಚಲಾಯಿಸಿ:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` ಎರಡೂ ಪ್ರಯೋಗಗಳನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ, ಹೊಸ ಸೆರೆಹಿಡಿತವನ್ನು ಉಳಿಸಿದ
ಪರೀಕ್ಷಾ ದತ್ತಾಂಶಗಳೊಂದಿಗೆ ಹೋಲಿಸುತ್ತದೆ. ಇದು ಮುದ್ರಿಸುವುದು `Checked 3 fixtures: a fresh capture of each lab matches.`
ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು `--check` ಇಲ್ಲದೆ ಚಲಾಯಿಸಿ; ಪ್ರಯೋಗ ಬದಲಾದ ನಂತರ ಪರೀಕ್ಷಾ ದತ್ತಾಂಶಗಳನ್ನು ಮರುಬರೆಯಲು.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) ಉಳಿಸಿದ ಪರೀಕ್ಷಾ ದತ್ತಾಂಶಗಳನ್ನು ಮಾತ್ರ ಓದುತ್ತದೆ, ಆದ್ದರಿಂದ ಇದಕ್ಕೆ
ನೆಟ್‌ವರ್ಕ್ ಅಗತ್ಯವಿಲ್ಲ. ಇದು ಕೊನೆಯಲ್ಲಿ ತೋರಿಸುವುದು `Ran 19 tests` ಮತ್ತು `OK`, ಮತ್ತು ಪ್ರತಿಯೊಂದು ಪರೀಕ್ಷೆಯೂ
ಪರಿಶೀಲಿಸುವ ಹೇಳಿಕೆಯ ಹೆಸರಿನಿಂದ ಗುರುತಿಸಲಾಗಿದೆ; ಉದಾಹರಣೆಗೆ
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

ಪ್ರತಿ ಉದ್ಧರಣವನ್ನು ಪ್ರತಿ ಸಂದೇಶಕ್ಕೆ ಒಂದು ಸಾಲಿನಂತೆ ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸಲಾಗಿದೆ:

- `->` ಕ್ಲೈಂಟ್‌ನಿಂದ ಸರ್ವರ್‌ಗೆ, `<-` ಸರ್ವರ್‌ನಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ, ಮತ್ತು `XX` ಪರೀಕ್ಷಾ ರಿಲೇ ಕೈಬಿಟ್ಟ ಸರ್ವರ್
  ಸಂದೇಶ.
- `#` ಸಾಲುಗಳು ಕ್ಲೈಂಟ್ ಅಪ್ಲಿಕೇಶನ್ ಕಂಡದ್ದನ್ನು ಅಥವಾ ಪ್ರಯೋಗ ಮಾಡಿದ ಹಂತವನ್ನು ತೋರಿಸುತ್ತವೆ.
- ಉದ್ಧರಣಗಳಲ್ಲಿ ಇವುಗಳನ್ನು ಬಿಡಲಾಗಿದೆ `jsonrpc`, ಪ್ರತಿ ವಿನಂತಿಗೆ ಇರುವ `_meta` (ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ,
  ಕ್ಲೈಂಟ್ ಮಾಹಿತಿ ಮತ್ತು ಸಾಮರ್ಥ್ಯಗಳು), ಕ್ಯಾಶ್ ಸುಳಿವುಗಳು, TTLಗಳು, ಟಾಸ್ಕ್ ಸಮಯಮುದ್ರೆಗಳು,
  `isError: false`, ವಿಷಯ `type`, ಮತ್ತು ಸಂಪನ್ಮೂಲದ `uri` ಮತ್ತು `mimeType` ಒಳಗಿನ
  ಓದು ಫಲಿತಾಂಶಗಳು. ಇವುಗಳನ್ನು ಸಹ ಬಿಡಲಾಗಿದೆ `server/discover` ಮತ್ತು `tools/list`
  ವಿನಿಮಯಗಳು. ಇವುಗಳನ್ನು ಉಳಿಸಲಾಗಿದೆ `progressToken` ಮತ್ತು ಸಬ್‌ಸ್ಕ್ರಿಪ್ಷನ್ ID. ಪರೀಕ್ಷಾ ದತ್ತಾಂಶಗಳಲ್ಲಿ
  ಪ್ರತಿಯೊಂದು ಸಂದೇಶವೂ ಇದೆ; ಮತ್ತು `test_readme_excerpts_come_from_the_fixtures`
  ಪ್ರತಿ ಉದ್ಧರಣ ಸಾಲನ್ನೂ ಅವುಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ ಪರಿಶೀಲಿಸುತ್ತದೆ.

### ವೈಫಲ್ಯ ಟ್ರೇಸ್: ನಂತರ ಮತ್ತೆ ಕೇಳಿ

ಮೂಲ: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
ಇದರಿಂದ ಸೆರೆಹಿಡಿಯಲಾಗಿದೆ [Python Tasks ಪ್ರಯೋಗ](../mcp-tasks/solution/python/README.md)
ಮೆಮೊರಿಯಲ್ಲಿನ Streamable HTTP ಮೂಲಕ. ಪ್ರತಿಯೊಂದು `->` ಮತ್ತು `<-` ಜೋಡಿಯೂ ಒಂದು POST ಮತ್ತು ಅದರ
HTTP ಪ್ರತಿಕ್ರಿಯೆಯಾಗಿದೆ. Alice ಮತ್ತು Bob ತಮ್ಮದೇ ಬೇರರ್ ಟೋಕನ್‌ಗಳಿರುವ ಪ್ರತ್ಯೇಕ ಕ್ಲೈಂಟ್‌ಗಳು; ಆದ್ದರಿಂದ ಪ್ರತಿಯೊಂದೂ ವಿನಂತಿ ID 1ರಿಂದ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ,
ಯಾದೃಚ್ಛಿಕ ಟಾಸ್ಕ್ IDಯನ್ನು ಬದಲಿಸುತ್ತದೆ; ಮತ್ತು ಪರೀಕ್ಷಾ ದತ್ತಾಂಶದಲ್ಲಿ ಎಂದಿಗೂ ದಾಖಲಾಗುವುದಿಲ್ಲ `server/discover`. `<taskId>`
ಹೆಡರ್. `Authorization`
ಹೆಡರ್.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**ಇದು ತೋರಿಸುವುದು:** ಟಾಸ್ಕ್ ಹ್ಯಾಂಡಲ್ ಒಂದು ದೃಢೀಕರಣ ರುಜುವಾತಲ್ಲ; ರದ್ದತಿ
ದೃಢೀಕರಣವು ಕೆಲಸ ಮುಗಿದಿದೆ ಎಂದರ್ಥವಲ್ಲ. Bobಗೆ ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ; Aliceಯ ಟಾಸ್ಕ್
ಇಲ್ಲಿಯವರೆಗೆ `working` ನಂತರದ ಪೋಲ್‌ನಲ್ಲಿ ಕಾಣಿಸುವವರೆಗೆ `cancelled`.

ಒಂದು `tasks/get` ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ, `resultType: "complete"` ಪ್ರತಿಕ್ರಿಯೆಯನ್ನೇ ವಿವರಿಸುತ್ತದೆ;
ಮತ್ತು `status` ಟಾಸ್ಕ್ ಅನ್ನು ವಿವರಿಸುತ್ತದೆ. ಈ ನಿಯಮಗಳು ಇಲ್ಲಿಂದ ಬಂದಿವೆ
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [ಟಾಸ್ಕ್ ರದ್ದತಿ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “ಯಶಸ್ವಿಯಾದಾಗ ಸರ್ವರ್ **MUST** ಖಾಲಿ ಫಲಿತಾಂಶದೊಂದಿಗೆ ವಿನಂತಿಯನ್ನು ದೃಢೀಕರಿಸಬೇಕು.” ಟಾಸ್ಕ್‌ನ ಗಮನಿಸಬಹುದಾದ ಸ್ಥಿತಿ
  ಯಾವುದೋ "**ಆಗಿರಬಹುದು** ಅಥವಾ `working` (ಇನ್ನಾವುದೇ
  ಅಂತಿಮವಲ್ಲದ ಸ್ಥಿತಿಯಲ್ಲಿಯೂ ಇರಬಹುದು) ದೃಢೀಕರಣದ ನಂತರ.” “ರದ್ದತಿ
  **ಸಹಕಾರಾತ್ಮಕವಾಗಿದೆ**: ವಿನಂತಿಯು ಉದ್ದೇಶವನ್ನು ಸೂಚಿಸುತ್ತದೆ; ಅದನ್ನು ಗೌರವಿಸಬೇಕೇ
  ಮತ್ತು ಯಾವಾಗ ಗೌರವಿಸಬೇಕು ಎಂಬುದನ್ನು ಸರ್ವರ್ ನಿರ್ಧರಿಸುತ್ತದೆ.”
- [ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “ಸರ್ವರ್‌ಗಳು **MUST** ಪ್ರತಿ ಟಾಸ್ಕ್-ಸಂಬಂಧಿತ ವಿನಂತಿಯಲ್ಲೂ ದೃಢೀಕರಣ ಮತ್ತು ಅನುಮತಿ ಪರಿಶೀಲನೆಗಳನ್ನು
  ನಡೆಸಬೇಕು; ಇದರಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ ಟಾಸ್ಕ್ ಪ್ರವೇಶಿಸಲು ಅನುಮತಿ ಇದೆಯೇ ಎಂಬುದು ಖಚಿತವಾಗುತ್ತದೆ
  .”
- [ಟಾಸ್ಕ್ ಪೋಲಿಂಗ್](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “ಕ್ಲೈಂಟ್‌ಗಳು **SHOULD** ಪತನ ಅಥವಾ ಮರುಪ್ರಾರಂಭದ ನಂತರ ಪೋಲಿಂಗ್
  ಮುಂದುವರಿಯಲು, ಟಾಸ್ಕ್ IDಗಳನ್ನು ಶಾಶ್ವತ ಸಂಗ್ರಹಣೆಯಲ್ಲಿ ಉಳಿಸಬೇಕು.”

“ಅಮಾನ್ಯ ಅಥವಾ ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲದ `taskId`” ಸ್ಥಿತಿಗಾಗಿ, ಸ್ಪೆಕ್‌ನ
[ಪ್ರೋಟೋಕಾಲ್ ದೋಷಗಳು](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
“ಸರ್ವರ್‌ಗಳು **MUST** ಈ ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸಬೇಕು ಎಂದು ಹೇಳುತ್ತವೆ `tasks/get`”, ಅಂದರೆ `-32602`.
ಇನ್ನೊಬ್ಬ ಕರೆದಾರನ ಟಾಸ್ಕ್‌ಗಾಗಿ ದೋಷವನ್ನು ಸ್ಪೆಕ್ ನಿರ್ದಿಷ್ಟಪಡಿಸುವುದಿಲ್ಲ. ಅದೇ
`-32602` ಅನ್ನು ಹಿಂತಿರುಗಿಸುವುದು ಪ್ರಯೋಗದ
[ಕಾರ್ಯವಿಧಾನವಾಗಿದೆ](../mcp-tasks/README.md#practice-in-this-lab), ಇದರಿಂದ ಕರೆದಾರನಿಗೆ ಬೇರೆಯವರ ಟಾಸ್ಕ್ ಅಸ್ತಿತ್ವದಲ್ಲಿದೆಯೇ ಎಂದು
ತಿಳಿಯಲಾಗುವುದಿಲ್ಲ. ಕ್ಲೈಂಟ್ ಕರೆಮಾಡಿದ ನಂತರ ಪೋಲಿಂಗ್ ನಿಲ್ಲಿಸಲು ಸಹ ಸ್ಪೆಕ್ ಅವಕಾಶ ನೀಡುತ್ತದೆ
. ಫಲಿತಾಂಶ ನಿಮಗೆ ಮುಖ್ಯವಾಗಿದ್ದರೆ, `tasks/cancel`ಪೋಲಿಂಗ್ ಮುಂದುವರಿಸಿ: ಕೆಲಸ ಇನ್ನೂ ಹೀಗೆ ಪೂರ್ಣಗೊಳ್ಳಬಹುದು
ಅಂತಿಮ ಸ್ಥಿತಿಯಾಗಿ `completed`.

### ವೈಫಲ್ಯ ಟ್ರೇಸ್: ಕ್ಯಾಟಲಾಗ್ ಬದಲಾದಾಗ ತಿಳಿಸಿ

ಮೂಲ:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
ಇದರಿಂದ ಸೆರೆಹಿಡಿಯಲಾಗಿದೆ [Subscriptions ಪ್ರಯೋಗ](../../03-GettingStarted/19-subscriptions/README.md)
ಅಧಿಕೃತ SDKಯ ಮೆಮೊರಿಯಲ್ಲಿನ ಸ್ಟ್ರೀಮ್‌ಗಳ ಮೂಲಕ; ಇವು stdioಯಂತೆಯೇ ಸಂದೇಶಗಳನ್ನು ಸಾಗಿಸುತ್ತವೆ
. `A`, `writer`, ಮತ್ತು `B` ಒಂದೇ ಸರ್ವರ್‌ಗೆ ಹಾಗೂ
ಒಂದೇ ಬೋರ್ಡ್‌ಗೆ ಸಂಪರ್ಕಿಸುವ ಮೂರು ಕ್ಲೈಂಟ್ ಸಂಪರ್ಕಗಳಾಗಿವೆ. ವಿನಂತಿ IDಗಳು SDKಯದ್ದೇ ಆಗಿದ್ದು, ಯಾವುದನ್ನೂ ಮರೆಮಾಡಿಲ್ಲ.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**ಇದು ತೋರಿಸುವುದು:** ಹೊಸ ಕೇಳುವ ಸ್ಟ್ರೀಮ್‌ಗೆ ಹೊಸ ID ಮತ್ತು ಹೊಸ
ದೃಢೀಕರಣ ಸಿಗುತ್ತದೆ; ಆದರೆ ಅದು ತಪ್ಪಿಸಿಕೊಂಡ ಬದಲಾವಣೆ ಸಿಗುವುದಿಲ್ಲ. ಕ್ಲೈಂಟ್‌ಗೆ
`Missed during disconnect` ಬೋರ್ಡ್ ಅನ್ನು ಮತ್ತೆ ಓದಿದಾಗ ಮಾತ್ರ ತಿಳಿಯುತ್ತದೆ; ಅದು
ಪರಿಷ್ಕರಣೆ 0ರಿಂದ ಪರಿಷ್ಕರಣೆ 1ಕ್ಕೆ ಬದಲಾಗಿದೆ.

ಈ ನಿಯಮಗಳು ಇಲ್ಲಿಂದ ಬಂದಿವೆ
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
ಪುಟ:

- [ದೃಢೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  “ಸರ್ವರ್ **MUST** ಕಳುಹಿಸಬೇಕು `notifications/subscriptions/acknowledged` ಇದನ್ನು
  ಸಬ್‌ಸ್ಕ್ರಿಪ್ಷನ್‌ನ ID ಹೊಂದಿರುವ ಮೊದಲ ಸಂದೇಶವಾಗಿ `_meta` ಒಳಗೆ
  `io.modelcontextprotocol/subscriptionId`".
- [ಸುಗಮವಾಗಿ ಮುಚ್ಚುವಿಕೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  ಪೂರ್ಣಗೊಳಿಸುವ ಫಲಿತಾಂಶವಿಲ್ಲದೆ ಸಾರಿಗೆ ಮುಚ್ಚಿದರೆ, ಅದು “ಅನಿರೀಕ್ಷಿತ ಸಂಪರ್ಕ ಕಡಿತವನ್ನು ಸೂಚಿಸುತ್ತದೆ; ಇದನ್ನು ಕ್ಲೈಂಟ್
  ಪ್ರಚೋದಕವಾಗಿ **MAY** ಮತ್ತೆ ಸಂಪರ್ಕಿಸಲು
  ಪರಿಗಣಿಸಬಹುದು.” stdioಯಲ್ಲಿ, “ಕ್ಲೈಂಟ್ **MUST** ಮತ್ತೆ ಕಳುಹಿಸಬೇಕು `subscriptions/listen` ಅನ್ನು
  ತನ್ನ ಸಬ್‌ಸ್ಕ್ರಿಪ್ಷನ್‌ಗಳನ್ನು ಮರುಸ್ಥಾಪಿಸಲು — ಸರ್ವರ್ ಮರುಸಂಪರ್ಕಗಳ ನಡುವೆ ಯಾವುದೇ ಸಬ್‌ಸ್ಕ್ರಿಪ್ಷನ್ ಸ್ಥಿತಿಯನ್ನು
  ಹಿಡಿದಿಡುವುದಿಲ್ಲ.”

ಹೊಸ ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿ ತಪ್ಪಿಸಿಕೊಂಡ ಬದಲಾವಣೆ ಮರುತಲುಪುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ
ಹೊಸ ದೃಢೀಕರಣದ ನಂತರ ಮತ್ತೆ ಓದುವುದರಿಂದ ಕ್ಲೈಂಟ್ ನವೀಕರಿಸಿಕೊಳ್ಳುತ್ತದೆ. ಪ್ರಯೋಗವು ಒಂದು
ಸಂಪನ್ಮೂಲದ ನವೀಕರಣಗಳಿಗೆ ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಆಗುತ್ತದೆ. ಈ `toolsListChanged`, `promptsListChanged`ಮತ್ತು
`resourcesListChanged` ಫಿಲ್ಟರ್‌ಗಳೂ ಅದೇ ಕೇಳುವ ಸ್ಟ್ರೀಮ್, ದೃಢೀಕರಣ ಮತ್ತು
ಚೇತರಿಕೆ ವಿಧಾನವನ್ನು ಬಳಸುತ್ತವೆ; ಆದರೆ ಈ ಟ್ರೇಸ್ ಅವುಗಳನ್ನು ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ.

### ವೈಫಲ್ಯ ಟ್ರೇಸ್: ಈ ವಿನಂತಿಯ ಪ್ರಗತಿಯನ್ನು ತಿಳಿಸಿ

ಮೂಲ: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
ಇದರಿಂದ ಸೆರೆಹಿಡಿಯಲಾಗಿದೆ; ಇದು Subscriptions ಪ್ರಯೋಗದ `import_tasks` ಮತ್ತು `add_task` ಟೂಲ್‌ಗಳನ್ನು
ಅದೇ ಮೆಮೊರಿಯಲ್ಲಿನ ಸ್ಟ್ರೀಮ್‌ಗಳ ಮೂಲಕ ಬಳಸುತ್ತದೆ. ಸಂಪರ್ಕ `C` ಈಗಾಗಲೇ ಕೇಳುವ ಸ್ಟ್ರೀಮ್ ಅನ್ನು
`listen-1` ತೆರೆದಿಟ್ಟಿದೆ. ರಿಲೇ ಎರಡು ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಕೈಬಿಡುತ್ತದೆ: `import_tasks` ನಂತರದ ಫಲಿತಾಂಶ
ಎರಡೂ ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳು ಬಂದ ಬಳಿಕ, ಮತ್ತು ಕೀ ಹೊಂದಿರುವ `add_task`ಗೆ ಬಂದ ಪ್ರತಿಕ್ರಿಯೆ. SDKಯ
ಒಂದು-ಸೆಕೆಂಡ್ ಕಾಲಮಿತಿ ನಂತರ ವರದಿ ಮಾಡುತ್ತದೆ `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**ಇದು ತೋರಿಸುವುದು:** ಪ್ರಗತಿ 2ರಲ್ಲಿ 2 ತಲುಪಿದೆ; ಆದರೆ ಉತ್ತರ ಬಂದಿಲ್ಲ, ಆದ್ದರಿಂದ
ಪ್ರಗತಿಯು ಕೆಲಸ ನಡೆಯುತ್ತಿದೆ ಎಂದು ಕ್ಲೈಂಟ್‌ಗೆ ತಿಳಿಸಿತು; ಅದು ಹೇಗೆ ಮುಗಿಯಿತು ಎಂಬುದನ್ನು ಅಲ್ಲ. ಕ್ಲೈಂಟ್
ಓದುವ ಮೂಲಕ ಆಮದು ಪ್ರಕ್ರಿಯೆಯ ಫಲಿತಾಂಶವನ್ನು ತಿಳಿದುಕೊಳ್ಳುತ್ತದೆ ಮತ್ತು ಅದೇ ಕಾರ್ಯಾಚರಣೆ ಕೀಲಿಯೊಂದಿಗೆ ಹೊಸ ವಿನಂತಿಯಾಗಿ ಬರಹವನ್ನು ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ
(ID 3 ಅಲ್ಲ, ID 4) ಅದನ್ನು ಸರ್ವರ್ ಅನ್ವಯಿಸದಂತೆ ಮಾಡುತ್ತದೆ
ಎರಡು ಬಾರಿ.

ಈ ನಿಯಮಗಳು ನಿರ್ದಿಷ್ಟೀಕರಣದಿಂದ ಬಂದಿವೆ:

- [ಬದಲಾವಣೆಗಳ ದಾಖಲೆ, ಪ್ರಮುಖ ಬದಲಾವಣೆ 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "ವಿನಂತಿಯ ವ್ಯಾಪ್ತಿಯಲ್ಲಿರುವ ಅಧಿಸೂಚನೆಗಳು, ಉದಾಹರಣೆಗೆ `notifications/progress` ಮತ್ತು
  `notifications/message` ಇವು ಸಂಬಂಧಿಸಿದ
  ವಿನಂತಿಯ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್‌ನಲ್ಲೇ ಹರಿಯುತ್ತವೆ; `subscriptions/listen` ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿ ಅಲ್ಲ".
- [ಬದಲಾವಣೆಗಳ ದಾಖಲೆ, ಪ್ರಮುಖ ಬದಲಾವಣೆ 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್ ಮುರಿದರೆ, ಪ್ರಗತಿಯಲ್ಲಿರುವ ವಿನಂತಿ ಕಳೆದುಹೋಗುತ್ತದೆ; ಕ್ಲೈಂಟ್‌ಗಳು **ಕಡ್ಡಾಯವಾಗಿ**
  ಹೊಸ ವಿನಂತಿ ID ಯೊಂದಿಗೆ ಅದನ್ನು ಹೊಸ ವಿನಂತಿಯಾಗಿ ಮರುಸಲ್ಲಿಸಬೇಕು".
- [ಪ್ರಗತಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "ಪ್ರಗತಿಯ ಅಧಿಸೂಚನೆಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಪೂರ್ಣಗೊಂಡ ನಂತರ ನಿಲ್ಲಬೇಕು".
- [ರದ್ದತಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio ನಲ್ಲಿ, "ಕ್ಲೈಂಟ್ **ಕಡ್ಡಾಯವಾಗಿ** ಒಂದು `notifications/cancelled`
  ವಿನಂತಿ ID ಅನ್ನು ಉಲ್ಲೇಖಿಸುವ ಅಧಿಸೂಚನೆಯನ್ನು ಕಳುಹಿಸಬೇಕು." Streamable HTTP ನಲ್ಲಿ, "
  SSE ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್ ಮುಚ್ಚುವುದೇ ರದ್ದತಿಯ ಸಂಕೇತ".

stdio ದಲ್ಲಿರುವಂತೆಯೇ, ಈ ಇನ್-ಮೆಮೊರಿ ಸ್ಟ್ರೀಮ್‌ಗಳಲ್ಲೂ, listen ಅಪ್‌ಡೇಟ್ ಮತ್ತು ಪ್ರಗತಿ
ಒಂದೇ ಚಾನಲ್ ಅನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ; `subscriptionId` ಮತ್ತು `progressToken` ಅವುಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿಡುತ್ತವೆ. Streamable HTTP ನಲ್ಲಿ,
ಪ್ರಗತಿಯು `tools/call` POST ನದೇ SSE
ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿ ಸಾಗುತ್ತಿತ್ತು. `-32001` ಇದು Python SDK ಯ ಟೈಮ್‌ಔಟ್ ಕೋಡ್; ನಿರ್ದಿಷ್ಟೀಕರಣದ ದೋಷವಲ್ಲ:
ಬದಲಾವಣೆಗಳ ದಾಖಲೆಯು `-32000` ಅನ್ನು `-32019` ಅನುಷ್ಠಾನಕ್ಕೆ ನಿರ್ದಿಷ್ಟಪಡಿಸದಂತೆ ಬಿಡುತ್ತದೆ.
`operation_key` ಆರ್ಗ್ಯುಮೆಂಟ್ ಪ್ರೋಟೋಕಾಲ್‌ನ ವೈಶಿಷ್ಟ್ಯವಲ್ಲ; ಅದು ಲ್ಯಾಬ್‌ನ ಎಂಜಿನಿಯರಿಂಗ್ ಅಭ್ಯಾಸವಾಗಿದೆ
; ನೋಡಿ [ವಿಶ್ವಾಸಾರ್ಹತೆಯ ಸೈಡ್‌ಕಾರ್‌ಗಳು](../../08-BestPractices/reliability-sidecars/README.md).

## ಒಂದು ಟೂಲ್‌ನ ಹಿಂದೆ Kafka ಅಥವಾ Pulsar ಅನ್ನು ಸಂಪರ್ಕಿಸಿ

ಪ್ರಮಾಣಿತ MCP ಸರ್ವರ್ ಅನ್ನು ಸಾರ್ವಜನಿಕ ಇಂಟರ್‌ಫೇಸ್ ಆಗಿ ಉಳಿಸಿಕೊಂಡು, ಒಳಭಾಗದಲ್ಲಿ ಬ್ರೋಕರ್
ಕನ್ಸ್ಯೂಮರ್ ಬಳಸಿ. Kafka ಗಾಗಿ, ಟಾಪಿಕ್/ಪಾರ್ಟಿಷನ್ ಅನುಮತಿಗಳು,
ಕನ್ಸ್ಯೂಮರ್-ಗ್ರೂಪ್ ಮಾಲೀಕತ್ವ, ಆಫ್‌ಸೆಟ್ ಕಮಿಟ್‌ಗಳು ಮತ್ತು ನಕಲಿ ಸಂದೇಶ ನಿರ್ವಹಣೆಯನ್ನು ನಿರ್ಧರಿಸಿ. Pulsar ಗಾಗಿ,
ಸಬ್‌ಸ್ಕ್ರಿಪ್ಶನ್ ಪ್ರಕಾರ, ದೃಢೀಕರಣಗಳು, ನಕಾರಾತ್ಮಕ ದೃಢೀಕರಣಗಳು ಮತ್ತು
ಮರು-ವಿತರಣೆ ನೀತಿಯನ್ನು ನಿರ್ಧರಿಸಿ. ಅನುಮತಿಸಲಾದ ಪಟ್ಟಿಯಿಂದ ತಪ್ಪಿಸಿಕೊಳ್ಳಲು ಮಾದರಿ ಒದಗಿಸಿದ ಟಾಪಿಕ್ ಅಥವಾ ಸಬ್‌ಸ್ಕ್ರಿಪ್ಶನ್ ಅನ್ನು ಬಳಸಬೇಡಿ.
ಅನುಮತಿಸಲಾದ ಪಟ್ಟಿಯನ್ನು ಮೀರಬೇಡಿ.

ಒಳಗಿನ ಸರತಿಗಳಿಗೆ ಮಿತಿಯನ್ನು ನಿಗದಿಪಡಿಸಿ ಮತ್ತು ಮಿತಿಯಿಲ್ಲದ ಮೆಮೊರಿಯ ಬದಲು ಬ್ಯಾಕ್‌ಪ್ರೆಶರ್ ಬಳಸಿ.
ಡೆಡ್‌ಲೈನ್‌ಗಳು ಮತ್ತು ರದ್ದತಿಯನ್ನು ಮುಂದಕ್ಕೆ ರವಾನಿಸಿ, ಲೈಫ್‌ಸೈಕಲ್
ಸ್ವಚ್ಛಗೊಳಿಸುವಾಗ ಕನ್ಸ್ಯೂಮರ್‌ಗಳನ್ನು ಮುಚ್ಚಿ. ಸ್ವೀಕೃತಿ ದೃಢೀಕರಣವನ್ನು ಯಶಸ್ವಿ ಸಂಸ್ಕರಣೆಯಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿಡಿ.
ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನ ಇನ್‌ವೇರಿಯಂಟ್ ಪೂರೈಸಿದ ನಂತರವೇ ಸುರಕ್ಷಿತ ಚೆಕ್‌ಪಾಯಿಂಟ್ ದಾಖಲಿಸಿ.
MCP ಆಗಲಿ ಬ್ರೋಕರ್ ಆಗಲಿ, ಸೈಡ್ ಎಫೆಕ್ಟ್ ನಿಖರವಾಗಿ ಒಮ್ಮೆ ಮಾತ್ರ ಸಂಭವಿಸುವುದನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಖಚಿತಪಡಿಸುವುದಿಲ್ಲ.

IoT ಗಾಗಿ, ಈವೆಂಟ್ ಸಮಯವನ್ನು ಬಳಸಿ ಮತ್ತು ತಡವಾಗಿ ಬರುವ ಓದುಗಳನ್ನು ಸಹಿಸಿಕೊಳ್ಳಿ. ಹಣಕಾಸು ಅಥವಾ ಕಾರ್ಯಾಚರಣೆಯ
ನಿರ್ಧಾರಗಳಿಗಾಗಿ, ಕಡಿಮೆ ಲೇಟೆನ್ಸಿಯನ್ನು ಸರಿಯಾಗಿರುವುದಕ್ಕೆ ಸಮವೆಂದು ಭಾವಿಸಬೇಡಿ; ಹಳೆಯ ಡೇಟಾ ಮತ್ತು
ಕ್ರಮ ತಪ್ಪಿದ ಡೇಟಾಕ್ಕಾಗಿ ನೀತಿಗಳನ್ನು ನಿರ್ಧರಿಸಿ. ಅನಾಲಿಟಿಕ್ಸ್‌ಗಾಗಿ, ಮರುಚಲಾವಣೆ/ಬ್ಯಾಕ್‌ಫಿಲ್ ಕೆಲಸದ ಹೊರೆಗಳನ್ನು
ಸಂವಾದಾತ್ಮಕ ವಿನಂತಿಗಳಿಂದ ಪ್ರತ್ಯೇಕಿಸಿ, ಹಂಚಿಕೆಯ ಕೋಟಾಗಳನ್ನು ರಕ್ಷಿಸಿ.

## ಮಿತಿಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ ಮತ್ತು ಸಾಕ್ಷ್ಯ ಸಂಗ್ರಹಿಸಿ

ಕೃತಕ ವೀಕ್ಷಣೆಗಳ ಪ್ರೊಡ್ಯೂಸರ್ ಬದಲಿಗೆ ನೀವು ನಿಯಂತ್ರಿಸುವ ಬ್ರೋಕರ್ ಬಳಸಿ; ಮಿತಿಗೊಳಿಸಿದ
ಟೂಲ್ ಇಂಟರ್‌ಫೇಸ್ ಅನ್ನು ಹಾಗೆಯೇ ಉಳಿಸಿ. ನಕಲಿ ಮತ್ತು ಕ್ರಮ ತಪ್ಪಿದ ಈವೆಂಟ್‌ಗಳು, ಕನ್ಸ್ಯೂಮರ್
ವೈಫಲ್ಯ, ಅವಧಿ ಮೀರಿದ ಕರ್ಸರ್, ರದ್ದತಿ ಮತ್ತು ಸಂಪೂರ್ಣವಾಗಿ ತುಂಬಿದ ಒಳ ಸರತಿಯನ್ನು ಪರೀಕ್ಷಿಸಿ. ಅಳೆಯಿರಿ
ವಿನಂತಿಯ ಲೇಟೆನ್ಸಿಯ ಜೊತೆಗೆ ಈವೆಂಟ್‌ನಿಂದ ಈವೆಂಟ್‌ವರೆಗಿನ ವಯಸ್ಸನ್ನೂ.

ಸ್ಥಳೀಯ ಉದಾಹರಣೆಯು MCP ಗಡಿಯನ್ನು ಪರೀಕ್ಷಿಸುತ್ತದೆ; ಅದು ನೇರ ಸಂಪರ್ಕವನ್ನು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ
Kafka/Pulsar ಸಂಪರ್ಕ, ಶಾಶ್ವತ ಮರುಚಲಾವಣೆ, ಕ್ಲೌಡ್ ನಿಯೋಜನೆ, ಥ್ರೂಪುಟ್ ಅಥವಾ ಸಂಪೂರ್ಣ
ಈವೆಂಟ್-ಪ್ರೊಸೆಸಿಂಗ್ ವೇದಿಕೆಯನ್ನು. ಇವುಗಳನ್ನು ಒದಗಿಸಿದ ಬ್ರೋಕರ್‌ಗಳೊಂದಿಗೆ ಪರೀಕ್ಷಿಸಿ.

ವೈಫಲ್ಯದ ಟ್ರೇಸ್‌ಗಳು ಇನ್-ಮೆಮೊರಿ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗಳು ಮತ್ತು ನಕಲಿ ಗಡಿಯಾರವನ್ನು ಬಳಸುತ್ತವೆ. ಅವು ತೋರಿಸುವುದಿಲ್ಲ
ನೈಜ ನೆಟ್‌ವರ್ಕ್ ಸಂಪರ್ಕ ಕಡಿತ, ಪ್ರಗತಿಯ ಮಧ್ಯದಲ್ಲಿ Streamable HTTP ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್ ಮುರಿಯುವುದು,
ಅಥವಾ C# Tasks ಲ್ಯಾಬ್.

## ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಸಾರಾಂಶಗೊಳಿಸಿ

ಒಂದು ಟೂಲ್ ಕರೆಯ ಪ್ರಗತಿ ಸ್ಟ್ರೀಮ್ ಶಾಶ್ವತ ಬ್ರೋಕರ್ ಸಬ್‌ಸ್ಕ್ರಿಪ್ಶನ್ ಆಗಿದೆಯೇ?
ಇಲ್ಲ. ಅದು ಆ ವಿನಂತಿಗೆ ಸೇರಿದೆ; ಶಾಶ್ವತ ಮರುಚಲಾವಣೆ ಮತ್ತು ಚೆಕ್‌ಪಾಯಿಂಟ್‌ಗಳು ಪ್ರತ್ಯೇಕ
ಅಪ್ಲಿಕೇಶನ್ ಮತ್ತು ಬ್ರೋಕರ್ ವಿಚಾರಗಳಾಗಿವೆ. ಸ್ಥಳೀಯ ಉದಾಹರಣೆಯು ಮಿತಿಗೊಳಿಸಿದ
ಕೃತಕ ಬ್ಯಾಚ್ ಅನ್ನು ಸಂಸ್ಕರಿಸುತ್ತದೆ; ನೇರ ಈವೆಂಟ್‌ಗಳನ್ನು ಅಲ್ಲ.

ಸರ್ವರ್ ನಿಮ್ಮದನ್ನು ದೃಢೀಕರಿಸಿದೆ `tasks/cancel`. ಕೆಲಸ ನಿಂತಿದೆಯೇ? ಅಗತ್ಯವಿಲ್ಲ.
ರದ್ದತಿ ಸಹಕಾರಾತ್ಮಕವಾಗಿರುವುದರಿಂದ, ಫಲಿತಾಂಶ ಮುಖ್ಯವಾಗಿದ್ದರೆ ನಿರಂತರವಾಗಿ ಪರಿಶೀಲಿಸಿ. ನಿಮ್ಮ listen ಸ್ಟ್ರೀಮ್ ಕಡಿತಗೊಂಡರೆ, ಮತ್ತೆ listen ಮಾಡಿ ಮತ್ತು ಮರುಓದಿ: ಹೊಸ
ಸ್ಟ್ರೀಮ್ ನೀವು ತಪ್ಪಿಸಿಕೊಂಡದ್ದನ್ನು ಮರುಪ್ಲೇ ಮಾಡುವುದಿಲ್ಲ.
ನೀವು ತಪ್ಪಿಸಿಕೊಂಡದ್ದನ್ನು ಮರುಪ್ಲೇ ಮಾಡುವುದಿಲ್ಲ.

## ಮುಂದೇನು

**ಹಿಂದಿನದು:** [ವೆಬ್ ಹುಡುಕಾಟ](../web-search-mcp/README.md) ·
**ಮುಂದಿನದು:** [ನೈಜ-ಸಮಯದ ವೆಬ್ ಹುಡುಕಾಟ](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->