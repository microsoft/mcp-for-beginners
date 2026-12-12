# Nucleu fără stare cu .NET

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Află despre descoperirea reală, metadatele per solicitare, handle-urile explicite și autorizarea între replici. Citește
lecția și avertismentul privind identitatea disponibilă doar local [înainte de a rula modul HTTP.](../../README.md)
Cerințe preliminare și configurare

## Folosește .NET SDK 10.0.404 și Python 3.13.17 pentru runnerul de teste din biblioteca standard.

În acest director:
și

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` sunt fixate la `ModelContextProtocol.AspNetCore` 2.4.1, cu ținta
. Limita minimă de suport a SDK-ului este 2.0.0; acest exemplu folosește `net10.0`ținta mai nouă din depozit. Compilarea tratează avertismentele drept erori.
Rulează

## Așteaptă-te să vezi

```powershell
dotnet run --no-build -- --client
```

, ambele nume ale instrumentelor și un rezultat care conține `Discovered 2026-07-28`Clientul fixează revizia și efectuează o descoperire reală, fără revenire la mecanismul vechi. `guide`.
Pentru HTTP, lasă acest server să ruleze:

Într-un alt terminal:

```powershell
dotnet run --no-build -- --http
```

Așteaptă-te la un rezultat JSON care conține

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

. Testele verifică faptul că crearea și `guide`continuarea folosesc replici diferite. Oprește serverul cu Ctrl+C.
Verifică

## Așteaptă-te la cinci teste reușite și două instrumente listate. Testele pornesc și opresc propriile

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

servere. Proveniența API-ului și limitele dovezilor sunt prezentate în
lecție [lecție](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->