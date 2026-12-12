# Prípadová štúdia: Sprístupnenie rozhrania REST API v API Management ako servera MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 20 – 40 minút, bez započítania nastavenia konta a
zriaďovania cloudových zdrojov. Dokončite [dokumentačný prípad](./docs-mcp/README.md)
a najprv si prečítajte [informácie o zabezpečení](../02-Security/README.md) . Nižšie uvedené bezplatné cvičenie
vyžaduje iba ukážkový scenár; voliteľný postup na portáli
vyžaduje predplatné Azure, inštanciu API Management, importované rozhranie REST
API, VS Code a prístup k službe Copilot. Za zdroje Azure sa môžu účtovať poplatky.

Koncový bod API je adresa operácie. Brána sa nachádza pred rozhraním
API a uplatňuje nakonfigurované pravidlá na požiadavky. Webový token JSON (JWT) môže obsahovať
nároky používané na autorizáciu; limit požiadaviek obmedzuje ich počet v rámci časového intervalu.

## Ciele vzdelávania

- Vysvetliť, ako sa operácia API prostredníctvom brány zmení na nástroj MCP.
- Vybrať operáciu určenú iba na čítanie a určiť jej požiadavky na prístup a obmedzenie počtu požiadaviek.

Azure API Management umiestňuje pred rozhrania API bránu. V závislosti od
vašej konfigurácie môže kontrolovať poverenia, obmedzovať počet požiadaviek a smerovať
požiadavky na koncové body backendu. Ponúka aj možnosti
[brány AI](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Prečo MCP + Azure API Management?

Nástroj MCP môže používať existujúcu operáciu API. API Management sprístupňuje vybraté
operácie prostredníctvom servera MCP a zároveň uplatňuje nakonfigurované pravidlá brány.

## Prehľad

Tento prípad ukazuje, ako sprístupniť vybraté operácie API ako nástroje MCP.

Voliteľný postup na portáli sa riadi pokynmi pre
[API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Podporu cieľovej revízie vo vašom nasadení treba otestovať samostatne.
Ak chcete overiť podporu MCP 2026-07-28 pre koncový bod Streamable HTTP,
použite klienta s prísnym moderným SDK
na odosielanie `server/discover`, kontrolu `supportedVersions`a testovanie
`tools/list` a operácie iba na čítanie `tools/call`.
[Dokumentačný klient](./docs-mcp/solution/python/README.md) predstavuje hranicu zisťovania; nasadenie APIM si vyžaduje aj vlastné nastavenie overovania.
hranice zisťovania; nasadenie APIM si vyžaduje aj vlastné nastavenie overovania.

## Kľúčové funkcie

- Výber operácií, ktoré sa sprístupnia ako nástroje.
- Konfigurácia pravidiel, napríklad obmedzenia počtu požiadaviek, pre tieto operácie.

## Precvičenie bez nasadzovania

Predstavte si rozhranie API s `GET /orders/{id}` a `DELETE /orders/{id}`. Ako prvý nástroj vyberte
operáciu určenú iba na čítanie `GET` a zapíšte si požadované ID objednávky,
požadované povolenie volajúceho a to, čo sa má stať, keď objednávka
neexistuje. Obmedzenie počtu požiadaviek chráni kapacitu, ale neudeľuje prístup; operáciu odstránenia
nesprístupňujte bez výslovnej obchodnej potreby a schválenia.

## Voliteľné: Import rozhrania API

Ak vaša inštancia API Management neobsahuje rozhranie API, postupujte podľa pokynov
[Import a publikovanie rozhrania API backendu](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Voliteľné: Sprístupnenie rozhrania API ako servera MCP

Ak chcete sprístupniť koncové body API, postupujte takto:

1. Prejdite na Azure Portal a na túto adresu <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Prejdite do svojej inštancie API Management.

1. V ponuke vľavo vyberte položku APIs > MCP Servers > + Create new MCP Server.

1. V časti API vyberte rozhranie REST API, ktoré chcete sprístupniť ako server MCP.

1. Vyberte jednu alebo viac operácií API, ktoré chcete sprístupniť ako nástroje. Môžete vybrať všetky operácie alebo iba konkrétne operácie.

    ![Vyberte metódy, ktoré chcete sprístupniť](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Vyberte možnosť **Create**.

1. Prejdite na položku ponuky **APIs** a **MCP Servers**, mali by ste vidieť toto:

    ![Zobrazenie servera MCP na hlavnom paneli](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Server MCP je vytvorený a operácie API sú sprístupnené ako nástroje. Server MCP je uvedený na paneli MCP Servers. Stĺpec URL zobrazuje koncový bod servera MCP, ktorý môžete volať na testovanie alebo v klientskej aplikácii.

## Voliteľné: Konfigurácia pravidiel

Pravidlá sú pravidlá XML, ktoré sa uplatňujú na požiadavky. Nasledujúci príklad obmedzuje počet volaní
podľa IP adresy klienta. Obmedzenie počtu požiadaviek nenahrádza overovanie ani autorizáciu.

Tu je postup nastavenia pravidla na obmedzenie počtu požiadaviek na server MCP:

1. Na portáli v časti APIs vyberte položku **MCP Servers**.

1. Vyberte server MCP, ktorý ste vytvorili.

1. V ponuke vľavo v časti MCP vyberte položku **Policies**.

1. V editore pravidiel pridajte alebo upravte pravidlá, ktoré chcete uplatniť na nástroje servera MCP. Pravidlá sú definované vo formáte XML. Môžete napríklad pridať pravidlo na obmedzenie počtu volaní nástrojov servera MCP (v tomto príklade 5 volaní za 30 sekúnd na jednu IP adresu klienta). Tu je XML, ktoré obmedzí počet požiadaviek:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Tu je obrázok editora pravidiel:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Vyskúšajte si to

Overme, či náš server MCP funguje podľa očakávania.

> [!NOTE]
> Azure API Management v súčasnosti sprístupňuje tento server prostredníctvom koncového bodu Streamable
> HTTP `/mcp` . Starší prenos HTTP+SSE `/sse` je zastaraný a
> mal by sa používať iba so staršími klientmi.

Aplikácia VS Code so službou GitHub Copilot je hostiteľská aplikácia; pre každý nakonfigurovaný server vytvorí klienta MCP
. Na natívne nastavenie použite **MCP: Add Server** a uložte
server do **Copilot Global** alebo, ak je táto možnosť k dispozícii, do koreňového priečinka pracovného priestoru `.mcp.json`.
. Tieto natívne umiestnenia používajú schému `mcpServers` :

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

Nepoužívajte `.vscode/mcp.json` pri nastavovaní nového prostredia Copilot. Tento súbor spravovaný editorom
používa `servers` schému zastaraného lokálneho nástroja. Pozrite si
[príručku ku konfigurácii MCP v VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
s aktuálnymi umiestneniami a informáciami o kompatibilite.

Ak váš produkt APIM vyžaduje kľúč predplatného, nakonfigurujte
**Ocp-Apim-Subscription-Key**. Tento mechanizmus prístupu špecifický pre APIM nie je
token nositeľa OAuth. Zadajte kľúč bez `Bearer` predpony a neukladajte ho do
zdieľaného konfiguračného súboru. Natívna konfigurácia môže odkazovať na
premennú prostredia:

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

Nastavte `APIM_KEY` v prostredí dostupnom hostiteľskej aplikácii Copilot. V prípade nasadenia MCP chráneného protokolom
OAuth postupujte podľa
[pokynov APIM na zabezpečenie MCP](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
a [aktuálnej špecifikácie autorizácie MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
; kľúč predplatného nenahrádza autorizáciu používateľa.

Prepojené snímky obrazovky APIM zobrazujú staršie nastavenie spravované editorom a nemusia
zodpovedať aktuálnemu používateľskému rozhraniu Copilot. Kroky v používateľskom rozhraní VS Code ani vzdialený koncový bod
neboli v tejto lekcii otestované.

### Použitie režimu Agent

Po pridaní servera prostredníctvom natívneho umiestnenia Copilot otvorte režim Agent
a skontrolujte, či sú uvedené jeho nástroje. Aktuálne používateľské rozhranie sa môže líšiť od
prepojených snímok obrazovky, ktoré zobrazujú starší postup nastavenia.

Mala by sa zobraziť ikona Nástroje, ako je znázornené nižšie, so zoznamom sprístupnených nástrojov zo servera:

![Nástroje zo servera](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Kliknite na ikonu nástrojov a mal by sa zobraziť ich zoznam, ako je znázornené nižšie:

    ![Nástroje](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Zadajte do chatu výzvu na vyvolanie nástroja. Ak ste napríklad vybrali nástroj na získavanie informácií o objednávke, môžete sa agenta opýtať na objednávku. Tu je príklad výzvy:

    ```text
    get information from order 2
    ```

    Teraz sa zobrazí ikona nástrojov s výzvou na potvrdenie volania nástroja. Výberom možnosti pokračovať spustíte nástroj; potom by sa mal zobraziť výstup, ako je znázornené nižšie:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Kontrola a riešenie problémov

Pri nástroji na čítanie objednávky očakávajte odpoveď týkajúcu sa objednávky, ktorú je volajúci
oprávnený čítať, alebo výslovnú chybu, ak neexistuje. Presná odpoveď
závisí od backendu; nie je zaručené, že ukážkové ID objednávky existuje.
Ak server nie je uvedený vo VS Code, skontrolujte URL a konfiguráciu podľa pokynov
[v príručke ku konfigurácii MCP v VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
. V prípade zamietnutej požiadavky skontrolujte predplatné APIM a pravidlá autorizácie;
nikdy nevkladajte kľúče do súborov sledovaných v systéme správy verzií. Ak zisťovanie zlyhá, overte
podporovanú verziu protokolu nasadenej brány namiesto predpokladu, že koncový bod
HTTP používa aktuálnu verziu.

## Súhrn

Brána sprístupňuje vybraté operácie API ako nástroje a uplatňuje nakonfigurované
pravidlá. Výber, autorizácia a obmedzenie počtu požiadaviek sú samostatné rozhodnutia.
Po skončení cvičenia odstráňte vytvorené zdroje, ak ich už nepotrebujete, v súlade
so zásadami vašej organizácie pre čistenie a uchovávanie.


## Referencie

Ďalšie informácie nájdete tu:

- [Kurz o Azure API Management a MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Ukážka v Pythone: Zabezpečenie vzdialených serverov MCP pomocou Azure API Management (experimentálna)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboratórium autorizácie klienta MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Import a správa rozhraní API pomocou rozšírenia Azure API Management pre VS Code](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Registrácia a zisťovanie vzdialených serverov MCP v Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Brána AI](https://github.com/Azure-Samples/AI-Gateway) Skvelé úložisko s množstvom ukážok možností Azure API Management pre AI
- [Workshopy o bráne AI](https://azure-samples.github.io/AI-Gateway/)  Obsahuje workshopy s použitím Azure Portal, čo je skvelý spôsob, ako začať skúmať možnosti AI.

## Čo ďalej

- Predchádzajúci voliteľný prípad: [Azure DevOps a YouTube](./UpdateADOItemsFromYT.md)
- Nasledujúci voliteľný prípad: [Publikovanie na sociálnych sieťach](./publora-social-publishing.md)
- Späť na: [Prehľad prípadových štúdií](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->