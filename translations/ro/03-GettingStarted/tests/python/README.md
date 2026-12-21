# Verificarea exemplelor Python din modulul 03

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți CPython **3.13.17** și MCP Python SDK **2.3.0**.

## Ce veți învăța

Folosiți această referință opțională, de nivel intermediar, împreună cu
[Testare și depanare](../../08-testing/README.md).
Aceasta face parte din estimarea de 45–90 de minute pentru lecție, fără timpul pentru configurare.
Veți rula verificările exemplelor Python și veți deosebi traficul MCP real de
răspunsurile simulate ale furnizorului.

## Cerințe preliminare

Parcurgeți [Primul server Python](../../01-first-server/solution/python/README.md)
și citiți [Modulul 02](../../../02-Security/README.md) înainte de exemplele de autorizare
. Pentru o recapitulare a clienților, instrumentelor și transporturilor, consultați
[Concepte de bază](../../../01-CoreConcepts/README.md). Începeți din rădăcina depozitului
cu mediul virtual al lecției despre primul server activ. Rulați
`python --version` pentru a confirma interpretorul.

## Cum funcționează verificările

Un *fixture* pregătește un test și face curățenie după aceea. Aceste fixture-uri pornesc
servere pe mașina locală și generează chei temporare de semnare. Furnizorul
modelului este simulat; solicitările către serverele MCP sunt reale. Nu aveți nevoie de
un cont cloud sau de un token de acces.

## Rularea suitei

### Pasul 1: Instalați pachetele de testare

În mediul activ, rulați:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Pasul 2: Rulați ambele seturi de teste

Transmiteți ambele directoare către pytest pentru a verifica exemplele și calculatorul:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

O rulare reușită se încheie cu numărul de teste al pytest `passed` și fără eșecuri. Dacă
pytest nu poate importa un pachet, folosiți `python -m pip --version` pentru a verifica
mediul înainte de a repeta pasul 1. Dacă un test eșuează, reluați pasul 2 cu
`-x` pentru a vă opri la primul eșec și a-i vedea numele.

## Acoperirea pe rădăcina fiecărui exemplu

Toate căile de mai jos sunt relative la `03-GettingStarted`. Pentru terminologia tokenurilor
(JWT și cheile publice folosite pentru verificarea unui token), consultați
[Autentificare simplă](../../11-simple-auth/README.md).
MRTR înseamnă [solicitare cu mai multe schimburi dus-întors][mrtr]:
serverul îi poate solicita clientului său mai multe date.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Rădăcina exemplului | Acoperire |
| --- | --- |
| `01-first-server/solution/python` | Descoperire, ambele instrumente și un șablon |
| `02-client/solution/python` | Client lansat din afara propriului director; căutare opțională de cod prin stdio |
| `03-llm-client/solution/python` | Rezultatul instrumentului returnat unui model simulat |
| `05-stdio-server/solution/python` | Patru instrumente și argumente nevalide |
| `06-http-streaming/solution/python` | Progres, rutare și antete HTTP |
| `10-advanced/code/python` | Definiții ale instrumentelor, validare și client |
| `11-simple-auth/code/basic/python` | Verificarea tokenurilor și `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | semnarea tokenurilor; fără server MCP |
| `11-simple-auth/solution/python` | Verificarea tokenurilor și `Admin.Write` |
| `16-foundry-toolbox/python` | antetul Bearer, listarea instrumentelor și metadatele de aprobare cu un substitut local; fără Azure |
| `samples/python` | Instrumentele calculatorului, împărțirea la zero și clientul |

Unele exemple folosesc aceleași funcții auxiliare: cele două exemple de autentificare folosesc aceleași
verificări ale tokenurilor.
Rulați ambele căi la pasul 2 pentru a exercita atât codul partajat, cât și
calculatorul. Suita compilează și fragmentele Python din lecțiile selectate
și rulează offline exemplul de testare și calculatorul Toolkit.

## Verificări de protocol și securitate

Descoperirea întreabă un server ce oferă. Clienții fixează `mode="2026-07-28"`,
trimit un `server/discover` real cu
`client.session.send_discover("2026-07-28")`, validează `DiscoverResult`și
îl adoptă. În acest SDK, `session.discover()` singur returnează rezultatul sintetic
stocat în cache și instalat de modul fixat. Revenirea automată la vechiul protocol și un
rezultat sintetic nu sunt dovezi ale suportului modern.
Alte teste inspectează direct mesajele. Ele verifică tipul rezultatului,
dacă rezultatele pot fi reutilizate, dacă listele repetate de instrumente rămân în
aceeași ordine și dacă o versiune nesuportată returnează `-32022`.
Testele exercită instrumentele, resursele și șabloanele de resurse. Aceste
servere nu oferă prompturi.

Verificările HTTP necesită solicitări POST cu metadate corespunzătoare pentru versiune,/metodă/și nume, fără
inițializare veche, antete de sesiune sau flux GET autonom.
Testele de autorizare disting între acreditări lipsă sau nevalide (401)
și acreditări fără permisiunea necesară pentru operațiune (403). De asemenea,
verifică semnăturile, expirarea și emitentul și destinatarul vizat al tokenului.
Testele MRTR folosesc [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), un server de
elicitation destinat exclusiv testării, în locul exemplelor Sampling eliminate. Ele exercită
apeluri reale prin stdio și HTTP, aprobarea,/refuzul,/anularea, alterarea, expirarea,
argumentele modificate, respingerea continuării între instrumente și apelanți diferiți, precum și
reluarea identică. Testul subiectului autentificat folosește în continuare verificatorul JWT
real din soluția de autentificare.

## Limite

Suita nu verifică un furnizor real de modele, autentificarea sau implementarea.
Fixture-ul de testare păstrează înregistrările în memorie; repornirea le șterge.
Starea sigilată nu împiedică o reluare identică să creeze o altă
înregistrare. Modificările din producție necesită idempotență durabilă, asociată apelantului, și
autorizare pentru fiecare operațiune. Fixture-ul nu este un exemplu de implementare.

Lecturi suplimentare: [testarea oficială a SDK-ului](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
și [autorizare](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verificați-vă înțelegerea

Dacă un test al clientului-model trece, ce cale a verificat? Modelul simulat
poate solicita un instrument și îi poate primi rezultatul printr-un client și un
server MCP reale. Testul nu a folosit contul dvs. activ de furnizor.

## Rezumat și pasul următor

Puteți folosi verificările locale pentru a testa instrumente, transporturi și autorizare
fără a trimite date unui furnizor. Reveniți la
[Testare și depanare](../../08-testing/README.md) pentru a vă proiecta propria verificare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->