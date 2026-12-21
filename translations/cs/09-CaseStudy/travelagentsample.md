# Případová studie: Cestovní agenti Azure AI

## Přehled

[Cestovní agenti Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
je referenční aplikace s více agenty. Její orchestrátor interpretuje cestovní
požadavek a volá specializované nástroje prostřednictvím klientů MCP. MCP standardizuje tyto
interakce s nástroji; samo o sobě neorchestruje agenty ani neukládá konverzace.

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Čas:** 20–40 minut, bez započítání nastavení, stahování,
a zprovoznění cloudu. Dokončete [dokumentační případ](./docs-mcp/README.md)
jako první. Toto šetření vyžaduje prohlížeč a odkazovaný zdroj; spuštění
aplikace je volitelné.

Jeden *orchestrátor* je aplikační kód, který koordinuje jednotlivé kroky. Klient MCP
propojuje tuto aplikaci se serverem, který zpřístupňuje operace nazývané nástroje.

Tento popis vychází z upstreamového
[README v revizi c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
zkontrolovaného 3. prosince 2026. Kompatibilita externí aplikace s
MCP 2026-07-28 zde nebyla ověřena. Popis architektury není důkazem
podpory protokolu ani připravenosti k produkčnímu nasazení.

## Cíle učení

- Rozlišujte orchestrace aplikace od přístupu k nástrojům MCP.
- Sledujte uživatelský požadavek přes specializované služby až zpět do uživatelského rozhraní.
- Porovnejte frameworky pro orchestrace a přitom zachovejte jednotnou hranici nástrojů.
- Určete, kam patří nasazení, identita, inference modelu a observabilita.

## Architektura

![Uživatelské rozhraní cestovní aplikace, orchestrátory a nezávisle hostované servery nástrojů MCP](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Nadřazená aplikace dokumentuje tři samostatné možnosti orchestrace:
**LangChain.js**, **LlamaIndex.TS**, a **Microsoft Agent Framework**. Každý
orchestrátor koordinuje agenty a klienty MCP. Servery MCP jsou implementovány
nezávisle v jazycích Python, Node.js, Java a .NET.

Zdokumentované odpovědnosti agenta jsou:

| Komponenta | Odpovědnost |
|---|---|
| Porozumění dotazu zákazníka | Extrahovat cestovní preference z požadavku uživatele. |
| Doporučení destinace | Navrhnout destinace na základě těchto preferencí. |
| Plánování itineráře | Sestavit itinerář a cestovní plán. |
| Echo Ping | Poskytnout jednoduchý příklad serveru MCP pro kontrolu konektivity. |

Kontejnery podporují nasazení do Azure Container Apps. README upstream projektu
také popisuje instrumentaci OpenTelemetry a řídicí panel Aspire.
orchestrátor, poskytovatel modelu a servery MCP jsou samostatné oblasti: změna
koncového bodu modelu nemusí vyžadovat změnu vstupního schématu nástroje.

Nepředpokládejte, že každé nasazení zahrnuje Azure AI Search, že server MCP
spravuje konverzaci nebo že jsou zavedena opatření pro řízení identity pouze
protože aplikace běží v Azure. Prověřte vybranou variantu upstreamu
a konfiguraci nasazení z hlediska těchto vlastností.

## Postupujte podle požadavku na cestu

Zvažte požadavek: „Naplánujte třídenní návštěvu Paříže s muzei a veřejnou
dopravou.“

1. Uživatelské rozhraní odešle požadavek vybranému aplikačnímu orchestrátoru.
2. Komponenta pro porozumění dotazu určí cíl, délku pobytu a
   preference. Hostitel uchovává veškerý potřebný stav konverzace.
3. Orchestrátor pomocí klientů MCP zavolá příslušné nástroje pro cíle a
   itineráře. Každý server nezávisle ověřuje argumenty svých nástrojů.
4. Orchestrátor zkombinuje výsledky nástrojů s výstupem modelu a vrátí plán
   uživatelskému rozhraní.
5. Monitorování zaznamenává jednotlivá volání, aby bylo možné
   odlišit selhání od neúplného nebo nepodporovaného doporučení.

Jde o koncepční trasu zdokumentovaných komponent, nikoli o zachycený
běh. Doporučení ohledně cest nejsou potvrzenými rezervacemi. Každé rozšíření
které provádí rezervace nebo platby, vyžaduje výslovné schválení a autorizaci na straně serveru;
anotace nástrojů jsou vodítka, nikoli vynucování oprávnění.

## Praktický průzkum

Řiďte se upstreamovými
[pokyny k nastavení a architektuře](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
pro zvolenou revizi, místo abyste kopírovali starý deployovací skript.

1. V propojeném README najděte diagram architektury a vyberte jednoho
   orchestrátora. V diagramu identifikujte UI, orchestrátor a servery nástrojů.
2. Zaznamenejte cestu požadavku pro Paříž od uživatele ke službě itineráře
   a zpět. Porovnejte ji s [výše uvedenou koncepční trasou](#follow-a-travel-request).
3. Volitelné: prozkoumejte vybranou implementaci a sledujte schéma nástroje a
   jeho implementaci. Zaznamenejte jeho vstupy, výstupy, zdroje dat a chyby.
4. Pokud jej spouštíte ve vlastním prostředí, zkontrolujte skutečnou revizi protokolu.
   Pro MCP 2026-07-28 odešlete požadavek s `2026-07-28` verzí v
   `_meta` ((například `server/discover`, potom zkontrolujte `supportedVersions`),
   poté vypište a zavolejte nástroj pouze pro čtení. Úspěšné `initialize` navázání spojení prokazuje
   pouze interoperabilitu se starší verzí, nikoli podporu aktuálního protokolu.
5. Porovnejte stejnou hranici nástroje v jiné variantě orchestrátoru. Oddělte
   stav specifický pro framework od zpráv protokolu a obchodní logiky.

Lokální náhled upstreamu využívá Docker Model Runner a rozsáhlý model; není
součástí offline testovací sady Pythonu tohoto modulu. Nasazení Azure může vytvořit
zpoplatněné prostředky. Před spuštěním si prostudujte předpoklady, odhady nákladů, nastavení identity,
a pokyny k vyčištění.

Pokud se cesta ke zdroji změnila, použijte výše uvedený připnutý soubor README, místo abyste předpokládali
že nejnovější větev je totožná. Pokud se místní model nebo kontejner nepodaří spustit,
zkontrolujte předpoklady projektu upstream a protokoly; cvičení s diagramem
nevyžaduje nasazení.

## Ověřte si, jak látce rozumíte

Která komponenta koordinuje agenty? Dělá to orchestrátor; MCP přenáší
požadavky klienta na serverové nástroje. Doporučení není potvrzená rezervace.
U rezervačního nástroje vyžadujte výslovné schválení a vynucujte autorizaci na
serveru, nejen v promptu.

## Přenositelné vzory

Orchestrace by měla zůstat v aplikaci, zpřístupňujte úzce vymezená rozhraní nástrojů a
ověřujte data na hranici serveru. U každé žádosti používejte identitu a autorizaci
u chráněných nástrojů HTTP, místo abyste se spoléhali na předchozí připojení nebo identifikátor relace. Upřednostněte
aktuální autorizační postup MCP
[aktuální autorizační postup MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
pro chráněné vzdálené servery; přihlašovací údaje stdio načítejte z prostředí.

Jde o doporučení pro návrh vaší implementace, nikoli o tvrzení, že
je již implementují všechny varianty upstreamu.

## Reference

- [Zdroj Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Verzování MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Moderní lokální klient dokumentace MCP](./docs-mcp/solution/python/README.md)

## Co dál

- Předchozí: [Získávání dokumentace](./docs-mcp/README.md)
- Volitelný následující případ: [Aktualizace položek Azure DevOps z YouTube](./UpdateADOItemsFromYT.md)
- Zpět na: [Přehled případových studií](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->