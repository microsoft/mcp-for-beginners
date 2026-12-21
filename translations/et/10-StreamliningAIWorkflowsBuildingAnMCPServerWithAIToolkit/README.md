# MCP-töövoogude loomine Microsoft Foundry Toolkitiga

Eelmise õppemooduli õppetund: [Moodul 07: varase kasutuselevõtu õppetunnid](../07-LessonsfromEarlyAdoption/README.md).
Rakenda selle MCP-kontseptsioone brauseriagendis, ilmaserveris ja
volitatud Giti/redaktori töövoos.
See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See on **kesktaseme** laiendus algajate õppeteekonnale. Läbi esmalt
varasemad õppetunnid MCP-klientide, serverite ja tööriistade kohta. Iga labor kestab
**45–90 minutit**, arvestamata tarkvara seadistamist, allalaadimisi ja pilvekeskkonna
ettevalmistamist. Laborid tuginevad üksteisele; Inspectori leht on
valikuline viitematerjal laboritele 2–4.

Agent **agent** on rakendus, mis kasutab mudelit ja tööriistu, et täita
ülesannet. MCP **host** käitab agenti, MCP **klient** ühendab selle
**serveriga**, ning server pakub võimalusi, näiteks tööriistu. Tööriist teeb
toimingu, ressurss annab andmeid ja viip pakub korduskasutatavat sõnumimalli.
Juurutus **juurutus** on sinu teenusepakkuja nimetatud mudeli eksemplar.
Näiteks on brauserilabori Pythoni agent host, `mcp.Client` aga
klient ning brauseriadapter server.
**stdio** ühendab kohaliku kliendi ja serveri standardse sisendi ja väljundi kaudu.
Voogedastusega HTTP kasutab selle asemel HTTP-päringuid; `127.0.0.1` on praeguse
arvuti loopback-aadress, mitte avaliku võrgu aadress.

## Õppeteekond

| Labor | Mida õpid | Käivitatav näidis |
| --- | --- | --- |
| [1. Tutvu mudelite ja agentidega](lab1/README.md) | Võrdle juurutusi, kavanda viipasid ja tuvasta hosti,/kliendi/ning serveri piir | Selles ainult kasutajaliidesega harjutuses MCP-serverit pole |
| [2. Ühenda brauseriagent](lab2/README.md) | Avasta tööriistu, automatiseeri Chromiumi ja tõlgi tööriistakutsed mudeliteenusepakkujale sobivaks | [Brauseriadapter ja agent](lab2/code/README.md) |
| [3. Loo ilmaserver](lab3/README.md) | Avalda tüübistatud tööriistu, ressursse ja viipasid; silu stdio ja HTTP-tööd | [Ilmanäidis](lab3/code/weather_mcp/README.md) |
| [4. Automatiseeri arenduse töövoog](lab4/README.md) | Luba GitHubist kloonimine ja redaktori käivitamine; testi väliste kirjutustoiminguteta | [Giti/redaktori näidis](lab4/code/github_mcp_server/README.md) |

Algne [töötoa video](https://youtu.be/r34Csn3rkeQ) ja ekraanipildid
pärinevad migratsioonieelsest ajast. Kasuta sisse kantud koodi ja käske, mitte ära
taasta Toolkiti vanu mallifaile.

## Versioonid ja eeltingimused

Korratava baaskeskkonna Python on **3.13.17**, MCP Pythoni SDK **2.3.0**,
OpenAI Pythoni SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, ja valikuline Inspector **2.18.0** koos Node.js-i versiooniga **26.14.0 LTS**.
Mudelipakkuja ja brauseriteegi fikseeritud versioonid on testitud saadaolevad versioonid,
mitte väited, et need on uusimad avaldatud paketid.

Paigalda esmalt Python ja Git. Visuaalsete harjutuste jaoks paigalda VS Code,
Pythoni ja Python Debuggeri laiendused ning
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot on valikuline. Azure'i ressurssi ega mandaati pole vaja
brauseri ja ilma/vaikimisi töövoogude ega automatiseeritud testide jaoks.

**Microsoft Foundry** on toote praegune nimi. Toolkiti kasutajaliidese sildid ja
teenusepakkuja kättesaadavus sõltuvad laienduse versioonist ja kontost. Mudeli
juurutuse nimi kuulub sinu ressursile; ära asenda seda vanalt ekraanipildilt
pärit mudelinimega. Valikuline agent kasutab
[Microsoft Foundry Modelsi Azure OpenAI v1 API-t](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
aadressil `/openai/v1/`, mitte aegunud GitHub Modelsi lõpp-punkti ega vananenud eelvaate-API-t.

## Kogu mooduli paigaldamine ja testimine

Käivita selles kataloogis järgmised PowerShelli käsud. Lühike virtuaalkeskkonna
tee väldib Windowsi pärandina kehtivat maksimaalse tee pikkuse piirangut `pywin32` sõltuvuse puhul.
Kasuta uut keskkonda, mitte mõne teise projekti interpretaatorit.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Testide arv peaks olema nullist suurem ja tõrkeid ei tohiks esineda. Agendi vaikekäivitus avab
Chromiumi, navigeerib komplektis oleva leheni ja väljastab `resultType: "complete"` väärtusega
`structuredContent.title` võrdub `MCP browser lesson`. Mudelit ei kutsuta.
macOS-is/ja Linuxis kasuta `python3`, lühikest teed, näiteks `/tmp/mcp10-env`, ning selle
keskkonna `bin/python`; Playwrighti Linuxi süsteeminõuded võivad vajada
`python -m playwright install --with-deps chromium`.

Sisse kantud lukufailid salvestavad sõltuvuste täpsed versioonid ja räsi. Alternatiivina
pipile paigalda uv **0.13.10** ja käivita:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Need on lähtekoodist käivitatavad õppetunnid, mitte paigaldatud Pythoni distributsioonid. Kui
paketi host pole saadaval, kasuta heakskiidetud peeglit või lahenda TLS-i
probleem; ära lülita sertifikaadi kontrollimist välja. Vaata
[Inspectori seadistamine](inspector/README.md) valikulise lähtekoodist koostamise juhiste saamiseks.

### Sõltuvuste muutmine

Hoia failid `pyproject.toml`, `uv.lock`ja `requirements.lock` sünkroonis. Pärast
tahtlikku sõltuvusemuudatust kasuta dokumenteeritud uv-versiooni, et mõlemad lukufailid
selles kataloogis uuesti luua:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Vajaduse korral uuenda ülaltoodud versioonide baastaset. Näidiste valideerimise töövoog
kontrollib, kas manifest vastab failile `uv.lock` ja kas räsidega kontrollitud
nõuded vastavad külmutatud ekspordile. Seejärel testitakse mõlemat dokumenteeritud paigaldusviisi
eraldi puhastes keskkondades, sealhulgas kohaliku HTTP-kliendi/ja serveri
teste ning brauseriagendi vaikimisi kohaliku lehe töövoogu. Need kontrollid ei
tõenda valikulise reaalajas mudeli kasutuse, Azure'i sisselogimise ega GitHubi väliste kirjutustoimingute toimimist.

## Ühenduse mõistmine

Nendes näidetes võimaldab avastamine kliendil teada saada serveri identiteedi,
toetatud versioonid ja võimalused. Klient kasutab
`Client(..., mode="2026-07-28")` ja sellele järgneb
`client.session.send_discover("2026-07-28")`, valideerib tüübistatud vastuse
ning võtab selle kasutusele. Nii minnakse mööda sünteetilisest avastuspuhvrist, mille täidab
selgesõnalise versiooni režiim. Kontrollitakse reklaamitud versiooni ja kunagi ei
mindagi tagasi `initialize`. SDK 2.3.0 käsitleb päringupõhiseid versioone, kliendi võimalusi,
ja identiteedi metaandmeid, HTTP `Mcp-Method`/`Mcp-Name` päiseid ning serveri identiteeti,
vahemälu vihjeid ja `resultType`. Iga HTTP-päring on iseseisev;
näited ei kasuta `Mcp-Session-Id`, taastatavat SSE-d ega kaudset ühenduse olekut.

Testid katsetavad SDK marsruute tööriistade, ressursside ja viipade jaoks. Nendes kasutatakse
sünteetilisi ilmaandmeid, ajutist kohalikku Giti hoidlat, salvestatud redaktori
käivitamist ja simuleeritud teenusepakkuja vastuseid. Need ei loo GitHubi
hoidlaid, ava redaktorit, juuruta Azure'i ega tekita mudelikulusid.

## Ühenda ja juuruta turvaliselt

Eelista töölauatööriistade puhul stdio-t. HTTP seotakse ainult aadressiga `127.0.0.1`; selle Host-/ja Origini
lubatud loend on sisse lülitatud. Pilves majutatud agent ei pääse sinu kohalikule loopback-
aadressile. Laborite HTTP-serveritel puudub autentimine ja need pole tootmisteenused.
Ära ava neid avalike tunnelite kaudu ega muuda sidumisaadressi
aadressiks `0.0.0.0` lihtsama lahendusena.

Tootmiskeskkonnas rakenda TLS, MCP-autentimine sihtrühmaga seotud lühiajaliste tunnustega,
kasutajapõhised tööriistaõigused, selgesõnaline lähtekohtade lubatud loend, kvoodid, ajalõpud
ja isoleeritud töötajad. Ära edasta teenusepakkuja mandaate MCP-serveritele ega
käsitle serveri/leheteksti autoriteedina muudatuste tegemiseks. Enne juurutamist tutvu
[MCP turvalisuse parimate tavadega](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
.

## Tõrkeotsing

- Kui `python --version` pole versioon 3.13.17, paigalda see versioon ja loo
  keskkond enne lukufaili paigaldamist uuesti.
- Kui Chromium pole paigaldatud, käivita `playwright install chromium` käsk
  sama `$python` interpretaatoriga, millega agenti käivitad.
- Kui port 3001 on juba kasutusel, peata teine server enne järgmise käivitamist
  või määra `PORT` ja uuenda kliendi URL-i.
- Kui `server/discover` aegub, kontrolli Pythoni versiooni, keskkonda ja
  serveri tõrkeid. Käivitus pole õnnestunud enne, kui avastamine on lõpule jõudnud.
- Fikstuuri kasutav test ei tõenda, et reaalajas teenusepakkuja, GitHubist kloonimine
  või töölauahost toimib. Järgi iga labori valikulisi reaalajas toiminguid eraldi.

## Järgmised sammud

Alusta [1. laborist](lab1/README.md). Pärast 4. laborit jätka
[Moodul 11: MCP-serveri praktilised laborid](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->