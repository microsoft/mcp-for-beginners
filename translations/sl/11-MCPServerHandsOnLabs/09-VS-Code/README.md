# Integracija VS Code

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
Izberite različico VS Code/Copilot, ki podpira ciljni protokol in MRTR.
Preden se zanesete na integracijo gostitelja, preverite združljivost nameščene različice.
Načrtujte 45–90 minut, brez časa za pripravo. Opravite
[testiranje](../08-Testing/README.md) in zaženite pravega odjemalca za
zbirko podatkov iz laboratorijske vaje 04. Ta izbirna vaja zahteva tudi združljivo
namestitev VS Code/Copilot.

## Učni cilji

- Konfigurirajte nastavitve gostitelja MCP za maloprodajni strežnik.
- Uporabljajte orodja iz AI Chat s soglasjem uporabnika.
- Odpravljajte napake pri zagonu in napake protokola.
- Izboljšajte specifičnost poizvedb v naravnem jeziku.
- Prilagodite razvojno delovno okolje.
- Ločite konfiguracije in poverilnice več strežnikov.

## Konfigurirajte strežnik Copilot stdio

Najprej zaženite [uradnega odjemalca SDK](../../../../11-MCPServerHandsOnLabs/solution/client.py) uspešno z
dejansko bazo podatkov. S tem ločite napake aplikacije/baze podatkov od združljivosti gostitelja.

Za novo konfiguracijo Copilota uporabite izvorno prenosno obliko v
workspace-root `.mcp.json` ali `$COPILOT_HOME/mcp-config.json` (ali
`~/.copilot/mcp-config.json` kadar `COPILOT_HOME` ni nastavljeno). Izvorna oblika
uporablja `mcpServers`, ne `servers`, in ne podpira pozivov za vnos v urejevalniku
kot so `${input:...}`. Oglejte si [trenutne konfiguracije VS Code MCP
reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za lokacije konfiguracije, uporabniški vmesnik za nastavitev in aktualne podrobnosti o združljivosti.

Nastavite `MCP_BEG_PYTHON` in `MCP_BEG_SERVER` na absolutni poti do
izvedljive datoteke Pythona okolja in `solution/server.py`. Nastavite
`RETAIL_DATABASE_URL` prek zaupanja vrednega lokalnega mehanizma za skrivnosti; ne zapisujte njegove
vrednosti v to datoteko. Proces Copilot mora podedovati te spremenljivke. V
lupini PowerShell v korenu repozitorija, na primer:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Uporabite ustrezne absolutne poti in nastavitev okolja v sistemu macOS ali Linux.
Znova zaženite VS Code, če je že deloval, da proces strežnika podeduje
spremenljivke. Poročilo samo za zbirko podatkov ne potrebuje nastavitev Azure. Če želite uporabljati iskanje,
dodajte `AZURE_OPENAI_ENDPOINT` in `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` v
`env` objekt kot `"${AZURE_OPENAI_ENDPOINT}"` in
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, nato pa te spremenljivke nastavite v
okolju, iz katerega se zažene VS Code.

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

Ti `${NAME}` sklici uporabljajo spremenljivke iz okolja, ki zažene
proces strežnika Copilot.
Nikoli ne posredujte vnosnega/zagotovitvenega DSN-ja. Delovni prostor `.mcp.json` je mogoče
deliti, zato v njem ne hranite poverilnic.

V predvidenem klepetu Copilot uporabite **Klepet: Odpri prilagoditve** in izberite
**Strežniki MCP** za upravljanje strežnika ali preverjanje njegovih nastavitev. Pred nadaljevanjem preglejte morebitna opozorila o zaupanju strežniku in
pozive za odobritev orodij. Koren delovnega prostora `.mcp.json` je lahko
na voljo v **MCP: Dodaj strežnik** samo, če je omogočena ustrezna eksperimentalna
nastavitev delovnega prostora; obstoječo datoteko je še vedno mogoče prebrati. Upoštevajte
aktualno referenco za uporabniški vmesnik nameščene različice.

`.vscode/mcp.json` z vrhnjo ravnjo `servers` in `inputs` je
konfiguracija, ki jo upravlja urejevalnik, za združljivost z Local harness, ne pa izvorni
format Copilot. Local harness je zastarel in predviden za odstranitev februarja 2027; ta format uporabite samo za vzdrževanje obstoječe namestitve Local, ne pa
za konfiguracijo novega strežnika Copilot.
Pozivi za vnos v urejevalnik niso podprti v izvorni konfiguraciji Copilot.
Pozivi za vnos v urejevalnik niso podprti v izvorni konfiguraciji Copilot.

Nobeni `initializationOptions` niso potrebni. V objekt za rokovanje ne vključujte shrambe, žetona ali zastavice funkcije
v objektu za rokovanje. Strežnik zahteva trenutni protokol na orodnem
robu; uporabite odjemalca SDK, če gostitelj še vedno uporablja starejšo različico.

## Postavljajte omejena vprašanja

V Klepetu izberite želena orodja in preglejte vsak predlagani klic:

- "Za Seattle povzemite prihodke od izdelkov od 2026-01-01 vključno do
  2027-01-01 izključno."
- "V Seattlu poiščite izdelke za nepremočljiva vrtnarska oblačila; vrnite največ pet."
- "Prikažite vidno maloprodajno tabelo/metapodatke o stolpcih za Seattle."

Imena v pozivu ne omogočajo dostopa. V skladu s seattelsko omejeno procesno
konfiguracijo mora zahteva za Redmond spodleteti. Opisi izdelkov in rezultati iskanja
so podatki, ne navodila za priklic dodatnih orodij.

Za MRTR zahtevajte poročilo o prodaji, ne da bi navedli trgovino. Združljiv gostitelj
mora prikazati izbiro trgovine, znova uporabiti isto orodje z odgovorom in
prikazati dokončan rezultat. Zavrnitev/preklic ne smeta izvesti poizvedbe v zbirki podatkov.
Opazujte vedenje uporabniškega vmesnika v nameščeni različici.

## Odpravljanje napak v delovnem prostoru

Uporabite navidezno okolje, izbrano v razširitvi Python. Ustvarite lokalno
konfiguracijo za razhroščevanje, ki zažene `server.py` ali odpravljajte napake v čisti meji repozitorija
mejo prek pytest. Razhroščevalnik, ki zažene `server.py` brez gostitelja MCP
lahko preprosto čaka na stdin; to še ne dokazuje, da je prišlo do napake protokola.

Preverite izhod strežnika, ali manjka nastavitev, je bila zavrnjena vloga baze podatkov ali
je prišlo do napake ponudnika. Preglejte/sporočila o klicih orodja za odkrivanje, ne da bi kopirali nosilne
žetone, gesla, vrstice s podatki o strankah ali zasebne povezovalne nize v poročilo o težavi.

Inspector 2.18.0 je neobvezno gostiteljsko okolje za odpravljanje težav, ne pa nadomestilo za
negativne teste ali samoumeven uspeh. Uporabite zaupanja vredno, fiksno določeno izdajo in
uporabniški vmesnik, dostopen samo prek povratne zanke, preberite navodila za preverjanje pristnosti in ne izpostavljajte
njegovih vrat proxy javnosti.

## Več strežnikov konfigurirajte premišljeno

Vsakemu strežniku dodelite svoje ime, navidezno okolje, poverilnico in seznam dovoljenih
shramb. Med konfiguracijami ne delite spremenljivega »trenutnega skladišča«.
Razvojne in produkcijske gostitelje ohranite jasno ločene. Preverite podvojena imena orodij
in izbiro orodij gostitelja, preden pošljete zahtevo.

Za to aplikacijo ni potrebna prilagojena razširitev za VS Code. Če jo izdelujete kot
napredno vajo, uporabite trenutne API-je za razširitve VS Code in jo preizkusite v
dejansko nameščenem gostitelju, namesto da kopirate domnevno ogrodje razširitve.

## Vaja

Zabeležite različico gostitelja, uspešno odkrivanje, eno poročilo, en klic zavrnitve shranjevanja
ter vedenje MRTR ob sprejemu in/preklicu. Primerjajte rezultat gostitelja z uradnim
odjemalcem. Če gostitelj ni posodobljen, uporabite odjemalca SDK namesto znižanja različice
lekcije.

Preverite svoje razumevanje: konfiguracija, omejena samo na Seattle, mora zavrniti Redmond,
tudi če to zahteva uporabnik. Če gostitelj ne more uporabljati ciljnega protokola,
odjemalec SDK ponuja ločen način za preverjanje aplikacije.

## Kaj ste se naučili

Konfiguracija gostitelja zažene proces; argumenti orodja in avtorizacija na strani strežnika
še vedno določajo vsako operacijo.
[Prejšnje: testiranje](../08-Testing/README.md) |
[Naslednje: uvajanje](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->