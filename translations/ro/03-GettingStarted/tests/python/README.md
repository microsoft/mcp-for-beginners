# Verificați exemplele Python din modulul 03

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți CPython **3.13.17** și MCP Python SDK **2.3.0**.

## Ce veți învăța

Folosiți acest material opțional, de nivel intermediar, împreună cu
[Testare și depanare](../../08-testing/README.md).
Face parte din estimarea de 45–90 de minute pentru lecția respectivă, fără a include configurarea.
Veți rula verificările exemplelor Python și veți distinge traficul MCP real de
răspunsurile simulate ale furnizorului.

## Cerințe preliminare

Parcurgeți [Primul server Python](../../01-first-server/solution/python/README.md)
și citiți [Modulul 02](../../../02-Security/README.md) înainte de
exemplele de autorizare. Pentru o recapitulare despre clienți, instrumente și transporturi, consultați
[Concepte de bază](../../../01-CoreConcepts/README.md). Începeți din directorul
rădăcină al depozitului, cu mediul virtual al lecției first-server activ. Rulați
`python --version` pentru a confirma interpretorul.

## Cum funcționează verificările

Un *fixture* pregătește un test și face curățenie după aceea. Aceste fixture-uri pornesc
servere pe mașina locală și generează chei temporare de semnare. Furnizorul
modelului este simulat; solicitările către serverele MCP sunt reale. Nu aveți nevoie de
un cont cloud sau de un token de acces.

## Rulați suita

### Pasul 1: Instalați pachetele pentru testare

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

O rulare reușită se încheie cu numărul de teste afișat de pytest `passed` și fără eșecuri. Dacă
pytest nu poate importa un pachet, folosiți `python -m pip --version` pentru a verifica
mediul înainte de a repeta pasul 1. Dacă un test eșuează, rulați din nou pasul 2 cu
`-x` pentru a opri la primul eșec și a-i vedea numele.

## Acoperire în funcție de directorul rădăcină al exemplului

Toate căile de mai jos sunt relative la `03-GettingStarted`. Pentru terminologia tokenurilor
(JWT și cheile publice folosite pentru verificarea unui token), consultați
[Autentificare simplă](../../11-simple-auth/README.md).
MRTR înseamnă [cerere cu mai multe schimburi][mrtr]:
serverul îi poate cere clientului să furnizeze date suplimentare.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Directorul rădăcină al exemplului | Acoperire |
| --- | --- |
| `01-first-server/solution/python` | Descoperire, ambele instrumente și un șablon |
| `02-client/solution/python` | Client lansat din afara propriului director; căutare opțională de cod prin stdio |
| `03-llm-client/solution/python` | Rezultatul instrumentului este transmis unui model simulat |
| `05-stdio-server/solution/python` | Patru instrumente și argumente nevalide |
| `06-http-streaming/solution/python` | Progres, rutare și antete HTTP |
| `10-advanced/code/python` | Definiții de instrumente, validare și client |
| `11-simple-auth/code/basic/python` | Verificarea tokenurilor și `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Semnarea tokenurilor; fără server MCP |
| `11-simple-auth/solution/python` | Verificarea tokenurilor și `Admin.Write` |
| `16-foundry-toolbox/python` | antet Bearer, listarea instrumentelor și metadatele de aprobare, folosind un înlocuitor local; fără Azure |
| `samples/python` | Instrumente de calculator, împărțire la zero și client |

Unele exemple folosesc aceleași funcții ajutătoare: cele două exemple de autentificare folosesc aceleași
verificări ale tokenurilor.
Rulați ambele căi la pasul 2 pentru a testa codul comun, precum și
calculatorul. Suita compilează și fragmente Python din anumite lecții
și rulează offline exemplul de testare și calculatorul Toolkit.

## Verificări de protocol și securitate

Descoperirea îi cere unui server să indice ce acceptă. Clienții fixează `mode="2026-07-28"`,
trimit un `server/discover` cu
`client.session.send_discover("2026-07-28")`validează `DiscoverResult`și
îl adoptă. În acest SDK, `session.discover()` returnează doar rezultatul simulat
memorată în cache, instalată în modul pinned. Revenirea automată la un mod vechi și un
rezultat simulat nu dovedesc compatibilitatea cu funcționalitățile moderne.
Alte teste inspectează direct mesajele. Verifică tipul rezultatului,
dacă rezultatele pot fi reutilizate, dacă listele repetate de instrumente rămân în
aceeași ordine și dacă o versiune neacceptată returnează `-32022`.
Testele verifică instrumentele, resursele și șabloanele de resurse. Aceste
servere nu oferă prompturi.

Verificările HTTP cer solicitări POST cu metadate corespunzătoare pentru versiune,/metodă/și nume, fără
inițializare veche, antete de sesiune sau flux GET independent.
Testele de autorizare disting între acreditări absente sau nevalide (401)
și acreditări fără permisiunea necesară pentru operațiune (403). De asemenea,
verifică semnăturile, expirarea și emitentul și destinatarul vizat al tokenului.
Testele MRTR folosesc [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), un server de testare exclusiv pentru
solicitarea de date, în locul exemplelor Sampling eliminate. Acestea testează
apeluri reale prin stdio și HTTP, aprobarea,/refuzul,/anularea, modificarea neautorizată, expirarea,
argumentele modificate, respingerea continuării între instrumente și între apelanți și
repetarea identică. Testul subiectului autentificat folosește în continuare verificatorul JWT real
din soluția de autentificare.

## Limitări

Suita nu verifică un furnizor real de modele, autentificarea sau implementarea.
Fixture-ul de testare păstrează înregistrările în memorie; o repornire șterge datele.
Starea sigilată nu împiedică o repetare identică să creeze o altă
înregistrare. Modificările din producție necesită idempotență durabilă, legată de apelant, și
autorizare pentru fiecare operațiune. Fixture-ul nu este un exemplu de implementare.

Lecturi suplimentare: [testarea oficială a SDK-ului](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
și [autorizare](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verificați-vă cunoștințele

Dacă un test al clientului modelului trece, ce cale a verificat? Modelul simulat
poate solicita un instrument și primi rezultatul printr-un client MCP și un
server real. Testul nu a verificat contul furnizorului pe care îl folosiți.

## Rezumat și pasul următor

Puteți folosi verificările locale pentru a testa instrumente, transporturi și autorizare
fără a trimite date unui furnizor. Reveniți la
[Testare și depanare](../../08-testing/README.md) pentru a vă proiecta propria verificare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->