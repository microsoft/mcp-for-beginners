# Prípadová štúdia: Sprístupnenie REST API v API Management ako servera MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 20 – 40 minút, bez nastavenia účtu a
zriaďovania cloudových zdrojov. Dokončite [dokumentačnú prípadovú štúdiu](./docs-mcp/README.md)
a najprv si preštudujte [bezpečnostné pokyny](../02-Security/README.md) ako prvé. Bezplatné cvičenie
nižšie vyžaduje iba ukážkový scenár; voliteľný postup na portáli
vyžaduje predplatné Azure, inštanciu API Management, importované REST
API, VS Code a prístup ku Copilotu. Za zdroje Azure môžu vzniknúť poplatky.

Koncový bod API je adresa operácie. Brána sa nachádza pred rozhraním
API a uplatňuje nakonfigurované pravidlá na požiadavky. Webový token JSON (JWT) môže obsahovať
nároky používané na autorizáciu; obmedzenie rýchlosti limituje počet požiadaviek v určitom časovom intervale.

## Ciele vzdelávania

- Vysvetliť, ako sa operácia API prostredníctvom brány zmení na nástroj MCP.
- Vybrať operáciu iba na čítanie a určiť jej požiadavky na prístup a obmedzenie rýchlosti.

Azure API Management umiestňuje pred rozhrania API bránu. V závislosti od
konfigurácie môže kontrolovať poverenia, obmedzovať frekvenciu požiadaviek a smerovať
požiadavky na koncové body backendu. Ponúka aj
[možnosti brány AI](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Prečo MCP + Azure API Management?

Nástroj MCP môže využívať existujúcu operáciu API. API Management sprístupňuje vybrané
operácie prostredníctvom servera MCP a súčasne uplatňuje nakonfigurované pravidlá brány.

## Prehľad

Táto prípadová štúdia sa zaoberá sprístupnením vybraných operácií API ako nástrojov MCP.

Voliteľný postup na portáli vychádza z pokynov pre
[API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Podporu cieľovej revízie vo vašom nasadení treba otestovať samostatne.
Ak chcete overiť podporu MCP 2026-07-28 pre koncový bod Streamable HTTP,
použite prísneho klienta s modernou súpravou SDK
na odoslanie `server/discover`, kontrolu `supportedVersions`a otestovanie
`tools/list` a operáciu iba na čítanie `tools/call`.
[Dokumentačný klient](./docs-mcp/solution/python/README.md) demonštruje hranicu
zisťovania; nasadenie APIM potrebuje aj vlastné nastavenie overovania.

## Kľúčové funkcie

- Vybrať, ktoré operácie sa sprístupnia ako nástroje.
- Nakonfigurovať pravidlá, napríklad obmedzenie rýchlosti, pre tieto operácie.

## Precvičte si to bez nasadenia

Predstavte si rozhranie API s operáciami `GET /orders/{id}` a `DELETE /orders/{id}`. Ako prvý nástroj vyberte
iba na čítanie `GET` operáciu. Zapíšte si požadované ID objednávky,
požadované povolenie volajúceho a čo sa má stať, keď objednávka
neexistuje. Obmedzenie rýchlosti chráni kapacitu, ale neautorizuje prístup; operáciu odstránenia
nesprístupňujte bez výslovnej obchodnej potreby a schválenia.

## Voliteľné: Importovanie rozhrania API

Ak vaša inštancia API Management neobsahuje rozhranie API, postupujte podľa pokynov
[na importovanie a publikovanie rozhrania API backendu](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Voliteľné: Sprístupnenie rozhrania API ako servera MCP

Ak chcete sprístupniť koncové body API, postupujte takto:

1. Prejdite na Azure Portal a na túto adresu <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Prejdite do svojej inštancie API Management.

1. V ponuke vľavo vyberte položku APIs > MCP Servers > + Create new MCP Server.

1. V položke API vyberte REST API, ktoré chcete sprístupniť ako server MCP.

1. Vyberte jednu alebo viac operácií API, ktoré chcete sprístupniť ako nástroje. Môžete vybrať všetky operácie alebo iba konkrétne operácie.

    ![Vyberte metódy, ktoré chcete sprístupniť](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Vyberte položku **Create**.

1. Prejdite na položku ponuky **APIs** a **MCP Servers**, mali by ste vidieť toto:

    ![Server MCP v hlavnom paneli](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Server MCP je vytvorený a operácie API sú sprístupnené ako nástroje. Server MCP je uvedený na paneli MCP Servers. V stĺpci URL sa zobrazuje koncový bod servera MCP, ktorý môžete volať na testovanie alebo z klientskej aplikácie.

## Voliteľné: Konfigurácia pravidiel

Pravidlá sú pravidlá XML uplatňované na požiadavky. Nasledujúci príklad obmedzuje počet volaní
podľa IP adresy klienta. Obmedzenie rýchlosti nenahrádza overovanie ani autorizáciu.

Takto môžete nastaviť obmedzenie rýchlosti pre svoj server MCP:

1. Na portáli v časti APIs vyberte položku **MCP Servers**.

1. Vyberte vytvorený server MCP.

1. V ponuke vľavo v časti MCP vyberte položku **Policies**.

1. V editore pravidiel pridajte alebo upravte pravidlá, ktoré chcete uplatniť na nástroje servera MCP. Pravidlá sa definujú vo formáte XML. Môžete napríklad pridať pravidlo na obmedzenie počtu volaní nástrojov servera MCP (v tomto príklade na 5 volaní za 30 sekúnd z jednej IP adresy klienta). Takto vyzerá XML, ktoré nastaví obmedzenie rýchlosti:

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

Overme, či náš server MCP funguje podľa očakávaní.

> [!NOTE]
> Azure API Management v súčasnosti sprístupňuje tento server prostredníctvom koncového bodu
> HTTP `/mcp` . Starší prenos HTTP+SSE `/sse` je zastaraný a
> mal by sa používať iba so staršími klientmi.

Hostiteľskou aplikáciou je VS Code s GitHub Copilotom; pre každý nakonfigurovaný server vytvorí klienta MCP.
Na natívne nastavenie použite príkaz **MCP: Add Server** a uložte
server do **Copilot Global** alebo, ak je táto možnosť k dispozícii, do koreňového priečinka pracovného priestoru. `.mcp.json`.
Tieto natívne umiestnenia používajú schému `mcpServers` :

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

Nepoužívajte `.vscode/mcp.json` pri novom nastavení Copilotu. Tento súbor spravovaný editorom
používa schému `servers` zastaraného lokálneho prostredia. Pozrite si
[sprievodcu konfiguráciou MCP vo VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
s aktuálnymi umiestneniami a informáciami o kompatibilite.

Ak váš produkt APIM vyžaduje kľúč predplatného, nakonfigurujte
**Ocp-Apim-Subscription-Key**. Tento mechanizmus prístupu špecifický pre APIM nie je
prístupový token OAuth. Zadajte kľúč bez `Bearer` predpony a neukladajte
ho do zdieľaného konfiguračného súboru. Natívna konfigurácia môže odkazovať na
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

Nastavte `APIM_KEY` v prostredí dostupnom hostiteľovi Copilotu. V prípade nasadenia MCP chráneného
protokolom OAuth postupujte podľa
[pokynov APIM na zabezpečenie MCP](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
a podľa [aktuálnej špecifikácie autorizácie MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
; kľúč predplatného nenahrádza autorizáciu používateľa.

Prepojené snímky obrazovky APIM zobrazujú staršie nastavenie spravované editorom a nemusia
zodpovedať aktuálnemu používateľskému rozhraniu Copilotu. Kroky v používateľskom rozhraní VS Code a vzdialený koncový bod neboli
v tejto lekcii otestované.

### Používanie režimu Agent

Po pridaní servera cez natívne umiestnenie Copilotu otvorte režim Agent
a skontrolujte, či sú uvedené jeho nástroje. Aktuálne používateľské rozhranie sa môže líšiť od
prepojených snímok obrazovky, ktoré zobrazujú starší postup nastavenia.

Mala by sa zobraziť ikona Nástroje, napríklad táto, pod ktorou sú uvedené sprístupnené nástroje vášho servera:

![Nástroje zo servera](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Kliknite na ikonu nástrojov. Zobrazí sa zoznam nástrojov, napríklad tento:

    ![Nástroje](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Zadajte do chatu výzvu, ktorá vyvolá nástroj. Ak ste napríklad vybrali nástroj na získanie informácií o objednávke, môžete sa agenta opýtať na objednávku. Tu je príklad výzvy:

    ```text
    get information from order 2
    ```

    Zobrazí sa ikona nástrojov s výzvou na pokračovanie vo volaní nástroja. Vyberte možnosť pokračovať v spúšťaní nástroja. Potom by sa mal zobraziť podobný výstup:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Kontrola a riešenie problémov

Pri nástroji na čítanie objednávky očakávajte odpoveď pre objednávku, ktorú je volajúci
oprávnený zobraziť, alebo výslovnú chybu, ak neexistuje. Presná odpoveď
závisí od backendu; nemožno zaručiť, že ukážkové ID objednávky existuje.
Ak server nie je uvedený vo VS Code, skontrolujte URL a konfiguráciu podľa pokynov
[v sprievodcovi konfiguráciou MCP vo VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Ak je požiadavka odmietnutá, skontrolujte predplatné APIM a autorizačné pravidlá;
nikdy nevkladajte kľúče do súborov spravovaných systémom na správu verzií. Ak zisťovanie zlyhá, overte
podporovanú verziu protokolu nasadenej brány namiesto predpokladu, že koncový bod
HTTP používa aktuálnu verziu.

## Zhrnutie

Brána sprístupňuje vybrané operácie API ako nástroje a uplatňuje nakonfigurované
pravidlá. Výber, autorizácia a obmedzenie rýchlosti sú samostatné rozhodnutia.
Po skončení cvičenia odstráňte všetky vytvorené zdroje, ktoré už nepotrebujete, v súlade
s pravidlami vašej organizácie pre čistenie a uchovávanie.


## Referencie

Ďalšie informácie nájdete tu:

- [Kurz o Azure API Management a MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Ukážka v jazyku Python: Zabezpečenie vzdialených serverov MCP pomocou Azure API Management (experimentálna)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboratórium autorizácie klientov MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Používanie rozšírenia Azure API Management pre VS Code na importovanie a správu rozhraní API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Registrácia a vyhľadávanie vzdialených serverov MCP v Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Brána AI](https://github.com/Azure-Samples/AI-Gateway) Skvelý repozitár, ktorý predstavuje množstvo možností AI pomocou Azure API Management
- [Workshopy o bráne AI](https://azure-samples.github.io/AI-Gateway/)  Obsahuje workshopy s využitím Azure Portal, ktoré sú skvelým spôsobom, ako začať skúmať možnosti AI.

## Čo ďalej

- Predchádzajúca voliteľná prípadová štúdia: [Azure DevOps a YouTube](./UpdateADOItemsFromYT.md)
- Nasledujúca voliteľná prípadová štúdia: [Publikovanie na sociálnych sieťach](./publora-social-publishing.md)
- Späť na: [Prehľad prípadových štúdií](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->