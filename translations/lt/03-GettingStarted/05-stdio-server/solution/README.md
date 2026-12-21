# MCP stdio serverių sprendimai

Šioje pamokoje nagrinėjama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Baigę [stdio pamoką](../README.md), pasirinkite sprendimą. Kiekviename vadove paaiškinama,
kokios vykdymo aplinkos reikia ir kaip jį paleisti. Stdio (standartinė įvestis ir išvestis)
sujungia klientą su vietiniu procesu. Atskirai priglobiamam serveriui
naudokite Streamable HTTP; senasis HTTP+SSE nebepalaikomas.

Pasirinkite vykdymo aplinką:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Sprendimuose parodoma, kaip teikti įrankius per stdio. Stdio leidžia išvengti vietinio HTTP serverio klausymosi,
tačiau tai nepakeičia saugaus įrankių įgyvendinimo ar autorizavimo. Laikykitės kiekvieno
vadovo nurodymų, skirtų klientui, palaikančiam reikiamą protokolą.

## Kas toliau

Tęskite skaitydami [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->