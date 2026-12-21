# Strežnik .NET Streamable HTTP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) z uradnim C# SDK 2.4.1.

Zaženite lokalni strežnik kalkulatorja prek Streamable HTTP.

## Kaj se boste naučili

Odkriti in poklicati orodje za seštevanje v strežniku HTTP.

## Predpogoji

Uporabite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) in [Node.js 26.14.0 LTS](https://nodejs.org/) (za Inspector 2.18.0).
Spodnje ukaze zaženite iz tega imenika.
Oglejte si [lekcijo Streamable HTTP](../../README.md).

SDK obravnava brezstanjskim zahtevam z `server/discover`, metapodatki o različici in zmožnostih za vsako zahtevo ter polji `resultType` . Trenutni odjemalci HTTP pošiljajo `Mcp-Method` in pri klicih orodij `Mcp-Name`; ni inicializacijskega rokovanja ali seje protokola.

## -1- Namestite odvisnosti

```bash
dotnet restore
```

## -2- Zaženite vzorec

```bash
dotnet run
```

Strežnik se privzeto poveže na `127.0.0.1:3001` in ponuja MCP prek Streamable
HTTP na `/mcp`. Privzeti seznam dovoljenih imen Host dopušča samo imena za povratno zanko in
Naslovi. Zahteve brez glave `Origin` so sprejete; podana glava
`Origin` se mora natančno ujemati s shemo in avtoriteto zahteve. Ta lokalni
prikaz nima preverjanja pristnosti. Pred oddaljeno izpostavitvijo dodajte HTTPS in avtorizacijo ter konfigurirajte
`AllowedHosts` za ime gostitelja v svoji uvedbi.

## -3- Preizkusite vzorec

Preden zaženete spodnji ukaz, odprite ločen terminal, da (zagotovite, da strežnik še vedno deluje).

Ko strežnik deluje v enem terminalu, odprite drugega in zaženite naslednji ukaz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

S tem bi se moral zagnati spletni strežnik z vizualnim vmesnikom, ki omogoča preizkus vzorca.

> Izberite **Streamable HTTP** kot vrsto prenosa in nastavite URL na `http://127.0.0.1:3001/mcp`.

Ko je strežnik povezan: 

- poskusite izpisati orodja in zaženite `add_numbers`, z argumentoma 2 in 4; rezultat bi moral biti 6.

> [!NOTE]
> C# metoda se imenuje `AddNumbers`## SDK jo objavi v snake_case kot `add_numbers`.

### Preizkušanje v načinu CLI

Zaženete ga lahko neposredno v načinu CLI tako, da zaženete naslednji ukaz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Seznam mora vključevati `add_numbers` z celoštevilskima vhodoma `a` in `b`. Celotni
odgovori vključujejo tudi `resultType`, `ttlMs`, in `cacheScope`.

Orodje pokličete tako, da vnesete:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Rezultat orodja mora vsebovati `3`.

> [!TIP]
> Preberite več o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Samodejni preizkus protokola

V popolnem klonu repozitorija upoštevajte [navodila za preizkuse .NET](../../../tests/dotnet/README.md). Zbirka preverja odkrivanje, izpis, `add_numbers`, napake zaradi nepodprtih različic, metapodatkovne glave HTTP, odsotnost sej protokola ter zavračanje nezaupanja vrednih izvorov, nedovoljenih gostiteljev in samostojnih tokov GET.

Če vaš register npm ne vsebuje določene izdaje Inspectorja, povezana
navodila za preizkuse pojasnjujejo, kako ga zgraditi iz izvorne kode. Ohranite
`--protocol-era modern` da se izognete zastareli privzeti vrednosti CLI.

## Odpravljanje težav

Če se Inspector ne more povezati, preverite, ali strežnik deluje na vratih 3001 in
ali ste izbrali Streamable HTTP z zgoraj prikazano končno točko.

## Preverite svoje razumevanje

Ali ta prikaz za povratno zanko preverja pristnost klicateljev? Ne. Dodajte ustrezno avtorizacijo
in nadzor uvedbe, preden ga omogočite za oddaljeni dostop.

## Povzetek

Lokalni strežnik obravnava klice orodja kalkulatorja prek Streamable HTTP.

## Kaj sledi

Nadaljujte z [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->