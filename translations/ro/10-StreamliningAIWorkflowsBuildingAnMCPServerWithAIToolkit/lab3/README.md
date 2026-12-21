# Laboratorul 3: Construiți și depanați un server meteo

Publicați un instrument meteo tipizat, o resursă și un prompt cu MCP SDK **2.3.0**,
apoi examinați comportamentul lor prin stdio și Streamable HTTP.
Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivel:** Intermediar. **Durată:** 45–90 de minute, fără a include configurarea,
și furnizarea resurselor cloud.

## Obiective de învățare

- Declarați constrângeri pentru intrări și rezultate structurate ale instrumentelor.
- Deosebiți erorile de execuție ale instrumentelor de erorile de protocol JSON-RPC.
- Expuneți o resursă și un prompt alături de un instrument.
- Depanați un server cu protocolul actual, fără handshake-ul învechit.
- Conectați o gazdă desktop compatibilă fără a presupune existența fișierelor Toolkit generate.

## Cerințe preliminare

Finalizați [Laboratorul 2](../lab2/README.md). Utilizați CPython **3.13.17**, opțional
debugpy **1.8.22**, și Inspector opțional **2.18.0** cu Node.js **26.14.0 LTS**.
Toate comenzile de instalare și/executare sunt în [README-ul exemplului meteo](code/weather_mcp/README.md).

## Examinați serverul

Un **instrument** execută o operațiune, o **resursă** furnizează date identificate printr-un
URI, iar un **prompt** este un șablon de mesaj reutilizabil. O schemă descrie
câmpurile și constrângerile pe care un client le poate inspecta înainte de a apela un instrument.

Deschideți [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` este clasa de server de nivel înalt din SDK 2.x; înlocuiește clasa din versiunea 1.x
`FastMCP` numele. Funcția `get_weather` acceptă o locație cu lungime limitată și care nu este goală și returnează un model
Pydantic. SDK-ul generează atât schemele de intrare, `Weather` cât și pe cele de ieșire, și produce
schemele de ieșire și produce `structuredContent`.

Instrumentul returnează date demonstrative deterministe, nu o prognoză aleatorie.
Câmpul său `source` indică faptul că rezultatul nu reprezintă vremea în timp real. Locațiile goale sau formate numai din spații
generează erori; o eroare nu este returnată ca șir de caractere reușit.

Resursa `weather://guide` descrie această limitare. Promptul îi cere modelului să o menționeze. Listați și apelați toate cele trei tipuri de capabilități `weather_report`
cu Inspector; nu confundați un șablon de prompt cu o instrucțiune de a rula
automat un instrument.
Rulați și conectați-vă

## Urmați

instrucțiunile de configurare a exemplului [Punctul de intrare acceptă](code/weather_mcp/README.md#install-and-run).
și aliasul `stdio`, `http`, iar `streamable-http` aliasul.
HTTP ascultă pe `http://127.0.0.1:3001/mcp`, cu verificări explicite pentru Host/și Origin,
răspunsuri JSON și solicitări fără stare.

Într-un Agent Builder Toolkit care folosește protocolul actual, adăugați acest endpoint ca server MCP Streamable HTTP personalizat
și selectați o implementare de model disponibilă. Întrebați:
`What does the Seattle weather fixture say, and is it a live forecast?`
Verificați dacă răspunsul precizează că datele sunt sintetice.

Dacă nu aveți o implementare aprobată, omiteți Agent Builder și utilizați
Inspector sau testele automate de mai jos. Exemplul nu oferă un profil automat de lansare pentru
Agent Builder.

## Depanați și verificați

Utilizați [configurarea sursei Inspector și comenzile CLI](../inspector/README.md).
Descoperiți serverul, listați instrumentele/resursele/și prompturile, apelați `get_weather`, citiți
`weather://guide`și preluați `weather_report` cu un argument de locație.
Examinați conținutul structurat al instrumentului și indiciile de cache disponibile. Este posibil ca CLI-ul Inspector să omită
învelișul mesajului transmis pe fir, care conține `resultType: "complete"`.
Pentru Seattle, așteptați-vă la `temperature_c` 21, `condition` `Sunny`și la un `source`
care identifică rezultatul drept un set de date demonstrativ. Aceleași valori nu reprezintă o
prognoză pentru niciun oraș.

Instrucțiunile [de depanare ale exemplului](code/weather_mcp/README.md#debug-and-test)
pornesc debugpy numai pe interfața loopback. Setați un punct de întrerupere în `get_weather`și conectați
VS Code, apoi apelați-l din clientul dvs. Pornirea unui proces de depanare nu
dovedește că s-a conectat o gazdă vizuală.

Din mediul de validare din rădăcina modulului, rulați:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Acestea sunt rute reale ale SDK-ului, nu apeluri doar către funcția Python. Testele acoperă
metadatele actuale și antetele de rutare, resursele/prompturile, intrările nevalide,
eroarea de resursă lipsă `-32602`și solicitările HTTP independente, fără
inițializare sau un ID de sesiune.

## Verificare și depanare

De ce să expuneți atât un instrument, cât și o resursă? Instrumentul returnează o observație structurată
pentru o locație; resursa explică modul de interpretare a acesteia. Promptul
este un șablon și nu apelează el însuși instrumentul. O locație goală este
o eroare, nu o prognoză.

Dacă portul HTTP este ocupat sau Inspector nu se poate conecta, opriți celălalt proces care ascultă
și verificați URL-ul și transportul în
[instrucțiunile de depanare a problemelor din exemplu](code/weather_mcp/README.md#troubleshooting).

Ați explorat toate cele trei tipuri de capabilități și limitele lor. Reveniți la
[lecția anterioară: Laboratorul 2](../lab2/README.md), sau continuați cu
[Laboratorul 4: Automatizați un flux de lucru de dezvoltare](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->