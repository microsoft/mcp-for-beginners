# Laboratorul 3: Construiește și depanează un server meteo

Publică un instrument meteo tipizat, o resursă și un prompt cu MCP SDK **2.3.0**,
apoi inspectează comportamentul acestora prin stdio și Streamable HTTP.
Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivel:** Intermediar. **Durată:** 45–90 de minute, fără a include configurarea, descărcările,
și provisionarea în cloud.

## Obiective de învățare

- Definește constrângeri de intrare și ieșiri structurate ale instrumentelor.
- Deosebește erorile de execuție ale instrumentului de erorile de protocol JSON-RPC.
- Expune o resursă și un prompt alături de un instrument.
- Depanează un server cu protocolul actual, fără handshake-ul vechi.
- Conectează o gazdă desktop compatibilă fără a presupune existența fișierelor Toolkit generate.

## Cerințe preliminare

Completează [Laboratorul 2](../lab2/README.md). Folosește CPython **3.13.17**, opțional
debugpy **1.8.22**, și Inspector opțional **2.18.0** cu Node.js **26.14.0 LTS**.
Toate comenzile de instalare și/de rulare se află în [README-ul exemplului meteo](code/weather_mcp/README.md).

## Examinează serverul

Un MCP **instrument** execută o operație, o **resursă** furnizează date identificate prin
un URI, iar un **prompt** este un șablon de mesaj reutilizabil. O schemă descrie
câmpurile și constrângerile pe care un client le poate inspecta înainte de a apela un instrument.

Deschide [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` este clasa de server de nivel înalt din SDK 2.x; înlocuiește denumirea din versiunea 1.x
`FastMCP` denumire. `get_weather` acceptă o locație nevidă, cu limite definite
și returnează un `Weather` model Pydantic. SDK-ul generează atât schemele de intrare
cât și schemele de ieșire și produce `structuredContent`.

Instrumentul returnează date didactice deterministe, nu o prognoză aleatorie.
Câmpul său `source` indică faptul că rezultatul nu reprezintă vremea în timp real. Locațiile goale sau formate numai din spații albe
generează erori; o eroare nu este returnată ca șir de succes.

Resursa `weather://guide` documentează această limitare. Promptul îi cere modelului să o menționeze. Listează și apelează toate cele trei tipuri de capabilități `weather_report`
cu Inspector; nu confunda un șablon de prompt cu o instrucțiune de a rula
automat un instrument.
automat un instrument.

## Rulează și conectează-te

Urmează [instrucțiunile de configurare a exemplului](code/weather_mcp/README.md#install-and-run).
Punctul de intrare acceptă `stdio`, `http`și aliasul `streamable-http` aliasul.
HTTP ascultă la `http://127.0.0.1:3001/mcp`, cu verificări explicite pentru Host și/Origin,
răspunsuri JSON și cereri fără stare.

Într-un Toolkit Agent Builder cu protocolul actual, adaugă acest endpoint ca server MCP Streamable HTTP
personalizat și selectează o implementare de model disponibilă. Întreabă:
`What does the Seattle weather fixture say, and is it a live forecast?`
Verifică dacă răspunsul dezvăluie că datele sunt sintetice.

Dacă nu ai o implementare aprobată, omite Agent Builder și folosește
Inspector sau testele automate de mai jos. Exemplul nu include un profil automat de lansare pentru Agent Builder.
Exemplul nu include un profil automat de lansare pentru Agent Builder.

## Depanează și verifică

Folosește [instrucțiunile de configurare a sursei Inspector și comenzile CLI](../inspector/README.md).
Descoperă serverul, listează instrumentele,/resursele/și prompturile, apelează `get_weather`și citește
`weather://guide`și preia `weather_report` cu un argument pentru locație.
Inspectează conținutul structurat al instrumentului și indiciile de cache disponibile. CLI-ul Inspector
poate omite anvelopa de pe fir pentru `resultType: "complete"`.
Pentru Seattle, așteaptă-te la `temperature_c` 21, `condition` `Sunny`și la un `source`
care identifică rezultatul drept un set de date didactic. Aceleași valori nu reprezintă o
prognoză pentru niciun oraș.

Instrucțiunile de [depanare ale exemplului](code/weather_mcp/README.md#debug-and-test)
pornesc debugpy numai pe interfața loopback. Setează un punct de întrerupere în `get_weather`conectează VS Code și apelează instrumentul din clientul tău. Pornirea unui proces de depanare nu
dovedește că s-a conectat o gazdă vizuală.
dovedește că s-a conectat o gazdă vizuală.

Din mediul de validare de la rădăcina modulului, rulează:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Acestea sunt rute reale ale SDK-ului, nu apeluri directe ale funcției Python. Testele acoperă
metadatele actuale și antetele de rutare, resursele și/prompturile, intrările nevalide,
eroarea de resursă lipsă `-32602`, precum și cereri HTTP independente, fără
inițializare sau un ID de sesiune.

## Verifică și depanează

De ce să expui atât un instrument, cât și o resursă? Instrumentul returnează o observație structurată
pentru o locație; resursa explică modul în care trebuie interpretată. Promptul
este un șablon și nu apelează el însuși instrumentul. O locație goală este
o eroare, nu o prognoză.

Dacă portul HTTP este ocupat sau Inspector nu se poate conecta, oprește celălalt ascultător
și verifică adresa URL și transportul în
[instrucțiunile de depanare ale exemplului](code/weather_mcp/README.md#troubleshooting).

Ai explorat toate cele trei tipuri de capabilități și limitele acestora. Revino la
[lecția anterioară: Laboratorul 2](../lab2/README.md), sau continuă cu
[Laboratorul 4: Automatizează un flux de lucru pentru dezvoltare](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->