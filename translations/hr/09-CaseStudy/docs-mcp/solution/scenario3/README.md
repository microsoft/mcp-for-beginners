# Scenario 3: Dokumentacija unutar uređivača s MCP serverom u VS Code-u

Ova lekcija obrađuje [MCP specifikaciju 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ova neobavezna grana [dokumentacijskog slučaja](../../README.md) je
srednje zahtjevna i uklapa se u procijenjenih 45–90 minuta, ne računajući postavljanje.
Najprije dovršite lokalno pretraživanje Pythona. Potrebni su vam VS Code, pristup GitHub Copilotu
pristup, internetska veza i radni prostor u kojem možete stvoriti
workspace-root `.mcp.json`. Nativna konfiguracija Copilota odabire udaljeni
poslužitelj; ne instalira taj poslužitelj lokalno.

## Pregled

**Napomena o kompatibilnosti (3. prosinca 2026.):** Javna krajnja točka Learn odbila je
suvremenu verziju `server/discover` u izravnoj provjeri SDK-a. The
[Python scenariji](../python/README.md) omogućuju funkcionalni lokalni MCP 2026-07-28
demo i izričito označenu vanjsku zastarjelu vježbu. VS Code odabire vlastitu
kompatibilnu reviziju; ova konfiguracija ne nameće podršku za suvremenu verziju.
Za nove postavke upotrijebite izvorni Copilotov `mcpServers` način konfiguracije. Starija
`.vscode/mcp.json` datoteka upotrebljava uređivačem upravljani `servers` format za Local
kompatibilnost s testnim okvirom; nemojte je koristiti za nove Copilotove konfiguracije. Koraci u grafičkom sučelju
ovdje nisu testirani, a snimke zaslona prikazuju raniji tijek postavljanja.

U ovom scenariju naučit ćete kako donijeti Microsoft Learn dokumentaciju izravno u vaše Visual Studio Code okruženje koristeći MCP server. Umjesto stalnog prebacivanja između kartica preglednika u potrazi za dokumentacijom, možete pristupati, pretraživati i referencirati službenu dokumentaciju izravno unutar vašeg uređivača. Ovakav pristup pojednostavljuje vaš tijek rada, omogućuje vam da ostanete usredotočeni i omogućuje besprijekornu integraciju s alatima poput GitHub Copilota.

- Pretražujte i čitajte dokumentaciju unutar VS Code-a bez napuštanja okruženja za kodiranje.
- Referencirajte dokumentaciju i umetnite poveznice izravno u svoje README ili datoteke tečajeva.
- Koristite GitHub Copilot i MCP zajedno za besprijekoran tijek rada s podrškom umjetne inteligencije.

## Ciljevi učenja

Na kraju ovog poglavlja razumjet ćete kako postaviti i koristiti MCP server unutar VS Code-a za unapređenje tijeka rada s dokumentacijom i razvojem. Moći ćete:

- Konfigurirati svoje radno okruženje za korištenje MCP servera za pretraživanje dokumentacije.
- Pretraživati i umetati dokumentaciju izravno iz VS Code-a.
- Kombinirati snagu GitHub Copilota i MCP-a za produktivniji, AI-pojačan tijek rada.

Ove vještine pomoći će vam da ostanete fokusirani, poboljšate kvalitetu dokumentacije i povećate svoju produktivnost kao programer ili tehnički pisac.

## Rješenje

Kako biste omogućili pristup dokumentaciji unutar uređivača, slijedit ćete niz koraka koji integriraju MCP server s VS Code-om i GitHub Copilotom. Ovo je rješenje idealno za autore tečajeva, pisce dokumentacije i programere koji žele zadržati fokus u uređivaču dok rade s dokumentacijom i Copilotom.

- Brzo dodajte referentne poveznice u README prilikom pisanja tečaja ili projektne dokumentacije.
- Koristite Copilot za generiranje koda, a MCP za trenutno pronalaženje i citiranje relevantne dokumentacije.
- Ostanite fokusirani u uređivaču i povećajte produktivnost.

### Vodič korak-po-korak

Za početak slijedite ove korake. Pregledajte poslužitelj i njegova dopuštenja prije
omogućivanja njegovih alata; vraćenu dokumentaciju tretirajte kao podatke, a ne kao upute.

1. **Dodajte nativnu konfiguraciju za Copilot:**
   U korijenu projekta stvorite `.mcp.json` i dodajte sljedeću konfiguraciju,
   ili upotrijebite **MCP: Add Server** u VS Codeu i odaberite **Copilot Global**:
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
   Ova konfiguracija govori Copilotu kako se povezati s
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Priložena [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) upotrebljava shemu kojom upravlja uređivač `servers`
   služi samo za kompatibilnost s postojećim Local harnessom. Nemojte je kopirati kao
   nativnu konfiguraciju u korijenu radnog prostora `.mcp.json`; umjesto toga upotrijebite gornji primjer.
   
   ![Ranije postavljanje kojim upravlja uređivač, s datotekom mcp.json u mapi .vscode](../../../../../../translated_images/hr/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Otvorite ploču za razgovor GitHub Copilota:**
   Ako još niste instalirali proširenje GitHub Copilot, otvorite prikaz proširenja u VS Codeu i instalirajte ga. Možete ga izravno preuzeti s [Visual Studio Code Marketplacea](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Zatim otvorite ploču za razgovor s Copilotom na bočnoj traci.

   ![2. korak: Otvorite ploču za razgovor s Copilotom](../../../../../../translated_images/hr/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Omogućite agentski način rada i provjerite alate:**
   Na ploči za razgovor s Copilotom omogućite agentski način rada.

   ![3. korak: Omogućite agentski način rada i provjerite alate](../../../../../../translated_images/hr/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Nakon što omogućite agentski način rada, provjerite je li dostupan alat za pretraživanje dokumentacije MCP poslužitelja.
   Zatim pokrenite pretraživanje samo za čitanje i pregledajte njegov izlaz:
   potvrdite da je poziv uspio. Provjerite dogovorenu verziju protokola ako je
   vaš klijent prijavljuje; u suprotnom smatrajte da je verzija nepoznata.
   
   ![3. korak: Provjerite alat MCP poslužitelja](../../../../../../translated_images/hr/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Započnite novi razgovor i zadajte upit agentu:**
   Otvorite novi razgovor na ploči za razgovor s Copilotom. Sada agentu možete postavljati upite o dokumentaciji. Agent će upotrijebiti MCP poslužitelj za dohvaćanje i prikaz relevantne dokumentacije za Microsoft Learn izravno u vašem uređivaču.

   - *"Pokušavam sastaviti plan učenja za temu X. Proučavat ću je 8 tjedana; za svaki tjedan predložite sadržaj koji bih trebao proučiti."*

   ![4. korak: Zadajte upit agentu u razgovoru](../../../../../../translated_images/hr/step4-prompt-chat.12187bb001605efc.webp)

5. **Provjerite odgovor:** Pitajte „Pronađi pregled Azure Functions na Microsoft
   Learnu.” Ako poziv alata uspije, očekujte poveznice na dokumentaciju i sažetak;
   otvorite poveznice da biste provjerili jesu li relevantne. Dostupnost alata i točni rezultati
   ovise o usluzi i verziji vašeg uređivača.
   
### Primjeri upita

Evo nekoliko primjera upita koje možete isprobati. Ovi upiti demonstriraju kako MCP server i Copilot mogu zajedno raditi na pružanju trenutne, kontekstualno osviještene dokumentacije i referenci bez napuštanja VS Code-a:

- "Pokaži mi kako koristiti Azure Functions trigger-e."
- "Umetni poveznicu na službenu dokumentaciju za Azure Key Vault."
- "Koje su najbolje prakse za osiguranje Azure resursa?"
- "Pronađi startni vodič za Azure AI servise."

## Rješavanje problema

Ako poslužitelj nije naveden, provjerite putanju datoteke radnog prostora i JSON prema
[vodiču za konfiguraciju MCP-a u VS Codeu](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Ako navedeni alat ne radi, provjerite mrežni pristup i trenutačnu
kompatibilnost. Nemojte pretpostaviti da je konfigurirani poslužitelj prihvatio poziv alata.
Za funkcionalnu lokalnu alternativu vratite se na
[rješenje u Pythonu](../python/README.md#troubleshooting).

## Provjera i sažetak

Možete li objasniti zašto sama konfiguracijska datoteka ne dokazuje kompatibilnost?
Ona navodi adresu; tek uspješan zahtjev potvrđuje da
odabrani klijent i poslužitelj mogu komunicirati. Provjerite povezane izvore prije nego što upotrijebite
odgovor, a zatim se vratite na [studiju slučaja](../../README.md#check-your-understanding)
ili odaberite drugi slučaj iz [pregleda](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->