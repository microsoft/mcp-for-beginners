# MCP serverių naudojimas „GitHub Copilot“ programoje

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ankstesnė:** [12 modulio apžvalga](../README.md)

**Lygis:** Vidutinis. **Trukmė:** 45–90 min., neįskaitant diegimo,
priklausomybių atsisiuntimo ir debesijos išteklių parengimo.

Prijunkite dokumentacijos serverį ir vietinę skaičiuoklę prie
[„GitHub Copilot“ programos](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Programa yra **pagrindinis kompiuteris**: jos MCP klientas prisijungia prie kiekvieno serverio ir pateikia agentui pasirinktus
įrankius. O **įrankis** yra serverio siūloma operacija, pavyzdžiui,
dviejų skaičių sudėjimas. Vien užklausa neįrodo, kad įrankis buvo paleistas; peržiūrėkite
įrankio iškvietimą ir jo rezultatą.

Pratybose naudojami du ryšio būdai, vadinami **transportais**. HTTP jungiasi
prie tinklo galinio taško arba URL. Naudojant **stdio**, programa paleidžia vietinio serverio
procesą ir keičiasi pranešimais per jo standartinę įvestį ir išvestį.

## Mokymosi tikslai

- Raskite ir tvarkykite MCP serverius programoje.
- Prijunkite priglobtą dokumentacijos serverį ir patikrinkite jo įrankių rezultatus.
- Užregistruokite vietinį stdio serverį, nurodydami vykdomąjį failą ir argumentus.
- Atskirkite transporto parametrus, autentifikavimą ir protokolo suderinamumą.

## Prieš pradėdami

Jums reikia [„GitHub Copilot“ programos](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
prisijungusios paskyros, kuriai leidžiama ja naudotis, ir leidimo pridėti MCP serverių.
„Microsoft Learn“ pratyboms reikia interneto prieigos. Skaičiuoklės pratyboms
reikia vietinės aplinkos, šios saugyklos klono ir CPython 3.13.17.
Debesijos išteklių ir API raktų nereikia.

Vietinei pratybai sukurkite virtualiąją aplinką ir įdiekite
[skaičiuoklės pavyzdžio priklausomybes](../../03-GettingStarted/samples/python/README.md).
Programa gali nepaveldėti terminale aktyvintos aplinkos ar darbinio
katalogo, todėl užsirašykite absoliučiuosius kelius iki „Python“ vykdomojo failo ir
`mcp_calculator_server.py`.

Veiksmai paremti [programos tinkinimo instrukcijomis](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Ekrano kopijose rodoma senesnė sąsaja. Dabartinė programos sąsaja ir jos ryšys
su šiais serveriais čia nebuvo išbandyti, todėl pavadinimai ir raginimai gali skirtis.
Jei organizacijos strategija neleidžia tęsti, kreipkitės į administratorių.

## 1 veiksmas: raskite MCP valdiklius

1. Programos šoninėje juostoje pasirinkite **Tinkinti**, tada **MCP**.
2. Peržiūrėkite pasiekiamus serverius arba pasirinkite pasirinktinio serverio pridėjimo parinktį.
3. Norėdami tvarkyti jau įdiegtą serverį, atidarykite **Įdiegta**.

Remiantis oficialiomis instrukcijomis, programoje taip pat pasiekiami saugykloje ir CLI sukonfigūruoti MCP serveriai.
Prieš keisdami patikrinkite konfigūracijos aprėptį:
asmeninis diegimas ir saugykloje apibrėžtas serveris nėra tas pats
parametras. Nekopijuokite į programą VS Code parametrų ir nemanykite, kad visi klientai
naudoja tą pačią konfigūracijos schemą.

Prieš diegdami peržiūrėkite serverio leidėją, šaltinį, prašomą prieigą ir paleidimo komandą.
Vietinis serveris vykdo kodą jį paleidžiančiame kompiuteryje.
Įjunkite tik pratyboms reikalingus įrankius ir prieš leisdami juos vykdyti peržiūrėkite jų teises.
Nemanykite, kad pridėjus serverį suteikiama neribota prieiga
arba kad kiekvieną programos versiją reikia paleisti iš naujo; patikrinkite jos būseną ir perkrovimo
instrukcijas.

## 2 veiksmas: prisijunkite prie „Microsoft Learn“

„ [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
ieško oficialioje dokumentacijoje ir pateikia straipsnius bei kodo pavyzdžius. Jo
paskelbtas galinis taškas naudoja „Streamable HTTP“ ir autentifikavimo nereikalauja.
„Streamable HTTP“ gali pateikti atsakymą kaip įvykių srautą. Serverio siunčiami įvykiai
(SSE) yra tokio srauto formatas; senesnis SSE transportas yra
atskira parinktis.

1. Skiltyje **Tinkinti** > **MCP**, ieškokite „Microsoft Learn“. Jei serveris pateiktas sąraše, pasirinkite
   jį ir peržiūrėkite diegimo raginimus. Jei jo sąraše nėra, pridėkite pasirinktinį
   serverį naudodami šias reikšmes:

   | Parametras | Reikšmė |
   | --- | --- |
   | Pavadinimas | `Microsoft Learn` |
   | Transportas | HTTP („Streamable HTTP“), o ne senasis SSE transportas |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autentifikavimas | Nėra; nepridėkite prisijungimo duomenų |

2. Patvirtinkite galinį tašką ir užbaikite diegimą. Skiltyje **Įdiegta**, patikrinkite
   ryšio būseną ir visas nurodytas klaidas.
3. Pokalbyje, kuriame pasiekiamas serveris, pateikite užklausą:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Peržiūrėkite įrankio iškvietimą, jo argumentus ir grąžintas dokumentacijos
   nuorodas. Modelio atsakymas be įrankio rezultato neįrodo, kad
   šis ryšys veikė. Jei įrankis nepasiekiamas, patikrinkite serverio būseną,
   strategijos apribojimus ir klaidas, o ne laikykite atsakymą sėkmingo veikimo įrodymu.

Galinis taškas grąžino rezultatus naudodamas senąją `2025-03-26` versiją.
Jo palaikymas `2026-07-28` nenustatytas; sėkminga paieška
neparodo, kurią versiją naudojo jūsų programa.

Galinio taško atidarymas naršyklėje nėra MCP bandymas. „Learn“ dokumentacijoje
nurodoma, kad naršyklės prieiga gali grąžinti HTTP 405. Nesėkmingas ryšys taip pat nėra
priežastis išjungti TLS tikrinimą ar pridėti prisijungimo duomenis prie šio viešo galinio taško.

## 3 veiksmas: prijunkite savo stdio serverį

Naudokite [„Python“ skaičiuoklę](../../03-GettingStarted/samples/python/README.md).
Ji pateikia `add`, `subtract`, `multiply`, o `divide`, API rakto nereikia
ir duomenų bazės taip pat nereikia.

1. Terminale pereikite į katalogą `03-GettingStarted/samples/python` savo klone,
   aktyvinkite pavyzdžio README aprašytą virtualiąją aplinką ir paleiskite:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Suaktyvinus aplinką, tos pačios komandos veikia „macOS“ ir „Linux“.
   Tikėkitės `1 passed`. Testas paleidžia skaičiuoklę naudodamas „Python“ parinktį `-u` nebuferinei išvesčiai
   . Jis tikrina skaičiuoklę per stdio, o ne jos ryšį
   su programa. Prieš tęsdami išspręskite visas priklausomybių ar testų klaidas.
2. Skiltyje **Tinkinti** > **MCP**, pridėkite pasirinktinį serverį su toliau nurodytais parametrais.
   Tikslūs laukų pavadinimai priklauso nuo programos versijos; toliau pateiktoje senesnėje ekrano kopijoje
   stdio transportas vadinamas **Vietinis**.

   | Parametras | Reikšmė |
   | --- | --- |
   | Pavadinimas | `Calculator` |
   | Transportas | stdio (Vietinis), o ne HTTP ar senasis SSE |
   | Komanda | Absoliutusis kelias iki virtualiosios aplinkos „Python“ vykdomojo failo |
   | Argumentai | `-u`, tada absoliutusis kelias iki `mcp_calculator_server.py`, kaip du atskiri argumentai |
   | Aplinkos kintamieji | Šiam pavyzdžiui nereikalingi |

   Pavyzdžiui, sistemoje „Windows“ komanda galėtų būti
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   o scenarijaus argumentas –
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Pakeiskite abu tikraisiais savo keliais. Jei kelyje yra tarpų, vykdomąjį failą laikykite atskirai nuo jo
   argumentų. Prieš scenarijaus kelią įrašykite `-u` ,
   o scenarijaus kelią, laikydamiesi formos argumentų įvedimo
   taisyklių, pateikite kaip vieną argumentą. Taip konfigūruojamas programos serverio procesas, atskirai nuo testo.

   ![Senesnės pasirinktinio serverio formos ekrano kopija, kurioje matyti vietinis transportas, komanda, argumentai ir aplinkos kintamieji.](../../../../translated_images/lt/config-stdio.7f605ca4d41a23a1.webp)

   Ekrano kopijoje pateikti failų sistemos serverio vietaženkliai netinka šiai
   skaičiuoklės pratybai. Pagrindinis kompiuteris paleidžia stdio procesą; nepaleiskite
   atskiro HTTP klausytojo ir neįveskite URL. Jei naudojate ne „Windows“, pasirinkite savo operacinės sistemos
   virtualiosios aplinkos „Python“ vykdomąjį failą.

3. Įrašykite konfigūraciją ir patikrinkite serverio būseną bei pateiktus įrankius.
4. Pokalbyje, kuriame pasiekiamas serveris, pateikite užklausą:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Patvirtinkite, kad `add` iškvietimas iš tiesų buvo vykdomas su tais argumentais ir
   grąžino `8`. Jei norite, bandykite dar kartą su `divide`, naudodami `a=10` ir `b=0`, kad
   peržiūrėtumėte įrankio klaidą, o ne palaikytumėte ją tinkamu rezultatu.

Naudojant stdio, MCP pranešimai perduodami per stdout. Serverio diagnostikos pranešimai turi būti siunčiami per stderr.
Terminale laukiantis MCP įvesties procesas savaime neįrodo nei nesėkmės, nei
sėkmės; naudokite MCP klientą, kad patikrintumėte aptikimą, sąrašą ir iškvietimą.

Programos ir skaičiuoklės ryšys bei klaidų pateikimas čia nebuvo
išbandyti. Savarankiškas testas nenustato, kurią versiją naudos jūsų
įdiegta programa.

## 4 veiksmas: sukonfigūruokite autentifikavimą ir aplinkos kintamuosius

Jei HTTP serveriui reikia autentifikavimo, vadovaukitės jo teikėjo
instrukcijomis. Jei teikėjas reikalauja OAuth – protokolo, skirto suteikti paslaugai ribotą prieigą, – pirmenybę teikite
pagrindinio kompiuterio palaikomam OAuth prisijungimo srautui. OAuth
kliento ID identifikuoja klientą; tai nėra prieigos
atpažinimo ženklas, todėl vien jį įvedus autorizavimas neužbaigiamas.

Jei teikėjas aiškiai reikalauja API rakto antraštės, įveskite jį tik
numatytoje serverio konfigūracijoje ir patikrinkite, kaip pagrindinis kompiuteris jį saugo. Nekopijuokite
atpažinimo ženklų į raginimus, ekrano kopijas, šaltinio kodą ar bendrinamą konfigūraciją. Nuotoliniams galiniams taškams naudokite
HTTPS; kūrimo aplinkos HTTP klausytoją susiekite tik su
kliento kompiuterio ciklinio grįžtamojo ryšio sąsaja.

![Senesnės HTTP serverio formos ekrano kopija, kurioje matyti URL, antraštės ir pasirenkamas OAuth kliento ID laukas.](../../../../translated_images/lt/config-http.b30537274d2c549a.webp)

Ši senesnė forma iliustruoja transportui skirtus laukus, o ne patvirtintą
visų teikėjų OAuth srautų palaikymą. Prisijungimo duomenų saugojimas, OAuth registracija,
atpažinimo ženklo atnaujinimas ir autentifikuoti ryšiai čia nebuvo išbandyti.

Naudojant stdio, reikalingus aplinkos kintamuosius perduokite antriniam procesui, o ne
įrašykite paslapčių į komandos argumentus. Nemanykite, kad paveldimi visi interaktyviosios aplinkos
apvalkalo kintamieji. Skaičiuoklei nereikia jokių paslapčių.
Peržiūrėkite serverio teises net ir tada, kai prisijungimo duomenų nereikia.

## Atskirai patikrinkite protokolo suderinamumą

MCP [specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
yra atskaitos taškas, o ne teiginys, kad ją palaiko kiekvienas pagrindinis kompiuteris ir išorinė paslauga.

- [Versijų valdymas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  kiekvienoje šiuolaikinėje užklausoje pateikiami protokolo metaduomenys; atskiro `initialize`
  paspaudimo nėra. Serveriai įgyvendina `server/discover`, kurią klientai gali naudoti
  palaikomoms versijoms ir galimybėms sužinoti.
- [„Streamable HTTP“](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  užklausoms naudojami POST, versijos ir metodo antraštės bei atitinkami užklausos metaduomenys.
  `tools/call` Taip pat reikalaujama `Mcp-Name`. Protokolo seansai ir senasis GET SSE
  srautas pašalinti. Užklausos atsakymas vis tiek gali būti SSE srautas.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  vietinis antrinis procesas bendrauja per stdin ir stdout. Pasirinkus stdio
  šiuolaikinis protokolas savaime nepasirenkamas.

Pasenusi **SSE** transporto parinktis nėra tas pats, kas SSE atsakymas į
„Streamable HTTP“ užklausą. Naudokite ją tik tada, kai sąmoningai jungiatės prie pasenusios
paslaugos su suderinamu klientu. Pasenusį ryšį pažymėkite kaip pasenusį,
o ne kaip šiuolaikinio suderinamumo įrodymą.

Savarankiškas skaičiuoklės testas tikrina šiuolaikinį aptikimą ir iškvietimus; jis
neįrodo, kurią versiją pasirinko programa. Savo ryšiui užsirašykite pagrindinio kompiuterio
versiją, serverio versiją, transportą, stebėtą protokolo versiją, įrankio argumentus
ir rezultatą arba klaidą. SDK versijos ir žalias ryšio būsenos indikatorius nėra
duomenų perdavimo laidu įrodymas.

## Trikčių šalinimas

| Požymis | Ką patikrinti |
| --- | --- |
| „Microsoft Learn“ sąraše nėra | Pridėkite jį kaip pasirinktinį HTTP serverį naudodami pirmiau pateiktą URL; patikrinkite organizacijos strategiją ir prieigą prie tinklo. |
| Skaičiuoklė nepasileidžia | Patikrinkite absoliučiuosius „Python“ ir scenarijaus kelius, pasirinktą stdio transportą ir tai, ar priklausomybės įdiegtos toje „Python“ aplinkoje. Dar kartą paleiskite pytest komandą. |
| Skaičiuoklės testas baigiasi skirtajam laikui pasibaigus ties `server/discover` | Patikrinkite „Python“ ir SDK versijas ir pakartokite testą. Testas paleidžia serverį su `-u`; jei vis tiek nepavyksta, užsirašykite klaidą, o ne manykite, kad ryšys veikia. |
| Baigiasi skirtasis laikas programos ryšiui su skaičiuokle | Patikrinkite, ar `-u` programos serverio argumentuose nurodytas prieš scenarijaus kelią. Jei ryšys vis tiek neveikia, patikrinkite serverio būseną ir klaidą. |
| Pokalbyje įrankis nepasiekiamas | Patikrinkite serverio būseną ir įjungtus įrankius skiltyje **Įdiegta**, tada peržiūrėkite visus leidimo raginimus ar klaidas. Patvirtinkite, kad pokalbis naudoja aplinką, kurioje pasiekiamas serveris. |
| Atsakyme nėra įrankio iškvietimo | Aiškiai paprašykite nurodyto įrankio ir peržiūrėkite jo iškvietimą. Atsakymo be įrankio nelaikykite sėkmingo ryšio įrodymu. |
| Dalyba iš nulio pateikia klaidą | Tai tikėtina: pavyzdyje neleidžiama dalyti iš nulio. Norėdami gauti sėkmingą rezultatą, bandykite su nenuliniu dalikliu. |

Norėdami apeiti klaidą, neišjunkite TLS tikrinimo ir nesidalykite prisijungimo duomenimis.

## Santrauka

Išmokote sukonfigūruoti priglobtą HTTP serverį ir vietinį stdio serverį,
o tada atskirti tikrą įrankio iškvietimą nuo nepatvirtinto atsakymo. Autentifikavimą,
įrankių teises ir protokolo suderinamumą tikrinkite atskirai,
kai jungiate savo paslaugas.

Pabaigoje paaiškinkite, kodėl sėkmingas `add` rezultatas neįrodo, kad programa
naudojo `2026-07-28`: suderinamas pasenęs ryšys galėtų pateikti tokį patį rezultatą.
Baigę išjunkite arba pašalinkite skaičiuoklės serverį skiltyje **Tinkinti** >
**Įdiegta** jei jo daugiau nebereikia.

Grįžkite į [modulio apžvalgą](../README.md#finish-the-journey) ir pasirinkite
kitą projektą arba pasidalykite tuo, ką išmokote.

## Papildomi ištekliai

- [„GitHub Copilot“ programos tinkinimas](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Programos saugyklos konfigūracijos nuoroda](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Naudoja `.github/github-app.yml` programos saugyklos parametrams; nemanykite, kad tai yra
  MCP serverio konfigūracijos schema.
- [„Microsoft Learn“ MCP serveris](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP bendruomenės komunikacijos kanalai](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->