# Iruta ang mga kahilingan sa tool ng MCP

Para sa araling ito, gamitin ang [Espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gamitin ang Python **3.13.17** at `mcp` **2.3.0** mula sa
[mga kinakailangan](../../../../05-AdvancedTopics/requirements.txt).

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang setup, mga download,
at provisioning sa cloud. Kumpletuhin ang [Modyul 09](../../09-CaseStudy/README.md)
at ihanda ang [lokal na kapaligiran ng pagsubok](../README.md#run-and-validate).
Pinipili ng pagruruta ang destinasyong hahawak sa isang kahilingan.
Pinapabagal o tinatanggihan ng backpressure ang mga bagong gawain kapag naabot na ng isang serbisyo ang kapasidad nito.
Maaaring ulitin ang isang idempotent na operasyon nang hindi nagdudulot ng karagdagang epekto.

## Mga layunin sa pagkatuto

- Magpatupad ng pagruruta batay sa nilalaman patungo sa mga kilalang serbisyo.
- Ihiwalay ang pagruruta ng application sa pagruruta batay sa pangalan ng/HTTP method.
- Magplano ng load balancing gamit ang mga deadline, pagsusuri sa kalusugan, at backpressure.
- Ilapat ang awtorisasyon bago pumili ng backend.

## Patakbuhin ang halimbawa

Ang [advanced na server](../../../../05-AdvancedTopics/samples/advanced_server.py) naglalantad sa
`route_query` tool sa pamamagitan ng opisyal na MCP SDK nito. Pinipili ng enum ng topic ang
isa sa dalawang kilalang backend, `weather` o `security`, at ibinabalik ang parehong teksto at
isang source identifier. Bumibigo sa validation ng schema ang mga hindi sinusuportahang destinasyon.

Mula sa `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Ipinapakita ng client ang protocol discovery at ang mga dokumento ng fixture; hindi nito
tinatawag `route_query`. Tinatawag ng test ang tool na iyon gamit ang `security` at sinusuri kung
ang `source` ay `security`; sinusuri rin nito kung ang isang arbitraryong URL ay
tinatanggihan. Asahan ang buod ng mga pagpasa/at pagkabigo ng pytest. Kung `mcp` hindi ma-import ang
i-activate ang kapaligiran sa [setup ng module](../README.md#run-and-validate).

Ang [Foundry bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
ay nagpapakita ng modelong pumipili sa tool na ito, na may tahasang allowlist at pag-apruba
bago isagawa ng host ang pagtawag. Hindi makakapagbigay ang modelo ng arbitraryong
destination URL o makakapagbago kung aling mga tool ang pinapayagan.

## Mga layer ng pagruruta

| Layer | Responsibilidad |
| --- | --- |
| MCP HTTP transport | Itugma `Mcp-Method`/`Mcp-Name` sa operasyon |
| Patakaran ng application | Suriin ang pagkakakilanlan, mga pahintulot, input, at mga destinasyon |
| Content router | Pumili ng kwalipikadong backend para sa hiniling na topic |
| Load balancer | Pumili ng malusog na replica sa loob ng awtorisadong backend |
| Client ng provider | Limitahan ang mga request; gumamit ng mga credential na partikular sa serbisyo |

Hindi patunay ng pagkakakilanlan ang mga routing header. Huwag gumamit ng mga header na ginawa ng modelo
upang lampasan ang patakaran. Konteksto ang pinipili ng topic o pangalan ng dokumento, hindi mga pribilehiyo.

## Ligtas na palakihin ang pagpapasya

Gumamit ng tahasang mga panuntunan sa pagruruta bago magpakilala ng classifier na batay sa modelo.
Sukatin ang error ng classifier, latency, at gastos kumpara sa mga query na may label. Kung hindi
makapili nang may kumpiyansa ang classifier, magbalik ng tahasang hindi sinusuportahang kahilingan
o humingi ng paglilinaw sa pamamagitan ng isang
[kahilingang may maraming round trip (MRTR)](../mcp-protocol-features/README.md). Sa isang
MRTR, humihingi ng input ang server at muling sumusubok ang client gamit ang tugon.
Huwag tahimik na magpadala ng sensitibong data sa ibang provider.

Sa loob ng awtorisadong backend, gumamit ng nasukat na queue depth, latency, at kalusugan
para sa balancing. Limitahan ang concurrency at mga retry; kailangan ng idempotency ang isang tool invocation na may mga panlabas na
side effect bago ang failover. Dapat iulat ng mga circuit breaker
ang hindi available na serbisyo, sa halip na magbalik ng mga inimbentong resulta.

Hindi na nagbibigay ang MCP ng protocol session para sa affinity. Ilagay ang kinakailangang
state sa pagitan ng mga pagtawag sa isang awtorisadong shared backend at ipasa ang isang
[handle na ginawa ng server](../mcp-root-contexts/README.md). Hindi dapat mag-iba ang mga discovery at tool
catalog depende sa koneksyon.

## Pagsasanay

Magdagdag ng ikatlong topic sa allowlist, pagkatapos ay subukan ang ruta nito at ang pagtanggi sa isang
arbitraryong URL. Magdisenyo ng backend na may dalawang replica at tukuyin ang deadline nito,
concurrency cap, patakaran sa kalusugan, at mga panuntunan sa retry. Hindi sinusukat ng lokal na halimbawa ang load o sinusubukan ang
distributed failover; subukan ang mga iyon sa iyong deployment
bago umasa sa mga ito.

## Suriin at balikan

Maaari bang pumili ang modelo ng arbitraryong backend URL sa halimbawang ito? Hindi. Tanging ang
mga `weather` at `security` topic lang ang tinatanggap. Pinipili ng pagruruta ang isang
destinasyon matapos suriin ang patakaran; hindi awtorisasyon ang mismong pagpili ng ruta.

## Ano ang susunod

**Nakaraan:** [tahasang konteksto](../mcp-root-contexts/README.md) ·
**Susunod:** [direktang tumawag sa isang modelo](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->