# MCP ಮೂಲಕ ನೈಜ-ಸಮಯದ ಡೇಟಾವನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಿ

> ಈ ಪಾಠವು [MCP specification 2026-07-28 ಅನ್ನು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿದೆ](https://modelcontextprotocol.io/specification/2026-07-28).

ಚಲಾಯಿಸಬಹುದಾದ ಉದಾಹರಣೆಗಳು Python ಅನ್ನು ಬಳಸುತ್ತವೆ **3.13.17** ಮತ್ತು `mcp` **2.3.0** ಇದರಿಂದ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ಹಂತ 5 · ಮುಂದುವರಿದ · ಅಂದಾಜು 60–120 ನಿಮಿಷಗಳು**, ಸೆಟಪ್, ಡೌನ್‌ಲೋಡ್‌ಗಳು,
ಮತ್ತು ಕ್ಲೌಡ್ ಒದಗಿಸುವಿಕೆಯನ್ನು ಹೊರತುಪಡಿಸಿ. ಪೂರ್ಣಗೊಳಿಸಿ [Module 09](../../09-CaseStudy/README.md)
ಮತ್ತು ಸಿದ್ಧಪಡಿಸಿ [ಸ್ಥಳೀಯ ಪರೀಕ್ಷಾ ಪರಿಸರವನ್ನು](../README.md#run-and-validate).
ಬ್ರೋಕರ್ ಎನ್ನುವುದು ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ನಡುವೆ ಈವೆಂಟ್‌ಗಳನ್ನು ಸ್ವೀಕರಿಸಿ ವಿತರಿಸುವ ಸೇವೆಯಾಗಿದೆ.
Pulsar subscription ಗ್ರಾಹಕರು ಸಂದೇಶಗಳನ್ನು ಹೇಗೆ ಹಂಚಿಕೊಳ್ಳುತ್ತಾರೆ ಮತ್ತು ದೃಢೀಕರಿಸುತ್ತಾರೆ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ.
ಸರ್ವರ್-ಸೆಂಟ್ ಈವೆಂಟ್‌ಗಳು (SSE) ಸರ್ವರ್‌ಗೆ HTTP ಮೂಲಕ ಈವೆಂಟ್‌ಗಳನ್ನು ಕಳುಹಿಸುವ ವಿಧಾನವಾಗಿದೆ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

- ಬ್ರೋಕರ್ ಡೇಟಾ ಸ್ಟ್ರೀಮಿಂಗ್ ಮತ್ತು MCP ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮಿಂಗ್ ನಡುವಿನ ವ್ಯತ್ಯಾಸವನ್ನು ಗುರುತಿಸಿ.
- ವಿನಂತಿಯ ವ್ಯಾಪ್ತಿಗೆ ಸೀಮಿತವಾದ ಪ್ರಗತಿಯೊಂದಿಗೆ ಸೀಮಿತ ಈವೆಂಟ್ ಬ್ಯಾಚ್ ಅನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಿ.
- ಹಿಂದಿನ ಒತ್ತಡ, ರದ್ದತಿ, ಕ್ರಮ ಮತ್ತು ಮರುಪ್ಲೇ ನೀತಿಗಳನ್ನು ಅನ್ವಯಿಸಿ.
- ಕಾರ್ಯ ಹ್ಯಾಂಡಲ್, subscription ಮತ್ತು ವಿನಂತಿ ಪ್ರಗತಿಯ ನಡುವೆ ಆಯ್ಕೆಮಾಡಿ, ಹಾಗೆಯೇ
  ಪ್ರತಿಯೊಂದರ ವೈಫಲ್ಯದಿಂದ ಚೇತರಿಸಿಕೊಳ್ಳಿ.
- Kafka/Pulsar ಏಕೀಕರಣವನ್ನು ಪರಸ್ಪರ ಕಾರ್ಯನಿರ್ವಹಿಸಬಲ್ಲ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನ ಹಿಂದೆ ವಿನ್ಯಾಸಗೊಳಿಸಿ.

## ಉದಾಹರಣೆಯನ್ನು ಚಲಾಯಿಸಿ

ಇದರಿಂದ ಪ್ರಾರಂಭಿಸಿ `stream_observations` ನಲ್ಲಿ
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). ಇದು 1-10
ಕೃತಕ ವೀಕ್ಷಣೆಗಳನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಿ, ಪ್ರತಿಯೊಂದರ ನಂತರ ಪ್ರಗತಿಯನ್ನು ವರದಿ ಮಾಡಿ, ಮತ್ತು ಅಂತಿಮ
ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಕೃತಕ ಮೌಲ್ಯಗಳು ಸ್ಪಷ್ಟವಾದ ಪರೀಕ್ಷಾ ಡೇಟಾ; ಅವು
ಬ್ರೋಕರ್ ವಿಫಲವಾದಾಗ ಬಳಸುವ ಉತ್ಪಾದನಾ ಪರ್ಯಾಯವಲ್ಲ.

ಇಂದ `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

ಪರೀಕ್ಷೆಯು ಅಧಿಕೃತ SDK ಮೂಲಕ ಕರೆಮಾಡಿ, ವೀಕ್ಷಣೆಗಳ ಕ್ರಮ ಮತ್ತು
ಮೂರು ಪ್ರಗತಿ ನವೀಕರಣಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ ಹಾಗೂ ಅಂತಿಮ `resultType: "complete"`.
ಕ್ಲೈಂಟ್ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ, ಮೂರು ವೀಕ್ಷಣೆಗಳನ್ನು ಒಳಗೊಂಡ ಫಲಿತಾಂಶವನ್ನು ಗಮನಿಸಿ; ಅವುಗಳ
ಕ್ರಮ ಮೌಲ್ಯಗಳು `0`, `1`, ಮತ್ತು `2`. Python ಆಮದು ವಿಫಲವಾದರೆ, ಸಕ್ರಿಯಗೊಳಿಸಿ
ಇದರಿಂದ ಪರಿಸರವನ್ನು [ಮಾಡ್ಯೂಲ್ ಸೆಟಪ್](../README.md#run-and-validate).
ಇದನ್ನು [ಕ್ಯೂ ಅಡಾಪ್ಟರ್](../../../../05-AdvancedTopics/samples/queue_transport.py) ಸೀಮಿತ ಗಾತ್ರದ
ಒಂದು-ಸಂದೇಶದ ಕ್ಯೂಗಳು ಮತ್ತು ನಿರ್ಧಾರಾತ್ಮಕ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆಯನ್ನು ತೋರಿಸುತ್ತದೆ.

## ಮೂರು ವಿಭಿನ್ನ ಸ್ಟ್ರೀಮ್‌ಗಳು

| ಸ್ಟ್ರೀಮ್ | ಉದ್ದೇಶ | ಅವಧಿ |
| --- | --- | --- |
| ಬ್ರೋಕರ್ ವಿಷಯ | ಶಾಶ್ವತ ಈವೆಂಟ್‌ಗಳು ಮತ್ತು ಚೆಕ್‌ಪಾಯಿಂಟ್‌ಗಳು | MCP‌ನಿಂದ ಸ್ವತಂತ್ರ |
| ಟೂಲ್ ಪ್ರತಿಕ್ರಿಯೆ/ಪ್ರಗತಿ | ಒಂದು ಕಾರ್ಯಾಚರಣೆಯ ಕೆಲಸವನ್ನು ವರದಿ ಮಾಡಿ | ಆ ವಿನಂತಿ |
| `subscriptions/listen` | ಆಯ್ಕೆಮಾಡಿದ ಬದಲಾವಣೆ ಅಧಿಸೂಚನೆಗಳು | ಒಂದು POST ಸ್ಟ್ರೀಮ್ |

MCP ಸಂಪನ್ಮೂಲ-ಬದಲಾವಣೆ ಅಧಿಸೂಚನೆಗಳಾಗಿ ಯಾದೃಚ್ಛಿಕ ಟೆಲಿಮೆಟ್ರಿಯನ್ನು ಕಳುಹಿಸಬೇಡಿ ಅಥವಾ
ಸಾಮಾನ್ಯ ಬ್ರೋಕರ್ subscription ಆಗಿ ಟೂಲ್ ವಿನಂತಿಯನ್ನು ಅನಂತಕಾಲ ತೆರೆದಿಡಬೇಡಿ. ಮಿತಿಗೊಳಿಸಿದ
ಪ್ರಶ್ನೆಗಳು, ಸ್ನ್ಯಾಪ್‌ಶಾಟ್‌ಗಳು ಅಥವಾ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸೂಕ್ತವಾದ ಸರ್ವರ್ ನೀಡಿದ ಕರ್ಸರ್ ಹ್ಯಾಂಡಲ್‌ಗಳನ್ನು ಒದಗಿಸಿ.
ಹ್ಯಾಂಡಲ್‌ಗಳ ಅವಧಿ ಮುಗಿಯಬೇಕು, ಅವುಗಳನ್ನು ಹಿಂತೆಗೆದುಕೊಳ್ಳಲು ಸಾಧ್ಯವಾಗಬೇಕು ಮತ್ತು ಪ್ರತಿ ಬಳಕೆಯಲ್ಲೂ ಅನುಮತಿ ಪರಿಶೀಲಿಸಬೇಕು.

MCP‌ಗೆ ಸಂಪರ್ಕ-ವ್ಯಾಪಿ ಪ್ರಾರಂಭೀಕರಣ ಅಥವಾ ಪ್ರೋಟೋಕಾಲ್ ಸೆಷನ್ ಇಲ್ಲ. ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್
ಮುರಿದರೆ ಅದರಲ್ಲಿರುವ ವಿನಂತಿ ಕಳೆದುಹೋಗುತ್ತದೆ; ಪ್ರಸ್ತುತ Streamable HTTP, SSE ಈವೆಂಟ್ IDಗಳು ಅಥವಾ
ಮೂಲಕ ಪುನರಾರಂಭಿಸುವುದಿಲ್ಲ `Last-Event-ID`. ಅಪ್ಲಿಕೇಶನ್ ಕರ್ಸರ್ ಉದ್ದೇಶಪೂರ್ವಕ ಮರುಪ್ಲೇಗೆ
ಬೆಂಬಲ ನೀಡಬಹುದು, ಆದರೆ ಅದು ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಪುನರಾರಂಭಿಸುವ ಸಾಮರ್ಥ್ಯವಲ್ಲ.

## ನಂತರ ಮತ್ತೆ ಕೇಳಿ, ಬದಲಾದಾಗ ತಿಳಿಸಿ, ಅಥವಾ ಪ್ರಗತಿ ಹೇಗಿದೆ ಎಂದು ತಿಳಿಸಿ

ಕ್ಲೈಂಟ್ ಉತ್ತರಕ್ಕಾಗಿ ಸುಮ್ಮನೆ ಕಾಯಲು ಸಾಧ್ಯವಾಗದಿದ್ದಾಗ, ಅದು ಮೂರು
ಪ್ರಶ್ನೆಗಳಲ್ಲಿ ಒಂದನ್ನು ಕೇಳುತ್ತಿದೆ. MCP 2026-07-28 ಪ್ರತಿಯೊಂದಕ್ಕೂ ವಿಭಿನ್ನ ವಿಧಾನದಿಂದ ಉತ್ತರಿಸುತ್ತದೆ; ಪ್ರತಿಯೊಂದು
ವಿಧಾನವೂ ವಿಭಿನ್ನವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ. ನೀವು ಕೇಳುತ್ತಿರುವ ಪ್ರಶ್ನೆಗೆ ಅನುಗುಣವಾಗಿ ಆಯ್ಕೆಮಾಡಿ;
“ಸ್ಟ್ರೀಮಿಂಗ್” ಎಂಬ ಪದವನ್ನು ಆಧರಿಸಿ ಅಲ್ಲ:

| ಮಾದರಿ | MCP ವಿಧಾನ | ಅದು ಬಳಸುವ ಸ್ಟ್ರೀಮ್ | ಅದನ್ನು ಯಾರು ಪ್ರಾರಂಭಿಸುತ್ತಾರೆ | ವೈಫಲ್ಯವಾದಾಗ ಏನಾಗುತ್ತದೆ | ಕ್ಲೈಂಟ್ ಮುಂದೆ ಏನು ಮಾಡುತ್ತದೆ | ಪ್ರಯೋಗಾಲಯ |
| --- | --- | --- | --- | --- | --- | --- |
| **ನಂತರ ಮತ್ತೆ ಕೇಳಿ** | Tasks ವಿಸ್ತರಣೆ, `io.modelcontextprotocol/tasks`. ಇದು ನೀವು ಆಯ್ಕೆಮಾಡಿ ಸಕ್ರಿಯಗೊಳಿಸುವ ಬೀಟಾ ವಿಸ್ತರಣೆ; ಇದು ಮೂಲ ಪ್ರೋಟೋಕಾಲ್‌ನ ಭಾಗವಲ್ಲ. ಒಂದು ಕರೆ ಕಾರ್ಯ ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ನಂತರ ನೀವು ಬಳಸುವುದು `tasks/get`, `tasks/update`, ಮತ್ತು `tasks/cancel`. | ಯಾವುದನ್ನೂ ತೆರೆದಿಡುವುದಿಲ್ಲ. ಪ್ರತಿಯೊಂದು ಪೋಲ್ ತನ್ನದೇ ಪ್ರತಿಕ್ರಿಯೆಯಿರುವ ಕಿರು ವಿನಂತಿಯಾಗಿದೆ. | ಕ್ಲೈಂಟ್ ವಿಸ್ತರಣೆಯನ್ನು ಘೋಷಿಸುತ್ತದೆ. ಪ್ರತಿ ವಿನಂತಿಗೆ ಹ್ಯಾಂಡಲ್ ಹಿಂತಿರುಗಿಸಬೇಕೇ ಎಂದು ಸರ್ವರ್ ನಿರ್ಧರಿಸುತ್ತದೆ. | ಮತ್ತೊಬ್ಬ ಕರೆಗಾರನ `tasks/get` ಗೆ `-32602`ಆಗುತ್ತದೆ. ಕಾರ್ಯ ಇನ್ನೂ `tasks/cancel` ಆಗಿರುವಾಗಲೇ ಒಂದು `working`. | ಕಾರ್ಯ IDಯನ್ನು ಶಾಶ್ವತ ಸಂಗ್ರಹದಲ್ಲಿ ಇರಿಸಿ, ಮತ್ತು ಕಾರ್ಯವು ಅಂತಿಮ ಸ್ಥಿತಿಗೆ ತಲುಪುವವರೆಗೆ `pollIntervalMs` ನಲ್ಲಿ ಪೋಲ್ ಮಾಡಿ. | [Tasks ಪ್ರಯೋಗಾಲಯ](../mcp-tasks/README.md#run-the-lab) |
| **ಕ್ಯಾಟಲಾಗ್ ಬದಲಾದಾಗ ತಿಳಿಸಿ** | ಮೂಲ `subscriptions/listen`, ಉದಾಹರಣೆಗೆ `toolsListChanged` ಅಥವಾ `resourceSubscriptions`ನಂತಹ ಫಿಲ್ಟರ್‌ಗಳು, ಸ್ವೀಕೃತಿ ಮತ್ತು subscription IDಯೊಂದಿಗೆ ಗುರುತಿಸಲಾದ ಅಧಿಸೂಚನೆಗಳೊಂದಿಗೆ. | ಆಲಿಸುವ ವಿನಂತಿಯದೇ ದೀರ್ಘಕಾಲ ತೆರೆದಿರುವ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್. | ಕ್ಲೈಂಟ್, ತಾನು ಬಯಸುವ ಅಧಿಸೂಚನೆ ಪ್ರಕಾರಗಳನ್ನು ಹೆಸರಿಸುವ ಮೂಲಕ. | ಸ್ಟ್ರೀಮ್ ಒಂದು `subscriptions/listen` ಫಲಿತಾಂಶವಿಲ್ಲದೆ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ. ಅದು ಸ್ಥಗಿತವಾಗಿದ್ದಾಗ ಸಂಭವಿಸಿದ ಬದಲಾವಣೆಯನ್ನು ಮರುಪ್ಲೇ ಮಾಡುವುದಿಲ್ಲ. | ಹೊಸ ವಿನಂತಿ IDಯೊಂದಿಗೆ ಮತ್ತೆ ಆಲಿಸಿ, ಹೊಸ ಸ್ವೀಕೃತಿಗಾಗಿ ಕಾಯಿರಿ, ನಂತರ ನೀವು ಅವಲಂಬಿಸಿರುವುದನ್ನು ಮತ್ತೆ ಓದಿ. | [Subscriptions ಪ್ರಯೋಗಾಲಯ](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **ಈ ವಿನಂತಿಯ ಪ್ರಗತಿ ಹೇಗಿದೆ ಎಂದು ತಿಳಿಸಿ** | ಮೂಲ `notifications/progress`, ಇದನ್ನು `progressToken` ನಲ್ಲಿ ವಿನಂತಿ ಕಳುಹಿಸಿದ `_meta`. | ಆ ಒಂದೇ ವಿನಂತಿಯ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್. | ಕ್ಲೈಂಟ್, ಒಂದು `progressToken`ಕಳುಹಿಸುವ ಮೂಲಕ. ವರದಿ ಮಾಡಬೇಕೇ ಎಂಬುದನ್ನು ಸರ್ವರ್ ನಿರ್ಧರಿಸುತ್ತದೆ. | 2ರಲ್ಲಿ 2ರ ಪ್ರಗತಿ ತಲುಪಿದ ನಂತರ ಉತ್ತರ ಕಳೆದುಹೋಗುತ್ತದೆ. ಸ್ಟ್ರೀಮ್ ಅನ್ನು ಪುನರಾರಂಭಿಸುವುದಾಗಲಿ ಉತ್ತರವನ್ನು ಮರುಕಳುಹಿಸುವುದಾಗಲಿ ಯಾವುದೂ ಇಲ್ಲ. | ಫಲಿತಾಂಶ ತಿಳಿಯಲು ಮತ್ತೆ ಓದಿ, ಅಥವಾ ಹೊಸ ವಿನಂತಿ IDಯೊಂದಿಗೆ ಹೊಸ ವಿನಂತಿ ಕಳುಹಿಸಿ. ಬರವಣಿಗೆ ಕಾರ್ಯಕ್ಕೆ ಕಾರ್ಯಾಚರಣೆ ಕೀಲಿಯನ್ನು ಕಳುಹಿಸಿ. | [Subscriptions ಪ್ರಯೋಗಾಲಯ, ಕರೆ ಸ್ಟ್ರೀಮ್](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

ಇವುಗಳನ್ನು ಒಟ್ಟಿಗೆ ಬಳಸಬಹುದು. Subscriptions ಪ್ರಯೋಗಾಲಯವು ಆಲಿಸುವ ಸ್ಟ್ರೀಮ್ ಅನ್ನು ತೆರೆದಿಡುತ್ತದೆ
ಮತ್ತು ಪ್ರಗತಿಯನ್ನು ವರದಿ ಮಾಡುವ ಟೂಲ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ; ಕ್ಲೈಂಟ್ ಈ ಎರಡನ್ನು
ಇವುಗಳ ಮೂಲಕ ಪ್ರತ್ಯೇಕಿಸುತ್ತದೆ `subscriptionId` ಮತ್ತು `progressToken`.

### ಟ್ರೇಸ್‌ಗಳನ್ನು ಸೆರೆಹಿಡಿದು ಪರಿಶೀಲಿಸಿ

ಕೆಳಗಿನ ಪ್ರತಿಯೊಂದು ವೈಫಲ್ಯ ಟ್ರೇಸ್ ಪ್ರಯೋಗಾಲಯಗಳ ಸ್ವಂತ ಸರ್ವರ್ ಕೋಡ್‌ನ ನೈಜ ಚಾಲನೆಯಿಂದ ಬಂದಿದೆ,
ಕೈಯಿಂದ ಬರೆದ ಉದಾಹರಣೆಯಲ್ಲ. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) ಪ್ರತಿ
ಸನ್ನಿವೇಶವನ್ನು ಪ್ರತ್ಯೇಕ Python ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ ಚಲಾಯಿಸಿ, ಪ್ರತಿಯೊಂದು ಸಂದೇಶವನ್ನೂ ದಾಖಲಿಸಿ,
ಒಂದು ವೈಫಲ್ಯವನ್ನು ಉಂಟುಮಾಡುತ್ತದೆ. ಇದರಿಂದ `05-AdvancedTopics/mcp-realtimestreaming/traces`ಚಲಾಯಿಸಿ:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` ಎರಡೂ ಪ್ರಯೋಗಾಲಯಗಳನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ, ಹೊಸ ಸೆರೆಹಿಡಿಯುವಿಕೆಯನ್ನು ಉಳಿಸಿದ
ಪರೀಕ್ಷಾ ಡೇಟಾದೊಂದಿಗೆ ಹೋಲಿಸುತ್ತದೆ. ಇದು ಮುದ್ರಿಸುವುದು `Checked 3 fixtures: a fresh capture of each lab matches.`
ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು `--check` ಆಯ್ಕೆಯಿಲ್ಲದೆ ಚಲಾಯಿಸಿ; ಪ್ರಯೋಗಾಲಯ ಬದಲಾದ ನಂತರ ಪರೀಕ್ಷಾ ಡೇಟಾವನ್ನು ಮರುಬರೆಯಲು.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) ಉಳಿಸಿದ ಪರೀಕ್ಷಾ ಡೇಟಾವನ್ನು ಮಾತ್ರ ಓದುತ್ತದೆ, ಆದ್ದರಿಂದ ಅದು
ನೆಟ್‌ವರ್ಕ್ ಅಗತ್ಯವಿಲ್ಲ. ಇದು ಇದರೊಂದಿಗೆ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ `Ran 19 tests` ಮತ್ತು `OK`, ಮತ್ತು ಪ್ರತಿಯೊಂದು ಪರೀಕ್ಷೆಯೂ ತಾನು ಪರಿಶೀಲಿಸುವ ಹೇಳಿಕೆಯ ಹೆಸರನ್ನು ಹೊಂದಿರುತ್ತದೆ, ಉದಾಹರಣೆಗೆ
ಪರಿಶೀಲಿಸುವ ಹೇಳಿಕೆಯ ಹೆಸರನ್ನೇ ಇಡಲಾಗಿದೆ, ಉದಾಹರಣೆಗೆ
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

ಪ್ರತಿಯೊಂದು ಉದ್ಧೃತ ಭಾಗವನ್ನು ಪ್ರತಿ ಸಂದೇಶಕ್ಕೆ ಒಂದು ಸಾಲಿನಂತೆ ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸಲಾಗಿದೆ:

- `->` ಕ್ಲೈಂಟ್‌ನಿಂದ ಸರ್ವರ್‌ಗೆ ಹೋಗುತ್ತದೆ, `<-` ಸರ್ವರ್‌ನಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ ಹೋಗುತ್ತದೆ, ಮತ್ತು `XX` ಸರ್ವರ್‌ನ
  ಪರೀಕ್ಷಾ ರಿಲೇ ಕೈಬಿಟ್ಟ ಸಂದೇಶ.
- `#` ಸಾಲುಗಳು ಕ್ಲೈಂಟ್ ಆ್ಯಪ್‌ಗೆ ಕಂಡದ್ದನ್ನು ಅಥವಾ ಪ್ರಯೋಗಾಲಯ ಕೈಗೊಂಡ ಹಂತವನ್ನು ತೋರಿಸುತ್ತವೆ.
- ಉದ್ಧೃತ ಭಾಗಗಳಲ್ಲಿ `jsonrpc`, ಪ್ರತಿ ವಿನಂತಿಯ `_meta` (ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ,
  ಕ್ಲೈಂಟ್ ಮಾಹಿತಿ ಮತ್ತು ಸಾಮರ್ಥ್ಯಗಳು), ಕ್ಯಾಶ್ ಸೂಚನೆಗಳು, TTLಗಳು, ಕಾರ್ಯದ ಸಮಯಮುದ್ರೆಗಳು,
  `isError: false`, ವಿಷಯ `type`, ಮತ್ತು ಸಂಪನ್ಮೂಲದ `uri` ಮತ್ತು `mimeType` ನಲ್ಲಿ
  ಓದುವ ಫಲಿತಾಂಶಗಳನ್ನು ಬಿಡಲಾಗಿದೆ. ಇವುಗಳಲ್ಲದೆ, ಅವು `server/discover` ಮತ್ತು `tools/list`
  ವಿನಿಮಯಗಳನ್ನೂ ಬಿಡುತ್ತವೆ. ಅವು ಉಳಿಸಿಕೊಳ್ಳುವುದು `progressToken` ಮತ್ತು ಚಂದಾದಾರಿಕೆ IDಯನ್ನು. ಫಿಕ್ಚರ್‌ಗಳು
  ಪ್ರತಿಯೊಂದು ಸಂದೇಶವನ್ನೂ ಹೊಂದಿವೆ, ಮತ್ತು `test_readme_excerpts_come_from_the_fixtures`
  ಪ್ರತಿ ಉದ್ಧೃತ ಸಾಲನ್ನು ಅವುಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ ಪರಿಶೀಲಿಸುತ್ತದೆ.

### ವೈಫಲ್ಯದ ಹಾದಿ: ಮತ್ತೆ ಕೇಳಿ ಎಂದು ಹೇಳಿ

ಮೂಲ: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
ಇದರಿಂದ ಸೆರೆಹಿಡಿಯಲಾಗಿದೆ [Python Tasks ಪ್ರಯೋಗಾಲಯದಿಂದ](../mcp-tasks/solution/python/README.md)
ಮೆಮೊರಿಯಲ್ಲಿನ Streamable HTTP ಮೂಲಕ. ಪ್ರತಿಯೊಂದು `->` ಮತ್ತು `<-` ಜೋಡಿಯು ಒಂದು POST ಮತ್ತು ಅದರ
HTTP ಪ್ರತಿಕ್ರಿಯೆ. ಆಲಿಸ್ ಮತ್ತು ಬಾಬ್ ತಮ್ಮದೇ ಬೇರೆ ಬೇರೆ bearer ಟೋಕನ್‌ಗಳನ್ನು ಹೊಂದಿರುವ ಪ್ರತ್ಯೇಕ ಕ್ಲೈಂಟ್‌ಗಳು,
ಆದ್ದರಿಂದ ಪ್ರತಿಯೊಬ್ಬರಲ್ಲೂ ವಿನಂತಿ ID 1ರಿಂದ ಆರಂಭವಾಗುತ್ತದೆ; ಇದರೊಂದಿಗೆ `server/discover`. `<taskId>`
ಯಾದೃಚ್ಛಿಕ task IDಯನ್ನು ಬದಲಾಯಿಸಲಾಗುತ್ತದೆ, ಮತ್ತು ಫಿಕ್ಚರ್ ಎಂದಿಗೂ ದಾಖಲಿಸದ `Authorization`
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

**ಇದು ತೋರಿಸುವುದೇನೆಂದರೆ:** task ಹ್ಯಾಂಡಲ್ ಒಂದು ರುಜುವಾತಲ್ಲ, ಮತ್ತು ರದ್ದತಿ
ಸ್ವೀಕೃತಿಯು ಕೆಲಸದ ಅಂತ್ಯವಲ್ಲ. ಬಾಬ್‌ನ ವಿನಂತಿಯನ್ನು ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ, ಮತ್ತು ಆಲಿಸ್‌ನ task
ಉಳಿಯುತ್ತದೆ `working` ನಂತರದ poll ತೋರಿಸುವವರೆಗೆ `cancelled`.

ಒಂದು `tasks/get` ಪ್ರತ್ಯುತ್ತರದಲ್ಲಿ, `resultType: "complete"` ಪ್ರತ್ಯುತ್ತರವನ್ನೇ ವಿವರಿಸುತ್ತದೆ,
ಮತ್ತು `status` task ಅನ್ನು ವಿವರಿಸುತ್ತದೆ. ಈ ನಿಯಮಗಳು ಇಲ್ಲಿಂದ ಬಂದಿವೆ:
[Tasks ನಿರ್ದಿಷ್ಟತೆ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Task ರದ್ದತಿ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "ಯಶಸ್ವಿಯಾದಾಗ, ಸರ್ವರ್ **ಕಡ್ಡಾಯವಾಗಿ** ಖಾಲಿ ಫಲಿತಾಂಶದೊಂದಿಗೆ ವಿನಂತಿಯನ್ನು ಸ್ವೀಕರಿಸಬೇಕು
  ಫಲಿತಾಂಶ." task‌ನ ಗಮನಿಸಬಹುದಾದ ಸ್ಥಿತಿ "**ಇರಬಹುದು** ಮುಂದುವರಿಯಬಹುದು `working` (ಅಥವಾ ಬೇರೆ ಯಾವುದಾದರೂ
  ಅಂತಿಮವಲ್ಲದ ಸ್ಥಿತಿಯಲ್ಲಿ) ಸ್ವೀಕೃತಿಯ ನಂತರ". "ರದ್ದತಿ
  **ಸಹಕಾರಾತ್ಮಕವಾಗಿದೆ**: ವಿನಂತಿಯು ಉದ್ದೇಶವನ್ನು ಸೂಚಿಸುತ್ತದೆ, ಮತ್ತು ಅದನ್ನು
  ಯಾವಾಗ ಹಾಗೂ ಯಾವ ರೀತಿಯಲ್ಲಿ ಪಾಲಿಸಬೇಕೆಂದು ಸರ್ವರ್ ನಿರ್ಧರಿಸುತ್ತದೆ."
- [ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "ಸರ್ವರ್‌ಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಪ್ರತಿ task-ಸಂಬಂಧಿತ ವಿನಂತಿಯಲ್ಲೂ ದೃಢೀಕರಣ ಮತ್ತು ಅಧಿಕಾರೀಕರಣ ಪರಿಶೀಲನೆಗಳನ್ನು ನಡೆಸಬೇಕು; ಇದರಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ ಪ್ರವೇಶಿಸಲು ಅನುಮತಿ ಇದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಬಹುದು
  ಒಂದು
  task‌ಗೆ."
- [Task polling](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "ಕ್ಲೈಂಟ್‌ಗಳು **ಮಾಡುವುದು ಸೂಕ್ತ** task IDಗಳನ್ನು ಶಾಶ್ವತ ಸಂಗ್ರಹಣೆಯಲ್ಲಿ ಉಳಿಸಬೇಕು, ಇದರಿಂದ polling
  ಕ್ರ್ಯಾಶ್ ಅಥವಾ ಮರುಪ್ರಾರಂಭದ ನಂತರ ಮುಂದುವರಿಯಬಹುದು."

"ಅಮಾನ್ಯ ಅಥವಾ ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲದ `taskId`"ಗಾಗಿ, ನಿರ್ದಿಷ್ಟತೆಯಲ್ಲಿನ
[ಪ್ರೋಟೋಕಾಲ್ ದೋಷಗಳು](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
ಹೀಗೆ ಹೇಳುತ್ತವೆ: "ಸರ್ವರ್‌ಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಈ ದೋಷವನ್ನು ಇದಕ್ಕಾಗಿ ಹಿಂತಿರುಗಿಸಬೇಕು `tasks/get`", ಅಂದರೆ `-32602`.
ನಿರ್ದಿಷ್ಟತೆಯು ಬೇರೆ ಕರೆ ಮಾಡಿದವರ task‌ಗೆ ಸಂಬಂಧಿಸಿದ ದೋಷವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುವುದಿಲ್ಲ. ಅದೇ ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುವುದು
`-32602` ಪ್ರಯೋಗಾಲಯದ
[ಆಚರಣೆ](../mcp-tasks/README.md#practice-in-this-lab), ಇದರಿಂದ ಕರೆ ಮಾಡಿದವರು ಬೇರೆಯವರ task ಅಸ್ತಿತ್ವದಲ್ಲಿದೆಯೇ ಎಂದು
ತಿಳಿದುಕೊಳ್ಳಲು ಸಾಧ್ಯವಾಗುವುದಿಲ್ಲ. ಕ್ಲೈಂಟ್‌ಗೆ
ಅದನ್ನು ಕರೆಯಿಸಿದ ಕೂಡಲೇ polling ನಿಲ್ಲಿಸಲು ಕೂಡ ನಿರ್ದಿಷ್ಟತೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ `tasks/cancel`. ಫಲಿತಾಂಶ ನಿಮಗೆ ಮುಖ್ಯವಾಗಿದ್ದರೆ,
polling ಮುಂದುವರಿಸಿ: ಕೆಲಸವು ಇನ್ನೂ ಹೀಗೆ ಪೂರ್ಣಗೊಳ್ಳಬಹುದು `completed`.

### ವೈಫಲ್ಯದ ಹಾದಿ: ಕ್ಯಾಟಲಾಗ್ ಬದಲಾದಾಗ ತಿಳಿಸಿ

ಮೂಲ:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
ಇದರಿಂದ ಸೆರೆಹಿಡಿಯಲಾಗಿದೆ [subscriptions ಪ್ರಯೋಗಾಲಯದಿಂದ](../../03-GettingStarted/19-subscriptions/README.md)
ಅಧಿಕೃತ SDKಯ ಮೆಮೊರಿಯಲ್ಲಿನ ಸ್ಟ್ರೀಮ್‌ಗಳ ಮೂಲಕ; ಅವು ಇದೇ ಸಂದೇಶಗಳನ್ನು ಸಾಗಿಸುತ್ತವೆ, ಹಾಗೆಯೇ
stdio ಕೂಡ. `A`, `writer`, ಮತ್ತು `B` ಒಂದೇ ಸರ್ವರ್‌ಗೆ ಮೂರು ಕ್ಲೈಂಟ್ ಸಂಪರ್ಕಗಳು ಹಾಗೂ
ಒಂದು ಬೋರ್ಡ್ ಇವೆ. ವಿನಂತಿ IDಗಳು SDKಯದೇ ಆಗಿವೆ ಮತ್ತು ಯಾವುದನ್ನೂ ಮರೆಮಾಚಿಲ್ಲ.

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

**ಇದು ತೋರಿಸುವುದೇನೆಂದರೆ:** ಹೊಸ listen ಸ್ಟ್ರೀಮ್‌ಗೆ ಹೊಸ ID ಮತ್ತು ಹೊಸ
ಸ್ವೀಕೃತಿ ಸಿಗುತ್ತದೆ, ಆದರೆ ತಪ್ಪಿಹೋದ ಬದಲಾವಣೆ ಸಿಗುವುದಿಲ್ಲ. ಕ್ಲೈಂಟ್‌ಗೆ ಅದರ ಬಗ್ಗೆ ತಿಳಿಯುವುದು
`Missed during disconnect` ಬೋರ್ಡ್ ಅನ್ನು ಮತ್ತೆ ಓದುವ ಮೂಲಕ ಮಾತ್ರ; ಅದು
ಪರಿಷ್ಕರಣೆ 0ರಿಂದ ಪರಿಷ್ಕರಣೆ 1ಕ್ಕೆ ಬದಲಾಗಿದೆ.

ಈ ನಿಯಮಗಳು ಇಲ್ಲಿಂದ ಬಂದಿವೆ:
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
ಪುಟ:

- [ಸ್ವೀಕೃತಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "ಸರ್ವರ್ **ಕಡ್ಡಾಯವಾಗಿ** ಕಳುಹಿಸಬೇಕು `notifications/subscriptions/acknowledged` ಇದನ್ನು
  ಚಂದಾದಾರಿಕೆಯ ID ಹೊಂದಿರುವ ಮೊದಲ ಸಂದೇಶವಾಗಿ `_meta` ಅಡಿಯಲ್ಲಿ
  `io.modelcontextprotocol/subscriptionId`".
- [ಸುಗಮ ಮುಚ್ಚುವಿಕೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  ಪೂರ್ಣಗೊಳಿಸುವ ಫಲಿತಾಂಶವಿಲ್ಲದೆ ಮುಚ್ಚುವ ಸಾರಿಗೆ ಸಂಪರ್ಕವು "ಸೂಚಿಸುವುದು
  ಅನಿರೀಕ್ಷಿತ ಸಂಪರ್ಕ ಕಡಿತವನ್ನು; ಕ್ಲೈಂಟ್ ಅದನ್ನು **ಬಹುದು** ಇದಕ್ಕೆ ಪ್ರೇರಕವಾಗಿ ಪರಿಗಣಿಸಬಹುದು:
  ಮರುಸಂಪರ್ಕ." stdioಯಲ್ಲಿ, "ಕ್ಲೈಂಟ್ **ಕಡ್ಡಾಯವಾಗಿ** ಮತ್ತೆ ಕಳುಹಿಸಬೇಕು `subscriptions/listen` ಇದನ್ನು
  ತನ್ನ ಚಂದಾದಾರಿಕೆಗಳನ್ನು ಮರುಸ್ಥಾಪಿಸಲು — ಮರುಸಂಪರ್ಕಗಳ ನಡುವೆ ಸರ್ವರ್ ಯಾವುದೇ ಚಂದಾದಾರಿಕೆ ಸ್ಥಿತಿಯನ್ನು ಉಳಿಸಿಕೊಳ್ಳುವುದಿಲ್ಲ
  ."

ಹೊಸ ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿ ತಪ್ಪಿಹೋದ ಬದಲಾವಣೆಯನ್ನು ಮರುಕಳುಹಿಸುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಹೊಸ
ಸ್ವೀಕೃತಿಯ ನಂತರ ಮತ್ತೆ ಓದುವುದರಿಂದಲೇ ಕ್ಲೈಂಟ್ ಬದಲಾವಣೆಗಳನ್ನು ಪಡೆದುಕೊಳ್ಳುತ್ತದೆ. ಪ್ರಯೋಗಾಲಯವು ಒಂದು
ಸಂಪನ್ಮೂಲದ ನವೀಕರಣಗಳಿಗೆ ಚಂದಾದಾರವಾಗುತ್ತದೆ. ಇದರ `toolsListChanged`, `promptsListChanged`, ಮತ್ತು
`resourcesListChanged` ಫಿಲ್ಟರ್‌ಗಳು ಅದೇ listen ಸ್ಟ್ರೀಮ್, ಸ್ವೀಕೃತಿ ಮತ್ತು
ಮರುಪಡೆಯುವಿಕೆಯನ್ನು ಬಳಸುತ್ತವೆ, ಆದರೆ ಈ ಹಾದಿಯಲ್ಲಿ ಅವುಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿಲ್ಲ.

### ವೈಫಲ್ಯದ ಹಾದಿ: ಈ ವಿನಂತಿಯ ಪ್ರಗತಿ ಹೇಗಿದೆ ಎಂದು ತಿಳಿಸಿ

ಮೂಲ: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
subscriptions ಪ್ರಯೋಗಾಲಯದ `import_tasks` ಮತ್ತು `add_task` ಟೂಲ್‌ಗಳ ಮೂಲಕ
ಅದೇ ಮೆಮೊರಿಯಲ್ಲಿನ ಸ್ಟ್ರೀಮ್‌ಗಳಲ್ಲಿ. ಸಂಪರ್ಕ `C` ಈಗಾಗಲೇ listen ಸ್ಟ್ರೀಮ್ ಅನ್ನು
`listen-1` ತೆರೆದಿಟ್ಟಿದೆ. ರಿಲೇ ಎರಡು ಪ್ರತ್ಯುತ್ತರಗಳನ್ನು ಕೈಬಿಡುತ್ತದೆ: `import_tasks` ಫಲಿತಾಂಶವು
ಎರಡೂ ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳ ನಂತರ ಬರುವ ಫಲಿತಾಂಶ, ಮತ್ತು ಕೀ ಹೊಂದಿರುವ `add_task`ವಿನಂತಿಗೆ ನೀಡುವ ಪ್ರತ್ಯುತ್ತರ. SDKಯ
ಒಂದು ಸೆಕೆಂಡಿನ ಕಾಲಮಿತಿ ನಂತರ ಹೀಗೆ ವರದಿ ಮಾಡುತ್ತದೆ `-32001`.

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

**ಇದು ತೋರಿಸುವುದು:** ಪ್ರಗತಿ 2ರಲ್ಲಿ 2ಕ್ಕೆ ತಲುಪಿತು, ಆದರೆ ಉತ್ತರ ಬರಲೇ ಇಲ್ಲ, ಆದ್ದರಿಂದ
ಪ್ರಗತಿಯು ಕೆಲಸ ನಡೆಯುತ್ತಿದೆ ಎಂದು ಕ್ಲೈಂಟ್‌ಗೆ ತಿಳಿಸಿತು, ಅದು ಹೇಗೆ ಮುಗಿಯಿತು ಎಂದು ಅಲ್ಲ. ಕ್ಲೈಂಟ್
ಓದುವ ಮೂಲಕ ಆಮದು ಕಾರ್ಯದ ಫಲಿತಾಂಶವನ್ನು ತಿಳಿದುಕೊಳ್ಳುತ್ತದೆ ಮತ್ತು ಅದೇ ಕಾರ್ಯಾಚರಣೆ ಕೀಲಿಯೊಂದಿಗೆ ಹೊಸ ವಿನಂತಿಯಾಗಿ ಬರವಣಿಗೆಯನ್ನು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸುತ್ತದೆ
(ID 4, 3 ಅಲ್ಲ) ಅದನ್ನು ಸರ್ವರ್ ಅನ್ವಯಿಸುವುದಿಲ್ಲ
ಎರಡು ಬಾರಿ.

ಈ ನಿಯಮಗಳು ನಿರ್ದಿಷ್ಟೀಕರಣದಿಂದ ಬಂದಿವೆ:

- [Changelog, ಪ್ರಮುಖ ಬದಲಾವಣೆ 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "ವಿನಂತಿ-ನಿರ್ದಿಷ್ಟ ಅಧಿಸೂಚನೆಗಳು, ಉದಾಹರಣೆಗೆ `notifications/progress` ಮತ್ತು
  `notifications/message` ಇವುಗಳು
  ಅವು ಸಂಬಂಧಿಸಿದ ವಿನಂತಿಯ `subscriptions/listen` ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿಯೇ ಮುಂದುವರಿಯುತ್ತವೆ, ಬೇರೆ ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿ ಅಲ್ಲ".
- [Changelog, ಪ್ರಮುಖ ಬದಲಾವಣೆ 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್ ತುಂಡಾದರೆ, ಪ್ರಗತಿಯಲ್ಲಿರುವ ವಿನಂತಿ ಕಳೆದುಹೋಗುತ್ತದೆ; ಕ್ಲೈಂಟ್‌ಗಳು **ಕಡ್ಡಾಯವಾಗಿ**
  ಹೊಸ ವಿನಂತಿ IDಯೊಂದಿಗೆ ಅದನ್ನು ಹೊಸ ವಿನಂತಿಯಾಗಿ ಮತ್ತೆ ಕಳುಹಿಸಬೇಕು".
- [ಪ್ರಗತಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಪೂರ್ಣಗೊಂಡ ನಂತರ ನಿಲ್ಲಬೇಕು".
- [ರದ್ದತಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdioನಲ್ಲಿ, "ಕ್ಲೈಂಟ್ **ಕಡ್ಡಾಯವಾಗಿ** ಒಂದು `notifications/cancelled`
  ವಿನಂತಿ IDಯನ್ನು ಉಲ್ಲೇಖಿಸುವ ಅಧಿಸೂಚನೆಯನ್ನು ಕಳುಹಿಸಬೇಕು." Streamable HTTPನಲ್ಲಿ, "
  SSE ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್ ಅನ್ನು ಮುಚ್ಚುವುದೇ ರದ್ದತಿಯ ಸಂಕೇತ."

stdioದಲ್ಲಿರುವಂತೆಯೇ, ಈ ಇನ್-ಮೆಮೊರಿ ಸ್ಟ್ರೀಮ್‌ಗಳಲ್ಲೂ listen ಅಪ್‌ಡೇಟ್ ಮತ್ತು ಪ್ರಗತಿ
ಒಂದೇ ಚಾನಲ್ ಅನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ; `subscriptionId` ಮತ್ತು `progressToken` ಅವುಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿರಿಸಿ.
Streamable HTTPನಲ್ಲಿ ಪ್ರಗತಿಯು `tools/call` POSTನ ಸ್ವಂತ SSE
ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್ ಮೂಲಕ ಸಾಗುತ್ತಿತ್ತು. `-32001` ಇದು Python SDKಯ ಟೈಮ್‌ಔಟ್ ಕೋಡ್, ನಿರ್ದಿಷ್ಟೀಕರಣದ ದೋಷವಲ್ಲ:
changelog `-32000` ರಿಂದ `-32019` ವ್ಯಾಖ್ಯಾನಿಸುವ ಹೊಣೆಗಾರಿಕೆಯನ್ನು ಅನುಷ್ಠಾನಕ್ಕೆ ಬಿಡುತ್ತದೆ.
`operation_key` ಆರ್ಗ್ಯುಮೆಂಟ್ ಪ್ರಯೋಗಾಲಯದ ಎಂಜಿನಿಯರಿಂಗ್ ಅಭ್ಯಾಸ, ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯವಲ್ಲ;
ಇದಕ್ಕಾಗಿ ನೋಡಿ [ವಿಶ್ವಾಸಾರ್ಹತಾ ಸೈಡ್‌ಕಾರ್‌ಗಳು](../../08-BestPractices/reliability-sidecars/README.md).

## ಒಂದು ಟೂಲ್‌ನ ಹಿಂದೆ Kafka ಅಥವಾ Pulsar ಅನ್ನು ಸಂಪರ್ಕಿಸಿ

ಪ್ರಮಾಣಿತ MCP ಸರ್ವರ್ ಅನ್ನು ಸಾರ್ವಜನಿಕ ಇಂಟರ್ಫೇಸ್ ಆಗಿ ಉಳಿಸಿಕೊಂಡು, ಒಳಭಾಗದಲ್ಲಿ ಬ್ರೋಕರ್
ಗ್ರಾಹಕವನ್ನು ಬಳಸಿ. Kafkaಗಾಗಿ, ಟಾಪಿಕ್/ವಿಭಜನಾ ಅಧಿಕಾರೀಕರಣ,
ಗ್ರಾಹಕ-ಗುಂಪಿನ ಮಾಲೀಕತ್ವ, ಆಫ್‌ಸೆಟ್ ಕಮಿಟ್‌ಗಳು ಮತ್ತು ನಕಲು ನಿರ್ವಹಣೆಯನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ. Pulsarಗಾಗಿ,
ಚಂದಾದಾರಿಕೆ ಪ್ರಕಾರ, ಸ್ವೀಕೃತಿಗಳು, ನಕಾರಾತ್ಮಕ ಸ್ವೀಕೃತಿಗಳು ಮತ್ತು
ಮರು-ವಿತರಣೆ ನೀತಿಯನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ. ಅನುಮತಿಪಟ್ಟಿಯಿಂದ ತಪ್ಪಿಸಿಕೊಳ್ಳಲು ಮಾದರಿ ಒದಗಿಸಿದ ಟಾಪಿಕ್ ಅಥವಾ ಚಂದಾದಾರಿಕೆಯನ್ನು
ಬಳಸಬೇಡಿ.

ಆಂತರಿಕ ಸರತಿಗಳಿಗೆ ಮಿತಿ ವಿಧಿಸಿ; ಮಿತಿಯಿಲ್ಲದ ಮೆಮೊರಿಯ ಬದಲು ಬ್ಯಾಕ್‌ಪ್ರೆಶರ್ ಬಳಸಿ.
ಡೆಡ್‌ಲೈನ್‌ಗಳು ಮತ್ತು ರದ್ದತಿಯನ್ನು ಮುಂದಕ್ಕೆ ರವಾನಿಸಿ, ಲೈಫ್‌ಸೈಕಲ್
ಶುಚಿಗೊಳಿಸುವಿಕೆಯ ವೇಳೆ ಗ್ರಾಹಕರನ್ನು ಮುಚ್ಚಿ. ಸ್ವೀಕೃತಿ ದೃಢೀಕರಣವನ್ನು ಯಶಸ್ವಿ ಪ್ರಕ್ರಿಯೆಯಿಂದ ಪ್ರತ್ಯೇಕಿಸಿ.
ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನ ಅಚಲ ನಿಯಮ ತೃಪ್ತಿಯಾದ ನಂತರವೇ ಸುರಕ್ಷಿತ ಚೆಕ್‌ಪಾಯಿಂಟ್ ದಾಖಲಿಸಿ.
MCP ಆಗಲಿ ಬ್ರೋಕರ್ ಆಗಲಿ, ಅಡ್ಡಪರಿಣಾಮವು ಖಚಿತವಾಗಿ ಒಂದೇ ಬಾರಿ ಸಂಭವಿಸುವಂತೆ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಮಾಡುವುದಿಲ್ಲ.

IoTಗಾಗಿ, ಈವೆಂಟ್ ಸಮಯವನ್ನು ಬಳಸಿ ಮತ್ತು ತಡವಾಗಿ ಬರುವ ಓದುಗಳನ್ನು ಸಹಿಸಿಕೊಳ್ಳಿ. ಹಣಕಾಸು ಅಥವಾ ಕಾರ್ಯಾಚರಣೆಯ
ನಿರ್ಧಾರಗಳಿಗಾಗಿ, ಕಡಿಮೆ ವಿಳಂಬವನ್ನು ಸರಿಯಾಗಿರುವುದಕ್ಕೆ ಸಮಾನವೆಂದು ಭಾವಿಸಬೇಡಿ; ಹಳೆಯ ಡೇಟಾ ಮತ್ತು
ಕ್ರಮಬಾಹಿರ ಘಟನೆಗಳ ನೀತಿಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ. ವಿಶ್ಲೇಷಣೆಗಾಗಿ, ಮರುಚಲಾವಣೆ/ಬ್ಯಾಕ್‌ಫಿಲ್ ಕೆಲಸದಭಾರಗಳನ್ನು ಪ್ರತ್ಯೇಕಿಸಿ
ಮತ್ತು ಹಂಚಿಕೆಯ ಕೋಟಾಗಳನ್ನು ರಕ್ಷಿಸಿ.

## ಮಿತಿಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ ಮತ್ತು ಸಾಕ್ಷ್ಯ ಒದಗಿಸಿ

ಕೃತಕ ವೀಕ್ಷಣೆ ಉತ್ಪಾದಕವನ್ನು ನಿಮ್ಮ ನಿಯಂತ್ರಣದಲ್ಲಿರುವ ಬ್ರೋಕರ್‌ನಿಂದ ಬದಲಾಯಿಸಿ,
ಮಿತಿಗೊಳಿಸಿದ ಟೂಲ್ ಇಂಟರ್ಫೇಸ್ ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ. ನಕಲಿ ಮತ್ತು ಕ್ರಮಬಾಹಿರ ಈವೆಂಟ್‌ಗಳು, ಗ್ರಾಹಕರ
ವೈಫಲ್ಯ, ಅವಧಿ ಮೀರಿದ ಕರ್ಸರ್, ರದ್ದತಿ ಮತ್ತು ತುಂಬಿದ ಆಂತರಿಕ ಸರತಿಯನ್ನು ಪರೀಕ್ಷಿಸಿ. ವಿನಂತಿಯ ವಿಳಂಬದ ಜೊತೆಗೆ
ಆರಂಭದಿಂದ ಅಂತ್ಯದವರೆಗಿನ ಈವೆಂಟ್ ವಯಸ್ಸನ್ನೂ ಅಳೆಯಿರಿ.

ಸ್ಥಳೀಯ ಉದಾಹರಣೆಯು MCP ಗಡಿಯನ್ನಷ್ಟೇ ಪರೀಕ್ಷಿಸುತ್ತದೆ; ಅದು ನೇರ
Kafka/Pulsar ಸಂಪರ್ಕ, ಶಾಶ್ವತ ಮರುಚಲಾವಣೆ, ಕ್ಲೌಡ್ ನಿಯೋಜನೆ, ಥ್ರೂಪುಟ್ ಅಥವಾ ಸಂಪೂರ್ಣ ಈವೆಂಟ್-ಪ್ರಕ್ರಿಯೆ ವೇದಿಕೆಯನ್ನು
ಸ್ಥಾಪಿಸುವುದಿಲ್ಲ. ಒದಗಿಸಿದ ಬ್ರೋಕರ್‌ಗಳೊಂದಿಗೆ ಅವುಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ.

ವೈಫಲ್ಯದ ಟ್ರೇಸ್‌ಗಳು ಇನ್-ಮೆಮೊರಿ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗಳು ಮತ್ತು ನಕಲಿ ಗಡಿಯಾರವನ್ನು ಬಳಸುತ್ತವೆ. ಅವು ನಿಜವಾದ
ನೆಟ್‌ವರ್ಕ್ ಸಂಪರ್ಕ ಕಡಿತ, ಪ್ರಗತಿಯ ಮಧ್ಯದಲ್ಲಿ Streamable HTTP ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್ ತುಂಡಾಗುವುದು ಅಥವಾ
C# Tasks ಪ್ರಯೋಗಾಲಯವನ್ನು ತೋರಿಸುವುದಿಲ್ಲ.

## ಪರಿಶೀಲನೆ ಮತ್ತು ಮರುಪರಿಶೀಲನೆ

ಒಂದು ಟೂಲ್ ಕರೆಯ ಪ್ರಗತಿ ಸ್ಟ್ರೀಮ್ ಶಾಶ್ವತ ಬ್ರೋಕರ್ ಚಂದಾದಾರಿಕೆಯೇ?
ಇಲ್ಲ. ಅದು ಆ ವಿನಂತಿಗೆ ಸೇರಿದೆ; ಶಾಶ್ವತ ಮರುಚಲಾವಣೆ ಮತ್ತು ಚೆಕ್‌ಪಾಯಿಂಟ್‌ಗಳು ಪ್ರತ್ಯೇಕ
ಅಪ್ಲಿಕೇಶನ್ ಮತ್ತು ಬ್ರೋಕರ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ವಿಷಯಗಳು. ಸ್ಥಳೀಯ ಉದಾಹರಣೆಯು ಮಿತಿಗೊಳಿಸಿದ
ಕೃತಕ ಬ್ಯಾಚ್ ಅನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುತ್ತದೆ, ನೇರ ಈವೆಂಟ್‌ಗಳನ್ನಲ್ಲ.

ಸರ್ವರ್ ನಿಮ್ಮದನ್ನು ದೃಢೀಕರಿಸಿದೆ `tasks/cancel`. ಕೆಲಸ ನಿಂತಿದೆಯೇ?
ಅಗತ್ಯವಾಗಿ ಅಲ್ಲ. ರದ್ದತಿ ಸಹಕಾರದ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿರುವುದರಿಂದ, ಫಲಿತಾಂಶ
ಮುಖ್ಯವಾಗಿದ್ದರೆ ಪರಿಶೀಲಿಸುತ್ತಲೇ ಇರಿ. ನಿಮ್ಮ listen ಸ್ಟ್ರೀಮ್ ಸಂಪರ್ಕ ಕಳೆದುಕೊಂಡರೆ, ಮತ್ತೆ listen ಮಾಡಿ ಮತ್ತು ಮರುಓದಿ: ಹೊಸ
ಸ್ಟ್ರೀಮ್ ನೀವು ತಪ್ಪಿಸಿಕೊಂಡದ್ದನ್ನು ಮತ್ತೆ ತೋರಿಸುವುದಿಲ್ಲ.

## ಮುಂದೇನು

**ಹಿಂದಿನದು:** [ವೆಬ್ ಹುಡುಕಾಟ](../web-search-mcp/README.md) ·
**ಮುಂದಿನದು:** [ನೈಜ-ಸಮಯದ ವೆಬ್ ಹುಡುಕಾಟ](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->