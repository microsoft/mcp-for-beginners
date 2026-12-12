# Returnează conținut MCP multimodal

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosește Python **3.13.17** și `mcp` **2.3.0**, fixată în
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările
și configurarea serviciilor cloud. Parcurge [Modulul 09](../../09-CaseStudy/README.md),
apoi pregătește [mediul local de testare](../README.md#run-and-validate).
Conținutul multimodal combină formate precum textul, imaginile și elementele audio.
Un tip MIME identifică un format de conținut, precum `image/png`.
Falsificarea cererilor pe partea serverului (SSRF) determină un server să acceseze o destinație neașteptată din
rețea.
Modulația prin impulsuri codificate (PCM) reprezintă sunetul ca o serie de eșantioane digitale.

## Obiective de învățare

- Distinge transportul imaginilor/și al elementelor audio de analiza sau generarea realizată de model.
- Returnează mai multe blocuri de conținut tipizate dintr-un singur instrument.
- Păstrează tipurile MIME și validează dimensiunea și proveniența încărcăturii utile.
- Proiectează o alternativă textuală accesibilă pentru conținutul non-textual.

## Rulează exemplul

Instrumentul `media_preview` din [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
returnează un obiect `CallToolResult` care conține text, o imagine PNG codificată în base64 și
un fișier WAV scurt cu PCM. SDK-ul serializează `mimeType` și câmpul obligatoriu
`resultType: "complete"` .

Conținutul media este în mod explicit **sintetic**: o imagine de un pixel și 0,1 secunde de
liniște. Nu pretinde că are loc înțelegerea imaginilor, recunoașterea vorbirii sau generarea în timp real de către un
furnizor. Textul însoțitor descrie exact ce a fost returnat.

Din `05-AdvancedTopics`, execută:

```powershell
python -m pytest tests\test_advanced.py -q
```

Clientul SDK oficial apelează instrumentul; testul decodifică imaginea returnată
și fișierul WAV, verifică semnătura PNG și citește numărul de cadre audio. Pentru a explora
serverul în mod interactiv, configurează gazda MCP să lanseze
`samples\advanced_server.py` cu același mediu Python.
Așteaptă rezumatul pytest pentru rezultate de/reușită
eșec; un test trecut confirmă încărcăturile utile ale acestui set de date de testare, `mcp` nu faptul că un model le înțelege. Dacă
nu poate fi importat, [activează mediul din configurarea modulului](../README.md#run-and-validate).

## Limitele analizei și generării

Blocurile de conținut MCP transportă date tipizate. Un furnizor trebuie totuși să efectueze analiza imaginilor,
transcrierea sau sinteza. Folosește o implementare configurată care
acceptă modalitatea respectivă și API-ul documentat. Nu presupune că orice model de chat sau
Responses acceptă generarea audio sau de imagini.

Lecția despre [integrarea directă cu furnizorul](../mcp-sampling/README.md) demonstrează izolarea acreditărilor
și injectarea furnizorului folosind un instrument de generare de text testat. Aplică
aceleași limite când adaugi un furnizor media: testează forma exactă a cererii,
capacitatea modelului//implementării, conversia răspunsului și gestionarea erorilor. Exemplul local
nu testează analiza și generarea în timp real a imaginilor sau a elementelor audio; acestea
necesită un furnizor configurat.

## Securitate și ușurință în utilizare

Permite doar tipurile MIME acceptate și decodifică//validează încărcăturile utile înainte de procesare.
Stabilește limite pentru dimensiunea codificată, dimensiunile decodate, durata audio și costul furnizorului.
Nu încărca fișiere din căi arbitrare și nu accesa adrese URL media furnizate de model fără
autorizare și măsuri de protecție împotriva SSRF. Scanează sau izolează codecurile care nu sunt de încredere, conform cerințelor
implementării tale.

Tratează textul încorporat și vorbirea transcrisă ca intrări care nu sunt de încredere. Acestea pot conține
instrucțiuni, însă acestea nu prevalează asupra politicilor aplicației.
Nu include conținut media sensibil în jurnale și obține consimțământul înainte de a-l trimite unui
furnizor extern. Returnează o alternativă textuală relevantă și păstrează atribuirea sursei
și marcajele temporale, acolo unde este cazul.

## Exercițiu

Înlocuiește imaginea sintetică cu un fișier local de testare dintr-o listă permisă. Adaugă o limită de dimensiune
și teste pentru o încărcătură utilă și un tip MIME nevalide. Apoi proiectează un instrument de transcriere
conectat la un furnizor, cu cerințe explicite privind păstrarea datelor și aprobarea;
nu îl declara verificat până când nu testezi API-ul în timp real.

## Verificare și recapitulare

Înseamnă primirea unui bloc de conținut PNG că un model a interpretat imaginea? Nu.
MCP transportă conținutul tipizat; analiza este efectuată de un model sau furnizor
separat. Setul de date de testare conține un pixel sintetic, liniște și o
alternativă textuală care le descrie.

## Ce urmează

**Anterior:** [integrare](../mcp-integration/README.md) ·
**Următorul:** [context explicit](../mcp-root-contexts/README.md).
Pentru a recapitula autorizarea, revino la lecția despre [OAuth din etapa 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->