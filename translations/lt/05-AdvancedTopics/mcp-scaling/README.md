# Mastelio keitimas būsenos neturinčiai MCP programai

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Paleidžiamuose pavyzdžiuose naudojama Python **3.13.17**, `mcp` **2.3.0**, ir modulio
[užfiksuotos priklausomybės](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · Pažengusiems · Numatyta trukmė – 60–120 minučių**, neįskaitant parengimo, atsisiuntimų,
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md)
ir paruoškite [vietinę testavimo aplinką](../README.md#run-and-validate).
Mastelio didinimas padidina pajėgumą pridedant išteklių arba paslaugos kopijų (replikų).
Pavyzdžiui, p95 delsa yra atsakymo laikas, per kurį arba greičiau įvykdoma 95 %
išmatuotų užklausų.
Galiojimo laikas (TTL) yra laikotarpis, kurį talpykloje esantį rezultatą galima naudoti pakartotinai.
Idempotentinę operaciją galima kartoti nesukeliant papildomo poveikio.
Serverio siunčiami įvykiai (SSE) perduoda serverio įvykius per HTTP. JSON-RPC yra
pranešimų formatas, naudojamas užklausoms ir atsakymams.

## Mokymosi tikslai

- Mastelinkite replikas nepasikliaudami MCP ryšio būsena.
- Apribokite CPU, I/O, lygiagretumą ir teikėjo išlaidas.
- Naudokite talpyklos užuominas neperžengdami autorizavimo ribų.
- Sukurkite gedimų valdymo strategiją ir matuokite pralaidumą bei didžiausių delsų reikšmes.

## Pradėkite nuo tikrojo protokolo

Naudokite [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Jis pateikia aritmetinį
įrankį, naudoja Streamable HTTP ir
susieja tik su grįžtamojo ryšio sąsaja, tikrindamas Host ir Origin.

Iš `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

serveris klausosi `http://127.0.0.1:8000` ir veikia, kol
paspausite Ctrl+C. Vien tai, kad procesas veikia, mastelio didinimo neįrodo. Jei
prievadas jau naudojamas, sustabdykite kitą vietinę tarnybą arba pasirinkite laisvą prievadą
pavyzdžio kopijoje prieš bandydami dar kartą.

Tai viešų duomenų **vietinis bandomasis pavyzdys**, o ne autentifikuotas diegimas.
Apsaugotiems darbo krūviams pradėkite nuo
[OAuth pavyzdžio](../mcp-oauth2-demo/README.md) ir
[saugos reikalavimų](../mcp-security/README.md) prieš suteikdami paslaugai išorinę prieigą.

## Horizontalusis ir vertikalusis mastelio keitimas

Kiekvienoje dabartinėje užklausoje pateikiama protokolo versija ir kliento galimybės;
nėra inicijavimo patvirtinimo seanso ar `Mcp-Session-Id`. Būsenos neturinčios
replikos gali aptarnauti nepriklausomas užklausas. Atradimas nesukuria prilipdytos sesijos
kūrimo, o katalogų sąrašai nesiskiria pagal ryšį.

Programos būseną laikykite autorizuotoje bendro naudojimo tarnyboje, nurodomoje
aiškiais serverio išduotais identifikatoriais.
[Konteksto fikstūra](../../../../05-AdvancedTopics/samples/advanced_server.py) sąmoningai saugo savo
trumpalaikius identifikatorius viename procese: ji parodo nuosavybę ir galiojimo pabaigą,
**o ne** paskirstytą saugyklą. Perkėlus ją už apkrovos balansavimo priemonės, bet
nepakeitus šios saugyklos, identifikatoriai kitose replikose būtų nepasiekiami.

Vertikaliajam mastelio didinimui pakartotinai naudokite teikėjų ryšius, pasirūpinkite, kad I//O operacijos reaguotų į atšaukimą,
venkite blokuoti įvykių ciklą ir apribokite kiekvieno iškvietimo darbą. Paieškos serveris
pakartotinai naudoja vieną HTTP klientą; `stream_observations` priima tik 1–10 įrašų.
Intensyvioms CPU užduotims naudokite apribotą darbuotojų telkinį, o ne kurkite neribotą
užduočių skaičių.

## Talpyklos naudojimas

Atradimo rezultatuose, sąrašuose ir išteklių nuskaitymo atsakymuose pateikiami `ttlMs` ir `cacheScope`.
Laikykitės nulio TTL reikšmės ir atskirkite viešus talpyklos duomenis nuo privačių.
Apsaugoto turinio talpyklos raktuose turi būti autorizavimo kontekstas ir
atitinkami parametrai; vien bendro URI nepakanka.

Grąžinkite įrankius stabilia tvarka ir sąmoningai anuliuokite talpyklos duomenis.
Niekada nelaikykite aukštesnio lygio sistemos skirtajam laikui pasibaigus ar įvykus autorizavimo klaidai tuščio
sėkmingo rezultato. Laikykitės teikėjo duomenų aktualumo ir licencijos sąlygų.

## Patikimumas ir stebimumas

Nustatykite galutinius terminus visam apdorojimui ir kiekvienam teikėjui atskirai. Apribokite pakartotinius bandymus, prireikus pridėkite atsitiktinį poslinkį
ir pakartotinai vykdomiems šalutiniams poveikiams reikalaukite programos lygmens idempotentiškumo.
Atsijungęs atsakymas neįrodo, kad operacija nebuvo įvykdyta.
SSE įvykių ID ir `Last-Event-ID` pakartotinis pristatymas nėra dabartinio
transporto dalis; išsiųskite tinkamą užklausą iš naujo su nauju JSON-RPC ID.

Matuokite užklausų dažnį, klaidų dažnį, eilės gylį, išteklių naudojimą ir p50/p95/p99
delsą. Į telemetriją neįtraukite prieigos raktų ir privačių įrankių duomenų. Atskirkite
užklausų priėmimo, teikėjo ir protokolo klaidas.

## Bandymas ir įrodymai

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Tai funkciniai patikrinimai, o ne pajėgumo etaloninis testas. Sukurkite apkrovos testą
su fiksuotu darbo krūviu, lygiagretumo riba, tiksliniu atsako laiku ir gedimų biudžetu.
Vykdykite jį su dviem apsaugotomis replikomis ir bendra konteksto saugykla. Vietiniai
patikrinimai neįrodo paskirstytos apkrovos, automatinio mastelio keitimo ar debesijos perjungimo į rezervinę sistemą; tam
reikia parengto diegimo ir matavimų.

## Patikrinkite ir apibendrinkite

Ar dvi replikos gali saugiai bendrai naudoti šios fikstūros konteksto identifikatorius, kaip parašyta? Ne.
Identifikatoriai laikomi viename procese. Kelių replikų diegimui reikia
autorizuotos bendros saugyklos, kiekvieno naudojimo patikrų ir išmatuoto pajėgumo, o ne
prielaidos, kad funkciniai testai įrodo pralaidumo tikslą.

## Kas toliau

**Ankstesnis:** [iškviesti modelį tiesiogiai](../mcp-sampling/README.md) ·
**Kitas:** [sauga](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->