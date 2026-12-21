# .NET klient kalkulačky

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálním C# SDK 2.4.1.

Spusťte klienta, který spustí místní server kalkulačky .NET.

## Co se naučíte

Vyhledat server a zavolat jeho nástroj pro sčítání přes stdio.

## Předpoklady

Použijte [SDK .NET 10 verze 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (běhové prostředí 10.0.15).
Použijte úplnou kopii repozitáře a příkazy spouštějte z tohoto adresáře.
Projděte si [první lekci pro klienta](../../README.md).

Klient připíná `McpClientOptions.ProtocolVersion` na `2026-07-28`, čímž zabrání přechodu na starší handshake. SDK vyhledá server a ke každému požadavku odešle metadata verze a funkcí.

## -1- Sestavení serveru

Klient spouští zkompilovaný server ze sousedního
[server](../server/README.md) projektu, proto ho nejprve sestavte:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Instalace závislostí

```bash
dotnet restore
```

## -3- Spuštění ukázky

```bash
dotnet run
```

Klient vypíše `add` nástroj a nahlásí `Result: Sum 4`. Zprávy protokolu serveru
se mohou objevit také na stderr.

## Automatizovaný test

V úplné kopii repozitáře postupujte podle pokynů k [testování .NET](../../../tests/dotnet/README.md). Sada testů spustí tohoto klienta a ověří `Result: Sum 4` kromě protokolových odpovědí serveru.

## Řešení problémů

Pokud se klientovi nedaří spustit server, sestavte sousední `server` projekt, jak je
uvedeno výše, a zkontrolujte verzi SDK. Poté spusťte klienta z tohoto adresáře.

## Ověřte své znalosti

Proč je třeba nejprve sestavit server? Tento klient spouští zkompilované sestavení serveru.

## Shrnutí

Klient spustí server, vyhledá jeho nástroj a zavolá ho.

## Co dál

Pokračujte [lekcí klienta LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->