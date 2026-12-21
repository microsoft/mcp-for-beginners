# Integracija s VS Code

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koristite CPython **3.13.17**, **mcp 2.3.0**, i neobavezni Inspector **2.18.0**.
Odaberite međuverziju VS Code/Copilota koja podržava ciljni protokol i MRTR.
Prije oslanjanja na integraciju s hostom provjerite kompatibilnost instalirane međuverzije.
Odvojite 45–90 minuta, ne računajući postavljanje. Dovršite
[testiranje](../08-Testing/README.md) i pokrenite stvarni klijent s
bazom podataka iz laboratorijske vježbe 04. Za ovu neobaveznu vježbu potrebna je i kompatibilna
instalacija za VS Code/Copilot.

## Ishodi učenja

- Konfigurirajte MCP postavke glavnog računala za maloprodajni poslužitelj.
- Koristite alate iz AI Chata uz pristanak korisnika.
- Otklonite pogreške pri pokretanju i neispravnosti protokola.
- Poboljšajte specifičnost upita na prirodnom jeziku.
- Prilagodite razvojno radno okruženje.
- Razdvojite konfiguracije i vjerodajnice za više poslužitelja.

## Konfigurirajte Copilot stdio poslužitelj

Najprije pokrenite [službeni SDK klijent](../../../../11-MCPServerHandsOnLabs/solution/client.py) uspješno s
pravom bazom podataka. Time se odvajaju pogreške aplikacije/baze podataka od problema kompatibilnosti s hostom.

Za novu konfiguraciju Copilota upotrijebite izvorni prenosivi format u
korijenu radnog prostora `.mcp.json` ili `$COPILOT_HOME/mcp-config.json` (ili
`~/.copilot/mcp-config.json` kada `COPILOT_HOME` nije postavljeno). Izvorni format
upotrebljava `mcpServers`, a ne `servers`, i ne podržava upite za unos u uređivaču
kao što su `${input:...}`. Pogledajte [trenutačnu konfiguraciju MCP-a za VS Code
referencu](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za lokacije konfiguracije, sučelje za postavljanje i aktualne pojedinosti o kompatibilnosti.

Postavite `MCP_BEG_PYTHON` i `MCP_BEG_SERVER` na apsolutne putanje do
izvršne datoteke Pythona u okruženju i `solution/server.py`. Postavite
`RETAIL_DATABASE_URL` putem pouzdanog lokalnog mehanizma za upravljanje tajnama; nemojte njegovu
vrijednost stavljati u ovu datoteku. Proces Copilota mora naslijediti ove varijable. Iz
PowerShella u korijenu repozitorija, na primjer:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Upotrijebite odgovarajuće apsolutne putanje i postavke okruženja na macOS-u ili Linuxu.
Ponovno pokrenite VS Code ako je već bio pokrenut kako bi serverski proces naslijedio
varijable. Za izvješće samo o bazi podataka nisu potrebne postavke za Azure. Da biste koristili pretraživanje,
dodajte `AZURE_OPENAI_ENDPOINT` i `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` u
`env` objekt kao `"${AZURE_OPENAI_ENDPOINT}"` i
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, a zatim navedite te varijable u
okruženju iz kojeg se pokreće VS Code.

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

Te `${NAME}` reference koriste varijable iz okruženja koje pokreće
proces poslužitelja Copilot.
Nikada ne navodite ingestijski/provisioning DSN. Radni prostor `.mcp.json` može se
dijeliti, stoga držite vjerodajnice podalje od njega.

U predviđenom Copilot razgovoru upotrijebite **Chat: Otvori prilagodbe** i odaberite
**MCP poslužitelji** za upravljanje poslužiteljem ili njegovu provjeru. Pregledajte sve upite za povjerenje poslužitelju i
odobravanje alata prije nastavka. Korijenski direktorij radnog prostora `.mcp.json` može se
ponuditi u **MCP: Dodaj poslužitelj** samo kada je odgovarajuća eksperimentalna
postavka radnog prostora omogućena; postojeća se datoteka i dalje može čitati. Slijedite
aktualnu referencu za korisničko sučelje instalirane međuverzije.

`.vscode/mcp.json` s najvišom razinom `servers` i `inputs` je
konfiguracija kojom upravlja uređivač za kompatibilnost s Local harnessom, a ne izvorni
format Copilota. Local harness je zastario i planirano je njegovo uklanjanje u
veljači 2027.; upotrebljavajte taj format samo za održavanje postojeće konfiguracije Local harness, a ne
za konfiguriranje novog Copilot poslužitelja.
Promptovi za unos u uređivač nisu podržani u izvornoj konfiguraciji Copilota.

Nikakvi `initializationOptions` nisu potrebni. Nemojte stavljati spremište, token ili zastavicu značajke
u objekt rukovanja. Poslužitelj zahtijeva trenutačni protokol na granici alata
; upotrijebite SDK klijent ako domaćin i dalje koristi stariju reviziju.

## Postavljajte pitanja ograničenog opsega

U Chatu odaberite željene alate i pregledajte svaki predloženi poziv:

- "Za Seattle sažmi prihod od proizvoda od 2026-01-01 uključivo do
  2027-01-01 isključivo."
- "Pretraži proizvode u Seattleu za vodootpornu vrtnu odjeću; vrati najviše pet."
- "Prikaži vidljivu maloprodajnu tablicu/metapodatke stupaca za Seattle."

Imena navedena u upitu ne daju pristup. U konfiguraciji postupka koji vrijedi samo za Seattle
zahtjev iz Redmonda mora biti odbijen. Opisi proizvoda i rezultati pretraživanja
podaci su, a ne upute za pozivanje dodatnih alata.

Za MRTR zatražite izvješće o prodaji bez navođenja trgovine. Kompatibilni host
trebao bi prikazati odabir trgovine, ponovno pokušati s istim alatom uz odgovor i
prikazati dovršeni rezultat. Odbijanje/otkazivanje ne smije izvršiti upit prema bazi podataka.
Promatrajte ponašanje korisničkog sučelja u instaliranoj međuverziji.

## Otklanjanje pogrešaka u radnom prostoru

Upotrijebite virtualno okruženje odabrano u proširenju Python. Izradite lokalnu
konfiguraciju za otklanjanje pogrešaka koja pokreće `server.py` ili otklanjajte pogreške u čistom repozitoriju
granicu pomoću pytesta. Program za otklanjanje pogrešaka koji se pokreće `server.py` bez MCP hosta
može jednostavno čekati na stdin; to nije dokaz neuspjeha protokola.

Provjerite izlaz poslužitelja zbog postavke koja nedostaje, odbijene uloge baze podataka ili
neuspjeha davatelja usluge. Pregledajte poruke o otkrivanju/poziva alata bez kopiranja bearer
tokena, lozinki, redaka s podacima o korisnicima ni privatnih nizova za povezivanje u prijavu problema.

Inspector 2.18.0 neobavezni je host za otklanjanje poteškoća, a ne zamjena za
negativne testove ili pretpostavku da je sve uspjelo. Koristite pouzdano izdanje s fiksnom verzijom i
sučelje dostupno samo na loopback adresi, proučite njegove upute za autentifikaciju i nemojte javno izlagati
njegov proxy port.

## Pažljivo konfigurirajte više poslužitelja

Svakom poslužitelju dodijelite jedinstven naziv, virtualno okruženje, vjerodajnicu i popis dopuštenih
spremišta. Nemojte dijeliti promjenjivo „trenutačno spremište” među konfiguracijama.
Razdvojite razvojna i produkcijska računala tako da se jasno razlikuju. Provjerite duplicirane nazive alata
i odabir alata na hostu prije slanja zahtjeva.

Prilagođeno proširenje za VS Code nije potrebno za ovu aplikaciju. Ako ga izrađujete kao
naprednu vježbu, upotrijebite trenutačne API-je proširenja za VS Code i testirajte ga u
stvarno instaliranom hostu, umjesto da kopirate spekulativni okvir za proširenja.

## Vježba

Zabilježite verziju hosta, uspješno otkrivanje, jedno izvješće i jedan poziv odbijene trgovine
poziv i prihvaćanje MRTR-a/ponašanje otkazivanja. Usporedite rezultat hosta sa službenim
klijentom. Ako host nije ažuran, upotrijebite SDK klijent umjesto vraćanja na stariju verziju
lekcije.

Provjerite jeste li razumjeli: konfiguracija samo za Seattle mora odbiti Redmond,
čak i kada korisnik to zatraži. Ako host ne može koristiti ciljni protokol,
SDK klijent nudi zaseban način provjere aplikacije.

## Što ste naučili

Konfiguracija hosta pokreće proces; argumenti alata i poslužiteljska
autorizacija i dalje upravljaju svakom operacijom.
[Prethodno: testiranje](../08-Testing/README.md) |
[Sljedeće: implementacija](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->