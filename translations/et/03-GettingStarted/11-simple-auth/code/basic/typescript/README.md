# Kohalik kandjaautentimine

See õppetund lähtub spetsifikatsioonist [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita kandjaautentimistõendiga kaitstud kohalik server.

## Mida õpid

Saada päringuga õppetööks mõeldud token ja vaata, kuidas kehtetu token tagasi lükatakse.

## Eeltingimused

Kasuta Node.js 26.14.0 LTS-i. See on kohalik õppetööks mõeldud autentimistõend, mitte OAuthi
autoriseerimisserver ega tootmiskeskkonna autentimislahendus. Kaugjuurutused
nõuavad HTTPS-i ja spetsifikatsioonis kirjeldatud autoriseerimisvoogu.
Tutvu esmalt [autentimisõppetunniga](../../../README.md) .

## Seadistamine ja käivitamine

Paigalda selles kataloogis sõltuvused ja koosta näidis:

```sh
npm ci
npm run build
```

Loo PowerShellis juhuslik õppetööks mõeldud token ja käivita server:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Kopeeri kuvatud token privaatselt; ära lisa seda versioonihaldusse ega jaga terminaliväljundit.
Ava selles kataloogis teine PowerShelli terminal, määra
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` ja käivita
`npm run client`.
Fikseeritud versiooniga klient avastab serveri ja kutsub `get-current-time`.
Väljundis kuvatakse see tööriist ja praegune UTC-aeg; kellaaeg muutub.
Server kuulab ainult aadressil `127.0.0.1:8000`, kontrollib Host- ja Origin-päiseid ning valideerib
kandja autentimistõendit iga päringu korral. See ei loo MCP-seanssi.

Muuda kliendi keskkonnamuutuja väärtust, et kontrollida `401 Unauthorized`. Puuduvad
autentimistõendid ja autentimistõendid ilma `Bearer` eesliiteta lükatakse samuti tagasi.

## Mõisted

Kandjatoken annab juurdepääsu kõigile, kes selle esitavad. Hoia see salajas.
See näidis võrdleb kohalikku tokenit; see ei väljasta ega valideeri OAuthi tokeneid.

## Tõrkeotsing

Kui klient ei saa ühendust, kontrolli, kas server töötab endiselt ja kas mõlemad
terminalid kasutavad sama tokenit ning porti 8000 ei kasuta mõni teine protsess.

## Kontrolli arusaamist

Kas õppetööks mõeldud token on tootmiskeskkonna OAuthi teostus? Ei. See näide
kasutab kohalikku kandja autentimistõendit ega rakenda autoriseerimisserverit.

## Kokkuvõte

Klient saadab serverile iga päringuga kohaliku õppetööks mõeldud tokeni.

## Mis järgmiseks

Jätka [autentimise lahendusega](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->