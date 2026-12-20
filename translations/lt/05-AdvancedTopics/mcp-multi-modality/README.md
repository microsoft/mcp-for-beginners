# Grąžinkite multimodalinį MCP turinį

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Python **3.13.17** ir `mcp` **2.3.0**, nurodyta faile
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · Pažengusiesiems · Numatoma trukmė – 60–120 min.**, neįskaitant aplinkos paruošimo, atsisiuntimų,
ir debesijos išteklių paruošimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md),
tada paruoškite [vietinę testavimo aplinką](../README.md#run-and-validate).
Multimodalinis turinys apima tokius formatus kaip tekstas, vaizdai ir garsas.
MIME tipas nurodo turinio formatą, pavyzdžiui, `image/png`.
Serverio pusės užklausų klastojimas (SSRF) priverčia serverį gauti nenumatytą
tinklo adresą.
Impulsinio kodo moduliacija (PCM) garsą pateikia kaip skaitmeninių imčių seką.

## Mokymosi tikslai

- Atskirti vaizdų/ir garso perdavimą nuo modelio analizės ar generavimo.
- Iš vieno įrankio grąžinti kelis tipizuotus turinio blokus.
- Išsaugoti MIME tipus ir tikrinti duomenų turinio dydį bei kilmę.
- Sukurti prieinamą tekstinį netekstinės išvesties aprašą.

## Paleiskite pavyzdį

Faile `media_preview` esantis įrankis [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
grąžina tikrą `CallToolResult` su tekstu, base64 koduotu PNG vaizdu ir
trumpu PCM WAV failu. SDK serializuoja `mimeType` ir privalomą
`resultType: "complete"` lauką.

Medija aiškiai yra **sintetinė**: vieno pikselio vaizdas ir 0,1 sekundės
tylos. Tai nereiškia, kad atliktas vaizdo supratimas, kalbos atpažinimas ar tiesioginis
tiekėjo generavimas. Pridedamame tekste tiksliai aprašyta tai, kas buvo grąžinta.

Iš `05-AdvancedTopics`, paleiskite:

```powershell
python -m pytest tests\test_advanced.py -q
```

Oficialus SDK klientas iškviečia įrankį; testas iškoduoja grąžintą vaizdą
ir WAV failą, patikrina PNG signatūrą ir nuskaito garso kadrų skaičių. Norėdami
interaktyviai išbandyti serverį, sukonfigūruokite MCP pagrindinę programą taip, kad ji paleistų
`samples\advanced_server.py` naudodama tą pačią Python aplinką.
Tikėkitės pytest sėkmės/ir nesėkmės suvestinės; sėkmingas testas patvirtina šios fikstūros
duomenų turinį, o ne tai, kad modelis jį supranta. Jei `mcp` nepavyksta importuoti,
aktyvinkite aplinką, paruoštą [modulio parengimo instrukcijose](../README.md#run-and-validate).

## Analizės ir generavimo ribos

MCP turinio blokai perduoda tipizuotus duomenis. Tiekėjas vis tiek turi atlikti vaizdų
analizę, transkripciją arba sintezę. Naudokite sukonfigūruotą diegimo aplinką, kuri
palaiko šį modalumą ir jo dokumentuotą API. Nemanykite, kad bet kuris pokalbių ar
Responses modelis palaiko garso ar vaizdų generavimą.

Pamokoje [apie tiesioginį tiekėją](../mcp-sampling/README.md) parodoma kredencialų
izoliacija ir tiekėjo įterpimas naudojant išbandytą teksto generavimo įrankį. Taikykite
šias ribas, kai pridedate medijos tiekėją: išbandykite tikslų užklausos formatą,
modelio/diegimo aplinkos galimybes, atsakymo konvertavimą ir klaidų apdorojimą. Vietinis
pavyzdys netikrina tiesioginės vaizdų ar garso analizės ir generavimo; tam
reikia sukonfigūruoto tiekėjo.

## Saugumas ir patogumas

Įtraukite palaikomus MIME tipus į leidžiamų sąrašą ir iškoduokite/duomenų turinį prieš apdorojimą.
Nustatykite koduoto duomenų turinio dydžio, iškoduotų matmenų, garso trukmės ir tiekėjo
išlaidų ribas. Neįkelkite savavališkų kelių failų ir neatidarykite modelio pateiktų medijos URL adresų be
autorizacijos ir SSRF apsaugos priemonių. Jei reikia pagal jūsų diegimo aplinką, nuskaitykite nepatikimus kodekus arba juos izoliuokite.
atsižvelgdami į savo diegimo aplinką.

Įterptą tekstą ir transkribuotą kalbą laikykite nepatikima įvestimi. Juose gali būti
instrukcijų, tačiau jos nepakeičia programos politikos.
Nelaikykite jautrios medijos žurnaluose ir prieš siųsdami ją išoriniam tiekėjui gaukite sutikimą. Grąžinkite prasmingą tekstinį aprašą ir, jei taikoma, išsaugokite šaltinio
priskyrimą bei laiko žymas.
kai taikoma.

## Praktinė užduotis

Pakeiskite sintetinį vaizdą vietiniu, leidžiamų sąraše esančiu pavyzdiniu failu. Pridėkite dydžio
ribą ir netinkamo duomenų turinio bei MIME tipo testus. Tada suprojektuokite
tiekėjo teikiamą transkripcijos įrankį, kuriam būtų aiškiai nustatyti duomenų saugojimo ir patvirtinimo
reikalavimai; nevadinkite jo patikrintu, kol neišbandėte veikiančios API.

## Patikrinkite ir apibendrinkite

Ar gavus PNG turinio bloką reiškia, kad modelis interpretavo vaizdą? Ne.
MCP perduoda tipizuotą turinį; analizę atlieka atskiras modelis arba
tiekėjas. Pavyzdį sudaro vienas sintetinis pikselis, tyla ir juos aprašantis
tekstinis aprašas.

## Kas toliau

**Ankstesnė:** [integracija](../mcp-integration/README.md) ·
**Kita:** [aiškus kontekstas](../mcp-root-contexts/README.md).
Norėdami pakartoti autorizacijos temas, peržiūrėkite [3 etapo OAuth pamoką](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->