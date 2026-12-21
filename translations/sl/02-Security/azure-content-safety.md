# Napredna varnost MCP z Azure Content Safety

Ta lekcija obravnava [specifikacijo MCP z dne 28. 7. 2026][mcp-spec].
Upoštevajte veljavne [zahteve glede avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
in [najboljše varnostne prakse](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
preden dodate pregledovanje vsebine. Filtriranje vsebine je ena od obrambnih plasti,
ne pa dokaz, da je operacija avtorizirana ali da je izhod orodja varen.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Raven:** Koncept za začetnike do srednje napredne ravni. **Predvideni čas:** 20 minut,
brez časa za nastavitev.

**Predpogoji:** Opravite [lekcijo o varnosti](./README.md) najprej. Poskus
**obhoda zaščitnih ukrepov** poskuša doseči, da sistem umetne inteligence prezre svoje zaščitne ukrepe.
Pregled vsebine preverja besedilo glede tveganj; ne odloča o tem, ali ima klicatelj
dovoljenje. Za ta koncept ne potrebujete računa Azure ali uvedbe.

## Učni cilji

Po branju tega koncepta boste znali:

- Opišite, kako lahko pregled vsebine pomaga prepoznati tvegano besedilo.
- Pojasnite, zakaj uspešen rezultat pregleda ne nadomesti avtorizacije.

Za JWT in MRTR glejte [napredne izraze](./README.md#terms-for-the-advanced-references).

> **OWASP MCP tveganje, ki ga naslovlja**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety ponuja več zmogljivih orodij, ki lahko izboljšajo varnost vaših implementacij MCP. Za praktične izkušnje z implementacijo glejte [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) tabor 3: Varnost I/O.

## Zaščite pred pozivi (Prompt Shields)

Microsoftovi AI Prompt Shields pomagajo zaznati neposredne in posredne poskuse vbrizgavanja pozivov
prek:

1. **Napredno zaznavanje**: Uporablja strojno učenje za prepoznavanje zlonamernih navodil, vgrajenih v vsebino.
2. **Osvetlitev (Spotlighting)**: Pretvori vhodno besedilo, da AI sistemi lažje ločijo veljavna navodila od zunanjih vhodov.
3. **Ločila in označevanje podatkov**: Označuje meje med zaupanja vrednimi in nezaupljivimi podatki.
4. **Integracija z Content Safety**: Deluje z Azure AI Content Safety za zaznavanje poizkusov jailbreaka in škodljive vsebine.
5. **Nenehne posodobitve**: Microsoft redno posodablja zaščitne mehanizme proti novim grožnjam.

## Implementacija Azure Content Safety z MCP

Aplikacija lahko združuje več kontrolnikov:
- Pregledovanje vhodov pred obdelavo
- Preverjanje izhodov pred vrnitvijo
- Uporaba blok seznamov za znane škodljive vzorce
- Izraba neprestano posodobljenih modelov varnosti vsebine Azure

## Ohranite meje zahtev in zaupanja

Vsako zahtevo avtorizirajte neodvisno. Preverite zahtevana `_meta` polja
in HTTP `MCP-Protocol-Version`, `Mcp-Method`, in ustrezne `Mcp-Name`
glave pred pošiljanjem. Ni rokovanja MCP ali seje protokola.
Uporabite `server/discover`, izrecne argumente orodij in stanje, vezano na principal
ročice, kot je opisano v [kontrolnem seznamu modula](./README.md#secure-the-current-request-model).

Pridobljene dokumente in izhod orodij obravnavajte kot nezaupanja vredne podatke, tudi potem ko jih
razvrščevalnik sprejme. Omejite dovoljenja orodij, izolirajte dostop do datotečnega sistema
in zahtevajte odobritev za občutljiva dejanja. Detektor lahko spregleda poskus vbrizgavanja;
nikoli ne sme dodeljevati novih dovoljenj ali nadomestiti JWT/preverjanja obsega.
Pri ponovnih poskusih MRTR sta potrebna ponovna avtorizacija in preverjanje vsebine.

## Preverite svoje razumevanje

Pooblaščeni klicatelj zahteva povzetek pridobljenega dokumenta. Storitev za pregledovanje vsebine
dokumenta ne označi, vendar ta vsebuje navodilo
za pošiljanje drugih datotek drugam. Ali naj jih pomočnik pošlje?

**Odgovor:** Ne. Detektor lahko spregleda napad, uspešen rezultat pa ne
pomeni dovoljenja za pošiljanje datotek. Dokument obravnavajte kot nezaupanja vreden in ločeno
odobrite predlagano dejanje ter po potrebi zanj zaprosite za odobritev.

## Viri za Azure Content Safety

Za več informacij o implementaciji Azure Content Safety z vašimi MCP strežniki uporabite te uradne vire:

1. [Dokumentacija za Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Uradna dokumentacija za Azure Content Safety.
2. [Dokumentacija za Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Preberite, kako preprečiti napade z vbrizgavanjem pozivov.
3. [Referenca za API Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Podrobna referenca za API za implementacijo Content Safety.
4. [Hitri začetek: Azure Content Safety s C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Kratek vodnik za implementacijo z uporabo C#.
5. [Odjemalske knjižnice za Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Odjemalske knjižnice za različne programske jezike.
6. [Zaznavanje poskusov obhoda zaščitnih omejitev](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Posebna navodila za zaznavanje in preprečevanje poskusov obhoda zaščitnih omejitev.
7. [Najboljše prakse za varnost v Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Smernice za večplastno obrambo, vključno s filtriranjem vsebine in Prompt Shields.

Za bolj poglobljeno implementacijo glejte naš [Vodnik za implementacijo Azure Content Safety](./azure-content-safety-implementation.md).

## Ključna ugotovitev

Pregled vsebine pomaga prepoznati tvegano besedilo, vendar nezaupanja vredne vsebine ne spremeni
v odobreno navodilo.

## Kaj sledi

- Prejšnje: [Varnostna lekcija](./README.md)
- Izbirno naslednje: [Vzorec implementacije Azure Content Safety](./azure-content-safety-implementation.md)
- Vrnitev na: [Pregled varnostnega modula](./README.md)
- Nadaljujte osnovno pot: [Preprosta avtentikacija](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->