# Nucleu fără stare în Python

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aflați despre descoperire, metadatele per apel, handle-uri explicite și
autorizarea între replici. Citiți [lecția și avertismentul privind identitatea exclusiv locală](../../README.md)
înainte de a rula modul HTTP.

## Cerințe preliminare și configurare

Folosiți Python 3.13.17. În acest director, creați și activați un mediu virtual,
apoi instalați versiunile exacte:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/Linux, activați cu `source .venv/bin/activate` în schimb.
Versiunile fixate sunt MCP SDK 2.3.0, Uvicorn 0.54.0 și httpx2 2.17.0.
Versiunea minimă acceptată de SDK este 2.0.0; ținta depozitului este 2.3.0.

## Rulați

```powershell
python -W error client.py
```

Așteptați-vă la descoperirea `2026-07-28`, la respingerea versiunii deliberate nesuportate
versiuni (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`și
`Documents: guide`Ambele apeluri STDIO raportează replica `stdio`.

Pentru HTTP, mențineți serverul în execuție:

```powershell
python -W error server.py --http
```

Într-un alt terminal, cu același mediu:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Așteptați-vă la replici diferite pentru creare și continuare, plus `Documents: guide`.
Opriți serverul cu Ctrl+C.

Gateway-ul redirecționează imediat fragmentele răspunsului, inclusiv confirmările de abonare.
Doar `subscriptions/listen` nu are timeout de citire; apelurile obișnuite
păstrează un timeout de cinci secunde pentru serverul upstream. Închide răspunsul upstream
când fluxul downstream se încheie. Consultați [lecția 3.19](../../../19-subscriptions/README.md)
pentru evenimentele de modificare și reascultare; catalogul acestui coș nu se modifică.
Versiunea explicită a serverului furnizează metadatele recomandate privind identitatea
răspunsului. Această identitate nu înlocuiește niciodată acreditarea didactică.

## Verificați

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Așteptați-vă la cinci teste reușite și la două instrumente listate. Testele își pornesc și își opresc
propriile servere. Proveniența API-ului și limitele dovezilor sunt prezentate în [lecția](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->