# Stsenaarium 3: redaktorisisesed dokumendid MCP-serveriga VS Code'is

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See valikuline haru [dokumentatsiooni kasutusjuhtumist](../../README.md) on
keskmise raskusastmega ja mahub hinnangulise 45–90 minuti sisse, millele seadistamiseks kuluvat aega juurde ei arvestata.
Lõpeta esmalt kohalik Pythoni otsingulahendus. Sul on vaja VS Code'i, GitHub Copiloti
kasutusõigust, internetiühendust ja tööruumi, kus saad luua
workspace-root `.mcp.json`. Copiloti natiivne konfiguratsioon valib kaugserveri;
seda serverit ei installita kohalikult.

## Ülevaade

**Ühilduvuse märkus (3. detsember 2026):** Avalik Learn'i lõpp-punkt lükkas otsese SDK-kontrolli käigus tagasi
modern `server/discover` versiooni. Kasutusvalmis
[Pythoni stsenaariumid](../python/README.md) pakuvad töötavat kohalikku MCP 2026-07-28 demo
ning selgelt märgistatud välist pärandsüsteemi harjutust. VS Code valib ise sobiva versiooni; see konfiguratsioon ei sunni kasutama modern tuge.
VS Code valib ise sobiva versiooni; see konfiguratsioon ei sunni modern tuge kasutama.
Kasuta Copiloti natiivset `mcpServers` konfiguratsiooni uute seadistuste jaoks. Vanem
`.vscode/mcp.json` fail kasutab redaktori hallatavat `servers` vormingut kohaliku harness'i ühilduvuse tagamiseks; ära kasuta seda uutes Copiloti konfiguratsioonides. Graafilise kasutajaliidese
samme pole siin katsetatud ning ekraanipildid näitavad varasemat seadistusvoogu.
Graafilise kasutajaliidese samme pole siin katsetatud ning ekraanipildid näitavad varasemat seadistusvoogu.

Selles stsenaariumis õpid tooma Microsoft Learn Docsi otse Visual Studio Code'i keskkonda MCP-serveri abil. Selle asemel, et dokumentatsiooni otsimiseks pidevalt brauseri vahelehti vahetada, saad ametlikke dokumente avada, otsida ja tsiteerida otse redaktoris. Selline lähenemine muudab töövoo sujuvamaks, aitab keskenduda ja võimaldab sujuvat lõimimist selliste tööriistadega nagu GitHub Copilot.

- Otsi ja loe dokumentatsiooni VS Code'is, lahkumata oma programmeerimiskeskkonnast.
- Viita dokumentatsioonile ning lisa lingid otse oma README-faili või kursusefailidesse.
- Kasuta GitHub Copiloti ja MCP-d koos, et luua sujuv tehisintellektil põhinev dokumentatsiooni töövoog.

## Õpieesmärgid

Selle peatüki lõpuks oskad MCP-serverit VS Code'is seadistada ja kasutada, et täiustada oma dokumentatsiooni- ja arendustöövoogu. Oskad:

- Seadistada tööruumi MCP-serveri abil dokumentatsiooni otsimiseks.
- Otsida dokumentatsiooni ja lisada seda otse VS Code'ist.
- Ühendada GitHub Copiloti ja MCP võimalused, et töövoog oleks tootlikum ja tehisintellekti abil täiendatud.

Need oskused aitavad sul keskenduda, parandada dokumentatsiooni kvaliteeti ja suurendada oma tootlikkust arendaja või tehnilise kirjutajana.

## Lahendus

Dokumentatsioonile redaktoris juurdepääsu saamiseks järgi mitut sammu, mis lõimivad MCP-serveri VS Code'i ja GitHub Copilotiga. See lahendus sobib kursuste autoritele, dokumentatsiooni koostajatele ja arendajatele, kes soovivad dokumentide ja Copilotiga töötades redaktoris keskenduda.

- Lisa kursuse või projekti dokumentatsiooni kirjutamise ajal kiiresti README-faili viitelinke.
- Kasuta koodi loomiseks Copiloti ning asjakohase dokumentatsiooni kiireks leidmiseks ja viitamiseks MCP-d.
- Püsi redaktoris keskendununa ja suurenda tootlikkust.

### Üksikasjalik juhend

Alustamiseks järgi neid samme. Enne serveri ja selle õiguste ülevaatamist
ja selle tööriistade lubamist käsitle serveri tagastatud dokumentatsiooni andmetena, mitte juhistena.

1. **Lisa Copiloti natiivne konfiguratsioon:**
   Loo projekti juurkaustas fail `.mcp.json` ja lisa sinna järgmine konfiguratsioon,
   või kasuta käsku **MCP: Lisa server** VS Code'is ja vali **Copiloti globaalne**:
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
   See konfiguratsioon ütleb Copilotile, kuidas serveriga ühenduda
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Kaasasolev [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) kasutab redaktori hallatavat `servers`
   skeemi ainult olemasoleva kohaliku harness'i ühilduvuse tagamiseks. Ära kopeeri seda
   natiivse workspace-root-failina `.mcp.json`; kasuta selle asemel ülaltoodud näidet.
   
   ![Varasem redaktori hallatava seadistuse kuva, kus .vscode kaustas on mcp.json-fail](../../../../../../translated_images/et/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Ava GitHub Copilot Chati paneel:**
   Kui GitHub Copiloti laiendus pole veel installitud, ava VS Code'is laienduste vaade ja installi see. Saad selle alla laadida otse [Visual Studio Code Marketplace'ist](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Seejärel ava külgribalt Copilot Chati paneel.

   ![2. samm: ava Copilot Chati paneel](../../../../../../translated_images/et/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Luba agendirežiim ja kontrolli tööriistu:**
   Luba Copilot Chati paneelis agendirežiim.

   ![3. samm: luba agendirežiim ja kontrolli tööriistu](../../../../../../translated_images/et/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Pärast agendirežiimi lubamist kontrolli, kas MCP-serveri dokumentatsiooniotsingu
   tööriist on saadaval. Seejärel käivita kirjutuskaitstud otsing ja vaata selle väljund üle:
   veendu, et päring õnnestub. Kontrolli kokkulepitud protokolliversiooni, kui
   klient sellest teatab; vastasel juhul käsitle versiooni teadmata väärtusena.
   
   ![3. samm: kontrolli MCP-serveri tööriista](../../../../../../translated_images/et/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Alusta uut vestlust ja anna agendile viip:**
   Ava Copilot Chati paneelis uus vestlus. Nüüd saad anda agendile dokumentatsiooniga seotud päringuid. Agent kasutab MCP-serverit, et tuua asjakohane Microsoft Learn'i dokumentatsioon ja kuvada see otse redaktoris.

   - *"Püüan koostada X-teema õppekava. Kavatsen seda õppida 8 nädalat. Soovita iga nädala jaoks õppematerjale."*

   ![4. samm: anna agendile vestluses viip](../../../../../../translated_images/et/step4-prompt-chat.12187bb001605efc.webp)

5. **Kontrolli vastust:** Küsi: „Leia Microsofti Azure Functions'i ülevaade
   Learn'ist.“ Kui tööriista päring õnnestub, oota dokumentatsiooni linke ja kokkuvõtet;
   ava lingid, et kontrollida nende asjakohasust. Tööriistade saadavus ja täpsed tulemused
   sõltuvad teenusest ja redaktori versioonist.
   
### Näidispäringud

Siin on mõned näidispäringud, mida saad proovida. Need päringud näitavad, kuidas MCP-server ja Copilot saavad koos pakkuda viivitamatut, konteksti arvestavat dokumentatsiooni ja viiteid, ilma et peaksid VS Code'ist lahkuma:

- „Näita, kuidas Azure Functions'i päästikuid kasutada.“
- „Lisa link Azure Key Vaulti ametlikule dokumentatsioonile.“
- „Millised on Azure'i ressursside turvalisuse tagamise head tavad?“
- „Leia Azure'i tehisintellektiteenuste kiirjuhend.“

## Tõrkeotsing

Kui serverit loendis pole, kontrolli tööruumi failiteed ja JSON-i vastavust
[VS Code'i MCP konfiguratsioonijuhendile](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Kui loendis olev tööriist ei tööta, kontrolli võrguühendust ja serveri praegust
ühilduvust. Ära eelda, et konfigureeritud server on tööriistapäringu vastu võtnud.
Toimiva kohaliku alternatiivi leidmiseks pöördu tagasi
[Pythoni lahenduse juurde](../python/README.md#troubleshooting).

## Kontroll ja kokkuvõte

Kas saad selgitada, miks konfiguratsioonifail üksi ei tõenda ühilduvust?
See määrab aadressi; ainult edukas päring kinnitab, et
valitud klient ja server saavad omavahel suhelda. Enne kasutamist kontrolli
vastust viidatud allikate põhjal, seejärel naase [juhtumiuuringu juurde](../../README.md#check-your-understanding)
või vali ülevaatest mõni muu juhtum [.](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->