# Înregistrarea instrumentelor Python cu scheme

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un server Python de nivel scăzut care descrie și validează argumentele unui instrument.
O schemă descrie numele și tipurile de argumente așteptate.

## Ce veți învăța

Înregistrați un instrument cu o schemă și apelați-l dintr-un client MCP.

## Cerințe preliminare

Folosiți CPython **3.13.17** și **mcp==2.3.0**.

## Configurare și rulare

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Pe macOS sau Linux, activați cu `source .venv/bin/activate`.
Clientul lansează serverul stdio de nivel scăzut și apelează `add(5, 3)`.
Rezultatul enumeră `add` instrumentul, iar conținutul rezultatului conține `8.0`.

## Ce veți învăța

`tools/schema.py` definește modelul de intrare folosind Pydantic, o bibliotecă Python pentru date
validare;
`tools/add.py` asociază schema cu gestionarul său. Serverul anunță schema
completă `model_json_schema()` în loc să reconstruiască manual o schemă cu pierderi.
Înregistrează SDK `on_*` handler-ele și returnează erori ale instrumentului pentru intrări nevalide.

Rulați [testele Python comune](../../../tests/python/README.md) din
rădăcina depozitului. Acestea verifică descoperirea, apelurile corecte și invalide, stabilitatea listei
și executarea clientului în afara acestui director.

Model sursă: [ghidul oficial pentru serverul de nivel scăzut](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Depanare

Dacă Python nu poate importa `mcp` sau `pydantic`, activați mediul virtual și
rulați din nou `python -m pip install -r requirements.txt` din acest director.

## Verificați ce ați înțeles

De ce să furnizați o schemă completă de intrare? Aceasta le indică clienților ce argumente acceptă instrumentul
și permite validarea.

## Rezumat

Serverul validează argumentele instrumentelor în raport cu o schemă și gestionează fiecare apel.

## Ce urmează

Reveniți la [lecția avansată despre server](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->