# Bezustavno jezgro u Pythonu

Ova se lekcija usredotočuje na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite otkrivanje, metapodatke po pozivu, eksplicitne ručice i
autorizaciju među replikama. Pročitajte [lekciju i upozorenje o identitetu ograničenom na lokalno okruženje](../../README.md)
prije pokretanja HTTP načina rada.

## Preduvjeti i postavljanje

Koristite Python 3.13.17. U ovom direktoriju stvorite i aktivirajte virtualno okruženje,
a zatim instalirajte točno navedene verzije:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Na macOS-u//Linuxu aktivirajte pomoću `source .venv/bin/activate` umjesto toga.
Točno određene verzije su MCP SDK 2.3.0, Uvicorn 0.54.0 i httpx2 2.17.0.
Najniža podržana verzija SDK-a je 2.0.0; ciljna verzija repozitorija je 2.3.0.

## Pokrenite

```powershell
python -W error client.py
```

Očekujte otkrivanje alata `2026-07-28`, odbijanje namjerno nepodržane
verzije (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, kao i
`Documents: guide`. Oba poziva STDIO prijavljuju repliku `stdio`.

Za HTTP ostavite ovaj poslužitelj pokrenut:

```powershell
python -W error server.py --http
```

U drugom terminalu, s istim okruženjem:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Očekujte različite replike pri stvaranju i nastavku, kao i `Documents: guide`.
Zaustavite poslužitelj kombinacijom Ctrl+C.

Pristupnik odmah prosljeđuje dijelove odgovora, uključujući potvrde
pretplate. Samo `subscriptions/listen` nema vremensko ograničenje čitanja; uobičajeni
pozivi zadržavaju vremensko ograničenje od pet sekundi za uzvodni poslužitelj. Zatvara uzvodni odgovor
kad završi nizvodni tok. Pogledajte [lekciju 3.19](../../../19-subscriptions/README.md)
o događajima promjena i ponovnom slušanju; katalog ove košarice ne mijenja se.
Eksplicitna verzija poslužitelja pruža preporučene metapodatke o identitetu odgovora
Ti metapodaci nikad ne zamjenjuju vjerodajnicu za poduku.

## Provjera

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Očekujte pet uspješno izvršenih testova i dva navedena alata. Testovi pokreću i zaustavljaju vlastite
poslužitelje. Podrijetlo API-ja i ograničenja dokaza navedeni su u [lekciji](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->