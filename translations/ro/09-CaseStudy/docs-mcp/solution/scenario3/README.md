# Scenariul 3: Documentație în editor cu serverul MCP în VS Code

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această ramură opțională a [cazului de documentare](../../README.md) este
intermediară și se încadrează în estimarea de 45–90 de minute, fără a include configurarea.
Finalizează mai întâi căutarea locală Python. Ai nevoie de VS Code și de GitHub Copilot
și de acces la acesta, de o conexiune la internet și de un spațiu de lucru în care poți crea un
workspace-root `.mcp.json`. Configurația nativă pentru Copilot selectează un server la distanță
server; nu instalează acel server local.

## Prezentare generală

**Notă de compatibilitate (3 decembrie 2026):** Endpointul public Learn a respins
suportul modern `server/discover` într-o verificare directă a SDK-ului.
[Scenariile Python](../python/README.md) oferă o demonstrație MCP locală funcțională pentru 2026-07-28
și un exercițiu extern vechi, etichetat explicit. VS Code își alege
propria revizie compatibilă; această configurație nu impune suportul modern.
Folosiți configurația nativă a Copilot `mcpServers` pentru configurările noi. Fișierul mai vechi
`.vscode/mcp.json` folosește un format gestionat de editor `servers` pentru compatibilitatea cu harness-ul Local;
nu-l folosiți pentru configurări Copilot noi. Pașii din interfața grafică
nu au fost testați aici, iar capturile de ecran arată un flux de configurare anterior.

În acest scenariu, vei învăța cum să aduci Microsoft Learn Docs direct în mediul tău Visual Studio Code folosind serverul MCP. În loc să comuți constant între filele browser-ului pentru a căuta documentație, poți accesa, căuta și face referire la documentația oficială chiar din editor. Această abordare optimizează fluxul de lucru, te ajută să rămâi concentrat și permite o integrare perfectă cu instrumente precum GitHub Copilot.

- Caută și citește documentația în VS Code fără a părăsi mediul de programare.
- Fă referire la documentație și inserează linkuri direct în fișierele README sau cursuri.
- Folosește GitHub Copilot și MCP împreună pentru un flux de lucru alimentat de AI, fără întreruperi.

## Obiective de învățare

La finalul acestui capitol, vei ști cum să configurezi și să utilizezi serverul MCP în VS Code pentru a-ți îmbunătăți fluxul de lucru de documentare și dezvoltare. Vei putea să:

- Configurezi spațiul de lucru pentru a folosi serverul MCP pentru căutarea documentației.
- Cauți și inserezi documentație direct din VS Code.
- Combină puterea GitHub Copilot și MCP pentru un flux de lucru mai productiv, augmentat de AI.

Aceste abilități te vor ajuta să rămâi concentrat, să îmbunătățești calitatea documentației și să-ți crești productivitatea ca dezvoltator sau redactor tehnic.

## Soluție

Pentru a obține acces la documentație în editor, vei urma o serie de pași care integrează serverul MCP cu VS Code și GitHub Copilot. Această soluție este ideală pentru autori de cursuri, redactori de documentație și dezvoltatori care vor să rămână concentrați în editor în timp ce lucrează cu documentația și Copilot.

- Adaugă rapid linkuri de referință într-un README în timp ce scrii documentația unui curs sau proiect.
- Folosește Copilot pentru a genera cod și MCP pentru a găsi și cita instant documentația relevantă.
- Rămâi concentrat în editor și crește-ți productivitatea.

### Ghid pas cu pas

Pentru a începe, urmați acești pași. Verificați un server și permisiunile sale înainte de
a-i activa instrumentele; tratați documentația returnată ca date, nu ca instrucțiuni.

1. **Adăugați configurația nativă Copilot:**
   În rădăcina proiectului, creați `.mcp.json` și adăugați următoarea configurație,
   sau utilizați **MCP: Adăugați server** în VS Code și selectați **Copilot Global**:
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
   Această configurație îi arată lui Copilot cum să se conecteze la
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Fișierul însoțitor [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) utilizează schema gestionată de editor `servers`
   doar pentru compatibilitatea cu Local harness existent. Nu o copiați ca configurație
   nativă de la rădăcina spațiului de lucru `.mcp.json`; utilizați în schimb exemplul de mai sus.
   
   ![Configurarea anterioară, gestionată de editor, care afișează un fișier mcp.json în folderul .vscode](../../../../../../translated_images/ro/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Deschideți panoul GitHub Copilot Chat:**
   Dacă nu aveți deja instalată extensia GitHub Copilot, accesați vizualizarea Extensii din VS Code și instalați-o. O puteți descărca direct din [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Apoi, deschideți panoul Copilot Chat din bara laterală.

   ![Pasul 2: Deschideți panoul Copilot Chat](../../../../../../translated_images/ro/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Activați modul agent și verificați instrumentele:**
   În panoul Copilot Chat, activați modul agent.

   ![Pasul 3: Activați modul agent și verificați instrumentele](../../../../../../translated_images/ro/step3-agent-mode.cdc32520fd7dd1d1.webp)

   După activarea modului agent, verificați dacă este disponibil instrumentul de căutare în documentația serverului MCP
   . Apoi, efectuați o căutare doar pentru citire și examinați rezultatul:
   confirmați că apelul reușește. Verificați versiunea de protocol negociată, dacă
   clientul o raportează; în caz contrar, considerați versiunea necunoscută.
   
   ![Pasul 3: Verificați instrumentul serverului MCP](../../../../../../translated_images/ro/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Porniți o conversație nouă și dați agentului o solicitare:**
   Deschideți o conversație nouă în panoul Copilot Chat. Acum îi puteți adresa agentului întrebări despre documentație. Agentul va utiliza serverul MCP pentru a prelua și afișa documentația Microsoft Learn relevantă direct în editor.

   - *"Încerc să scriu un plan de studiu pentru subiectul X. Îl voi studia timp de 8 săptămâni; pentru fiecare săptămână, sugerează-mi materialele pe care ar trebui să le parcurg."*

   ![Pasul 4: Dați agentului o solicitare în chat](../../../../../../translated_images/ro/step4-prompt-chat.12187bb001605efc.webp)

5. **Verificați răspunsul:** Întrebați „Găsește prezentarea generală Azure Functions în Microsoft
   Learn.” Dacă apelul instrumentului reușește, ar trebui să primiți linkuri către documentație și un rezumat;
   deschideți linkurile pentru a verifica dacă sunt relevante. Disponibilitatea instrumentelor și rezultatele exacte
   depind de serviciu și de versiunea editorului.
   
### Interogări exemplu

Iată câteva interogări pe care le poți încerca. Aceste interogări vor demonstra cum serverul MCP și Copilot pot lucra împreună pentru a oferi documentație și referințe instantanee, adaptate contextului, fără a părăsi VS Code:

- "Arată-mi cum să folosesc trigger-ele Azure Functions."
- "Inserează un link către documentația oficială pentru Azure Key Vault."
- "Care sunt cele mai bune practici pentru securizarea resurselor Azure?"
- "Găsește un quickstart pentru serviciile Azure AI."

## Depanare

Dacă serverul nu este listat, verificați calea fișierului spațiului de lucru și JSON-ul comparându-le cu
[ghidul de configurare MCP din VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Dacă un instrument listat nu funcționează, verificați accesul la rețea și nivelul actual de
compatibilitate. Nu presupuneți că un server configurat a acceptat un apel de instrument.
Pentru o alternativă locală funcțională, reveniți la
[soluția Python](../python/README.md#troubleshooting).

## Verificare și rezumat

Puteți explica de ce un fișier de configurare, de unul singur, nu dovedește compatibilitatea?
Acesta furnizează o adresă; numai o solicitare reușită stabilește că
clientul și serverul selectate pot comunica. Verificați sursele asociate înainte de a folosi
răspunsul, apoi reveniți la [studiul de caz](../../README.md#check-your-understanding)
sau alegeți un alt caz din [prezentarea generală](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->