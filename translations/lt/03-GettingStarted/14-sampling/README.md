# Kur perkelta 3.14 pamoka: prašykite naudotojo arba modelio

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Atskiri tinklaraščio santraukos ir produkto aprašymo pavyzdžiai buvo
pašalinti. Sampling nebenaudojama pagal SEP-2577, net kai jos duomenys perduodami
kelių užklausų ciklo užklausoje (MRTR). Naujos realizacijos turėtų naudoti
tiesiogines modelių teikėjų API. Žr. [nebenaudojamų funkcijų registrą](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
ir [pakeitimų žurnalą](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Kas tai pakeitė

Pasirinkite eilutę, atitinkančią tai, ką norite padaryti:

| Norite… | Eikite į | Kodėl |
| --- | --- | --- |
| **Paprašyti naudotojo** trūkstamos neskelbtinos informacijos neturinčios reikšmės | [3.18 kelių užklausų ciklo užklausos](../18-multi-round-trip/README.md) | Serveris grąžina `input_required` rezultatą su elicitation užklausa, o klientas pakartoja užklausą su naudotojo atsakymu. Python, TypeScript ir C# pavyzdžiai yra paruošti vykdyti. |
| **Paprašyti modelio** sugeneruoti tekstą iš jūsų serverio | [5.6 Tiesiogiai iškviesti modelį](../../05-AdvancedTopics/mcp-sampling/README.md) | Serveris valdo teikėjo konfigūraciją, išlaidų limitus ir kredencialus. Tai taip pat pakeičia pašalintą tiesioginio LLM palyginimo pavyzdį. |
| **Paprašyti modelio** iš jūsų kliento arba pagrindinės programos | [3.3 LLM klientai](../03-llm-client/README.md) | Klientas tvarko teikėjo kredencialus, modelio pasirinkimą ir įrankių patvirtinimą. Pavyzdžiai apima Python, TypeScript, C#, Java ir Rust. |
| **Suteikti serveriui konteksto**, pavyzdžiui, nurodyti, kurį dokumentą naudoti | [3.17 būsenos neturinti branduolio dalis](../17-stateless-core/README.md) ir [5.4 aiškus kontekstas](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Vietoj Roots galimybės naudokite leidžiamų argumentų sąrašą, išteklių URI ir su kvietėju susietas nuorodas. |

Tęsinio būseną laikykite nepermatoma ir grąžinkite nepakeistą. Būsenos vientisumas ir
galiojimo pabaiga nepakeičia kvietėjo autorizavimo ir neapsaugo nuo pasikartojančių įrašų:
kiekvieną pakartotinį bandymą autorizuokite, o pakeitimams naudokite patvarų, su kvietėju susietą idempotentiškumo mechanizmą.
Bendrieji [Python patikrinimai](../tests/python/README.md#protocol-and-security-checks)
apima klastojimo, galiojimo pabaigos ir užklausos/susiejimo su kvietėju bei pakartojimo atvejų tikrinimą, naudojant
tik elicitation skirtą bandymų įtaisą.

Šiame puslapyje ši nuoroda palikta kaip pakaitinė pastaba, skirta esamoms žymėms. Čia nebeliko jokių Sampling
užduočių ar vykdomų Sampling pavyzdžių.

## Kas toliau

Tęskite mokydamiesi apie [MCP Apps](../15-mcp-apps/README.md) arba grįžkite į
[mokymosi kelią](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->