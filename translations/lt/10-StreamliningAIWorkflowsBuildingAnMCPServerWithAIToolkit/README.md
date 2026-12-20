# Kurkite MCP darbo eigas naudodami „Microsoft Foundry Toolkit“

Ankstesnė pamoka: [07 modulis. Ankstyvojo naudojimo patirtis](../07-LessonsfromEarlyAdoption/README.md).
Pritaikykite MCP sąvokas naršyklės agentui, orų serveriui ir
autorizuotai Git/redaktoriaus darbo eigai.
Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tai **vidutinio lygio** praplėtimas pradedančiųjų mokymosi keliui. Pirmiausia užbaikite
ankstesnes pamokas apie MCP klientus, serverius ir įrankius. Kiekvienas laboratorinis darbas trunka
**45–90 minučių**, neįskaitant programinės įrangos sąrankos, atsisiuntimų ir debesijos išteklių
parengimo. Laboratoriniai darbai remiasi vienas kitu; „Inspector“ puslapis yra
neprivaloma nuoroda, naudojama 2–4 laboratoriniuose darbuose.

„ **Agentas** “ yra programa, kuri naudoja modelį ir įrankius, kad atliktų
užduotį. „ **Host** “ vykdo agentą, MCP **klientas** prijungia jį prie
**serverio**, o serveris teikia tokias galimybes kaip įrankiai. Įrankis atlieka
operaciją, išteklius pateikia duomenis, o raginimas – daugkartinio naudojimo pranešimo
šabloną. „ **Diegimas** “ – tai jūsų teikėjo pavadintas modelio egzempliorius.
Pavyzdžiui, naršyklės laboratorinio darbo Python agentas yra „host“, `mcp.Client` yra
klientas, o naršyklės adapteris – serveris.
**stdio** sujungia vietinį klientą ir serverį per standartinę įvestį ir išvestį.
„Streamable HTTP“ vietoj to naudoja HTTP užklausas; `127.0.0.1` yra dabartinio
kompiuterio grįžtamojo ryšio adresas, o ne viešosios tinklo sąsajos adresas.

## Mokymosi kelias

| Laboratorinis darbas | Ko išmoksite | Vykdomas pavyzdys |
| --- | --- | --- |
| [1. Susipažinkite su modeliais ir agentais](lab1/README.md) | Palyginkite diegimus, kurkite raginimus ir nustatykite „host“/kliento/ir serverio ribą | Šiame tik naudotojo sąsajos pratime MCP serverio nėra |
| [2. Prijunkite naršyklės agentą](lab2/README.md) | Atraskite įrankius, automatizuokite „Chromium“ ir pritaikykite įrankių iškvietimus modelio teikėjui | [Naršyklės adapteris ir agentas](lab2/code/README.md) |
| [3. Sukurkite orų serverį](lab3/README.md) | Pateikite tipizuotus įrankius, išteklius ir raginimus; derinkite stdio ir HTTP | [Orų pavyzdys](lab3/code/weather_mcp/README.md) |
| [4. Automatizuokite kūrimo darbo eigą](lab4/README.md) | Suteikite leidimą klonuoti iš „GitHub“ ir paleisti redaktorių; išbandykite neatlikdami išorinių pakeitimų | [Git/redaktoriaus pavyzdys](lab4/code/github_mcp_server/README.md) |

Pirminis [praktinio seminaro vaizdo įrašas](https://youtu.be/r34Csn3rkeQ) ir ekrano kopijos
sukurti prieš šią migraciją. Naudokite įtrauktą kodą ir komandas, užuot
atkūrę senus „Toolkit“ šablonų failus.

## Versijos ir būtinosios sąlygos

Atkuriamoje bazinėje konfigūracijoje naudojama CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, ir pasirinktinis „Inspector“ **2.18.0** su Node.js **26.14.0 LTS**.
Modelio teikėjo ir naršyklės bibliotekų versijų fiksuotos reikšmės yra patikrintos prieinamos versijos,
o ne teiginys, kad tai naujausi paskelbti paketai.

Pirmiausia įdiekite Python ir Git. Vaizdinėms užduotims įdiekite VS Code,
Python ir Python Debugger plėtinius bei
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
„GitHub Copilot“ naudoti neprivaloma. Numatytosioms naršyklės ir
orų/darbo eigoms ar automatizuotiems testams nereikia „Azure“ ištekliaus ar kredencialų.

**Microsoft Foundry** yra dabartinis produkto pavadinimas. „Toolkit“ naudotojo sąsajos žymos ir
teikėjų prieinamumas priklauso nuo plėtinio versijos ir paskyros. Modelio
diegimo pavadinimas priklauso jūsų ištekliui; nepakeiskite jo modelio pavadinimu iš
senos ekrano kopijos. Pasirinktinis agentas naudoja
[„Azure OpenAI“ „Microsoft Foundry Models“ v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
adresu `/openai/v1/`, o ne nebenaudojamą „GitHub Models“ galinį tašką ar pasenusią peržiūros API.

## Įdiekite ir išbandykite visą modulį

Šiame kataloge vykdykite šias „PowerShell“ komandas. Trumpas virtualiosios aplinkos
kelias padeda išvengti senosios didžiausio kelio ilgio ribos sistemoje „Windows“ `pywin32` priklausomybei.
Naudokite naują aplinką, o ne kito projekto interpretuoklį.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Tikėkitės, kad testų bus daugiau nei nulis ir nė vienas jų nepavyks. Pagal numatytuosius nustatymus paleidus agentą, atidaroma
„Chromium“, įkeliamas į paketą įtrauktas puslapis ir išvedama `resultType: "complete"` reikšmė, kurios
`structuredContent.title` reikšmė yra `MCP browser lesson`. Modelis neiškviečiamas.
„macOS“/ir „Linux“ sistemose naudokite `python3`, trumpą kelią, pvz., `/tmp/mcp10-env`, ir tą
aplinkos `bin/python`failą; „Playwright“ sistemos būtinosioms sąlygoms „Linux“ sistemoje gali reikėti
`python -m playwright install --with-deps chromium`.

Įtrauktuose užrakinimo failuose įrašytos tikslios priklausomybių versijos ir maišos. Kaip
alternatyvą „pip“ įdiekite uv **0.13.10** ir vykdykite:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Tai pamokos, kuriose kodas vykdomas iš šaltinio, o ne įdiegiami Python platinamieji paketai. Jei
paketų serveris nepasiekiamas, naudokite patvirtintą veidrodinį serverį arba išspręskite TLS
problemą; neišjunkite sertifikatų tikrinimo. Žr.
[„Inspector“ sąranką](inspector/README.md) ir sužinokite, kaip pasirinktinai kurti iš šaltinio.

### Priklausomybių keitimas

Palaikykite `pyproject.toml`, `uv.lock`, ir `requirements.lock` sinchronizuotus. Sąmoningai pakeitę priklausomybę, naudokite dokumentuotą uv versiją, kad šiame kataloge iš naujo sugeneruotumėte
abi užrakinimo rinkmenas:
iš šio katalogo:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Prireikus atnaujinkite pirmiau pateiktą versijų bazinę konfigūraciją. Pavyzdžio tikrinimo darbo eiga
patikrina, ar manifestas sutampa su `uv.lock` ir ar maišomis patikrintos
priklausomybės atitinka užfiksuotą eksportą. Tada abiem dokumentuotais diegimo
būdais atlieka testus atskirose švariose aplinkose, įskaitant vietinio HTTP kliento ir/serverio
testus bei numatytąjį naršyklės agento srautą su vietiniu puslapiu. Šie patikrinimai
nepatvirtina pasirinktinės prieigos prie veikiančio modelio, prisijungimo prie „Azure“ ar išorinių „GitHub“ pakeitimų.

## Supraskite ryšio užmezgimą

Šiuose pavyzdžiuose aptikimas leidžia klientui sužinoti serverio tapatybę,
palaikomas versijas ir galimybes. Klientas naudoja
`Client(..., mode="2026-07-28")` o po to
`client.session.send_discover("2026-07-28")`, patikrina tipizuotą atsakymą
ir jį priima. Taip apeinama sintetinė aptikimo talpykla, užpildyta
aiškaus versijos nurodymo režimu. Patikrinama skelbiama versija ir niekada
negrįžtama prie `initialize`. SDK 2.3.0 apdoroja kiekvienos užklausos versiją, kliento galimybes
ir tapatybės metaduomenis, HTTP `Mcp-Method`/`Mcp-Name` antraštes bei serverio tapatybę;
talpyklos užuominas ir `resultType`. Kiekviena HTTP užklausa yra savarankiška;
pavyzdžiuose nenaudojama `Mcp-Session-Id`, tęsiamas SSE srautas ar numanoma ryšio būsena.

Testais tikrinami SDK įrankių, išteklių ir raginimų maršrutai. Juose naudojami
sintetiniai orų duomenys, laikina vietinė Git saugykla, užfiksuotas redaktoriaus
iškvietimas ir imituojami teikėjo atsakymai. Jie nesukuria „GitHub“
saugyklų, neatidaro redaktoriaus, nediegia į „Azure“ ir nesukelia modelio naudojimo išlaidų.

## Saugiai prisijunkite ir diekite

Stalinio kompiuterio įrankiams teikite pirmenybę stdio. HTTP susiejamas tik su `127.0.0.1`; įjungtas jo „Host“/„Origin“ leidžiamų reikšmių sąrašas. „Debesyje“ veikiantis agentas negali pasiekti vietinio grįžtamojo ryšio
adreso. Laboratorinių darbų HTTP serveriai neturi autentifikavimo ir nėra gamybinės
paslaugos. Neatskleiskite jų per viešus tunelius ir nekeiskite susiejimo adreso
į kitą reikšmę
kaip `0.0.0.0` trumpesnio kelio.

Gamybinėje aplinkoje įgyvendinkite TLS, MCP autorizavimą naudojant su auditorija susietus žetonus,
kiekvienam naudotojui pritaikytus įrankių leidimus, aiškų kilmės adresų leidžiamų reikšmių sąrašą, kvotas, skirtąsias laiko
ir izoliuotas vykdymo aplinkas. Nepersiųskite teikėjo kredencialų MCP serveriams ir
nepriimkite serverio/puslapio teksto kaip leidimo atlikti pakeitimus. Prieš diegdami peržiūrėkite
[MCP saugumo geriausią praktiką](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
.

## Trikčių šalinimas

- Jei `python --version` versija nėra 3.13.17, įdiekite šią versiją ir iš naujo sukurkite
  aplinką prieš diegdami užrakinimo failą.
- Jei „Chromium“ neįdiegtas, dar kartą paleiskite komandą `playwright install chromium` komandą
  naudodami tą patį `$python` interpretuoklį, kuriuo paleidžiate agentą.
- Jei 3001 prievadas jau naudojamas, prieš paleisdami kitą serverį sustabdykite esamą
  serverį arba nustatykite `PORT` ir atnaujinkite kliento URL.
- Jei `server/discover` baigiasi skirtasis laikas, patikrinkite Python versiją, aplinką ir
  serverio klaidas. Paleidimas laikomas sėkmingu tik užbaigus aptikimą.
- Testas, kuriame naudojama imitacinė priemonė, neįrodo, kad veikia tikras teikėjas, „GitHub“ klonavimas
  arba darbalaukio aplinka. Atskirai atlikite kiekvieno laboratorinio darbo pasirinktinius veiksmus su veikiančiomis paslaugomis.

## Tolesni veiksmai

Pradėkite nuo [1 laboratorinio darbo](lab1/README.md). Baigę 4 laboratorinį darbą, tęskite
[11 modulis. Praktiniai MCP serverio laboratoriniai darbai](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->