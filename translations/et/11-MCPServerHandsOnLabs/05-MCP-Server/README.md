# MCP-serveri teostus

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythonit **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectorit **2.18.0**.
Ühine [lähtekood](../../../../11-MCPServerHandsOnLabs/solution/server.py) kasutab ametliku SDK
kõrgtaseme `MCPServer` klassi.
Arvesta 45–90 minutiga, millele lisandub seadistusaeg. Läbi [labor 04](../04-Database/README.md)
ja seadista piiratud õigustega andmebaasikasutaja päris kliendi käivitamiseks. Võrguühenduseta protokollitestid vajavad ainult
kohalikku [seadistust](../solution/README.md#run-without-external-services).

## Õpieesmärgid

- Loo korrastatud MCP-server praeguse ametliku SDK-ga.
- Kasuta ühendusekogumit ja käsitle vigu selgesõnaliselt.
- Loo skeemi introspekteerimise ja päringute käivitamise tööriistad.
- Piira RLS-i kontekst ühe toiminguga.
- Lisa tervisekontrollid ja jälgitavus.
- Testi kohalikult ja ühenda ühilduva VS Code'i hostiga.

## Tutvu kompositsioonijuurtega

Serveri [tehas](../../../../11-MCPServerHandsOnLabs/solution/server.py) võtab vastu `Repository`,
`Embedder`ja usaldatud `Principal`. See registreerib viis tööriista kindlas järjekorras.
Tootmiskeskkonna kood `main` loob need sõltuvused SDK elutsükli sees;
testid annavad välised sõltuvused ette, kuid kasutavad siiski päris SDK ruuterit.

Kaks olulist importi, mis on kopeeritud testitud lähtekoodist, on järgmised:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` on päringupõhine. See pakub praeguseid protokolli metaandmeid ja MRTR-i
sisendvastuseid. See pole koht, kuhu talletada kasutaja/poevalikut tulevaste
päringute jaoks, ning selle protokolli logiteavituste abifunktsioonid on aegunud alates
2026-07-28; logi selle asemel Pythoni `logging` mooduli kaudu stderr-i.

`dependencies` Failis [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) avatakse ja suletakse asyncpg
ühendusekogum, Entra mandaat ja HTTP-klient. Käivitamisel lükatakse tagasi superkasutaja- ja käitusaja rollid. Järgi
`BYPASSRLS` juhiseid [laboris 04](../04-Database/README.md) tagamaks,
et roll poleks ka omanik ning sellel oleksid ainult ettenähtud õigused.

## Tee avastuspäring enne tööriistade kutsumist

Käivita [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), mitte pärandlikku lähtestusjada.
See kasutab `Client(..., mode="2026-07-28")` ja saadab selgesõnaliselt
`client.session.send_discover("2026-07-28")` enne `client.call_tool`.
See valideerib vastuse `types.DiscoverResult.model_validate`ning võtab
selle tulemuse kasutusele ja kontrollib `client.session.protocol_version` kas `2026-07-28`.
SDK versioonis 2.3.0 laadib fikseeritud režiim sünteetilise avastusteabe eellaaditult: selle kutsumine
`client.session.discover()` üksi võib tagastada selle vahemälu ilma
serveriga ühendust võtmata. Päringu selgesõnaline saatmine kinnitab, et server seda tegelikult toetab.

SDK loob iga päringu jaoks reserveeritud metaandmed ja serialiseerib Pythoni
snake_case väljad protokollinimedeks. Edukad juhtmeprotokolli vastused sisaldavad
`resultType: "complete"`; MRTR-i vastused sisaldavad `resultType: "input_required"`.
Toetamata versioonide korral saadakse veateade `-32022`, nagu näitas juhtmetest.

Ära lisa ühenduse/seansi lähtestamise suvandeid. Poe ja kuupäeva argumendid
kuuluvad iga päringu juurde. Rakendus kasutab kohaliku harjutuse jaoks sihilikult stdio-t;
kaugühendusega Streamable HTTP vajab eraldi
[autoriseerimispiiri](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Käivita rakendus

Lõpeta [seadistamine](../solution/README.md) ja loo esmalt andmebaas.
Käivita `solution`usaldusväärsed keskkonnaväärtused määrates:

```powershell
.\.venv\Scripts\python.exe client.py
```

See käivitab serveri alamprotsessina, teeb avastuspäringu ja küsib
Seattle'i aruannet kuupäeva `[2026-01-01, 2027-01-01)`kohta. Sünteetiliste algandmete korral
sisaldab aruanne toodet Rain jacket, kahte ühikut ja tulu `"160.00"`. Tõrgete korral
klient annab vea, selle asemel et kuvada tühja „õnnestunud” tulemust.

Et teine host saaks protsessi käivitada, seadista see täitma `server.py`
sama virtuaalkeskkonna abil. Ära väljasta käsitsi bännereid ega diagnostilisi
andmeid stdout-i; stdio-transport haldab stdout-i. Logid suunatakse stderr-i.

## Kontrolli tervist ja tõrkeid

`health(store_id)` autoriseerib poe ja kontrollib andmebaasi, kasutades sama
tehingu ulatusega teed nagu andmetööriistad. See pole avalik autentimata
haldustoimingute lõpp-punkt. `schema(store_id)` tagastab tabelite/veerumetaandmed
mis on piiratud rollile nähtavad, mitte kliendikirjete sisu.

Käivita võrguühenduseta protokollitestid enne väliste teenustega ühendamist:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testid käivitavad iga tööriista ametliku SDK marsruutimise kaudu ja kontrollivad toorest
stdio-protokolli eraldi. Need ei kinnita andmebaasi valmisolekut päriskeskkonnas.

## Harjuta

Jälgi `sales_summary` dekoraatorit, skeemi, argumentide valideerimist, identiteedi
kontrolli, hoidla väljakutset ja serialiseeritud tulemust. Käivita `solution`, käivita
olemasolev vigase päringu test:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Vaata selle kuupäevavahemiku juhtumit ja veendu, et test kinnitab sõltuvuste väljakutsete puudumist.
Võrdle tööriista viga protokolliveaga, mis tekib toetamata versiooni korral.

Kontrolli oma arusaamist: vigane kuupäevavahemik põhjustab tööriistavea; toetamata
protokolliversioon lükatakse protokollipiiril tagasi veaga `-32022`.

## Mida õppisid

SDK pakub protokolli toimemehhanismid; rakenduse kood tagab piiritletud
toimingud ja autoriseerimise. [Eelmine: andmebaasi kavandamine](../04-Database/README.md) |
[Järgmine: tööriistade arendamine](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->