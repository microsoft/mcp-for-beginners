# Předplatná a události změn

Tato lekce vychází z [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte se dostávat oznámení o změnách místo jejich průběžného dotazování. Klient otevře
`subscriptions/listen` stream, sdělí, které změny ho zajímají, a znovu načte
data pouze tehdy, když server oznámí změnu. Naučíte se také, co dělat, když
stream skončí, protože zmeškané události se nikdy nepřehrávají.

Představte si předplatné jako oznámení o doručení. Nemusíte pořád kontrolovat
přede dveřmi. Počkáte na zprávu a pak si dojdete pro balík. Pokud byl váš
telefon vypnutý, po jeho zapnutí se jednou podíváte ke dveřím.

## Cíle výuky

- Otevřít `subscriptions/listen` stream s filtrem oznámení.
- Zkontrolovat potvrzený filtr a ID předplatného.
- Znovu načíst prostředek, když dorazí `ResourceUpdated` událost, a pochopit, proč
  SDK nejprve odstraní kopii z mezipaměti.
- Rozlišit řádné ukončení od přerušeného streamu.
- Znovu naslouchat a načíst data po skončení jakéhokoli streamu.
- Rozlišit naslouchací stream od samostatného volání, které hlásí průběh,
  pomocí zaznamenaného přenosu.
- Zopakovat zápis, jehož odpověď se ztratila, aniž by se provedl dvakrát, pomocí
  klíče operace na úrovni aplikace.

## Předpoklady

Dokončete [lekci o klientovi](../02-client/README.md) a
[bezstavové požadavky](../17-stateless-core/README.md). V
[laboratoři mezipaměti](../../04-PracticalImplementation/caching/README.md) jsou vysvětleny
`ttlMs` a `cache_mode`, které tato lekce používá.

| Jazyk | Prostředí | Připnutá verze SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Řešení v Pythonu](solution/python/README.md) |

Nejsou potřeba žádné cloudové prostředky ani přihlašovací údaje k modelu. Laboratoř používá pouze přenos
stdio. Verze v TypeScriptu a C# zde nejsou implementované; jejich
absence není důkazem omezení SDK.

## Jak funguje předplatné

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

Klient vybere požadované události pomocí těchto polí filtru. Všechna jsou
nepovinná; pokud některé vynecháte, danou událost neobdržíte.

| Pole filtru | Událost, kterou klient obdrží |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` pro uvedené URI |

Specifikace [předplatných](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
stanoví tato pravidla:

- Server **nesmí** odeslat typ oznámení, který si klient nevyžádal.
- Server **musí** nejprve odeslat `notifications/subscriptions/acknowledged` .
  Jeho filtr je podmnožina toho, co server souhlasil podporovat. Klient **by měl**
  porovnat filtr s tím, co požadoval.
- Každá zpráva ve streamu obsahuje
  `io.modelcontextprotocol/subscriptionId` v `_meta`. Jeho hodnota je
  ID požadavku JSON-RPC. V přenosu stdio musí klienti `subscriptions/listen` požadavku. V přenosu stdio klienti
  **musí** pomocí něj přiřazovat oznámení k jejich předplatnému.
- Klient **může** mít současně několik předplatných.
- Server, který sám ukončí předplatné, **by měl** odpovědět na původní
  `subscriptions/listen` požadavek `complete` výsledkem. Jde o řádné
  ukončení.
- Po opětovném připojení přes stdio musí klient **znovu** odeslat
  `subscriptions/listen` . Server neuchovává stav předplatného.

## Spuštění laboratoře

Postupujte podle souboru [README k řešení v Pythonu](solution/python/README.md). Klient
spustí server jako podproces a potom:

1. Načte prázdnou tabuli.
2. Začne naslouchat aktualizacím `board://tasks`.
3. Přidá úkol, počká na událost a znovu načte tabuli.
4. Zavolá `import_tasks` se zpětným voláním průběhu, zatímco naslouchací stream zůstane
   otevřený. Průběh dorazí spolu s voláním; na naslouchací stream dorazí jedna událost změny.
   naslouchacím streamu.
5. Zavolá `drain_subscriptions`, čímž server řádně ukončí všechny
   otevřené streamy, jak by mohl učinit při nasazení.
6. Přidá další úkol, když nikdo nenaslouchá.
7. Znovu začne naslouchat a pak dvakrát načte tabuli: jednou z mezipaměti a jednou
   pomocí `cache_mode="refresh"`.

Očekávaný výstup se zhuštěnými mezerami. Hodnota `revision` tabule je počet jejích úkolů
:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Výstup | Co ukazuje |
| --- | --- |
| `honored` | Server souhlasil s celým filtrem. Porovnejte ho se svým požadavkem. |
| `board_after_event` | Hodnota `ttlMs` tabule je 60 sekund, přesto načtení vrátilo aktuální data. SDK odstranilo tabuli z mezipaměti dříve, než vám předalo událost. |
| `import_progress` | `[done, total]` páry z `notifications/progress`. Patří k `import_tasks` volání, nikoli k předplatnému. |
| `import_event` | Dávka vytvořila jednu událost změny na naslouchacím streamu. |
| `first_stream_end` | Smyčka skončila bez chyby, takže server stream záměrně ukončil. |
| `cached_board_revision` | Čtvrtý úkol byl přidán, když nikdo nenaslouchal. Žádná událost nedorazila, takže mezipaměť stále obsahuje revizi 3. |
| `refetched_board` | Opětovné načtení po zahájení dalšího naslouchání vrátí zmeškanou změnu. |

## Rozlišení naslouchacího streamu od streamu volání

Předplatné a volání hlásící průběh jsou samostatné požadavky a každý
má vlastní zprávy. Nezaměňujte je:

| Chcete vědět | Požádejte pomocí | Zprávy obsahují |
| --- | --- | --- |
| „Dejte mi vědět, až se tabule změní“ | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, shodné s ID naslouchacího požadavku |
| „Řekněte mi, jak tento požadavek pokračuje“ | Libovolný požadavek s `_meta.progressToken` | `params.progressToken`, shodným s tokenem odeslaným daným požadavkem |

Zaznamenejte skutečný provoz a přesvědčte se. `--record` spustí server za
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), proxy stdio, která
zapisuje jeden objekt JSON na zprávu:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Tento úryvek ze zaznamenaného běhu ukazuje prokládání obou streamů v jednom
spojení stdio, zhuštěné na jeden řádek na zprávu:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Kontrola označí přenos za chybný, pokud požadavek jiný než `server/discover` neobsahuje
verzi protokolu `2026-07-28`, pokud potvrzení neobsahuje ID předplatného, pokud
aktualizace není přiřazena k naslouchacímu požadavku, pokud volání hlásící průběh znovu použije ID naslouchání, pokud průběh obsahuje ID předplatného nebo pokud
volání nikdy nevrátí výsledek. Poslední řádek úplného přenosu často obsahuje chybu
otevřeného
požadavku `listen-2` : klient uzavřel `-32000 Connection closed`spojení, aniž nejprve ukončil naslouchání.
Záznamový nástroj funguje s libovolným jazykem. Vložte jej před příkaz serveru,

který spouští váš klient:
Zopakování ztraceného zápisu bez duplikace

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Přenosy z 2026-07-28 neumožňují obnovit ztracenou odpověď. Pokud odpověď

nedorazí, klient může požadavek pouze odeslat znovu a opakování je
nový **požadavek s novým ID JSON-RPC
.**. Protokol nedokáže klientovi sdělit, zda
se první pokus už provedl. U čtení to nevadí. U zápisu se však může
změna provést dvakrát.

`add_task` přijímá nepovinný `operation_key` o délce 8 až 128 znaků.
Klient vytvoří jeden klíč pro každou zamýšlenou změnu a při
každém opakování této změny odešle stejný klíč. Server zaznamená výsledek každého klíče. Opakovaný požadavek vrátí
výsledek `Already applied: <original message>` a znovu nezapíše ani
nepublikuje.

Testy simulují ztracenou odpověď: záznamový přenosový prostředník zahodí první
`add_task` odpověď, takže klient po jedné sekundě vyprší časový limit s
`MCPError(-32001, "Request 'tools/call' timed out")`, a SDK odešle
`notifications/cancelled`. Zápis už proběhl. Klient pak požadavek zopakuje:

| Opakování | Následný stav tabule | Aktualizace na přenosu | Odpověď na opakovaný požadavek |
| --- | --- | --- | --- |
| S `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Bez klíče | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> SDK pro Python slučuje totožné dosud nepřečtené události, takže
> naslouchací stream předal jednu událost v **obou** bězích, přestože server bez klíče odeslal dvě události
> . Považujte událost za podnět k opětovnému načtení, nikoli za protokol změn.
> Počítejte změny podle dat nebo podle přenosu, nikdy podle předaných událostí.

Jde o technické postupy, nikoli o pravidla protokolu:

- Opakujte požadavky po vypršení časového limitu a přerušených spojeních se stejným klíčem. Potichu neopakujte selhání ověřování ani autorizace. Výsledek nástroje s
  znamená, že volání proběhlo; neopakujte ho bez rozmyslu.
  `isError: true` Zrušení je požadavek, nikoli záruka. Server může zápis dokončit
- dříve, než zrušení obdrží.
  Tato tabule má jednoho uživatele, takže její klíče platí pro celou tabuli. Skutečná služba omezuje platnost klíčů na volajícího a nástroj, po uplynutí doby uchovávání je vyprší `notifications/cancelled`.
- a ukládá každý klíč ve stejné transakci jako zápis.
  Zpracování všech způsobů ukončení streamu
  Události se nikdy nepřehrávají, takže po každém ukončení následuje stejná obnova: znovu naslouchat

## a pak znovu načíst vše, na čem závisíte, bez použití kopie z mezipaměti. Liší se pouze způsob, jak zjistíte, že stream skončil.

Způsob ukončení
Chování SDK pro Python
Co udělat

| Řádné ukončení: server odešle | výsledek | Smyčka |
| --- | --- | --- |
| normálně skončí `complete` Až budete připraveni, znovu začněte naslouchat a potom znovu načtěte data | Přerušený stream: spojení selže bez výsledku `async for` Smyčka vyvolá výjimku | V případě potřeby se znovu připojte, začněte naslouchat a pak znovu načtěte data |
| Kód opustí blok | SDK zruší požadavek `SubscriptionLost` | Nic, pokud už události nepotřebujete |
| Více než 1 024 nepřečtených událostí `async with` SDK ukončí stream jako ztracený a vyvolá výjimku | Čtěte události průběžně; znovu začněte naslouchat a načtěte data `subscriptions/listen` Nevolejte opakovaně | u odpojeného klienta. Test |
| přerušeného spojení | předvádí `SubscriptionLost` | postup obnovy: |

Zjistěte `listen()` kdy se výstup přenosu serveru uzavře bez závěrečného
[výsledku.](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) Opusťte kontexty starého předplatného a klienta, aby se jejich úlohy uklidily.
Otevřete

1. nový přenos a klienta `SubscriptionLost` Sdílená mezipaměť odpovědí může stále obsahovat
   zdánlivě aktuální, ale zastaralou tabuli; opětovné připojení ji neaktualizuje. `subscriptions/listen` Znovu odešlete
2. a ověřte nové potvrzení a filtr.
3. Načtěte tabuli pomocí **a slaďte tak zmeškané změny.**. Následné události zpracovávejte běžným způsobem. SDK před předáním každé události odstraní odpovídající položku, takže tato načtení nepotřebují
   test ponechá tabuli v paměti a zároveň vymění spojení. Uzavře přenos SDK typu memory-stream, aby vyvolal EOF, místo aby do prvního streamu vložil
4. nebo zavolal nástroj pro řádné vyprázdnění. `subscriptions/listen` Poté provede změnu během odpojení, prokáže, že se žádná zmeškaná událost nepřehraje, a po obnovení obdrží novou aktualizaci. Jde o deterministický test ztráty přenosu, nikoli o test selhání TCP nebo restartu podprocesu.
5. Produkční smyčka obnovy by měla hlásit odpojení, používat omezené prodlevy se zpožděním a náhodným rozptylem a respektovat zrušení. Potichu neopakujte selhání ověřování `cache_mode="refresh"` ani autorizace. Před opětovným použitím
6. sdílené mezipaměti znovu ověřte kontext autorizace;
   rozdělení mezipaměti `refresh`.

platí i po opětovném připojení.
Znovu načtěte data
`SubscriptionLost` po
potvrzení nového streamu, nikoli před ním. Jinak by změna provedená mezi opětovným načtením a potvrzením zůstala nepovšimnuta.
Vysvětlení serveru
používá nízkoúrovňové

rozhraní, aby si mohl
uchovat odkaz na obslužnou rutinu naslouchání:
přenáší události v rámci jednoho procesu.
Po změně tabule [na něm publikuje události.](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
zpracovává

> [!TIP]
> . Odesílá *potvrzení, filtruje události pro každý stream a označuje každý rámec* ID předplatného.
> volá svou metodu

## , která

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) zahájí řádné ukončení všech streamů, aniž by čekala na jejich dokončení. `Server` Používá nízkoúrovňové rozhraní
aby si mohl uchovat odkaz na obslužnou rutinu naslouchání:

- `InMemorySubscriptionBus` přenáší události v rámci jednoho procesu. `add_task`
  Po změně tabule na něm `ResourceUpdated(uri="board://tasks")` publikuje události.
  zpracovává
- `ListenHandler(bus)` . Odesílá `subscriptions/listen`potvrzení, filtruje události pro každý stream a označuje každý rámec
  ID předplatného.
  volá svou metodu `drain_subscriptions` , která `close()` zahájí řádné ukončení všech streamů, aniž by čekala na jejich dokončení.
  .
- Výsledek tabule obsahuje `ttlMs: 60000`Doručené aktualizační události vytěsní klientovu
  kopii před vypršením, ale zmeškané události to nedokážou. Po opětovném naslouchání proveďte obnovení.

`MCPServer` vytvoří za vás sběrnici a obslužnou rutinu. Publikujte z nástroje pomocí
`await ctx.notify_resource_updated(uri)` nebo
`await ctx.notify_tools_changed()`. Předejte `subscriptions=False` a vypněte tak
`subscriptions/listen` .

Tabule a sběrnice jsou v paměti: restartováním ukázkového podprocesu přijdete o jeho
úlohy. Pokud potřebujete obnovit stav po
restartu serveru, samotné opětovné připojení nezajistí trvalé uchování dat.

Sběrnice v paměti doručuje události pouze klientům připojeným ke stejnému procesu. Pokud
spustíte několik replik za nástrojem pro vyrovnávání zátěže, předejte `MCPServer` nebo
`ListenHandler` sběrnici `SubscriptionBus` založenou na sdílené službě publikování a odběru
aby každá replika viděla každou událost.

## Ověření chování

V adresáři [`solution/python`](solution/python/README.md), spusťte 14 testů v
`test_subscriptions.py`. Používají skutečné klienty SDK a ověřují, že:

- Potvrzení obsahuje ID odběru a požadovaný filtr.
- Aktualizační událost vyřadí tabuli z mezipaměti, takže další čtení se obrátí na server.
- Bez odběru zůstane tabule v mezipaměti zastaralá, dokud nevyprší její TTL
  nebo ji neobnovíte.
- Událost dorazí pouze do proudů, jejichž filtr jí odpovídá.
- Řádné uzavření ukončí smyčku bez chyby; druhé naslouchání získá nové
  ID a opětovné načtení vrátí zmeškanou změnu.
- Konec přenosu vyvolá `SubscriptionLost`. Nový klient a přenos
  začnou znovu naslouchat s novým ID, obnoví stále uloženou tabuli, nedostanou žádné přehrání zmeškaných událostí
  a následné aktualizace přijímají běžným způsobem.
- Průběh z `import_tasks` nese token průběhu volání a neobsahuje
  ID odběru, zatímco jeho událost změny dorazí do proudu naslouchání.
- Opakovaný pokus po ztracené odpovědi použije nové ID JSON-RPC. S klíčem operace
  obsahuje tabule jeden úkol a přenos jednu aktualizaci. Bez klíče tabule
  obsahuje dva úkoly a přenos dvě aktualizace.
- Kontrola trasování odmítne nekorelovanou aktualizační událost, průběh nesoucí
  ID odběru a požadavek, který deklaruje `2025-11-25`.
- `add_task` odmítne prázdný název a klíč operace kratší než osm
  znaků; `import_tasks` odmítne prázdnou dávku.
- Zdokumentovaný klient vypíše výstup uvedený výše a jeho zaznamenaná
  trasovací stopa stdio projde kontrolou.

## Co toto nahrazuje

`subscriptions/listen` nahrazuje `resources/subscribe`,
`resources/unsubscribe`a samostatný proud událostí HTTP GET. Přes HTTP
získá každý požadavek na naslouchání vlastní proud odpovědí a klient jej zruší
uzavřením. U připojení, které vyjednalo starší verzi protokolu, Python SDK
vyvolá `ListenNotSupportedError` a odkáže vás na starší
`subscribe_resource()` API. Viz
[záznam změn z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
a [co se změnilo 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Původ zdrojů

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`a
  `src/mcp/server/mcpserver/context.py`.
- Testovací přípravek pro ztrátu přenosu používá
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Specifikace odběrů](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Zpět na [studijní cestu modulu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->