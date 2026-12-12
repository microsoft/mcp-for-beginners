# Server MCP pentru vreme

Aflați despre instrumentele, resursele și prompturile tipizate.
Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți CPython **3.13.17**, SDK-ul MCP **2.3.0**, debugpy opțional **1.8.22**,
și Inspector opțional **2.18.0**. Datele meteo sunt o mostră deterministă,
nu o prognoză în timp real; nu este necesar niciun cont meteo extern.

Acesta este materialul practic executabil care însoțește [Laboratorul 3](../../README.md). Un instrument execută
căutarea vremii, o resursă explică datele de test, iar un prompt furnizează o
solicitare reutilizabilă pentru un model.

## Instalare și rulare

Din acest director, în PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Lăsați serverul pornit. Punctul său final este `http://127.0.0.1:3001/mcp`.
Pentru stdio, rulați în schimb `& $python .\src\__init__.py stdio` printr-un client MCP
; stdout este rezervat mesajelor de protocol. Opriți serverul HTTP cu
Ctrl+C când ați terminat.

Pentru uv, setați `UV_PROJECT_ENVIRONMENT` la o cale scurtă, dedicată, cum ar fi
`$env:TEMP\mcp10-weather-uv`. Pentru a folosi rezoluția tranzitivă inclusă în proiect, rulați
`uv sync --frozen --extra dev
--python 3.13.17`, apoi `uv run --frozen python src/__init__.py http`.
Consultați [notele de configurare și platformă ale modulului](../../../README.md#install-and-test-the-complete-module).

## Exersați toate capabilitățile

Urmați [configurarea partajată a Inspector](../../../inspector/README.md) în loc să
instalați vechiul pachet de dependențe Inspector 2.0. Acesta este opțional și nu
face parte din dependențele de execuție ale serverului.

| Operație | Intrare | Rezultat așteptat |
| --- | --- | --- |
| `server/discover` | Fără argumente | Include `2026-07-28` și identitatea serverului |
| `tools/list` | Fără argumente | `get_weather` cu schemele de intrare și de ieșire |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, și o sursă de date sintetice |
| `resources/read` | `weather://guide` | Explică datele de test |
| `prompts/get` | `weather_report`, Seattle | Mențiune privind datele sintetice |

Listați resursele și prompturile înainte de a le citi. Locațiile goale produc un
rezultat al instrumentului cu `isError: true`; resursele inexistente generează eroarea JSON-RPC
`-32602`. SDK-ul furnizează elementele obligatorii `resultType`, metadatele de identitate și
indicii de cache fără serializare personalizată a protocolului.

Pentru Agent Builder, adăugați manual punctul final local Streamable HTTP și
selectați o implementare disponibilă. Nu este furnizată nicio configurație `.aitk` sau conexiune automată.
Un agent găzduit în cloud nu poate accesa serverul de pe loopback-ul local.

## Depanare și testare

Opriți ascultătorul existent, selectați acest mediu în VS Code și porniți:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Atașați Python Debugger la `127.0.0.1:5678`, setați un punct de întrerupere în `get_weather`,
și conectați separat Inspector. Nu există un profil de lansare compus preconfigurat
. Pentru validare automată, instalați mediul de testare din
[rădăcina modulului](../../../README.md#install-and-test-the-complete-module),
apoi rulați din directorul modulului:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testele acoperă instrumentul meteo, resursa și promptul prin SDK-ul real.
Depanarea vizuală și conexiunile Agent Builder necesită o verificare interactivă.

## Configurarea sigură a HTTP

Setați `PORT` înainte de pornire pentru a selecta alt port și actualizați URL-ul clientului.
Serverul acceptă numai Host/Origin corespunzător pentru loopback. Nu are
autentificare: nu-l expuneți printr-un tunel și nu-l legați la o adresă publică.
Pentru autorizare, TLS, izolare și permisiuni per utilizator în producție, consultați
limitele de [implementare](../../../README.md#connect-and-deploy-safely).

## Depanare

- Dacă ascultătorul nu poate porni deoarece portul 3001 este ocupat, opriți celălalt
  server sau setați `PORT` și actualizați URL-ul clientului.
- Dacă Inspector nu se poate conecta, verificați dacă serverul rulează și dacă ați
  selectat HTTP pentru URL-ul loopback sau stdio pentru comanda Python.
- Dacă un instrument raportează o locație nevalidă, furnizați un șir nevid de cel mult
  120 de caractere. O resursă inexistentă este o eroare de protocol, nu date meteo.

Reveniți la [Laboratorul 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->