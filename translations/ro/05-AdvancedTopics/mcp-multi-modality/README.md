# Returnează conținut MCP multimodal

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosește Python **3.13.17** și `mcp` **2.3.0**, fixat în
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără timpul pentru configurare, descărcări
și configurarea serviciilor cloud. Parcurge [Modulul 09](../../09-CaseStudy/README.md),
apoi pregătește [mediul local de testare](../README.md#run-and-validate).
Conținutul multimodal combină formate precum textul, imaginile și conținutul audio.
Un tip MIME identifică un format de conținut, precum `image/png`.
Falsificarea cererilor de pe server (SSRF) determină un server să acceseze o destinație de rețea
neintenționată.
Modulația în impulsuri codificate (PCM) reprezintă sunetul ca o serie de eșantioane digitale.

## Obiective de învățare

- Diferențiază transportul/imaginilor și al conținutului audio de analiza sau generarea de către modele.
- Returnează mai multe blocuri de conținut tipizate dintr-un singur instrument.
- Păstrează tipurile MIME și validează dimensiunea și proveniența datelor utile.
- Concepe o alternativă textuală accesibilă pentru conținutul non-textual.

## Rulează exemplul

Instrumentul `media_preview` din [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
returnează un obiect `CallToolResult` care conține text, o imagine PNG codificată în base64 și
un fișier WAV PCM scurt. SDK-ul serializează `mimeType` și câmpul
`resultType: "complete"` necesar.

Conținutul media este în mod explicit **sintetic**: o imagine de un pixel și 0,1 secunde de
liniște. Nu pretinde că oferă înțelegerea imaginilor, recunoașterea vorbirii sau generarea de către un furnizor
în timp real. Textul însoțitor descrie exact ce a fost returnat.

Din `05-AdvancedTopics`, rulează:

```powershell
python -m pytest tests\test_advanced.py -q
```

Clientul SDK oficial apelează instrumentul; testul decodifică imaginea și fișierul WAV returnate
și verifică semnătura PNG, apoi citește numărul de cadre audio. Pentru a explora
serverul interactiv, configurează gazda MCP să lanseze
`samples\advanced_server.py` folosind același mediu Python.
Așteaptă rezumatul testelor reușite/și eșuate al pytest; un test reușit confirmă această mostră de test
pentru datele utile, nu faptul că un model le înțelege. Dacă `mcp` nu poate fi importat,
activează mediul în [configurarea modulului](../README.md#run-and-validate).

## Limitele dintre analiză și generare

Blocurile de conținut MCP transportă date tipizate. Un furnizor trebuie totuși să efectueze analiza
imaginilor, transcrierea sau sinteza. Folosește o implementare configurată care
acceptă modalitatea și API-ul documentat al acesteia. Nu presupune că orice model Chat sau
Responses acceptă generarea audio sau de imagini.

Lecția despre [furnizorul direct](../mcp-sampling/README.md) demonstrează izolarea acreditărilor
și injectarea furnizorului folosind un instrument de generare de text testat. Aplică
aceleași limite când adaugi un furnizor media: testează forma exactă a cererii,
capacitățile implementării/modelului, conversia răspunsului și gestionarea erorilor. Exemplul local
nu testează analiza și generarea live de imagini sau de conținut audio; acestea
necesită un furnizor configurat.

## Securitate și ușurință în utilizare

Permite doar tipurile MIME acceptate și decodează/și validează datele utile înainte de procesare.
Stabilește limite pentru dimensiunea datelor codificate, dimensiunile după decodificare, durata audio și costurile furnizorului.
Nu încărca căi arbitrare și nu accesa URL-uri media furnizate de model fără
autorizare și protecție împotriva SSRF. Scanează codecurile nefiabile sau izolează-le conform cerințelor
implementării tale.

Tratează textul încorporat și vorbirea transcrisă ca intrări nefiabile. Acestea pot conține
instrucțiuni, dar instrucțiunile respective nu prevalează asupra politicii aplicației.
Nu include conținut media sensibil în jurnale și obține consimțământul înainte de a-l trimite unui
furnizor extern. Oferă o alternativă textuală relevantă și păstrează atribuirea sursei
și marcajele temporale, dacă este cazul.

## Exercițiu

Înlocuiește imaginea sintetică cu un fișier local de test permis. Adaugă o limită de dimensiune
și teste pentru o sarcină utilă și un tip MIME nevalide. Apoi concepe un instrument de transcriere
bazat pe un furnizor, cu cerințe explicite privind păstrarea datelor și aprobarea;
nu-l declara verificat până nu testezi API-ul live.

## Verificare și recapitulare

Înseamnă primirea unui bloc de conținut PNG că un model a interpretat imaginea? Nu.
MCP transportă conținutul tipizat; un model sau furnizor separat efectuează
analiza. Mostra de test conține un pixel sintetic, liniște și o alternativă textuală
care le descrie.

## Ce urmează

**Anterior:** [integrare](../mcp-integration/README.md) ·
**Următorul:** [context explicit](../mcp-root-contexts/README.md).
Pentru o recapitulare a autorizării, revizitează lecția despre [OAuth din etapa 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->