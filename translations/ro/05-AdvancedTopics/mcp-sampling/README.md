# Apelează direct un model

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, și
`azure-identity` **1.27.1**, fixate în [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările,
și configurarea serviciilor cloud. Finalizați [Modulul 09](../../09-CaseStudy/README.md)
și pregătiți [mediul local de testare](../README.md#run-and-validate).
Un furnizor de modele oferă serviciul care generează răspunsuri ale modelului.
Responses API este interfața furnizorului folosită aici pentru a solicita generarea.

## Obiective de învățare

- Alegeți parametrii de generare pentru extragere, explicare și brainstorming.
- Limitați dimensiunea intrării, dimensiunea rezultatului, latența și costurile.
- Integrați-vă direct cu un furnizor în loc să folosiți MCP Sampling, care este depreciat.
- Separați obiectivele de reproductibilitate de garanțiile pe care un serviciu de modele nu le oferă.
- Păstrați aprobarea umană și acreditările furnizorului în afara intrării neîncrezute a modelului.

## Arhitectură

Serverul de [generare](../../../../05-AdvancedTopics/samples/generation_server.py) expune un `generate`
instrument prin SDK-ul oficial MCP. Acesta apelează un model
Microsoft Foundry configurat prin Responses API, compatibilă cu OpenAI. Transporturile MCP
transmit solicitarea și rezultatul instrumentului; nu aleg și nu rulează modelul.

| Sarcină | Efort de raționare | Număr maxim de tokenuri pentru rezultat |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Acestea sunt presetări ale aplicației, nu câmpuri MCP sau parametri de model
acceptați universal. Acest exemplu folosește efortul de raționare GPT-5 prin Responses API;
selectați o implementare care le acceptă pe ambele. Un efort mai mare poate crește latența și
consumul de tokenuri de `max_output_tokens` raționare. Limita
include tokenurile de raționare și rezultatul vizibil, așadar răspunsul poate fi incomplet dacă bugetul este prea mic.
Parametrii neacceptați trebuie să genereze o eroare vizibilă; nu reîncercați în tăcere folosind alt
model și nu eliminați controalele.

Efortul de raționare controlează cât raționează modelul; nu este un
control al aleatorietății și **nu garantează un rezultat determinist**. Versiunea furnizorului,
modificările infrastructurii și operațiunile nedeterministe pot schimba răspunsurile.
Fixați versiunea unei implementări când acest lucru este acceptat, înregistrați intrările de evaluare și identificatorii furnizorului
și comparați valorile de calitate în loc să promiteți o reproducere
identică la nivel de octet.

## Rulați folosind implementarea dvs.

Apelarea modelului configurat poate genera costuri; folosiți o implementare autorizată
și un buget.

Din `05-AdvancedTopics`, instalați cerințele fixate, autentificați-vă cu
`az login`și configurați endpointul și **numele real al implementării dvs.**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Endpointul trebuie să folosească HTTPS și să se termine în `/openai/v1/`. `DefaultAzureCredential`
obține un token pentru serviciul Foundry; nicio cheie API sau niciun token de acces al utilizatorului nu este
inclus într-un argument al instrumentului. Acordați doar rolul necesar pentru invocarea modelului.
Rulați acest proces stdio de la o gazdă MCP sau configurați gazda să îl lanseze.
Nu trimiteți solicitări în text liber care conțin acreditări sau date personale.

Serverul validează lungimea intrării și enumerarea sarcinilor, transmite o
implementare explicită și o presetare cu limite și respinge răspunsurile incomplete sau goale ale furnizorului.
Erorile furnizorului devin erori ale instrumentului MCP, nu un răspuns inventat.
Examinați politica de erori și reîncercări înainte de a adăuga reîncercări automate la
o operațiune cu plată.

## Testați fără acces la cloud

```powershell
python -m pytest tests\test_providers.py -q
```

Testele injectează un furnizor simulat și verifică parametrii reali ai solicitării SDK-ului,
gestionarea răspunsurilor incomplete și propagarea erorilor. Ele nu testează generarea live
în Foundry, care necesită o implementare și acreditări configurate.
Testele simulate nu stabilesc disponibilitatea regională, compatibilitatea modelului sau
autorizarea în mediul live.

## Control uman

Setările de generare nu reprezintă consimțământ, iar apelarea unui model nu este gratuită. Separați trei
aspecte:

| Aspect | Unde este prezentat |
| --- | --- |
| **Cost**: limitați numărul de tokenuri, latența, concurența și cheltuielile cu furnizorul | [Scalare: limite de cost ale furnizorului](../mcp-scaling/README.md) și presetările de mai sus |
| **Consimțământ**: aprobați înainte ca un instrument să trimită mesaje, să cheltuiască bani sau să modifice date | [Practici de securitate: evaluați o solicitare a instrumentului](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Date de intrare lipsă**: serverul are nevoie de o valoare nesensibilă de la utilizator | [solicitări cu mai multe schimburi, în 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

Folosiți 3.18 doar pentru a colecta datele de intrare lipsă. Serverul returnează
`resultType: "input_required"` cu o solicitare de elicitație, iar clientul
reîncearcă apelul inițial cu răspunsul utilizatorului. Acel răspuns este o intrare, nu o
aprobare pentru a cheltui bani și nu este MCP Sampling: în această lecție se apelează direct
furnizorul modelului.
Folosiți stderr sau OpenTelemetry pentru jurnalele operaționale; dacă păstrați
jurnalizarea protocolului, respectați nivelul solicitat de apelant pentru fiecare
`io.modelcontextprotocol/logLevel` solicitare și nu emiteți jurnale de protocol fără acesta.

## Exercițiu

Adăugați o presetare testată pentru rezumare, cu un buget mai mic pentru rezultat. Evaluați-o
folosind aceleași intrări ca pentru `explain`, măsurați latența și calitatea răspunsului și
înregistrați versiunea implementării. Explicați de ce schimbarea efortului de raționare nu garantează
corectitudinea sau determinismul.

## Notă despre funcționalitatea veche

MCP Sampling este depreciat în `2026-07-28`; implementările noi ar trebui să apeleze direct
API-urile furnizorilor. În timpul întreținerii pentru compatibilitate, solicitările de sampling
folosesc MRTR în locul apelurilor `sampling/createMessage` de
sampling nesolicitate. Nu adăugați o capabilitate

## Verificare și recapitulare

Setarea efortului de raționare la `none` garantează același răspuns de fiecare dată?
Nu. Implementarea și furnizorul pot produce în continuare variații. MCP transmite solicitarea
instrumentului; furnizorul configurat generează răspunsul și trebuie să-și aplice propriile
controale de acces și cost.

## Referințe

- [Funcționalități depreciate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Endpoint compatibil cu OpenAI din Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Ce urmează

**Anterior:** [rutare](../mcp-routing/README.md) ·
**Următorul:** [scalare](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->