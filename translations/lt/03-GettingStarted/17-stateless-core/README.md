# Būsenos neturinčios užklausos ir aiškūs deskriptoriai

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sukurkite krepšelį serveryje A, tada pridėkite dokumentą serveryje B. Paprastas
apkrovos balansavimo šliuzas pakaitomis nukreipia užklausas, bet nenaudoja nuolatinio maršrutizavimo. Krepšelis yra
programos duomenys, o ne protokolo seansas.

## Mokymosi tikslai

- Aptikti serverį per STDIO ir pasirinkti palaikomą protokolo versiją.
- Siųsti nepriklausomus užklausos metaduomenis ir atitinkamas HTTP maršrutizavimo antraštes.
- Perduoti serverio sukurtą deskriptorių tarp iškvietimų ir autorizuoti kiekvieną jo naudojimą.
- Vietoj Roots perduoti dokumento argumentą iš leidžiamų reikšmių sąrašo.
- Stebėkite `resultType`, privačios podėlio užuominos ir versijų klaidos perduodant duomenis.

## Būtinosios sąlygos

Užbaikite [pirmąjį savo serverį](../01-first-server/README.md) ir
[pirmąjį savo klientą](../02-client/README.md). Pasirinkite vieną vietinį diegimą:

| Kalba | Vykdymo aplinka | Prisegta SDK versija | Instrukcijos |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python sprendimas](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Moduliniai paketai 2.4.0; Node adapteris 2.1.2 | [TypeScript sprendimas](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` ir ASP.NET Core integracija 2.4.1 | [C# sprendimas](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (modernioji API) | [Java sprendimas](solution/java/README.md) |
| Rust | Rust 1.100.1, edition 2024 | `rmcp` 3.12.1 | [Rust sprendimas](solution/rust/README.md) |

Nereikia debesijos išteklių, modelio API ar privačių prisijungimo duomenų. Pirmieji
stabilūs palaikomi SDK leidimai aprašyti
[minimalių palaikomų versijų lentelėje](../../working/mcp-2026-07-28-migration.md#sdk-support).
Šiuose pavyzdžiuose naudojamos naujesnės saugyklos tikslinės versijos, o ne grąžinama prie tų minimalių
versijų. Visi penki serveriai išlaiko tuos pačius `test_protocol.py` ir
`test_transcript.py` perduodamų duomenų patikrinimus. Java ir Rust realizacijos apima tik pagrindinius
mainus: aptikimą, kiekvienos užklausos `_meta`, `-32022`, išdėstytą `tools/list`,
ir krepšelio deskriptorių. Jų README failuose nurodyta, ko jos neapima.

## Atlikite užduotį

Pasirinkto sprendimo aplanke vykdykite jo sąrankos komandas. Pirmiausia paleiskite klientą:
jis paleidžia tikrą STDIO serverį ir patikrina aptikimą, užuot daręs prielaidą, kad
paketo versijos prisegimas įrodo suderinamumą. HTTP režimu paleiskite serverį viename terminale,
o klientą paleiskite kito terminalo lange naudodami `--url http://127.0.0.1:8017/mcp` .

HTTP programa viename procese paleidžia du nepriklausomus MCP klausytojus ir šliuzą.
Abu klausytojai naudoja bendrą riboto dydžio programos saugyklą. Programa išveda:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klientas sukuria krepšelį ir perduoda nenuspėjamą jo `basket_id` į
`add_document` su `document: "guide"`. Išvestyje yra `guide`; Python taip pat
išveda `Created on A; continued on B` (tvarką galima sukeisti vietomis).
Protokolo testai patvirtina, kad visomis kalbomis kūrimo ir tęsinio užklausos pasiekia skirtingas
replikas.

Kiekviena HTTP užklausa turi `Mcp-Method`, `MCP-Protocol-Version`, o jei naudojama
`tools/call`, `Mcp-Name`. Šliuzas išsaugo šias antraštes; SDK jas patikrina
pagal JSON-RPC apvalkalą. Metaduomenyse yra protokolo versija, kliento
galimybės ir kliento informacija kiekvieno **iškvietimo** metu.

## Svarbios ribos

> [!WARNING]
> Viešosios eilutės `Bearer local-alice` ir `Bearer local-bob` yra mokomosios
> tapatybės, o ne gamybinio autentifikavimo priemonės. Bet kuris vietinis naudotojas, jas žinantis, gali
> apsimesti bet kuria iš šių tapatybių. Visi klausytojai susiejami su cikline sąsaja, riboja Host
> antraštes ir priima tik `http` Origin antraštes, skirtas `localhost` arba `127.0.0.1`.
> Tušti, netaisyklingi ir kiti Origin atmetami. Neatskleiskite šių galinių taškų ir nenukreipkite į juos srauto.
> Neatskleiskite šių galinių taškų ir nenukreipkite į juos srauto.

STDIO proceso riba užtikrina fiksuotą tapatybę `local-process`.
Nei `clientInfo` nei įrankio argumentas nenustato tapatybės. Nežinomas
HTTP mokomasis prisijungimo duomuo atmetamas dar prieš SDK apdorojimo funkciją.

Krepšelis priklauso jį sukūrusiam naudotojui, nustoja galioti po penkių minučių ir jame yra tik
leidžiamų dokumentų raktai. Kita tapatybė negali jo naudoti. Įsivaizduokite, kad
`basket_id` yra pretenzijos bilietas, o ne raktas į svetimą krepšelį: jis nurodo
serveriui, apie kurį krepšelį kalbate, bet neįrodo, kad galite juo naudotis. Serveris
kiekvieno iškvietimo metu patikrina skambinančiojo tapatybę pagal krepšelio savininką.
`../private.txt`
nėra kelias, kurį galima atverti, o tik nežinomas raktas. Pakartotinai pridėjus elementą, dublikatų neatsiranda. Saugykloje telpa daugiausia 100 galiojančių krepšelių, o paleidus iš naujo ji ištuštinama.
Saugykloje telpa daugiausia 100 galiojančių krepšelių, o paleidus iš naujo ji ištuštinama.

Tai **nėra** paskirstytojo nuolatinio saugojimo pavyzdys: atskiriems procesams reikėtų
bendros duomenų bazės su atomine autorizacija ir atnaujinimais. Deskriptoriaus sukūrimas
nėra idempotentinis; nebandykite jo aklai pakartotinai sukurti, jei atsakymas negautas.

## Stebėkite suderinamumą, podėliavimą ir klaidas

Įprasti rezultatai turi `resultType: "complete"`. Aptikimo/sąrašo rezultatuose pateikiamos
SDK podėlio užuominos; šiame pratime įrankių sąrašai paliekami ties `ttlMs: 0`,
`cacheScope: "private"`. Podėlis neįgyvendinamas ir neteigiama, kad podėlio pataikymo
izoliavimas užtikrinamas. Niekada nebendrinkite konkrečiam iškvietėjui skirtų podėlio duomenų vien todėl, kad
metodo pavadinimas sutampa.

Testai naujame STDIO procese siunčia nepalaikomą versiją ir tikisi
`-32022`, tada parodo galiojančią HTTP užklausą po versijos atmetimo.
Python klientas papildomai tiesiogiai parodo šį tik skaitymo atkūrimo veiksmą.
TypeScript automatinis derinimas leidžia tik `2026-07-28`; C# naudoja šią versiją.
Nė viena realizacija nepersijungia tyliai į senąją sąsają.

Tie patys testai tikrina stabilią įrankių tvarką, trūkstamus metaduomenis (`-32602`),
ir nesutampančias pavadintas antraštes (`-32020`), privačią nuosavybę, neleidžiamus dokumentų
raktus, pakartotinius pridėjimus ir tikrųjų SDK klientų HTTP metaduomenis. Skaidrus
testavimo įrašymo įrenginys persiunčia užklausas tikriesiems SDK serveriams; jis nepakeičia
MCP serverio imitacija. Atskiri dalimis perduodami užklausų duomenys per šliuzą keliauja tiesiogiai, be įrašymo įrenginio. Buferizuodamas užklausą, TypeScript
šliuzas pašalina gaunamos užklausos kadravimo antraštes, kad
suformuotų kito perėjimo kadrus. `fetch` suformuotų kito perėjimo kadrus.

## Inspector ir šaltinių kilmė

Naudokite kalbos README nurodytas Inspector 2.18.0 komandas. Aiškiai pasirinkite šiuolaikinį režimą,
nes pagal numatytuosius nustatymus Inspector naudoja senąjį režimą. `tools/list` turėtų rodyti
`create_basket` ir `add_document`; `tools/call create_basket` grąžina deskriptorių.
Inspector komanda paleidžia naują STDIO procesą, todėl deskriptorius neišlieka
atskirose CLI komandose. Šiam procesui naudokite SDK klientą arba testus.

Šaltiniai, kuriais pagrįsta API:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` ir
  `src/mcp/server/mcpserver/server.py`
  ([leidimo](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([šaltinis](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([šaltinis](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Žr. [versijų kūrimo taisykles](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
ir [nebenaudojamų funkcijų registrą](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Užfiksuoti paleidimai ir apribojimai pateikti [migravimo ataskaitoje](../../working/mcp-2026-07-28-migration.md).

## Kas toliau

Tęskite nuo temos [naudotojo įvestis per kelis apsikeitimus](../18-multi-round-trip/README.md),
grįžkite į [modulio mokymosi kelią](../README.md#your-learning-path)arba nagrinėkite
[tiesioginio ryšio su teikėju klientus](../03-llm-client/README.md) modelio integravimui.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->