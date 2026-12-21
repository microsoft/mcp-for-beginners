# Iskanje po dokumentaciji in študijski načrti z MCP

Uporabite uradni MCP Python SDK za iskanje dokumentacije in pripravo
tedenskega učnega načrta. Oba scenarija ukazne vrstice se privzeto izvajata na pravem lokalnem
strežniku MCP, brez poverilnic ali dostopa do omrežja po namestitvi.
Isti odjemalci podpirajo tudi oddaljene končne točke Streamable HTTP.

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta rešitev podpira [dokumentacijski primer](../../README.md),
vmesno vajo, ocenjeno na 45–90 minut brez upoštevanja priprave. Najprej dokončajte
ta [uvod za odjemalca](../../../../03-GettingStarted/02-client/README.md)
. Odjemalec zahteva iskanje; lokalni strežnik posreduje majhen,
izbran nabor referenc. Spodnji vodič se poveže z lokalnim strežnikom
prek Streamable HTTP z uporabo `--server`. Brez `--server` (ali z
`--server demo`), odjemalec zažene lokalni strežnik in komunicira prek
standardnega vhoda in izhoda (stdio) namesto tega.

## Predpogoji in namestitev

Uporabite Python 3.10 ali novejši. Ta primer je bil preizkušen s Pythonom 3.13.17 in
`mcp==2.3.0`. V tem imeniku:

```shell
python -m venv .venv
```

Aktivirajte okolje:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Model Azure OpenAI, poverilnice Azure ali plačljiva uvedba niso potrebni.

## Zaženite strežnik brez povezave

V tem imeniku zaženite predstavitev na povratni zanki v aktiviranem terminalu:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Pustite ga zagnanega za vaje, odjemalske ukaze spodaj pa izvedite v
drugem terminalu z aktiviranim okoljem v istem imeniku. Ko končate, strežnik ustavite s Ctrl+C
Vmesnik za povratno zanko sprejema povezave samo z vašega računalnika; ta predstavitev
nima preverjanja pristnosti in ni namenjena produkcijski uporabi.

## Scenarij 1: Iskanje dokumentacije

Zaženite interaktivno iskanje:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Vnesite `Azure Functions`, `Key Vault`, ali `MCP`; vnesite `exit` ali `quit` za ustavitev.
Za ponovljivo posamezno poizvedbo:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Ta `demo_server.py` strežnik izpostavlja `microsoft_docs_search` orodje z uporabo
`MCPServer`. Išče majhen skrbno izbran nabor referenc in označi
vsak odgovor `OFFLINE DEMO`; ne trdi, da pridobiva vsebino Learn v živo.
Za neujemajočo se temo se izpiše izrecno sporočilo »Ni lokalnih referenc za ujemanje«.
Za ukaz z eno poizvedbo pričakujte `MCP 2026-07-28: server discovery verified.`
in `OFFLINE DEMO` rezultat, ki vsebuje URL pregleda Azure Functions.

## Scenarij 2: Ustvari študijski načrt

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Izpustite argumente za interaktivni vnos teme in trajanja. Trajanje je
omejeno na 1–12 tednov, da se omejijo oddaljene zahteve. Odjemalec išče
osnove v 1. tednu, vadnice v vmesnih tednih in pregled projekta/v
zadnjem tednu. Enotedenski načrt se začne z osnovami.

Izhod vključuje en razdelek za vsak teden in vsebino dokumentacije orodja,
vključno z morebitnimi izvornimi URL-ji. To je determinističen načrt, zasnovan na iskanju, **ne**
odgovor, ki ga je ustvaril LLM, ali preverjen učni načrt za certificiranje. Rezultati se lahko prekrivajo
med tedni; predstavitvena različica brez povezave namenoma vsebuje le nekaj referenc. Preglejte
vire in prilagodite vaje svojim učnim ciljem.
Pri zgornjem ukazu preverite, ali so na voljo `# Study plan: Azure Functions` in razdelke
`## Week 1` do `## Week 4`. Vrednost nič tednov se zavrne pred vzpostavitvijo povezave.

## Odpravljanje težav

- **`No module named mcp`:** Aktivirajte navidezno okolje in znova zaženite
  zgornje namestitvene ukaze z istim `python` izvršljivim programom.
- **Aktiviranje je v PowerShellu blokirano:** Zaženite tolmač navideznega okolja
  neposredno z `-m pip` za namestitev ter za oba zgornja ukaza strežnika
  in odjemalca, pri čemer zamenjajte `python` z `.\.venv\Scripts\python.exe`.
- **Ni ustreznih lokalnih referenc:** Poskusite `Azure Functions`, `Key Vault`, ali `MCP`.
  Predstavitev brez povezave ne išče poljubnih tem.
- **Oddaljeno odkrivanje ne uspe:** Preverite URL in podprto revizijo ponudnika.
  Uporabite `--legacy-server` samo, če namerno uporabljate starejšo končno točko; to ne
  dokazuje podpore za trenutni protokol.
- **Orodje za iskanje manjka:** Preverite, ali izbrani strežnik ponuja
  `microsoft_docs_search`; tega orodja ne ponuja vsak strežnik MCP.
- **Pri lokalnem odkrivanju prek stdio poteče časovna omejitev:** V sistemu Windows s Pythonom 3.13.14 in
  `mcp==2.3.0`, je pri privzeti predstavitvi potekla časovna omejitev med `server/discover` v enem
  okolju. Nastavitev `$env:PYTHONUNBUFFERED = "1"` v PowerShellu je omogočila
  nekaterim klicem stdio, da so uspeli v tem okolju, vendar ni odpravila vseh
  časovnih omejitev. Namesto tega uporabite [strežnik HTTP na povratni zanki](#start-the-offline-server) namesto tega
  če klic še vedno ne uspe. Rezultati se lahko razlikujejo pri drugih konfiguracijah.

## Sodobni oddaljeni strežniki

Izberite svojo sodobno končno točko z `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Ta [strežnik brez povezave](#start-the-offline-server) zgoraj je en primer. Ohranite ga
vezanega na loopback; nima preverjanja pristnosti.

Odjemalec uporablja **MCP 2026-07-28** izrecno. Pošilja `server/discover`,
preveri strežnikovo `supportedVersions`, sprejme ta rezultat, prikaže orodja in
nato pokliče `microsoft_docs_search`. Samo datumski način SDK-ja lahko lokalno sproži odkrivanje
lokalno, zato je izrecni `send_discover` pomemben pri preverjanju strežnika.
Ni sodobnega `initialize` rokovanja. SDK zagotavlja metapodatke za posamezno zahtevo
in usmerjevalne glave HTTP, vključno z `Mcp-Method` in `Mcp-Name` za klice orodij.

Zavrnjeno odkrivanje se konča z neničelno izhodno kodo procesa. Odjemalec nikoli
ne preide samodejno na nižjo različico. Za besedilno vsebino se ne predpostavlja, da je JSON; samo strukturirani
rezultati se serializirajo, napake orodij, prazni rezultati in nepodprta nebesedilna
vsebina pa izrecno povzročijo napako, namesto da bi se spremenili v uspešen načrt študije.

## Microsoft Learn: Izrecna podpora za interoperabilnost z zastarelimi sistemi

Dne **3. decembra 2026**, je bila dejanska zahteva SDK-ja, poslana na
`https://learn.microsoft.com/api/mcp` vrnila
`Method 'server/discover' is not available.` Iskanje v živo in dvotedenski načrt
uspela le z izrecno podporo za interoperabilnost s starejšimi različicami, s pogajanji o **2025-06-18**.
To ni dokaz, da zunanja storitev podpira MCP 2026-07-28.

Ta [opazovanja omrežnega prometa z dne 5. decembra](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ohranjajo napako pri sodobnem odkrivanju in ločeno zastarelo rokovanje/kataloški
seznam. Ponovno so opazili 2025-06-18, ne da bi uporabili katero koli orodje. Ti datirani
posnetki dopolnjujejo, ne pa nadomeščajo, opazovanje z dne 3. decembra.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

To so omrežni klici samo za branje. `--legacy-server` izpiše dejansko dogovorjeno
revizijo na standardni izhod za napake in zahteva izrecno izbrano končno točko. Uporabite ga samo, kadar
želite preizkusiti starejši zunanji strežnik, ne pa potrditi podpore za sodobne strežnike.
Ko ponudnik nadgradi sistem, odstranite zastavico in znova zaženite strogo preverjanje odkrivanja.
Za te poizvedbe Learn ne potrebujete ključa API ali računa Azure.

## Ponovljivo preverjanje brez povezave

V korenskem imeniku repozitorija, po namestitvi odvisnosti tega vzorca:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Preizkusi zaženejo dejanske `MCPServer` primerke, uporabijo nameščeni `Client`, in
Preizkusi HTTP pregledajo zahteve, ki so dejansko
poslane prek povratne zanke: odkrivanje, seznam orodij/klicanje, metapodatke o različici,
`Mcp-Method`, `Mcp-Name`, in odsotnost inicializacijskega rokovanja ali sejne
glave. Preizkusijo tudi podprocese CLI, privzeti stdio in tedensko
vsebino, omejitve vnosa in posredovanje napak. Ne vzpostavljajo stika s storitvami v oblaku.

Preskusi brez povezave ne dokazujejo, da VS Code, overjeni ponudniki ali
uvajanja v oblak tretjih oseb podpirajo ciljno revizijo.

## Scenarij 3: Dokumentacija v urejevalniku

Za izvorno nastavitev Copilota glejte `mcpServers` primer v
[vodiču v urejevalniku](../scenario3/README.md). Priložena
[konfiguracijska datoteka](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) uporablja urejevalniško upravljano `servers`
obliko zgolj zaradi združljivosti z obstoječim ogrodjem Local; ne uporabljajte je kot izvorni
koren delovnega prostora `.mcp.json`.
sama konfiguracija ne potrjuje podpore za ciljno revizijo.

## Viri

- [Uradni Python SDK v različici v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementacija odjemalca](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementacija odkrivanja sej](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Različice MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Strežnik MCP za Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Kaj sledi

Vrnite se k [študiji primera](../../README.md#check-your-understanding) za primerjavo
lokalnega in oddaljenega iskanja ali pa preizkusite neobvezno [vejo VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->