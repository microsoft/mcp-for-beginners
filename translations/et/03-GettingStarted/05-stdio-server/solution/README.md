# MCP stdio-serveri lahendused

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pärast [stdio õppetundi](../README.md), vali lahendus. Iga juhend selgitab
selle käituskeskkonna eeltingimusi ja käivitamist. Stdio (standardne sisend ja väljund)
ühendab kliendi kohaliku protsessiga. Kasuta Streamable HTTP-d eraldi
majutatava serveri jaoks; pärand-HTTP+SSE on aegunud.

Vali käituskeskkond:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Lahendused demonstreerivad tööriistu stdio kaudu. Stdio väldib kohaliku HTTP-kuulari vajadust
kuid ei asenda tööriistade turvalist rakendamist ega autoriseerimist. Järgi iga
juhendi juhiseid, et kasutada sihtprotokolli toetavat klienti.

## Mis edasi?

Jätka teemaga [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->