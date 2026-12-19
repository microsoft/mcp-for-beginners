# Pagsubaybay at observability

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang CPython **3.13.17**, **mcp 2.3.0**, at opsyonal na Inspector **2.18.0**.
Magsimula sa telemetry na inilalabas na ng
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) at [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Maglaan ng 45–90 minuto, hindi kasama ang pag-setup at provisioning. Kumpletuhin ang
[pagsubok](../08-Testing/README.md); kailangan din ng opsyonal na cloud exercise ang
isang aprubadong Azure Monitor resource at isang hiwalay na na-configure na exporter.

## Mga layunin sa pagkatuto

- Planuhin ang integrasyon sa Application Insights.
- Magdisenyo ng mga log na may istruktura at isinasaalang-alang ang privacy.
- Mangolekta ng makabuluhang sukatan ng performance.
- Mag-configure ng mga alertong makabuluhan.
- Bumuo ng mga operational dashboard.
- Magtatag ng mga runbook para sa pag-troubleshoot ng insidente.

## Obserbahan ang lokal na daloy na naipatupad

Sinusukat ng wrapper ng operasyon ng tool ang lumipas na oras gamit ang isang monotonic clock at
nagsusulat ng matatag na pangalan ng tool at tagal sa stderr. Nagsusulat ang mga inaasahang pagkabigo ng uri ng pagkabigo
uri; ang mga adapter ng database/provider ay nagtatago ng mga pribadong detalye ng tugon mula sa
error na ipinapakita sa tool. Hindi kailanman inilalabas ng proseso ang mga diagnostic sa MCP stdout
channel.

`tool_finished` nangangahulugang natapos ang operasyon, **hindi** na nagtagumpay ito. Iugnay ang
sa `tool_failed` at resulta ng tool; huwag gamitin ang bilang ng mga natapos na event
bilang sukatan ng tagumpay. Dapat magtala ang isang production exporter ng tahasang may hangganang label ng
kinalabasan at ugnayan sa kahilingan sa iisang event/span.

Nagsusulat din ang tool ng ulat ng bilang ng mga row na na-sanitize (`sales_summary row_count=N`)
sa stderr sa pamamagitan ng parehong operator logger. Hindi ito nagpapadala ng mga notification ng log sa protocol
dahil hindi na ginagamit ang kakayahan sa pag-log ng MCP simula 2026-07-28.
Ang kahilingang nagbibigay ng `io.modelcontextprotocol/logLevel` metadata key
ay wala pa ring natatanggap, at walang binabago sa pag-log ng operator o nagtatatag ng
permanenteng estado ng pag-log.

Patakbuhin ang wire test para makita ang asal na ito. Kinukuha nito ang stderr ng server
at sinusuri kung JSON-RPC lang ang laman ng stdout:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Mga senyas ito para sa operasyon, hindi isang matibay na tindahan ng event na pang-audit o
independiyenteng patunay ng awtorisasyon. Huwag kailanman isama sa telemetry ang mga halaga ng SQL, hilaw na prompt,
vector, token, DSN, data ng customer, o sensitibong resulta ng tool.

## Idagdag ang Application Insights bilang tahasang pagsasanay

Ang **exporter** ay nagpapadala ng telemetry mula sa isang application patungo sa isang serbisyo ng observability.
Ang Application Insights ang serbisyo ng Azure na ginagamit sa opsyonal na pagsasanay na ito.
Ang **histogram** ay nagpapangkat ng mga sukat sa mga saklaw upang makatulong na ipakita ang distribusyon ng mga ito.

Para sa aprubadong Azure environment, sundin ang kasalukuyang
[gabay sa Azure Monitor OpenTelemetry Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Pumili at i-pin ang isang katugmang Azure Monitor distribution sa hiwalay at nasuring
pagbabago sa dependency, pagkatapos ay i-configure ito nang isang beses sa pagsisimula ng proseso. Hindi nag-i-install ng cloud exporter ang lokal na app na ito
o nagpapanggap na nakapagpadala na ito ng telemetry.

1. Tukuyin ang aprubadong Application Insights resource at patakaran sa pagpapanatili ng/access
   . Ibigay ang configuration ng exporter sa pamamagitan ng mga protektadong setting ng proseso.
1. Lagyan ng instrumentasyon ang pagpasok sa tool/paglabas, pagkuha ng koneksyon mula sa pool, pagpapatupad ng SQL, at mga tawag sa
   provider gamit ang parent/at child span. Huwag itala ang mga pahayag ng database o katawan ng kahilingan
   na may sensitibong halaga.
1. Iugnay ang mga lokal na event ng kinalabasan/at tagal sa mga counter at histogram na may may-hanggang
   tool/at status label. Huwag isama sa mga label ng metric ang mga ID ng store,/customer,/o produkto.
1. Tiyakin ang pagpapasa ng context sa magkakasabay na kahilingan at pagkansela; walang user
   o tenant context ang dapat manatiling nakakabit sa muling ginagamit na koneksyon/task.
1. Bumuo ng synthetic na tagumpay, tinanggihang store, timeout, at pagkabigo ng provider.
   Tiyakin ang pagtanggap, pagtatago ng sensitibong impormasyon, sampling, at gawi sa/shutdown kapag nagfa-flush.

Kailangan sa pagsasanay na ito ang pag-install at pag-configure ng exporter at pagkumpirma
na natatanggap ng Application Insights ang mga event. Sundin ang kasalukuyang API ng naka-install na
SDK/exporter sa halip na kopyahin ang haka-hakang instrumentasyon.

## Pumili ng mga metric na sumasagot sa mga tanong tungkol sa operasyon

| Tanong | Senyal | Suriin bago mag-alert |
| --- | --- | --- |
| Nakakatanggap ba ng mga ulat ang mga user? | Mga tawag ayon sa tool/kinalabasan at ratio ng error | Pinakamababang bilang ng kahilingan at nawawalang telemetry |
| Sobra ba ang karga ng database? | Paghihintay sa pool at tagal ng command | Bilang ng replica, maximum ng pool at limitasyon ng koneksyon sa DB |
| Bumabagal ba ang paghahanap? | Latency ng provider/429 at tagal ng query | Quota, laki ng vector corpus at plano ng index |
| Sinusubukan ba ang isang hangganan? | Tinanggihang store/token/mga event ng pinagmulan | Ugnayan at mga false positive nang hindi inilalantad ang mga lihim |
| Nagkaroon ba ng regresyon sa release? | Latency/paghahambing ng error ayon sa rebisyon | Magkatulad na halo ng kahilingan, tagal ng panahon at laki ng sample |

Dapat ipakita ng dashboard ang dami ng kahilingan, mga error, percentile ng latency, paghihintay sa database,
paglilimita ng provider, at rebisyon ng deployment. Ihiwalay ang walang aktibidad
sa kawalan ng telemetry. Gumamit ng mga baseline na sinukat at mga layunin sa antas ng serbisyo,
hindi mga inimbentong porsiyento/ng limitasyon ng latency na kinopya mula sa halimbawa.

## Bumuo ng maisasagawang runbook

Para sa bawat alerto, itala ang apektadong serbisyo, kalubhaan, may-ari, query para sa paunang pagsusuri,
ligtas na pag-iwas sa pinsala, ruta ng pag-escalate, at pagtiyak ng paggaling.

Para sa pagdami ng error sa tool, ihambing ang mga kinalabasan ng tool sa mga pagkabigo ng pool/at provider.
Para sa mababagal na tugon, paghiwa-hiwalayin ang pagkuha ng koneksyon mula sa pool, oras ng database, oras ng embedding,
at oras ng host/gateway. Kung may alalahanin sa isolation, limitahan ang access sa pamamagitan ng
aprubadong proseso at panatilihin ang ebidensiyang na-sanitize; huwag kailanman i-disable ang RLS para maibalik ang
availability.

Hindi dapat magmukhang maayos na walang aktibidad ang pagkabigo ng exporter. Subaybayan ang
export/at mga pagkabigo sa pag-flush nang magkahiwalay, at magtakda ng may hangganang patakaran sa pag-buffer para sa/pag-drop.
Dapat pinakamababa lang ang pribilehiyo at limitado ang pagpapanatili ng mga kredensyal para sa audit at monitoring.

## Pagsasanay

Kumuha ng lokal na matagumpay na ulat, tinanggihang store, at pagkabigo ng dependency
nang hindi itinatala ang mga pribadong argumento. Bumuo ng draft na dashboard at tuntunin ng alerto mula sa
mga field ng event na iyon. Para sa cloud exercise, obserbahan ang parehong synthetic na kaso
sa nilalayong resource.

Suriin ang iyong pagkaunawa: `tool_finished` kabilang dito ang matagumpay at nabigong
operasyon. Hindi ito sapat nang mag-isa bilang panukat ng tagumpay.

## Mga natutuhan mo

Kapaki-pakinabang ang telemetry kapag pinananatili nito ang mga hangganan ng kahilingan, privacy, at kahulugan ng
kinalabasan. [Nakaraan: deployment](../10-Deployment/README.md) |
[Susunod: pinakamahuhusay na kasanayan](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->