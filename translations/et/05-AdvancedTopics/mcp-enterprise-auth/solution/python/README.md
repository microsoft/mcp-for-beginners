# Ettevõtte autentimine Pythonis

> See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivitage kasutaja delegeerimine, kliendi mandaatide laiendus ja ettevõtte hallatav
autoriseerimine kohaliku IdP, kohaliku MCP autoriseerimisserveri ja kahe
kohaliku MCP-serveriga. Lugege [õppetunni ülevaadet](../../README.md) esmalt.

> [!CAUTION]
> Need on õppeotstarbelised näidisobjektid, mitte tootmiskood. Need allkirjastavad tokeneid
> mälus loodud ajutiste ES256 võtmetega, kasutavad fikseeritud kella ja suunavad
> „HTTP-päringud” funktsioonikutsete kaudu. Need ei avalda JWKS-i, vaheta
> võtmeid, säilita saladusi turvaliselt ega ava soklit. Päris juurutustes kasutage oma identiteedipakkujat ja
> MCP SDK OAuthi tuge.

## Eeltingimused ja seadistus

Kasutage Python 3.13.17. Selles kataloogis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-is/Linuxis aktiveerige käsuga `source .venv/bin/activate` selle asemel.
Ainus fikseeritud versioon on MCP SDK 2.3.0. See installib ka PyJWT ja `cryptography`, mida
näidisobjektid kasutavad tokenite allkirjastamiseks. Testide käivitamiseks pytestiga installige lisaks
`"pytest>=9.2.0,<10"`. Ka standardteegi `unittest` käivitaja töötab.

## Käivitamine

```powershell
python -W error demo.py
```

Demo käivitab kaheksa stsenaariumi ja prindib ühe JSON-aruande. Aruanne ei
sisalda kunagi tokenit. Võrrelge seda
[oodatava väljundiga](../../README.md#expected-output).

HTTP-jäljendite uuesti genereerimiseks failis `../../transcripts`käivitage:

```powershell
python -W error demo.py --write-transcripts
```

Test võrdleb sisse kantud jäljendeid värske väljundiga, seega genereerige need uuesti
iga kord, kui muudate näidisobjekti.

## Kontrollimine

```powershell
python -W error -m pytest -q
```

Või ilma pytestita:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Oodake 33 edukalt läbitud testi. Need ei vaja võrku: üks test keelab soklid ja
käivitab kõik stsenaariumid. Iga test lõpeb auditiga, mis kontrollib iga väljastatud või
vastu võetud tokenit konfiguratsioonist võetud piirangute alusel, nii et voog, mis avardab
juurdepääsu, kukub läbi selle käivitanud testi. Vt
[Kontrollige käitumist](../../README.md#verify-the-behavior) testide puhul, mis on seotud
iga kriteeriumiga.

## Selle kataloogi sisu

| Fail | Mida see teeb |
| --- | --- |
| `idp.py` | Ettevõtte identiteedipakkuja. Autendib kasutajad ja vahetab seejärel ID-tokeni ID-JAGi vastu (RFC 8693) rühmapoliitika alusel. |
| `authorization_server.py` | MCP autoriseerimisserver tee sisaldava väljastajaga. Toetab `authorization_code` PKCE-ga, `refresh_token`, `client_credentials`ja JWT kandjatunnuse andmisvoogu ID-JAGide jaoks. Keeldub värskendustokenitest, kui neid pole seadistatud. |
| `resource_server.py` | MCP serveri HTTP-kiht. Kontrollib `typ`, `iss`, `aud`, ulatust ja `Mcp-Method` ning `Mcp-Name` päiseid ning pakub kaitstud ressursi metaandmeid. |
| `discovery.py` | Koostab metaandmete URL-id SEP-2351 järjestuses ja kontrollib metaandmeid `issuer`. |
| `client.py` | Kolm klienti: kasutaja delegeerimine, teenus ja EMA agent. Samuti RFC 9207 kontroll, laienduse läbirääkimine, varuvariant ja väljastaja järgi määratavad mandaadid. |
| `world.py` | Seob osapooled üheks mälusiseseks maailmaks, suunab päringud hosti ja tee järgi ning keeldub kõigist hostidest, mida ta ei halda. |
| `tokens.py` | Ainult õppeotstarbeks mõeldud JWT allkirjastamise ja kontrollimise abifunktsioonid. |
| `wire.py` | Väikesed HTTP-laadsed päringu- ja vastusetüübid. |
| `asgi.py` | ASGI-adapter, mis võimaldab MCP SDK OAuthi pakkujatel näidisobjekte protsessi sees kasutada. |
| `demo.py` | Käivitab stsenaariumid, prindib aruande ja renderdab jäljendid. |
| `test_enterprise_auth.py` | Testid. |

## Proovige teistsugust näidisseadistust

`world.build_world()` võtab märksõnaargumente, mis muudavad korraga üht asja.
Näiteks lülitage autoriseerimisserveri metaandmetes ID-JAGi profiil välja
ja andke EMA agendile varuklient. Sellest kataloogist:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Oodatav väljund:

```text
200 ['fallback:authorization_code']
```

Ilma `fallback=`tekitab agent erindi `ExtensionUnavailable` enne, kui see saadab
Lugege `build_world` failis `world.py` teiste seadete kohta, näiteks
nagu `metadata_location`, `issue_refresh_tokens`, `include_iss`, ja
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->