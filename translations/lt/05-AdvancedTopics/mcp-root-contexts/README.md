# Aiškiai perduodamas kontekstas ir serverio sukurti identifikatoriai

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pavyzdyje naudojama Python **3.13.17** ir oficialusis `mcp` SDK **2.3.0**.

**5 etapas · Pažengusiems · Numatoma trukmė: 60–120 min.**, neįskaitant sąrankos, atsisiuntimų,
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md)
ir paruoškite [vietinę testavimo aplinką](../README.md#run-and-validate).
Identifikatorius yra nepermatomas identifikatorius, naudojamas serverio saugomai būsenai nurodyti. OS reiškia
operacinė sistema.

## Mokymosi tikslai

- Aiškiai perduoti kontekstą įrankių argumentais ir išteklių URI.
- Atskirti konteksto pasirinkimą nuo leidimo pasiekti duomenis.
- Sukurti, naudoti, nustatyti galiojimo pabaigą ir atšaukti nepermatomą konteksto identifikatorių.
- Kurti kelių iškvietimų būseną nenaudojant protokolo sesijų.

## Kodėl tai pakeičia Roots

Programai dažnai reikia, kad keli iškvietimai nurodytų tą patį dokumentą. Tam
nereikia, kad klientas skelbtų failų sistemos šakninius katalogus ar serveris įsimintų
inicijuotą ryšį. Pasirinkite vieną iš trijų šiuo metu naudojamų šablonų:

| Reikalavimas | Šablonas |
| --- | --- |
| Nedidelis kontekstas | Perduoti leidžiamą dokumento pavadinimą kaip argumentą |
| Pasiekiamas turinys | Skaityti `lesson://documents/weather` |
| Kelių iškvietimų būsena | Perduoti serverio sukurtą nepermatomą identifikatorių kaip argumentą |

Ne URI, ne identifikatorius nenulemia prieigos teisių. Pateiktas failų sistemos
kelias nesuteikia leidimo skaityti tame kelyje esančio failo.

## Paleiskite pavyzdį

Iš `05-AdvancedTopics`, įdiekite [užfiksuotą priklausomybių sąrašą](../../../../05-AdvancedTopics/requirements.txt)
virtualiojoje aplinkoje, tada paleiskite:

```powershell
python samples\advanced_client.py
```

Šis [serveris](../../../../05-AdvancedTopics/samples/advanced_server.py) naudoja nedidelį viešų dokumentų
leidžiamų sąrašą, užuot priėmęs bet kokį failų sistemos kelią. Šis
[klientas](../../../../05-AdvancedTopics/samples/advanced_client.py) atveria `weather`, perduoda gautą
identifikatorių į `read_context`ir uždaro jį `finally` bloke. Jis naudoja
`Client(..., mode="2026-07-28")`; inicijavimo rankos paspaudimo nėra.

Serveris `ContextStore` susieja kiekvieną identifikatorių su vietiniu OS naudotoju, nustato jo galiojimo trukmę
iki 60 sekundžių ir kiekvieno skaitymo metu iš naujo patikrina dokumentų leidžiamų sąrašą. Atšaukus
identifikatorių, jis pašalinamas. Nežinomi, nebegaliojantys, kitam savininkui priklausantys ir atšaukti identifikatoriai sukelia
tą pačią klaidą, kad iškvietėjai negalėtų nustatyti, ar identifikatorius priklauso kitam naudotojui.

Tai yra **tik stdio naudojantis konteksto pavyzdys**. Jo susiejimas su OS naudotoju tinka
vietoje paleistam antriniam procesui, bet ne bendram nuotoliniam HTTP serveriui. Įdiegta
versija turi gauti pagrindinį subjektą iš patvirtintos autentifikavimo tarpinės programinės įrangos,
o ne iš įrankio argumento, kliento metaduomenų ar savavališkos užklausos antraštės.
Jei kelioms kopijoms reikia bendrų identifikatorių, saugokite juos bendroje autorizuotoje saugykloje.
Net jei identifikatoriaus neįmanoma nuspėti kriptografiniais metodais, vis tiek
nustatykite galiojimo pabaigą ir tikrinkite teises atliekant kiekvieną operaciją.

## Įrodykite, kad iškvietėjo A identifikatorius iškvietėjui B neleidžia pasiekti duomenų

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` V
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) du klientai tame pačiame procese
veikia su vienu bendru `ContextStore`, naudodami subjektus `alice` ir `bob`,
ir susitaria dėl `2026-07-28`. Alisa atveria kontekstą ir gauna identifikatorių. Bobas
pakartoja tiksliai tą patį identifikatorių ir gauna tokią pačią `Context unavailable` klaidą kaip ir
suklastoto identifikatoriaus atveju, todėl klaida neatskleidžia, kad identifikatorius egzistuoja. Bobo
`close_context` taip pat nepavyksta, o Alisa vis tiek gali skaityti. Pašalinkite
`entry.principal != principal` patikrą iš `ContextStore.read` ir šis testas
nepavyks. Identifikatorius nurodo būseną, bet niekada nesuteikia iškvietėjui teisių.

## MRTR nėra sesija

Kai įrankiui reikia daugiau nejautrios informacijos, grąžinkite `InputRequiredResult`
ir leiskite klientui pakartoti pradinę operaciją su `inputResponses`.
Ši [protokolo pamoka](../mcp-protocol-features/README.md) aptaria šią eigą.
Jei naudojate `requestState`, susiekite vientisumą užtikrinančią būseną su pagrindiniu subjektu,
operacija, parametrais ir trumpu galiojimo laiku; jei operacija to reikalauja, serverio pusėje užtikrinkite, kad būsena būtų naudojama tik vieną kartą. Šiam pavyzdžiui nereikia
nes jo `requestState` auditorijos pasirinkimas turi įtakos tik skaitymui skirtai santraukai.
auditorijos pasirinkimas turi įtakos tik skaitymui skirtai santraukai.

## Praktinė užduotis

Paleiskite konteksto testus, tada įtraukite į serverio leidžiamų sąrašą trečią dokumentą.
Patikrinkite, ar nepavyksta naudoti nežinomo pavadinimo, kelio perėjimo eilutės, kito savininko identifikatoriaus, nebegaliojančio identifikatoriaus
ir uždaryto identifikatoriaus. Paaiškinkite, kaip nuotolinėje aplinkoje būtų nustatoma tapatybė.
Istorija: kaip anksčiau veikė Roots

```powershell
python -m pytest tests\test_advanced.py -q
```

## Istorija: kaip anksčiau veikė Roots

> [!NOTE]
> Iki `2026-07-28`, serveris galėjo išsiųsti neinicijuotą `roots/list` užklausą
> ir sužinoti, kuriuos katalogus klientas buvo pateikęs. Roots yra pasenusi funkcija,
> `2026-07-28` o nuo 2027-07-28 ją bus galima pašalinti; tai
> nereiškia pažado, kad ji bus pašalinta būtent tą dieną. Serveris, kuriam dėl
> suderinamumo vis dar reikia roots, prašo jų MRTR `input_required` rezultate, o ne kaip
> serverio inicijuotos užklausos. Roots niekada nebuvo prieigos kontrolės riba:
> klientas jos neužtikrina, todėl serveris vis tiek turi autorizuoti kiekvieną kelią.
> Vietoj to naudokite aiškius argumentus, išteklių URI ir serverio sukurtus identifikatorius,
> kaip ir šioje pamokoje.

## Patikra ir apibendrinimas

Ar turimas identifikatorius įrodo, kad iškvietėjas gali skaityti dokumentą? Ne. Serveris
turi tikrinti iškvietėją ir galiojimo laiką kiekvieno skaitymo metu. Šiame vietiniame pavyzdyje
identifikatoriai susiejami su operacinės sistemos naudotoju; bendrai paslaugai reikia autentifikuoto
pagrindinio subjekto ir tinkamos bendros saugyklos.

## Nuorodos

- [Pasenusios funkcijos ir jų pakaitalai](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Būsenos neturintis gyvavimo ciklas](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Kelių etapų užklausos](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Kas toliau

**Ankstesnė:** [daugiamodis turinys](../mcp-multi-modality/README.md) ·
**Kita:** [maršrutizavimas](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->