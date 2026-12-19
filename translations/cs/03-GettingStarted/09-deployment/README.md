# Nasazení serverů MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Odhadovaná doba:** 60–120 minut, bez nastavení
a zřizování. **Předpoklad:** [Testování](../08-testing/README.md) a
bezpečnostní fáze popsaná v [učební cestě](../README.md#your-learning-path).

**Cesta:** [Předchozí: Testování](../08-testing/README.md) |
[Další: Praktická implementace](../../04-PracticalImplementation/README.md).

Zabalte aktuální server MCP ještě před výběrem hostingové platformy. Balíčková
aktualizace sama o sobě nestačí: nasazení klienti musí používat moderní mechanismy discovery a
při každém volání odesílat metadata požadavků a směrovací hlavičky HTTP.

## Cíle učení

- Vyberte mezi místním podprocesem a síťovou službou.
- Zabalte aktuální server uložený v repozitáři do kontejneru.
- Určete, jaká autorizační a síťová opatření jsou nutná před nasazením do cloudu.

## Lokální podprocesy

Hostitel stdio spouští server sám. Sestavte
[server s TypeScriptem jako primárním jazykem](../01-first-server/solution/typescript/README.md)
s Node.js 26.14.0 LTS:
Tyto příkazy spusťte z `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Nakonfigurujte hostitele tak, aby spustil `node` s absolutní cestou k `build/index.js`.
Použijte hostitele, který podporuje `2026-07-28`; vlastní klienti musí zafixovat tuto revizi.
Nevypisujte diagnostiku při spouštění na stdout.

## Místní kontejnery HTTP

Použijte již zařazenou [kalkulačku v jazyce Java](../samples/java/calculator/README.md),
která implementuje moderní MCP, nikoli nesouvisející starší server počasí.
Její Dockerfile sestavuje projekt pomocí Javy 25 a Mavenu 3.9.16.

Z `03-GettingStarted/samples/java/calculator`, spusťte:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Přepsání adresy umožňuje službě přijímat provoz **uvnitř kontejneru**.
Port hostitele zůstává dostupný pouze přes loopback. Neměňte vazbu portu hostitele na
`0.0.0.0` ani jej nezpřístupňujte na internetu: tato místní kalkulačka není
autentizovanou vzdálenou službou.

Připojit Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Moderní Streamable HTTP používá samostatné požadavky POST, nikoli `/sse`,
`initialize`, ID relace ani samostatný oznamovací proud GET. SDK
nastavuje `MCP-Protocol-Version`, `Mcp-Method`a u pojmenovaných operací
`Mcp-Name`, v souladu s tělem JSON-RPC.

## Nasazení do cloudu

Služby kontejnerů, Kubernetes a vhodné bezserverové platformy mohou hostovat
stejný protokol. Před zpřístupněním tohoto lokálního příkladu implementujte a ověřte:

1. HTTPS a autorizace v souladu s
   [aktuálními požadavky na autorizaci](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Přesné zásady pro důvěryhodné hodnoty Host a Origin pro nasazený koncový bod.
1. Ukládání tajných údajů, ověřování audience tokenu a autorizace každé operace.
1. Limity požadavků, rušení, časové limity, sondy stavu a protokolování do stderr nebo telemetrie.
1. Sdílené trvalé úložiště explicitních aplikačních identifikátorů podle potřeby s
   vazbou na volajícího, expirací a autorizací pro každou operaci.

Nepoužívejte relace protokolu jako identitu ani k autorizaci. Nakonfigurujte
klienta pro nasazený `/mcp` koncový bod a ověřte zjišťování, každý vystavený
nástroj, odmítnutí směrovací hlavičky a chybu nepodporované verze `-32022`.

**Limity ověřování:** lokální testy protokolu Java se spouštějí bez cloudových prostředků.
Sestavování obrazů Dockeru, zajištění platformy, veřejný příchozí přístup a živé cloudové
autorizace je stále třeba ověřit ve vašem prostředí.
Součástí tohoto cvičení není žádné nasazení do cloudu ani vytváření zpoplatněných prostředků.

## Řešení problémů

Pokud se místní kontejner nepodaří spustit, zkontrolujte výstup Dockeru a zda je port
8080 již používán. Pokud se Inspector nemůže připojit, zkontrolujte, zda kontejner
běží a zda je port hostitele navázán na rozhraní loopback.

## Ověřte si své znalosti

1. Proč příklad kontejneru mapuje port hostitele na `127.0.0.1`?
2. Je relace protokolu MCP autentizačním mechanismem?

Vazba na loopback omezuje přístup z jiných hostitelů. Protokolové relace nejsou
autentizačním mechanismem; místo toho u každé operace uplatňujte autorizaci.

## Shrnutí

Spouštějte místní servery s omezeným vystavením a ověřte přenosová a autorizační
opatření před nasazením serveru pro vzdálený přístup.

## Další zdroje

- [Přehled Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Požadavky na přenos MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Osvědčené bezpečnostní postupy MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Co dál

Pokračujte k [praktické implementaci](../../04-PracticalImplementation/README.md).
Chcete-li se ponořit hlouběji, můžete prozkoumat [pokročilá témata serveru](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->