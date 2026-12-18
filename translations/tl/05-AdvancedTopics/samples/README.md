# Mga maisasagawang advanced na halimbawa ng MCP

Nakaayon ang mga halimbawang ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gamitin ang Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, at
`azure-ai-ml` **1.35.2**, kasama ang kumpletong mga naka-pin na bersyon sa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Gumagamit ang mga test ng `pytest` **9.2.0**.
Mga kahilingang may maraming round-trip (MRTR) para makahiling ang isang server ng input bago
muling subukan ng isang client ang operasyon gamit ang tugon.

Sundin ang [pag-setup ng module](../README.md#run-and-validate) upang gumawa at mag-activate ng
isang virtual environment. Mula sa `05-AdvancedTopics`, patakbuhin:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Pinagmulan | Aralin | Panlabas na serbisyo |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) at [client](../../../../05-AdvancedTopics/samples/advanced_client.py) | Mga context handle, pagruruta, media, progreso, resource, prompt, MRTR | Wala; mga pampublikong synthetic fixture |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Stateless Streamable HTTP, mga pagsusuri sa Host/at Origin | Wala; aritmetika lamang, lokal at walang pagpapatotoo |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adapter para sa limitadong stream at paglilinis | Wala; mga queue ng SDK na nasa proseso |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Direktang pagpapalit ng provider para sa Sampling | Naka-configure na deployment ng modelo sa Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Sinuring Azure ML job at tool para sa nakarehistrong modelo | Naka-configure na workspace, job, at modelo |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dalawang magkasalungat na agent at isang hurado na gumagamit ng magkakaparehong ebidensya ng MCP | Ipinasa na client ng provider |
| [Search server](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Apat na tool ng SerpAPI | SerpAPI key para sa live na pagpapatakbo |
| [Foundry bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Mga aprubadong tawag ng function ng agent sa pamamagitan ng modernong MCP | Naka-configure na proyekto sa Foundry |

Ginagaya ng mga test ang may bayad na/mga cloud provider sa hangganan ng mga ito, at hindi kailanman bilang production
fallback. Hindi sinusubukan ng mga lokal na test ang live na Azure/Foundry, SerpAPI, o
mga distributed broker; kailangan ng mga iyon ng nakahandang resource at kredensyal. Walang
lokal na test na pumasa ang nagpapahiwatig ng pahintulot o kapasidad sa cloud.

Ang pagkakaugnay ng pagkakakilanlan ng context server ay sa OS user na naglunsad nito, kaya angkop
lamang ito para sa lokal na stdio. Huwag itong ilantad bilang nakabahaging HTTP service. Gamitin ang
[halimbawa ng OAuth](../mcp-oauth2-demo/README.md) at
[gabay sa seguridad](../mcp-security/README.md) para sa mga protektadong remote resource.

Para sa mga API ng pinagbabatayang SDK, tingnan ang
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[pagtawag ng function sa Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
at ang [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Bumalik sa [indeks ng module](../README.md) upang pumili ng aralin at ng pagsasanay nito.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->