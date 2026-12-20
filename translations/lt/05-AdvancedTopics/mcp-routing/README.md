# Maršrutizuokite MCP įrankio užklausas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Python **3.13.17** ir `mcp` **2.3.0** modulio
[reikalavimų](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · Pažengusiems · Numatyta trukmė 60–120 min.**, neįskaitant aplinkos paruošimo, atsisiuntimų
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md)
ir paruoškite [vietinę testavimo aplinką](../README.md#run-and-validate).
Maršrutizavimas parenka paskirties vietą, kurioje apdorojama užklausa.
Kai paslauga pasiekia savo pajėgumų ribą, apkrovos valdymas pristabdo naują darbą arba jį atmeta.
Idempotentinę operaciją galima kartoti nesukeliant papildomo poveikio.

## Mokymosi tikslai

- Įgyvendinti turiniu pagrįstą maršrutizavimą į žinomas paslaugas.
- Atskirti taikomosios programos maršrutizavimą nuo HTTP metodo/ir pavadinimo maršrutizavimo.
- Planuoti apkrovos balansavimą naudojant terminus, būklės patikras ir apkrovos valdymą.
- Prieš parenkant galinę paslaugą, taikyti autorizavimą.

## Paleiskite pavyzdį

Šis [pažangusis serveris](../../../../05-AdvancedTopics/samples/advanced_server.py) pateikia
`route_query` įrankį per oficialų MCP SDK. Jo temų enumas parenka
vieną iš dviejų žinomų galinių paslaugų, `weather` arba `security`, ir grąžina tekstą bei
šaltinio identifikatorių. Nepalaikomos paskirties vietos atmetamos tikrinant schemą.

Iš `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klientas pateikia protokolo aptikimo informaciją ir fiktyvius dokumentus; jis neatlieka
iškvietimo `route_query`. Testas iškviečia šį įrankį su `security` ir patikrina, ar
rezultato `source` yra `security`; taip pat patikrina, ar savavališkas URL yra
atmetamas. Tikėkitės pytest sėkmingų/ir nesėkmingų testų suvestinės. Jei `mcp` negalima importuoti,
aktyvinkite aplinką, nurodytą [modulio sąrankoje](../README.md#run-and-validate).

Šis [Foundry tiltas](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
rodo, kaip modelis pasirenka šį įrankį, naudojant aiškų leidžiamų įrankių sąrašą ir patvirtinimą
prieš pagrindinei programai atliekant iškvietimą. Modelis negali pateikti savavališko
paskirties URL ar keisti leidžiamų įrankių sąrašo.

## Maršrutizavimo sluoksniai

| Sluoksnis | Atsakomybė |
| --- | --- |
| MCP HTTP transportas | Susieti `Mcp-Method`/`Mcp-Name` su operacija |
| Taikomosios programos politika | Tikrinti tapatybę, leidimus, įvestis ir paskirties vietas |
| Turinio maršrutizatorius | Parinkti tinkamą galinę paslaugą pagal prašomą temą |
| Apkrovos balansavimo priemonė | Pasirinkti veikiančią repliką iš autorizuotų galinių paslaugų |
| Teikėjo klientas | Apriboti užklausas; naudoti konkrečiai paslaugai skirtus kredencialus |

Maršrutizavimo antraštės nėra tapatybės patvirtinimas. Nenaudokite modelio sugeneruotų antraščių
politikai apeiti. Tema ar dokumento pavadinimas parenka kontekstą, o ne privilegijas.

## Saugiai išplėskite sprendimų priėmimą

Prieš diegdami modeliu pagrįstą klasifikatorių, naudokite aiškias maršrutizavimo taisykles.
Įvertinkite klasifikatoriaus klaidas, delsą ir kainą pagal pažymėtas užklausas. Jei
klasifikatorius negali užtikrintai parinkti, grąžinkite aiškų pranešimą, kad užklausa nepalaikoma,
arba paprašykite patikslinti užklausą per
[daugelio kelionių pirmyn ir atgal užklausą (MRTR)](../mcp-protocol-features/README.md). Per
MRTR serveris paprašo įvesties, o klientas pakartoja užklausą su atsakymu.
Nesiųskite neskelbtinų duomenų kitam teikėjui jiems apie tai nepranešę.

Autorizuotos galinės paslaugos viduje balansavimui naudokite išmatuotą eilės ilgį, delsą ir būklę.
Apribokite vienalaikių užklausų skaičių ir bandymus iš naujo; prieš perduodant valdymą kitai paslaugai įrankio iškvietimas, turintis išorinių
šalutinių poveikių, turi būti idempotentinis. Grandinės pertraukikliai turi pranešti
apie nepasiekiamą paslaugą, o ne pateikti išgalvotus rezultatus.

MCP nebeteikia protokolo sesijos ryšiui išlaikyti. Būtiną
būseną tarp iškvietimų saugokite autorizuotoje bendro naudojimo galinėje paslaugoje ir perduokite
[serverio sugeneruotą identifikatorių](../mcp-root-contexts/README.md). Aptikimo ir įrankių
katalogai neturi skirtis priklausomai nuo ryšio.

## Praktinė užduotis

Pridėkite trečią leidžiamą temą, tada išbandykite jos maršrutą ir savavališko URL atmetimą.
Sukurkite dviejų replikų galinę paslaugą ir nurodykite jos terminą,
vienalaikių užklausų ribą, būklės politiką ir bandymų iš naujo taisykles. Vietinis pavyzdys ne
matuoja apkrovos ir netikrina paskirstyto persijungimo į kitą paslaugą; prieš pasikliaudami tuo
išbandykite šiuos dalykus savo diegimo aplinkoje.

## Patikra ir apibendrinimas

Ar modelis šiame pavyzdyje gali pasirinkti savavališką galinės paslaugos URL? Ne. Įrankis
priima tik `weather` ir `security` temas. Maršrutizavimas parenka
paskirties vietą po politikos patikrų; pats maršrutizavimo pasirinkimas nėra autorizavimas.

## Kas toliau

**Ankstesnė:** [aiškus kontekstas](../mcp-root-contexts/README.md) ·
**Kita:** [tiesiogiai iškviesti modelį](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->