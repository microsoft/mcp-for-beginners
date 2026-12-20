# Brezstanjskie zahteve in izrecni ročaji

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ustvarite košarico na strežniku A, nato dodajte dokument na strežniku B. Preprost
prehod z izmeničnim usmerjanjem izmenjuje zahteve brez lepljivega usmerjanja. Košarica je
aplikacijski podatek, ne protokolarna seja.

## Učni cilji

- Odkrijte strežnik prek STDIO in izberite podprto različico protokola.
- Pošiljajte neodvisne metapodatke zahtev in ustrezne glave za usmerjanje HTTP.
- Med klici posredujte ročaj, ki ga je izdal strežnik, in vsako uporabo avtorizirajte.
- Zamenjajte Roots z argumentom dokumenta s seznama dovoljenih.
- Opazujte `resultType`, namige za zasebni predpomnilnik in napake različic na žici.

## Predpogoji

Dokončajte [svoj prvi strežnik](../01-first-server/README.md) in
[svojega prvega odjemalca](../02-client/README.md). Izberite eno lokalno implementacijo:

| Jezik | Izvajalno okolje | Zaklenjeni SDK | Navodila |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rešitev za Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modularni paketi 2.4.0; adapter Node 2.1.2 | [Rešitev za TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` in integracija ASP.NET Core 2.4.1 | [Rešitev za C# rešitev](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (sodobni API) | [Rešitev za Javo](solution/java/README.md) |
| Rust | Rust 1.100.1, izdaja 2024 | `rmcp` 3.12.1 | [Rešitev za Rust](solution/rust/README.md) |

Ne potrebujete virov v oblaku, API-ja modela ali zasebnih poverilnic. Prve
stabilne izdaje podpornih SDK-jev so navedene v
[tabeli minimalnih podprtih različic](../../working/mcp-2026-07-28-migration.md#sdk-support).
Ti primeri uporabljajo novejše ciljne različice repozitorija in ne prehajajo na te
minimalne različice. Vseh pet strežnikov uspešno opravi enake `test_protocol.py` in
`test_transcript.py` preverjanja prenosa. Različici za Javo in Rust pokrivata samo osnovno
izmenjavo: odkrivanje, na posamezno zahtevo vezane `_meta`, `-32022`, urejene `tools/list`,
in ročaj košarice. V datotekah README je navedeno, česa ne pokrivata.

## Izvedite vajo

V mapi izbrane rešitve upoštevajte navodila za nastavitev. Najprej zaženite odjemalca:
ta zažene pravi strežnik STDIO in preveri odkrivanje, namesto da bi predpostavil, da
zaklenjena različica paketa zagotavlja združljivost. V načinu HTTP zaženite strežnik v enem terminalu
in odjemalca z `--url http://127.0.0.1:8017/mcp` v drugem.

Program HTTP zažene dva neodvisna poslušalnika MCP in prehod v enem
procesu. Oba poslušalnika uporabljata omejeno shrambo aplikacije. Izpiše:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Odjemalec ustvari košarico in njen nepredvidljiv `basket_id` posreduje
`add_document` z `document: "guide"`. Izhod vključuje `guide`; Python izpiše tudi
izpiše `Created on A; continued on B` (vrstni red je mogoče zamenjati).
Protokolarni testi preverijo, da ustvarjanje in nadaljevanje v vseh jezikih dosežeta
različni repliki.

Vsaka zahteva HTTP vsebuje `Mcp-Method`, `MCP-Protocol-Version`, za
`tools/call`, `Mcp-Name`. Prehod ohrani te glave; SDK jih preveri
glede na ovojnico JSON-RPC. Metapodatki vsebujejo različico protokola, zmožnosti odjemalca
in podatke o odjemalcu pri **vsakem** klicu.

## Pomembne omejitve

> [!WARNING]
> Javna niza `Bearer local-alice` in `Bearer local-bob` sta učna
> identifikatorja, ne avtentikacija za produkcijsko rabo. Vsak lokalni uporabnik, ki ju pozna, se lahko
> izda za katero koli od teh identitet. Vsi poslušalniki se vežejo na povratno zanko, omejujejo Host
> in sprejemajo samo glave `http` Origin za `localhost` ali `127.0.0.1`.
> Prazne, nepravilno oblikovane in druge vrednosti Origin so zavrnjene. Teh končnih točk ne izpostavljajte
> in ne posredujte skozi tunel.

Meja procesa STDIO zagotavlja fiksno identiteto `local-process`.
Niti `clientInfo` niti argument orodja ne določa identitete. Neznana
učna poverilnica HTTP je zavrnjena, še preden se izvede obravnavalnik SDK-ja.

Košarica pripada svojemu ustvarjalcu, poteče po petih minutah in vsebuje samo
ključe dokumentov s seznama dovoljenih. Druga identiteta je ne more uporabiti. Predstavljajte si
`basket_id` kot zahtevek za prevzem, ne kot ključ do tuje košarice: strežniku pove,
katero košarico imate v mislih, vendar ne dokazuje, da jo smete uporabiti. Strežnik
pri vsakem klicu preveri identiteto klicatelja glede na lastnika košarice.
`../private.txt`
ni pot do odpiranja datoteke: gre za neznan ključ. Ponovljeno dodajanje ne ustvari
podvojenih vnosov. Shramba vsebuje največ 100 aktivnih košaric in se ob ponovnem zagonu izbriše.

To **ni** primer porazdeljene obstojnosti: ločeni procesi bi
potrebovali skupno podatkovno zbirko z atomsko avtorizacijo in posodobitvami. Ustvarjanje ročaja
ni idempotentno; po negotovem odgovoru ga ne poskušajte znova slepo.

## Opazujte združljivost, predpomnjenje in napake

Običajni rezultati vsebujejo `resultType: "complete"`. Rezultati odkrivanja/seznama razkrijejo
namige za predpomnjenje SDK-ja; ta vaja ohranja sezname orodij pri `ttlMs: 0`,
`cacheScope: "private"`. Ne implementira predpomnilnika in ne zagotavlja izolacije zadetkov v predpomnilniku
. Nikoli ne delite podatkov, specifičnih za klicatelja, zgolj zato, ker se ime metode
ujema.

Testi pošljejo nepodprto različico v svežem procesu STDIO in pričakujejo
`-32022`, nato pa po zavrnitvi različice prikažejo veljavno zahtevo HTTP.
Odjemalec Python dodatno neposredno prikaže to obnovitev samo za branje.
Samodejno pogajanje TypeScript dovoljuje samo `2026-07-28`; C# pa to različico zaklene.
Nobena implementacija tiho ne preide na zastarelo rokovanje.

Isti testi preverjajo stabilni vrstni red orodij, manjkajoče metapodatke (`-32602`),
in neusklajene poimenovane glave (`-32020`), zasebno lastništvo, nedovoljene ključe dokumentov
, ponovljeno dodajanje in metapodatke HTTP, ki jih pošiljajo dejanski odjemalci SDK. A
transparentni testni zapisovalnik posreduje zahteve pravim strežnikom SDK; ne
nadomešča ponarejenega strežnika MCP. Ločene razkosane zahteve gredo skozi prehod
neposredno, brez zapisovalnika. Ko medpomni zahtevo, prehod TypeScript
odstrani glave za okvirjanje, prejete skupaj z zahtevo, tako da `fetch` okviri naslednji skok.

## Inspector in izvorno poreklo

Uporabite ukaze Inspector 2.18.0 iz datoteke README za izbrani jezik. Izrecno izberite sodobni način
: privzeto je v Inspectorju zastareli način. `tools/list` bi moral prikazati
`create_basket` in `add_document`; `tools/call create_basket` vrne ročaj.
Ukaz Inspector zažene nov proces STDIO, zato ročaj ne ostane veljaven
med ločenimi klici CLI. Za ta potek uporabite odjemalca SDK ali teste.

Viri utemeljenih API-jev:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` in
  `src/mcp/server/mcpserver/server.py`
  ([izdaja](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([izvorna koda](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([izvorna koda](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Glejte [pravila različic](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
in [register zastarelih funkcij](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Zabeleženi poteki in omejitve so opisani v [poročilu o migraciji](../../working/mcp-2026-07-28-migration.md).

## Kaj sledi

Nadaljujte z [večkrožnim uporabniškim vnosom](../18-multi-round-trip/README.md),
vrnite se na [učno pot modula](../README.md#your-learning-path), ali preučite
[odjemalce za neposredne ponudnike](../03-llm-client/README.md) za integracijo modela.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->