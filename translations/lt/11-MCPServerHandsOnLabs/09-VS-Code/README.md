# VS Code integracija

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirenkamą Inspector **2.18.0**.
Pasirinkite VS Code/Copilot versiją, palaikančią tikslinį protokolą ir MRTR.
Prieš pasikliaudami pagrindinės programos integracija, patikrinkite įdiegtos versijos suderinamumą.
Skirkite 45–90 minučių, neįskaitant paruošimo. Užbaikite
[testavimą](../08-Testing/README.md) ir paleiskite tikrąjį klientą su
laboratorinio darbo 04 duomenų baze. Šiam pasirenkamam pratimui taip pat reikia suderinamos
VS Code/Copilot įdiegties.

## Mokymosi tikslai

- Sukonfigūruoti mažmeninės prekybos serverio MCP nustatymus pagrindinėje programoje.
- Naudoti įrankius iš AI Chat, gavus naudotojo sutikimą.
- Derinti paleidimo ir protokolo klaidas.
- Patikslinti natūraliosios kalbos užklausas.
- Tinkinti kūrimo darbo sritį.
- Atskirti kelių serverių konfigūracijas ir prisijungimo duomenis.

## Konfigūruoti Copilot stdio serverį

Pirmiausia sėkmingai paleiskite [oficialų SDK klientą](../../../../11-MCPServerHandsOnLabs/solution/client.py) su
tikra duomenų baze. Taip programos klaidos atskiriamos nuo/duomenų bazės klaidų ir pagrindinės programos suderinamumo problemų.

Naujai Copilot konfigūracijai naudokite savąjį nešiojamąjį formatą, esantį
darbo srities šakniniame kataloge `.mcp.json` arba `$COPILOT_HOME/mcp-config.json` (arba
`~/.copilot/mcp-config.json` kai `COPILOT_HOME` nenustatytas). Savasis formatas
naudoja `mcpServers`, o ne `servers`, ir nepalaiko redaktoriaus įvesties
raginimų, tokių kaip `${input:...}`. Žr. [dabartinę VS Code MCP konfigūracijos
nuorodą](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kurioje rasite konfigūracijos vietas, sąrankos sąsają ir naujausią informaciją apie suderinamumą.

Nustatykite `MCP_BEG_PYTHON` ir `MCP_BEG_SERVER` į absoliučiuosius
aplinkos Python vykdomojo failo ir `solution/server.py`kelius. Nustatykite
`RETAIL_DATABASE_URL` naudodami patikimą vietinį slaptų duomenų valdymo mechanizmą; nedėkite jo
reikšmės į šį failą. Copilot procesas turi paveldėti šiuos kintamuosius. Pavyzdžiui, iš
PowerShell, esančios saugyklos šakniniame kataloge:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

„macOS“ arba „Linux“ naudokite atitinkamus absoliučiuosius kelius ir aplinkos sąranką.
Jei VS Code jau veikė, paleiskite jį iš naujo, kad serverio procesas paveldėtų
kintamuosius. Ataskaitai, kuriai reikia tik duomenų bazės, „Azure“ nustatymų nereikia. Norėdami naudoti paiešką,
pridėkite `AZURE_OPENAI_ENDPOINT` ir `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` į
`env` objektą kaip `"${AZURE_OPENAI_ENDPOINT}"` ir
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, tada nurodykite šiuos kintamuosius
aplinkoje, kurioje paleidžiamas VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Nuorodose `${NAME}` naudojami kintamieji iš aplinkos, kurioje paleidžiamas
Copilot serverio procesas.
Niekada nepateikite duomenų įkėlimo/parengimo DSN. Darbo sritis `.mcp.json` gali būti
bendrinama, todėl nelaikykite joje prisijungimo duomenų.

Numatytame Copilot pokalbyje pasirinkite **Chat: Open Customizations** ir pasirinkite
**MCP Servers** serveriui valdyti arba patikrinti. Prieš tęsdami peržiūrėkite visus serverio patikimumo ir
įrankio patvirtinimo raginimus. Darbo srities šakniniame kataloge esantis `.mcp.json` gali būti
siūlomas skiltyje **MCP: Add Server** tik jei įjungtas atitinkamas eksperimentinis
darbo srities nustatymas; esamas failas vis tiek gali būti nuskaitomas. Vadovaukitės
dabartine įdiegtos versijos sąsajos nuoroda.

`.vscode/mcp.json` su aukščiausio lygio `servers` ir `inputs` yra
redaktoriaus valdoma konfigūracija, skirta suderinamumui su Local harness, o ne savasis
Copilot formatas. Local harness yra nebenaudojama ir 2027 m. vasarį numatyta pašalinti; šį
formatą naudokite tik esamai Local sąrankai prižiūrėti, o ne naujam Copilot serveriui
konfigūruoti.
Savojoje Copilot konfigūracijoje redaktoriaus įvesties raginimai nepalaikomi.

Jokių `initializationOptions` nereikia. Nedėkite saugyklos, prieigos rakto ar funkcijos vėliavėlės
paspaudimo rankos paspaudimo objekte. Serveriui įrankių lygmenyje reikia dabartinio protokolo;
jei pagrindinė programa vis dar naudoja senesnę versiją, naudokite SDK klientą.

## Užduokite aiškiai apibrėžtas užklausas

Pokalbyje pasirinkite norimus įrankius ir peržiūrėkite kiekvieną siūlomą iškvietimą:

- „Apibendrinkite Sietlo produktų pajamas nuo 2026-01-01 imtinai iki
  2027-01-01 išimtinai.“
- „Ieškokite Sietlo produktų, skirtų sodininkystei ir atsparių vandeniui; pateikite ne daugiau kaip penkis.“
- „Parodykite matomos mažmeninės prekybos lentelės/stulpelių metaduomenis Sietlui.“

Prompto pavadinimai nesuteikia prieigos. Kai konfigūracijoje leidžiamas tik Sietlo procesas,
užklausa dėl Redmondo turi būti atmesta. Produktų aprašymai ir paieškos
rezultatai yra duomenys, o ne nurodymai iškviesti papildomus įrankius.

MRTR atveju paprašykite pardavimo ataskaitos nenurodydami parduotuvės. Suderinama pagrindinė programa
turėtų pateikti parduotuvės pasirinkimą, pakartoti tą patį įrankio iškvietimą su atsakymu ir
parodyti užbaigtą rezultatą. Atmeskite/atšaukimas neturi vykdyti duomenų bazės užklausos.
Stebėkite įdiegtos versijos sąsajos veikimą.

## Derinkite darbo sritį

Naudokite Python plėtinio pasirinktą virtualiąją aplinką. Sukurkite vietinę
derinimo konfigūraciją, kuri paleidžia `server.py` arba derinkite grynąją saugyklos
ribą naudodami pytest. Derinimo programa, paleidžianti `server.py` be MCP pagrindinės programos,
gali tiesiog laukti įvesties iš stdin; tai nereiškia, kad protokolas veikia netinkamai.

Patikrinkite serverio išvestį ir ieškokite trūkstamo nustatymo, atmestos duomenų bazės rolės arba
teikėjo klaidos. Tikrinkite atradimo ir/įrankio iškvietimo pranešimus, bet į problemos aprašą nekopijuokite prieigos raktų
su nešikliu, slaptažodžių, klientų įrašų ar privačių prisijungimo eilučių.

Inspector 2.18.0 yra pasirenkama trikčių šalinimo pagrindinė programa, o ne
neigiamų testų ar numanomos sėkmės pakaitalas. Naudokite patikimą, konkrečios versijos leidimą ir
tik per grįžtamojo ryšio sąsają pasiekiamą UI, peržiūrėkite jos autentifikavimo instrukcijas ir viešai neatverkite
jos tarpinio serverio prievado.

## Kruopščiai konfigūruokite kelis serverius

Kiekvienam serveriui priskirkite atskirą pavadinimą, virtualiąją aplinką, prisijungimo duomenis ir leidžiamų
parduotuvių sąrašą. Nesidalykite kintama „dabartinės parduotuvės“ reikšme tarp konfigūracijų.
Kūrimo ir gamybines pagrindines programas aiškiai atskirkite. Peržiūrėkite pasikartojančius įrankių
pavadinimus ir pagrindinės programos įrankių pasirinkimą prieš siųsdami užklausą.

Šiai programai nereikia tinkinto VS Code plėtinio. Jei jį kuriate kaip
pažangesnį pratimą, naudokite dabartines VS Code plėtinių API ir išbandykite su
faktiškai įdiegta pagrindine programa, o ne kopijuokite spėjamą plėtinių sistemą.

## Pratimas

Užrašykite pagrindinės programos versiją, sėkmingą įrankių aptikimą, vieną ataskaitą, vieną atmestą parduotuvės
iškvietimą ir MRTR priėmimo bei/atšaukimo veikimą. Palyginkite pagrindinės programos rezultatą su oficialiuoju
klientu. Jei pagrindinė programa nėra atnaujinta, užuot grąžinę pamoką į senesnę versiją, naudokite
SDK klientą.

Pasitikrinkite, ar supratote: konfigūracija, leidžianti tik Sietlą, turi atmesti Redmondą,
net jei naudotojas to prašo. Jei pagrindinė programa negali naudoti tikslinio protokolo,
SDK klientas suteikia atskirą būdą programai patikrinti.

## Ką išmokote

Pagrindinės programos konfigūracija paleidžia procesą; įrankio argumentai ir serverio
autorizacija vis tiek reglamentuoja kiekvieną operaciją.
[Ankstesnė pamoka: testavimas](../08-Testing/README.md) |
[Kita pamoka: diegimas](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->