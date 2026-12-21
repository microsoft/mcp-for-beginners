# Apelați direct un model

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, și
`azure-identity` **1.27.1**, fixate în [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările
și configurarea serviciilor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md)
și pregătiți [mediul local de testare](../README.md#run-and-validate).
Un furnizor de modele oferă serviciul care generează răspunsuri ale modelului.
Responses API este interfața furnizorului folosită aici pentru a solicita generarea.

## Obiective de învățare

- Selectați parametri de generare pentru extragere, explicații și brainstorming.
- Limitați dimensiunea intrării, dimensiunea rezultatului, latența și costul.
- Integrați-vă direct cu un furnizor, în loc să folosiți MCP Sampling, care este depreciat.
- Separați obiectivele de reproductibilitate de garanțiile pe care un serviciu de model nu le oferă.
- Păstrați aprobarea umană și acreditările furnizorului în afara intrărilor neîncrezute ale modelului.

## Arhitectură

Serverul de [generare](../../../../05-AdvancedTopics/samples/generation_server.py) expune un `generate`
instrument prin SDK-ul oficial MCP. Apelează o implementare configurată de model Microsoft Foundry
prin Responses API compatibilă cu OpenAI. MCP transportă
solicitarea și rezultatul instrumentului; nu alege și nu execută modelul.

| Sarcină | Efort de raționare | Număr maxim de tokenuri de ieșire |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Acestea sunt presetări ale aplicației, nu câmpuri MCP sau parametri ai modelului
acceptați universal. Acest exemplu folosește efortul de raționare GPT-5 prin Responses API;
alegeți o implementare care le acceptă pe ambele. Un efort mai mare poate crește latența și
consumul de tokenuri de raționare. Limita de `max_output_tokens` tokenuri include raționarea și
rezultatul vizibil, așadar răspunsul poate fi incomplet dacă bugetul este prea mic.
Parametrii neacceptați trebuie să producă o eroare vizibilă; nu reîncercați în tăcere cu un alt
model și nu eliminați controalele.

Efortul de raționare controlează cât raționează modelul; nu este un
control al aleatorietății și **nu garantează un rezultat determinist**. Versiunea furnizorului,
modificările infrastructurii și operațiunile nedeterministe pot schimba răspunsurile.
Fixați versiunea unei implementări, dacă acest lucru este acceptat, înregistrați intrările de evaluare și identificatorii
furnizorului și comparați valorile de calitate, în loc să promiteți o reproducere
identică la nivel de octet.

## Rulați cu implementarea dvs.

Apelarea modelului configurat poate genera costuri; folosiți o implementare autorizată
și un buget.

Din `05-AdvancedTopics`, instalați cerințele fixate, autentificați-vă cu
`az login`și setați punctul final și **numele real al implementării dvs.**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Punctul final trebuie să folosească HTTPS și să se termine cu `/openai/v1/`. `DefaultAzureCredential`
obține un token pentru serviciul Foundry; nicio cheie API sau niciun token de acces al utilizatorului nu este
inclus într-un argument al instrumentului. Acordați doar rolul necesar pentru invocarea modelului.
Rulați acest proces stdio dintr-o gazdă MCP sau configurați gazda să-l lanseze.
Nu trimiteți solicitări libere care conțin acreditări sau date cu caracter personal.

Serverul validează lungimea intrării și enumerarea sarcinilor, transmite o
implementare explicită și o presetare cu limite și respinge răspunsurile incomplete sau goale ale furnizorului.
Erorile furnizorului devin erori ale instrumentului MCP, nu răspunsuri fabricate.
Examinați politica privind erorile și reîncercările înainte de a adăuga reîncercări automate la
o operațiune contra cost.

## Testați fără acces la cloud

```powershell
python -m pytest tests\test_providers.py -q
```

Testele injectează un furnizor simulat și verifică parametrii reali ai solicitării SDK-ului,
gestionarea răspunsurilor incomplete și propagarea erorilor. Ele nu testează generarea live
în Foundry, care necesită o implementare configurată și acreditări.
Testele simulate nu confirmă disponibilitatea regională, compatibilitatea modelului sau
autorizarea în mediul live.

## Controlul uman

Setările de generare nu constituie consimțământ, iar un apel către model nu este gratuit. Separați trei
aspecte:

| Aspect | Unde este abordat |
| --- | --- |
| **Cost**: limitați tokenurile, latența, concurența și cheltuielile cu furnizorul | [Scalare: limite de cost ale furnizorului](../mcp-scaling/README.md) și presetările de mai sus |
| **Consimțământ**: aprobați înainte ca un instrument să trimită mesaje, să cheltuiască bani sau să modifice date | [Practici de securitate: evaluați o solicitare a instrumentului](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Date de intrare lipsă**: serverul are nevoie de o valoare nesensibilă de la utilizator | [solicitări cu mai multe schimburi, conform secțiunii 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

Folosiți secțiunea 3.18 numai pentru a colecta date de intrare lipsă. Serverul returnează
`resultType: "input_required"` cu o solicitare de elicitare, iar clientul
reîncearcă apelul inițial cu răspunsul utilizatorului. Acest răspuns este o intrare, nu o
aprobare pentru a cheltui bani și nu este MCP Sampling: în această lecție se apelează direct
furnizorul modelului.
Folosiți stderr sau OpenTelemetry pentru jurnalele operaționale; dacă întrețineți jurnalizarea
protocolului, respectați valoarea
`io.modelcontextprotocol/logLevel` pentru fiecare solicitare a apelantului și nu emiteți jurnale de protocol fără aceasta.

## Exercițiu

Adăugați o presetare testată pentru rezumare, cu un buget de ieșire mai mic. Evaluați-o
pe aceleași intrări ca `explain`și măsurați latența și calitatea răspunsurilor, apoi
înregistrați versiunea implementării. Explicați de ce modificarea efortului de raționare nu garantează
corectitudinea sau determinismul.

## Notă despre funcționalitatea veche

MCP Sampling este depreciat în `2026-07-28`; implementările noi ar trebui să apeleze
direct API-urile furnizorului. În timpul întreținerii compatibilității, solicitările de sampling
folosesc MRTR, nu apeluri `sampling/createMessage` nesolicitate. Nu adăugați o
capabilitate de sampling la exemplu.

## Verificați și recapitulați

Setarea efortului de raționare la `none` garantează același răspuns de fiecare dată?
Nu. Implementarea și furnizorul pot produce în continuare variații. MCP transportă
solicitarea instrumentului; furnizorul configurat efectuează generarea și trebuie să-și aplice
propriile controale de acces și cost.

## Referințe

- [Funcționalități depreciate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Punct final Foundry compatibil cu OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Ce urmează

**Anterior:** [rutare](../mcp-routing/README.md) ·
**Următorul:** [scalare](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->