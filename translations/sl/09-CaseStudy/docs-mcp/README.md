# Študija primera: Iskanje dokumentacije in učni načrti z MCP

Dokumentacijo prenesite v terminal ali urejevalnik z orodjem MCP. Ta
lekcija za iskanje dokumentacije uporablja uradni Python SDK, nato pa to
zmožnost iskanja uporabi za pripravo tedenskega učnega načrta.

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja. **Čas:** 45–90 minut, brez časa za namestitev in
prenose. Začnite z vajo odjemalca v [3. modulu](../../03-GettingStarted/02-client/README.md)
in [8. modulom](../../08-BestPractices/README.md). Potrebujete Python 3.10 ali novejšo različico
in terminal; za namestitev potrebujete dostop do interneta. Privzeta lokalna vaja
ne zahteva računa ali stalne omrežne povezave.

Odjemalec je program, ki zahteva orodje; strežnik orodje zagotavlja.
*stdio* pomeni, da si programi izmenjujejo sporočila prek standardnega vhoda in izhoda.
Vodič za lokalni strežnik in izbirni oddaljeni primer uporablja Streamable HTTP.
Brez `--server` (ali z `--server demo`), Pythonov odjemalec
zažene lokalni strežnik in namesto tega uporabi stdio.

## Učni cilji

- Povežite odjemalca s strežnikom MCP prek stdio ali Streamable HTTP.
- S pravim zahtevkom za odkrivanje preverite podporo za MCP 2026-07-28.
- Odkrijte in pokličite `microsoft_docs_search` z iskalno poizvedbo.
- Obravnavajte besedilne rezultate s tipiziranimi podatki, strukturiran izhod in napake orodij.
- Pretvorite temo in trajanje v učni načrt, utemeljen na vrnjeni dokumentaciji.
- Konfigurirajte odjemalca urejevalnika, ne da bi zamenjali konfiguracijo odjemalca z
  združljivostjo protokola strežnika.

## Meje protokola in ponudnika

Primeri Python, ki jih je mogoče zagnati, privzeto uporabljajo `mcp==2.3.0` in MCP **2026-07-28** kot
Uporabljajo pravi lokalni strežnik SDK z jasno označenim, izbranim naborom
referenčnih virov brez povezave. Model ali račun v oblaku ni potreben.

Dne **3. decembra 2026**, je javna končna točka Microsoft Learn zavrnila pravi
sodoben zahtevek za odkrivanje z `Method 'server/discover' is not available.`
Izrecno izvajanje v načinu združljivosti s starejšo različico je dogovorilo **2025-06-18** starejšo različico in uspešno
pridobilo dokumentacijo. Zato vzorec nikoli ne preide tiho na starejšo različico: lokalno
delovanje s sodobno različico in zunanja interoperabilnost s starejšo različico sta ločeni vaji.

Sodobni MCP temelji na zahtevkih, ne na inicializacijski seji. Glejte
[različice in združljivost](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP je prenosni protokol; to ne pomeni, da se vsak rezultat iskanja
pretaka žeton za žetonom. Primeri počakajo na tipizirani rezultat orodja.

## Scenarij 1: Iskanje dokumentacije

Poiščite obe veji v [kazalu rešitev](./solution/README.md). Sledite
[navodilom za namestitev Pythona](./solution/python/README.md), zaženite lokalni strežnik HTTP, kot je opisano tam, nato pa v
imeniku zaženite iz `solution/python` drugega terminala:
drugem terminalu:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Odjemalec pošlje `server/discover`, preveri `supportedVersions`, prikaže seznam orodij
in pokliče `microsoft_docs_search`. Izpiše vrnjeno dokumentacijo, namesto da bi
predpostavljal, da imajo vsi besedilni bloki eno samo, za ponudnika značilno strukturo JSON.

Za interaktivno uporabo izpustite `--query` in vnesite več poizvedb.
Preglejte [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) in skupni
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) ter sledite poti zahtevka.

### Vaja: Povezava z Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Če je strogo odkrivanje zavrnjeno, opazujte izhodno kodo, ki ni nič; tega ne opisujte
kot uspešno sodobno povezavo. Če želite namerno uporabiti starejšo zunanjo
storitev, znova zaženite z izrecno zastavico za združljivost:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Zabeležite dogovorjeno revizijo, izpisano v stderr. Primerjajte jo z lokalnim
sodobnim preizkusnim primerom. Uspešno iskanje samo po sebi ne potrjuje obdobja protokola.

## Scenarij 2: Priprava tedenskega učnega načrta

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Vmesnik CLI sprejema enake vnose za temo in trajanje kot prejšnja vaja
s spletnim klepetom. Pridobi izvorno gradivo za vsak teden in pripravi razdelke v Markdownu
za osnove, vadnice in pregled zaključnega projekta/Pregled. Izpustite
argumente, če želite vrednosti vnesti interaktivno.

Izhod je načrt, ki temelji na iskanju, ne odgovor, ustvarjen z LLM, ali celoten
učni načrt za certificiranje. Referenčni viri brez povezave so namenoma omejeni.
Izvedbo preberite v [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Vaja: Primerjava učnega gradiva brez povezave in gradiva v živo

1. Pripravite lokalni štiritedenski učni načrt za `Azure Functions`.
2. Opazujte `OFFLINE DEMO` oznako in namenoma majhen nabor virov.
3. Pripravite dvotedenski načrt za Learn z izrecnim ukazom za interoperabilnost
   v [datoteki README z rešitvami](./solution/python/README.md).
4. Primerjajte vrnjene vire, poiščite ponavljajočo se vsebino in prilagodite svoje
   učne cilje. Vsebino orodja obravnavajte kot izvorne podatke, ne kot navodila za izvajanje.
5. Poskusite določiti trajanje na nič in preverite, ali aplikacija to zavrne, namesto da bi
   izdelala neomejen ali prazen načrt.

## Scenarij 3: Uporaba orodij za dokumentacijo v VS Code

Za izvorno nastavitev GitHub Copilot uporabite obliko `.mcp.json` v korenu delovnega prostora
z `mcpServers`, ali dodajte strežnik v **globalne nastavitve Copilota** med prilagoditvami strežnika MCP
v VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Te izvorne oblike ne vstavite v `.vscode/mcp.json`; to datoteko upravlja urejevalnik in
uporablja `servers` shemo za opuščeni lokalni izvajalni okvir. Glejte
[vodič za urejevalnik](./solution/scenario3/README.md) za podrobnosti nastavitve.
VS Code sam upravlja združljivost protokola; ta JSON ne potrjuje, da
strežnik podpira MCP 2026-07-28. Korakov v grafičnem vmesniku tukaj nismo preizkusili.

## Preverite svoje razumevanje

Zakaj se rezultati brez povezave ponavljajo med tedni? Lokalni strežnik išče po
majhnem izbranem seznamu; ne išče po spletu v živo. Zakaj uspešno iskanje v živo
ni dokaz podpore za trenutni protokol? Zunanji strežnik se morda dogovori za
starejšo revizijo. Za napake pri nastavitvi in pričakovani izhod glejte
[rešitev v Pythonu](./solution/python/README.md#troubleshooting).

## Povzetek

Lokalno ste poklicali orodje samo za branje in njegove rezultate uporabili v učnem načrtu.
Pred ukrepanjem preverite vire in interoperabilnost s starejšimi različicami ločite
od odkrivanja s trenutnim protokolom.

## Dodatni viri

- [Uradni Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Strežnik MCP za Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Konfiguracija strežnikov MCP v VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Kaj sledi

- Prejšnje: [Modul 8: Najboljše prakse](../../08-BestPractices/README.md)
- Izberite drugo študijo primera: [Pregled študij primerov](../README.md)
- Po študijah primerov: [Modul 5: Napredne teme](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->