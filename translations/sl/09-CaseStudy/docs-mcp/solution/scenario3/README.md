# Scenarij 3: Dokumentacija v urejevalniku z MCP strežnikom v VS Code

Ta lekcija se osredotoča na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta neobvezna veja [dokumentacijskega primera](../../README.md) je
srednje zahtevna in ustreza predvidenemu času 45–90 minut, brez časa za nastavitev.
Najprej dokončajte lokalno iskanje v Pythonu. Potrebujete VS Code, dostop do GitHub Copilot
dostop, internetno povezavo in delovno okolje, v katerem lahko ustvarite
workspace-root `.mcp.json`. Vgrajena konfiguracija Copilota izbere oddaljeni
strežnik; tega strežnika ne namesti lokalno.

## Pregled

**Opomba o združljivosti (3. december 2026):** Javna končna točka Learn je zavrnila
sodobno podporo `server/discover` pri neposrednem preverjanju SDK. Ti
[Scenariji Python](../python/README.md) omogočajo delujočo lokalno predstavitev MCP 2026-07-28
in izrecno označeno zunanjo zastarelo vajo. VS Code izbere svojo
lastno združljivo revizijo; ta konfiguracija ne vsili podpore za sodobno različico.
Uporabite Copilotovo izvorno `mcpServers` konfiguracijo za nove nastavitve. Starejša
`.vscode/mcp.json` datoteka uporablja obliko, ki jo upravlja urejevalnik, `servers` za lokalno
združljivost s preizkusnim okoljem; ne uporabljajte je za nove konfiguracije Copilota. GUI
koraki tukaj niso bili preizkušeni, posnetki zaslona pa prikazujejo starejši potek nastavitve.

V tem scenariju se boste naučili, kako v svojo okolje Visual Studio Code neposredno vključiti Microsoft Learn Docs z uporabo MCP strežnika. Namesto stalnega preklapljanja med zavihki v brskalniku za iskanje dokumentacije lahko do uradne dokumentacije dostopate, jo iščete in sklicujete neposredno znotraj svojega urejevalnika. Ta pristop poenostavi vaš delovni tok, vas ohranja osredotočene in omogoča brezhibno integracijo z orodji, kot je GitHub Copilot.

- Iskanje in branje dokumentacije znotraj VS Code brez zapuščanja razvojnega okolja.
- Sklicevanje dokumentacije in vstavljanje povezav neposredno v vašo README ali datoteke tečajev.
- Uporaba GitHub Copilot in MCP skupaj za tekoč in umetni inteligenci podprt delovni tok dokumentacije.

## Cilji učenja

Na koncu tega poglavja boste razumeli, kako nastaviti in uporabljati MCP strežnik znotraj VS Code za izboljšanje vašega delovnega toka z dokumentacijo in razvojem. Naučili se boste:

- Konfigurirati svoje delovno okolje za uporabo MCP strežnika za iskanje dokumentacije.
- Iskati in vstaviti dokumentacijo neposredno iz VS Code.
- Združiti moč GitHub Copilot in MCP za bolj produktiven, z umetno inteligenco podprt delovni tok.

Te veščine vam bodo pomagale ostati osredotočeni, izboljšati kakovost dokumentacije in povečati vašo produktivnost kot razvijalec ali tehnični pisec.

## Rešitev

Za dostop do dokumentacije v urejevalniku boste sledili nizu korakov, ki integrirajo MCP strežnik z VS Code in GitHub Copilot. Ta rešitev je idealna za avtorje tečajev, pisce dokumentacije in razvijalce, ki želijo ohraniti osredotočenost v urejevalniku med delom z dokumentacijo in Copilotom.

- Hitro dodajanje referenčnih povezav v README med pisanjem dokumentacije za tečaj ali projekt.
- Uporaba Copilota za generiranje kode in MCP za takojšnjo najdbo in citiranje relevantne dokumentacije.
- Ostanite osredotočeni v svojem urejevalniku in povečajte produktivnost.

### Korak po korak vodič

Za začetek upoštevajte te korake. Preglejte strežnik in njegova dovoljenja, preden
omogočite njegova orodja; vrnjeno dokumentacijo obravnavajte kot podatke, ne kot navodila.

1. **Dodajte izvorno konfiguracijo Copilota:**
   V korenski mapi projekta ustvarite `.mcp.json` in dodajte naslednjo konfiguracijo,
   ali pa uporabite **MCP: Add Server** v VS Code in izberite **Copilot Global**:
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
   Ta konfiguracija Copilotu pove, kako naj se poveže s
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Priložena [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) uporablja upravljano `servers`
   shemo urejevalnika samo zaradi združljivosti z obstoječim lokalnim ogrodjem. Ne kopirajte je kot
   izvorno konfiguracijo v korenski mapi delovnega prostora `.mcp.json`; namesto tega uporabite zgornji primer.
   
   ![Prejšnja nastavitev, upravljana v urejevalniku, s prikazano datoteko mcp.json v mapi .vscode](../../../../../../translated_images/sl/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Odprite podokno GitHub Copilot Chat:**
   Če razširitve GitHub Copilot še nimate nameščene, v VS Code odprite pogled Razširitve in jo namestite. Prenesete jo lahko neposredno iz [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Nato v stranski vrstici odprite podokno Copilot Chat.

   ![2. korak: Odprite podokno Copilot Chat](../../../../../../translated_images/sl/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Omogočite agentski način in preverite orodja:**
   V podoknu Copilot Chat omogočite agentski način.

   ![3. korak: Omogočite agentski način in preverite orodja](../../../../../../translated_images/sl/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Ko omogočite agentski način, preverite, ali je na voljo orodje za iskanje po dokumentaciji strežnika MCP
   . Nato izvedite iskanje samo za branje in preglejte njegov rezultat:
   preverite, ali je bil klic uspešen. Če odjemalec sporoči dogovorjeno različico protokola, jo preverite;
   sicer obravnavajte različico kot neznano.
   
   ![3. korak: Preverite orodje strežnika MCP](../../../../../../translated_images/sl/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Začnite nov klepet in podajte poziv agentu:**
   V podoknu Copilot Chat odprite nov klepet. Zdaj lahko agentu podate poizvedbe o dokumentaciji. Agent bo s strežnikom MCP pridobil in neposredno v urejevalniku prikazal ustrezno dokumentacijo Microsoft Learn.

   - *"Poskušam sestaviti učni načrt za temo X. Učil se bom 8 tednov; za vsak teden predlagaj vsebino, ki naj jo obravnavam."*

   ![4. korak: Podajte poziv agentu v klepetu](../../../../../../translated_images/sl/step4-prompt-chat.12187bb001605efc.webp)

5. **Preverite odgovor:** Vprašajte »Poišči pregled storitve Azure Functions v Microsoft
   Learn.« Če je klic orodja uspešen, pričakujte povezave do dokumentacije in povzetek;
   odprite povezave in preverite, ali so ustrezne. Razpoložljivost orodja in natančni rezultati
   so odvisni od storitve in različice urejevalnika.
   
### Primeri poizvedb

Tukaj je nekaj primerov poizvedb, ki jih lahko preizkusite. Te poizvedbe bodo pokazale, kako MCP strežnik in Copilot skupaj omogočata takojšnjo, kontekstualno zavestno dokumentacijo in reference brez zapuščanja VS Code:

- "Pokaži mi, kako uporabljati sprožilce Azure Functions."
- "Vstavi povezavo do uradne dokumentacije za Azure Key Vault."
- "Kakšne so najboljše prakse za varovanje virov v Azure?"
- "Najdi quickstart za Azure AI storitve."

## Odpravljanje težav

Če strežnika ni na seznamu, preverite pot do datoteke delovnega prostora in JSON v skladu z
[vodnikom za konfiguracijo MCP v VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Če navedeno orodje ne deluje, preverite omrežno povezavo in trenutno
združljivost. Ne predpostavljajte, da je konfigurirani strežnik sprejel klic orodja.
Če želite delujočo lokalno alternativo, se vrnite k
[rešitvi Python](../python/README.md#troubleshooting).

## Preverjanje in povzetek

Ali lahko pojasnite, zakaj konfiguracijska datoteka sama po sebi ne dokazuje združljivosti?
Navaja naslov; samo uspešna zahteva potrdi, da lahko
izbrani odjemalec in strežnik komunicirata. Preverite povezane vire, preden uporabite
odgovor, nato se vrnite na [študijo primera](../../README.md#check-your-understanding)
ali izberite drug primer iz [pregleda](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->