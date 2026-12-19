# Případová studie: Zpřístupnění rozhraní REST API v API Management jako serveru MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Čas:** 20–40 minut, bez započítání nastavení účtu a
zřizování cloudových prostředků. Nejprve si projděte [dokumentační případovou studii](./docs-mcp/README.md)
a nejprve si projděte [zabezpečení](../02-Security/README.md) . Bezplatné cvičení
níže vyžaduje pouze ukázkový scénář; volitelný postup na portálu
vyžaduje předplatné Azure, instanci API Management, importované rozhraní REST
API, VS Code a přístup ke Copilotu. Prostředky Azure mohou být zpoplatněny.

Koncový bod API je adresa operace. Brána stojí před
rozhraním API a na požadavky uplatňuje nakonfigurovaná pravidla. Webový token JSON (JWT) může nést
nároky používané k autorizaci; limit rychlosti omezuje počet požadavků v časovém intervalu.

## Cíle výuky

- Vysvětlit, jak se operace API prostřednictvím brány změní na nástroj MCP.
- Vybrat operaci pouze pro čtení a určit její požadavky na přístup a limit rychlosti.

Azure API Management umisťuje před rozhraní API bránu. Podle vaší
konfigurace může ověřovat přihlašovací údaje, omezovat rychlost požadavků a směrovat
požadavky na koncové body back-endu. Nabízí také
[možnosti brány AI](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Proč MCP + Azure API Management?

Nástroj MCP může využívat existující operaci API. API Management zpřístupňuje vybrané
operace prostřednictvím serveru MCP a současně uplatňuje nakonfigurované zásady brány.

## Přehled

Tento případ ukazuje, jak zpřístupnit vybrané operace API jako nástroje MCP.

Volitelný postup na portálu vychází z pokynů pro
[API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Podporu cílové revize je třeba v rámci vašeho nasazení samostatně otestovat.
Chcete-li ověřit podporu MCP 2026-07-28 pro koncový bod Streamable HTTP,
použijte přísného moderního klienta SDK
k odesílání `server/discover`, kontrole `supportedVersions`a testování
`tools/list` a klienta pouze pro čtení `tools/call`.
[Dokumentační klient](./docs-mcp/solution/python/README.md) ukazuje, že
hranice zjišťování; nasazení APIM potřebuje také vlastní nastavení ověřování.

## Klíčové funkce

- Určete, které operace budou zpřístupněny jako nástroje.
- Nakonfigurujte pro tyto operace zásady, například limit rychlosti.

## Procvičení bez nasazení

Představte si rozhraní API s operací `GET /orders/{id}` a operací `DELETE /orders/{id}`. Jako první nástroj vyberte
operaci pouze pro čtení `GET` . Zapište si požadované ID objednávky,
požadované oprávnění volajícího a očekávané chování, když objednávka
chybí. Limit rychlosti chrání kapacitu, ale nenahrazuje autorizaci přístupu; operaci odstranění
nezpřístupňujte bez výslovné obchodní potřeby a schválení.

## Volitelné: Import rozhraní API

Pokud vaše instance API Management žádné rozhraní API neobsahuje, postupujte podle pokynů
[pro import a publikování rozhraní API back-endu](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Volitelné: Zpřístupnění rozhraní API jako serveru MCP

Při zpřístupňování koncových bodů rozhraní API postupujte takto:

1. Přejděte na následující adresu na portálu Azure <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Přejděte do instance API Management.

1. V nabídce vlevo vyberte možnost APIs > MCP Servers > + Create new MCP Server.

1. V části API vyberte rozhraní REST API, které chcete zpřístupnit jako server MCP.

1. Vyberte jednu nebo více operací API, které chcete zpřístupnit jako nástroje. Můžete vybrat všechny operace nebo jen některé konkrétní.

    ![Vyberte metody, které chcete zpřístupnit](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Vyberte možnost **Create**.

1. Přejděte na položku nabídky **APIs** a **MCP Servers**, měli byste vidět následující:

    ![Zobrazte server MCP v hlavním podokně](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Server MCP je vytvořen a operace API jsou zpřístupněny jako nástroje. Server MCP je uveden v podokně MCP Servers. Ve sloupci URL se zobrazuje koncový bod serveru MCP, který můžete volat při testování nebo z klientské aplikace.

## Volitelné: Konfigurace zásad

Zásady jsou pravidla ve formátu XML, která se uplatňují na požadavky. Následující příklad omezuje počet volání
podle IP adresy klienta. Limit rychlosti nenahrazuje ověřování ani autorizaci.

Zde je postup nastavení zásady pro omezení rychlosti serveru MCP:

1. Na portálu v části APIs vyberte **MCP Servers**.

1. Vyberte vytvořený server MCP.

1. V nabídce vlevo v části MCP vyberte **Policies**.

1. V editoru zásad přidejte nebo upravte zásady, které chcete uplatnit na nástroje serveru MCP. Zásady se definují ve formátu XML. Můžete například přidat zásadu omezující počet volání nástrojů serveru MCP (v tomto příkladu na 5 volání za 30 sekund pro každou IP adresu klienta). Zde je XML, které nastaví omezení rychlosti:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Zde je obrázek editoru zásad:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Vyzkoušejte si to

Ověřme, že náš server MCP funguje podle očekávání.

> [!NOTE]
> Azure API Management aktuálně zpřístupňuje tento server prostřednictvím koncového bodu
> HTTP `/mcp` . Starší přenos HTTP+SSE `/sse` je zastaralý a
> měl by se používat pouze se staršími klienty.

Hostitelskou aplikací je VS Code s GitHub Copilotem; pro každý nakonfigurovaný server vytvoří klienta MCP. Pro nativní nastavení použijte
příkaz **MCP: Add Server** a server uložte do umístění
Copilot Global **nebo, pokud je tato možnost k dispozici, do kořene pracovního prostoru** . Tato nativní umístění používají schéma `.mcp.json`.
: `mcpServers` Schéma:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Nepoužívejte `.vscode/mcp.json` pro nové nastavení Copilotu. Tento soubor spravovaný editorem
používá `servers` schéma pro zastaralý místní nástroj. Viz
[příručka konfigurace MCP ve VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
s aktuálními umístěními a podrobnostmi o kompatibilitě.

Pokud váš produkt APIM vyžaduje klíč předplatného, nakonfigurujte
**Ocp-Apim-Subscription-Key**. . Tento mechanismus přístupu specifický pro APIM není
přístupový token OAuth typu bearer. Zadejte klíč bez `Bearer` předpony a neukládejte
jej do sdíleného konfiguračního souboru. Nativní konfigurace může odkazovat na
proměnnou prostředí:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Nastavte `APIM_KEY` v prostředí dostupném hostiteli Copilotu. Pro nasazení MCP chráněné pomocí
OAuth postupujte podle
[pokynů APIM k zabezpečení MCP](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
a [aktuální specifikace autorizace MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
; klíč předplatného nenahrazuje autorizaci uživatele.

Odkazy na snímky obrazovky APIM zobrazují starší nastavení spravované editorem a nemusí odpovídat
aktuálnímu uživatelskému rozhraní Copilotu. Kroky v uživatelském rozhraní VS Code ani vzdálený koncový bod nebyly
v této lekci otestovány.

### Použijte režim Agent

Po přidání serveru prostřednictvím nativního umístění Copilotu otevřete režim Agent
a ověřte, zda jsou jeho nástroje uvedené. Aktuální uživatelské rozhraní se může lišit od
odkazovaných snímků obrazovky, které zachycují starší postup nastavení.

Měla by se zobrazit ikona Nástroje, například tato, se seznamem zpřístupněných nástrojů vašeho serveru:

![Nástroje ze serveru](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Klikněte na ikonu nástrojů a měl by se zobrazit jejich seznam, například takto:

    ![Nástroje](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Zadejte do chatu pokyn k vyvolání nástroje. Pokud jste například vybrali nástroj pro získání informací o objednávce, můžete se agenta zeptat na objednávku. Zde je příklad pokynu:

    ```text
    get information from order 2
    ```

    Nyní se zobrazí ikona nástrojů s výzvou k potvrzení volání nástroje. Výběrem možnosti pokračujte ve volání nástroje; měl by se zobrazit výstup, například tento:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Kontrola a řešení potíží

U nástroje pro čtení objednávek očekávejte odpověď pro objednávku, kterou je volající
oprávněn číst, nebo výslovnou chybu, pokud neexistuje. Přesná odpověď
závisí na back-endu; není zaručeno, že ukázkové ID objednávky existuje.
Pokud server není ve VS Code uvedený, ověřte URL a konfiguraci podle
[příručky konfigurace MCP ve VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
. Pokud je požadavek zamítnut, zkontrolujte předplatné APIM a zásady autorizace;
nikdy nevkládejte klíče do souborů spravovaných systémem správy verzí. Pokud se zjišťování nezdaří, ověřte
podporovanou verzi protokolu nasazené brány namísto předpokladu, že je koncový bod HTTP
aktuální.

## Shrnutí

Brána zpřístupňuje vybrané operace API jako nástroje a uplatňuje nakonfigurované
zásady. Výběr, autorizace a omezení rychlosti jsou samostatná rozhodnutí.
Po skončení cvičení odstraňte vytvořené prostředky, pokud už nejsou potřeba, v souladu se
zásadami vaší organizace pro čištění a uchovávání prostředků.


## Reference

Další informace najdete zde:

- [Kurz o Azure API Management a MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Ukázka v Pythonu: Zabezpečení vzdálených serverů MCP pomocí Azure API Management (experimentální)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Praktická ukázka autorizace klienta MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Použití rozšíření Azure API Management pro VS Code k importu a správě rozhraní API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Registrace a zjišťování vzdálených serverů MCP v Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Brána AI](https://github.com/Azure-Samples/AI-Gateway) Skvělé úložiště s ukázkami mnoha funkcí AI v Azure API Management
- [Workshopy k bráně AI](https://azure-samples.github.io/AI-Gateway/)  Obsahuje workshopy využívající portál Azure, což je skvělý způsob, jak začít vyhodnocovat možnosti AI.

## Co dál

- Předchozí volitelný případ: [Azure DevOps a YouTube](./UpdateADOItemsFromYT.md)
- Následující volitelný případ: [Publikování na sociálních sítích](./publora-social-publishing.md)
- Zpět na: [Přehled případových studií](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->