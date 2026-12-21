# MCP įrankiai

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Paskutinis etapas: eikite toliau

**Ankstesnė pamoka:** [MCP duomenų bazės ir RAG laboratoriniai darbai](../11-MCPServerHandsOnLabs/README.md)

**Lygis:** Vidutinis. **Trukmė:** 20–40 minučių šiai apžvalgai ir
jos ištekliams peržiūrėti, neįskaitant diegimo, atsisiuntimų ir debesijos išteklių parengimo.

Pasirinktinai atlikite šį baigiamąjį etapą po duomenų bazės ir RAG laboratorinių darbų, kad prijungtumėte MCP
serverius prie pagrindinės programos:
programos, kuri pateikia serverio įrankius AI agentui. Šiems pratimams nereikia
Azure diegimo ar veikiančios duomenų bazės.

Iš pagrindinių sąvokų ir saugaus įrankių naudojimo modulių jau turėtumėte žinoti, kas yra klientai, serveriai ir įrankiai:
[pagrindinės sąvokos](../01-CoreConcepts/README.md) ir
[sauga](../02-Security/README.md). Jei kuri nors iš šių sąvokų jums nepažįstama,
pirmiausia peržiūrėkite tuos modulius.

## Pasirinkite kitą žingsnį

1. Atlikite [MCP serverių naudojimas „GitHub Copilot“ programoje](./01-copilot-app/README.md)
   ir prijunkite viešą dokumentacijos serverį bei vietinę skaičiuoklę, tada peržiūrėkite
   tikrą įrankio rezultatą. Peržiūra trunka 45–90 minučių, neskaičiuojant parengimo.
2. Palyginkite pagrindinės programos ir serverio veikimą su dabartine specifikacija. Vien
   sėkmingas įrankio iškvietimas neįrodo, kuri protokolo versija buvo naudojama.
3. Pasinaudokite toliau pateiktais ištekliais ir susipažinkite su jūsų darbui aktualiu serveriu. Prieš jį prijungdami, peržiūrėkite
   jo leidėjo informaciją, teises ir saugumo rekomendacijas.

## Pasitikrinkite, ką išmokote

Prieš tęsdami paaiškinkite, kuo skiriasi AI atsakymas ir įrankio
rezultatas. Atsakymas gali būti sugeneruotas neiškvietus serverio; įrankio rezultatas
rodo serverio iškvietimą ir jo grąžintus duomenis.

## Oficialūs MCP ištekliai

- 📘 [MCP dokumentacija](https://modelcontextprotocol.io/) –
  Išsamios mokomosios instrukcijos ir naudotojo vadovai
- 📜 [MCP specifikacija (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Protokolo architektūra ir techninė informacija
- 🧑‍💻 [MCP „GitHub“ organizacija](https://github.com/modelcontextprotocol) –
  Atvirojo kodo SDK, įrankiai ir kodo pavyzdžiai
- 🌐 [MCP bendruomenė](https://modelcontextprotocol.io/community/communication) –
  Dalyvaukite diskusijose ir prisidėkite prie bendruomenės veiklos
- 🔒 [MCP saugumo „Azure“ aplinkoje vadovas](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Geriausia saugumo užtikrinimo praktika ir rizikos mažinimo priemonės

## Bendruomenė ir pagalba

### Gaukite pagalbos

- **„Azure AI“ „Discord“ serveris**: [Prisijunkite ir gaukite ekspertų pagalbą](https://discord.com/invite/ByRwuEEgH4)
- **MCP bendruomenė**: [Prisijunkite prie platesnių diskusijų apie MCP](https://modelcontextprotocol.io/community/communication)

## Užbaikite kelionę

Peržiūrėję mokomąją instrukciją, pasirinkite užduotį, kurią norėtumėte patobulinti naudodami MCP, ir nustatykite, kokių
mažiausiai įrankių ir duomenų jai reikia. Prieš prijungdami serverį, peržiūrėkite jų teises.
Grįžkite į [mokymo programos pradžios puslapį](../README.md) ir pakartokite temą arba
pasidalykite tuo, ką sužinojote, su anksčiau nurodyta bendruomene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->