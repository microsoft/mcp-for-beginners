# Zadání aplikace Kámen, nůžky, papír

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je výchozí projekt pro stdio, nikoli sada souborů ke zkopírování do jiného projektu.

## Co se naučíte

Rozšiřte prezentaci výsledku nástroje v aplikaci MCP.

## Předpoklady

Projděte si [lekci MCP Apps](../../README.md) a použijte Node.js 26.14.0 LTS
s úplným klonem repozitáře.

## Sestavení a spuštění

Z tohoto adresáře:

```sh
cd my-app
npm ci
npm run build
```

V `my-app`, nakonfigurujte moderního hostitele podporujícího MCP Apps, aby spustil server
pomocí `node --import tsx main.ts`, nebo ho spusťte a zavolejte pomocí nástroje Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Výsledek udává výhru, prohru nebo remízu; server volí náhodně.
Hostitel nebo Inspector spustí server prostřednictvím standardního vstupu a výstupu
(stdio), takže nespouštějte další `npm start` pro toto připojení.

## Rozšířit aplikaci

Tento `play-rps` nástroj odkazuje na přibalený `ui://get-time/mcp-app.html` zdroj.
Rozšiřte prezentaci výsledků v `src/mcp-app.ts`, a pak znovu sestavte. Použijte
[úplný příklad HTTP](../../code/typescript/README.md) pro připojení k
zahrnutému hostiteli prohlížeče namísto konfigurace desktopového hostitele stdio.

## Řešení problémů

Pokud se prostředek uživatelského rozhraní nenačte, znovu jej sestavte z `my-app` a vygenerujte jeho HTML.
Pokud se Inspector nedaří nainstalovat z vašeho registru, podívejte se na
[alternativu sestavení ze zdrojového kódu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Ověřte si, čemu rozumíte

Obsahuje tento startovací projekt stdio hostitele prohlížeče? Ne. Pro testování v prohlížeči použijte odkazovaný HTTP
příklad a jeho hostitele.

## Shrnutí

Hostitel vykresluje prostředek aplikace propojený s `play-rps` nástrojem.

## Co dál

Porovnejte své změny s [úplným příkladem HTTP](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->