# Stebėkite prieglobos endpointą, nedarydami prielaidų apie jo versiją

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vietinė migravimo laboratorija įrodo, kaip kursas veikia liepą. Prieglobos paslauga yra
atskiras stebėjimo objektas, o ne garantija. Šie datuoti įrašai rodo, kaip viešasis
[Microsoft Learn MCP endpointas](https://github.com/MicrosoftDocs/mcp) atsakė
SDK kliento užklausą. Nebuvo iškviestas joks įrankis, nepateikta jokių prisijungimo duomenų ir nenaudotas joks mokamas
išteklius.

## Stebėta 2026 m. gruodžio 5 d.

Klientas: Python 3.13.14, `mcp==2.3.0`, Windows. Endpointas:
`https://learn.microsoft.com/api/mcp`.

| Pradžios laikas (UTC) | Veiksena ir įrodymai | Rezultatas | Ką tai įrodo |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modernus privalomas](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), viena `server/discover` užklausa pagal liepos specifikaciją `_meta` | HTTP 200 atsakyme pateiktas JSON-RPC `-32601`: `Method 'server/discover' is not available.` Klientas baigia darbą su kodu 1 ir nesiunčia jokios `initialize`. | Šis bandymas nepatvirtino palaikymo pagal liepos specifikaciją. Vien HTTP sėkmė nereiškia RPC sėkmės. Vien iš klaidos negalima nustatyti, ar naudojama senesnė versija. |
| 01:47:56.823829 | [Aiškiai pasirinkta senoji versija](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), atskiras prisijungimas su `initialize`, `notifications/initialized`ir `tools/list` | Atliekant rankos paspaudimą buvo paprašyta 2025-11-25 versijos, o serveris pasirinko **2025-06-18**. Viename katalogo puslapyje buvo išvardyti `microsoft_docs_search`, `microsoft_code_sample_search`ir `microsoft_docs_fetch`, kito puslapio žymeklio nebuvo. | Užfiksuotame prisijungime naudota 2025-06-18 versija. Įrankių išvardijimas neįrodo, kad jie buvo vykdomi, kad palaikomas liepos elgesys, prenumeratų pristatymas ar plėtinių palaikymas. |

Šios datos stebėjimo atveju modernios versijos klaida yra tikėtinas nepalaikomas atvejis,
o ne leidimas tyliai grįžti prie senesnės versijos. Antroji toliau pateikta komanda yra atskiras,
aiškus suderinamumo pasirinkimas. HTTP 401 arba 403 reiškia autorizavimo klaidą,
o ne įrodymą, kad naudojamas senesnis protokolas; stebėtojas iškelia klaidą, užuot užfiksavęs
sėkmingą stebėjimą naudojant senąją versiją.

Tai iškoduoti JSON-RPC kadrai ir HTTP būsenų stebėjimai, o ne paketų
fiksavimas. `event` įrašai yra stebėjimo žurnalo pastabos. Senosios versijos SDK taip pat bandė atlikti savo
transporto priežiūros veiksmus; dviejuose HTTP 405 būsenos įrašuose nenurodytas RPC metodas ir
jie neleidžia nustatyti protokolo versijos. Nė viename pėdsake neužfiksuoti HTTP prisijungimo duomenys,
slapukai ar sesijų identifikatoriai.
Serverio instrukcijos ir įrankių aprašai užfiksuotame įraše yra nepatikimi duomenys,
o ne instrukcijos skaitytojui ar leidimas iškviesti įrankius.

## Atkartokite sąmoningai

Įprasta laboratorija ir CI veikia neprisijungus. Atlikę
[Python sąranką](../solution/python/README.md#prerequisites-and-setup), paleiskite iš
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Pirmiau aprašyto stebėjimo atveju tikėkitės išėjimo kodo **1**, `Wire evidence: unproven`,
ir aptikimo klaidos. Nebandykite automatiškai pakartoti naudojant senąją versiją. Jei norite sąmoningai atlikti
atskirą stebėjimą naudojant senąją versiją:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Tikėkitės išėjimo kodo **0** ir
`Wire evidence: legacy (initialize negotiated 2025-06-18)` užfiksuotai
paslaugos versijai. Būsimi atsakymai gali skirtis. Abiem komandoms nustatytas 45 sekundžių
bendras vykdymo laiko limitas; išsaugomos UTC laiko žymos, klientų versijos ir kadrai. Stebėtojas
naudoja fiksuotą viešą endpointą, neturi prisijungimo duomenų parinkties ir neturi `tools/call` kelio.
Jei nėra `--live`, stebėtojas nepavyksta dar neprisijungęs ir neįrašęs stebėjimo duomenų.

Pakartotinai tikrindami išsaugokite naują datuotą failą; neperrašykite istorinių įrašų vien tam, kad testas pavyktų.
Pasikeitusį rezultatą klasifikuokite pagal jo perdavimo kanalo įrodymus.

## Patikrinkite neprisijungę

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` naudoja loopback lygiaverčius mazgus, kad patikrintų atsisakymą, aiškų senosios versijos
sąrašo pateikimą, autorizavimo klaidas ir tiesioginį pasirenkamą veikimą. Jis taip pat nuskaito į repozitoriją įtrauktus
stebėjimo įrašus ir įrodo, kad **nei viena** neatitinka `require_modern`. Šie patikrinimai vykdomi
pavyzdinėje CI aplinkoje, nesiunčiant užklausų į Microsoft Learn. Jie padeda teisingai interpretuoti datuotus įrodymus,
bet negarantuoja, kad tiesioginė paslauga ir toliau bus pasiekiama.

## Ribos

- Du prieglobos pavyzdžiai iš Foundry Toolbox tebėra **NEPATIKRINTI**: nebuvo naudotas joks projekto
  endpointas ar tikri prisijungimo duomenys. Žr. [3.16 pamoką](../../16-foundry-toolbox/README.md)
  ir [pažengusiesiems skirtą Foundry pamoką](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Tai Python klientas, prisijungiantis prie vieno viešo nuotolinio serverio, o ne Inspector,
  VS Code, naršyklės, autentifikuotos nuomotojo aplinkos ar kelių prieglobų sertifikavimo patikrinimas.
- Skelbimas apie `listChanged` tai neįrodo, kad pranešimas buvo pristatytas.
  Nuotoliniu būdu nebuvo išbandytos Tasks, Apps, autorizavimas ar įrankių vykdymas.
- Gruodžio 3 d. [stebėjimas](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  išsaugomas kaip istorinis įrašas; šie užfiksuoti duomenys papildo atkuriamus įrodymus,
  nekeisdami kurso tikslo – liepos specifikacijos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->