# Pritaikyti transportą nekeičiant MCP

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Python **3.13.17** ir oficialų `mcp` SDK **2.3.0**, nurodytą faile
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · Pažengusiesiems · Numatoma trukmė – 60–120 minučių**, neįskaitant aplinkos parengimo, atsisiuntimų,
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md)
ir paruoškite [vietinę testavimo aplinką](../README.md#run-and-validate).
Transportas perduoda MCP pranešimus tarp kliento ir serverio.
Nuodingas pranešimas – tai pranešimas, kurio apdorojimas nuolat nepavyksta ir kuriam reikia apgalvotos
tvarkymo strategijos, o ne nesibaigiančių pakartotinių bandymų.
Idempotentinę operaciją galima kartoti nesukeliant papildomo poveikio.
Serverio siunčiami įvykiai (SSE) yra būdas serveriui siųsti įvykius per HTTP.
JSON-RPC yra pranešimų formatas, naudojamas užklausoms ir atsakymams.
Kelių užklausų ciklo užklausa (MRTR) leidžia serveriui paprašyti įvesties, prieš klientui
pakartojant operaciją su atsakymu.

## Mokymosi tikslai

- Atskirkite JSON-RPC/MCP semantiką nuo transporto perdavimo mechanizmo.
- Įgyvendinkite riboto dydžio eiles, atsakymų susiejimą ir atšaukimo išteklių tvarkymą.
- Išsaugokite kiekvienos užklausos metaduomenis ir esamą aptikimo elgseną.
- Įvertinkite Event Grid/ir Event Hubs sprendinius neišgalvodami SDK sąsajų.
- Kai sąveikiam klientui reikia prisijungti, pirmenybę teikite standartiniams transportams.

## Paleiskite pavyzdį

Eilių [transporto pavyzdys](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstruoja
adapterio ribą. Jame naudojami vieši žemo lygio `Server` atgaliniai iškvietimai,
oficialaus SDK atminties srautai ir `ClientSession`.

Iš `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Eilių pavyzdyje pateikiamas `echo` įrankis ir išvedamas `Bounded queue transport`.
Testų ataskaitoje nurodoma, kiek jų pavyko/ir nepavyko. Jei `mcp` nepavyksta importuoti, aktyvinkite aplinką iš
modulio parengimo instrukcijų [modulio parengimo](../README.md#run-and-validate).

Dvi riboto dydžio vieno pranešimo eilės perduoda `SessionMessage` objektus tarp
kliento ir serverio. SDK tvarko užklausų ID, aptikimą, versijos metaduomenis,
schemas ir atsakymų apvalkalus. Adapteris paleidžia serverį užduočių
grupėje ir atšaukia bei/prijungia jį, kai ryšys uždaromas. Naudingosios apkrovos tikrinimas
apriboja atkartojamą įvestį iki 1 000 ženklų.

Tai nėra **mokomasis transportas viename procese,**, o ne tarpininko perdavimo formatas,
patvari eilė ar paskirstytasis autorizavimo mechanizmas. Jis neteigia užtikrinantis
ryšio su Event Grid, Event Hubs, Kafka ar Pulsar. Tikras tinklo adapteris
turi savarankiškai serializuoti ir tikrinti kadrus bei autentifikuoti ryšio dalyvius.

## Išsaugokite dabartinę sutartį

Kiekviena užklausa yra savarankiška; aptikimas nesukuria seanso.
Naudokite `server/discover`, kiekvienos užklausos versiją ir kliento galimybes, taip pat
`resultType` rezultatams. Stabilūs sąrašai apima esamas talpyklos užuominas. Transporto
pranešimo tapatybę laikykite atskirą nuo JSON-RPC užklausos ID.

Su pradine operacija susiekite užklausos apimties eigos ir diagnostikos pranešimus.
Grąžinkite MRTR `input_required` rezultatus ir apdorokite
kliento pakartotinę užklausą, užuot siuntę nepageidautinas atvirkštines RPC užklausas. Tikrinkite bet kokią
tęsinio būseną ir nedarykite išvadų apie autorizavimą pagal eilės skaidinį.

Patvaraus tarpininko bent vieno pristatymo garantija nereiškia, kad šalutinį poveikį turintis įrankis bus įvykdytas
tiksliai vieną kartą. Apibrėžkite taikomosios programos idempotentiškumą, dublikatų slopinimą, ribotą
saugojimo trukmę, terminus, atšaukimą ir nuodingų pranešimų tvarkymą. Pakartotinis pristatymas
po neaiškaus rezultato neturi nepastebimai du kartus įvykdyti mokamos operacijos.

## Standartinė HTTP alternatyva

HTTP [pavyzdyje](../../../../05-AdvancedTopics/samples/http_server.py) naudojamas oficialus Streamable HTTP
transportas ir vietinio ciklo Host/bei Origin tikrinimai. Paleiskite jį iš modulio katalogo:

```powershell
python samples\http_server.py
```

Dabartinėse POST užklausose pateikiami `Mcp-Method` ir `Mcp-Name` kai reikia.
`MCP-Protocol-Version` ir turinio metaduomenys turi sutapti. GET srautai, SSE įvykių
ID, `Last-Event-ID` pakartotinis pristatymas ir protokolo seanso antraštės nėra dabartinio
transporto dalis. Ilgalaikiai pakeitimų pranešimai siunčiami pasirinktinai įjungiamu
`subscriptions/listen` POST srautu.

Vietinis aritmetikos serveris sąmoningai neautentifikuojamas ir jame nėra
apsaugotų duomenų. Prieš [kurdamiprojektuojant](../mcp-oauth2-demo/README.md) apsaugotą nuotolinį diegimą, pasinaudokite
OAuth pavyzdžiu.

## Event Grid ir Event Hubs projektavimo užduotis

Standartinį MCP galinį punktą palikite prieigos krašte, o tarpininką naudokite už įrankio
nebent klientas ir serveris sąmoningai įgyvendina tą patį pasirinktinį
transportą. Taip išsaugomas klientų sąveikumas ir tarpininko pristatymo
semantika atskiriama nuo protokolo elgsenos.

Naudodami Event Grid nuspręskite, kaip žiniatinklio iškvietos priėmimas patvirtinamas atskirai nuo
įrankio užbaigimo, kaip aptinkami pasikartojantys įvykiai ir kur galima
gauti atsakymą. Naudodami Event Hubs apibrėžkite skaidinių raktus, vartotojų kontrolinius taškus,
rikiavimą ir saugojimo trukmę. Abiem atvejais naudokite valdomus kredencialus, mažiausiųjų
teisių principą, šifravimą, saugią telemetriją ir kiekvienos operacijos autorizavimą.

Išbandykite pristatymą ne eilės tvarka ir dublikatų pristatymą, per didelius pranešimus,
atšaukimą, pasibaigusio galiojimo užklausas ir prarastus atsakymus. Išmatuokite delsą ir eilės
gylį esant ribotai apkrovai. Eilių pavyzdžio testai neįrodo, kad veikia tiesioginis
Azure tarpininko pranešimų pristatymas, diegimas ar našumas; tam reikia parengtų
išteklių ir atskirų testų.

## Patikrinimas ir apibendrinimas

Ar eilių pavyzdyje, veikiančiame viename procese, užtikrinamas patvarus pristatymas? Ne. Jo riboto dydžio
eilės demonstruoja pranešimų apsikeitimą ir išteklių tvarkymą viename procese. Paskirstytam
adapteriui reikia atskirai patikrinti autentifikavimą, pristatymą ir pakartojimo
elgseną, kartu išsaugant MCP užklausų ir atsakymų sutartį.

## Nuorodos

- [Transporto reikalavimai](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Kas toliau

**Ankstesnė tema:** [konteksto inžinerija](../mcp-contextengineering/README.md) ·
**Kita tema:** [protokolo funkcijos](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->