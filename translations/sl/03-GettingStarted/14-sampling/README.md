# Kam se je preselila lekcija 3.14: vprašajte uporabnika ali model

Ta lekcija sledi [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Samostojna primera za povzetek bloga in opis izdelka sta bila
odstranjena. Sampling je opuščen v skladu s SEP-2577, tudi kadar se njegova vsebina prenaša
prek zahteve z več povratnimi potovanji (MRTR). Nove implementacije naj uporabljajo
neposredne API-je ponudnikov modelov. Oglejte si [register opuščenih funkcij](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
in [dnevnik sprememb](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Kaj je to nadomestilo

Izberite vrstico, ki ustreza temu, kar želite narediti:

| Želite … | Pojdite na | Zakaj |
| --- | --- | --- |
| **Vprašati uporabnika** za manjkajočo, neobčutljivo vrednost | [3.18 zahteve z več povratnimi potovanji](../18-multi-round-trip/README.md) | Strežnik vrne `input_required` rezultat z zahtevo za elicitation, odjemalec pa poskusi znova z uporabnikovim odgovorom. Primeri za Python, TypeScript in C# so pripravljeni za izvajanje. |
| **Vprašati model** naj ustvari besedilo iz vašega strežnika | [5.6 Neposredno pokličite model](../../05-AdvancedTopics/mcp-sampling/README.md) | Strežnik upravlja konfiguracijo ponudnika, omejitve stroškov in poverilnice. To nadomesti tudi odstranjeno neposredno primerjavo LLM-jev. |
| **Vprašati model** iz odjemalca ali gostitelja | [3.3 Odjemalci LLM](../03-llm-client/README.md) | Odjemalec hrani poverilnice ponudnika, izbiro modela in odobritev orodij. Primeri zajemajo Python, TypeScript, C#, Javo in Rust. |
| **Posredovati strežniku kontekst**, na primer, kateri dokument naj uporabi | [3.17 brezstansko jedro](../17-stateless-core/README.md) in [5.4 izrecni kontekst](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Namesto zmožnosti Roots uporabite argumente z dovoljenega seznama, URI-je virov in ročice, vezane na klicatelja. |

Stanje nadaljevanja naj ostane neprosojno in ga nespremenjenega vključite v odgovor. Celovitost stanja in
potek veljavnosti ne nadomestita pooblastila klicatelja in ne preprečita podvojenih zapisov:
pri vsakem ponovnem poskusu preverite pooblastila in za spremembe uporabite trajno idempotentnost, vezano na klicatelja.
Skupni [preizkusi za Python](../tests/python/README.md#protocol-and-security-checks)
ohranjajo preverjanje nedovoljenih sprememb, poteka veljavnosti in vezave zahteve na/klicatelja ter pokritost ponovitev z
preizkusnim primerkom, namenjenim samo elicitationu.

Ta razdelek ostaja kot nadomestno pojasnilo za obstoječe zaznamke. Tukaj ni več napotitve na Sampling
niti izvedljivega primera za Sampling.

## Kaj sledi

Nadaljujte z [aplikacijami MCP](../15-mcp-apps/README.md) ali pa se vrnite na
[učno pot](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->