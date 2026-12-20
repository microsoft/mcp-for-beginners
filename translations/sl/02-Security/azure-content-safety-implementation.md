# Implementacija Azure Content Safety z MCP

Ta lekcija se osredotoča na [specifikacijo MCP 2026-07-28][mcp-spec].
Upoštevajte aktualne [zahteve glede avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
in [uradne najboljše varnostne prakse](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Opisuje vzorec integracije, ne pa izvedljive implementacije kompleta Azure SDK.
Priloženi lokalni vzorec avtorizacije ne uvede nobenih virov Azure.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Raven:** Vmesna oblikovalska referenca. **Predvideni čas:** 20 minut,
brez časa za pripravo.

**Predpogoji:** Preberite [koncepte storitve Azure Content Safety](./azure-content-safety.md)
in dokončajte [varnostno lekcijo](./README.md). **Vmesna programska oprema** je koda, ki
se izvaja kot del obdelave zahtev; **klasifikator** analizira vsebino, da zazna
morebitna tveganja. Rezultat klasifikatorja ne podeljuje pooblastila. Glejte
[napredne izraze](./README.md#terms-for-the-advanced-references) za OAuth
izraze zahtev. Ta stran opisuje, kam sodijo preverjanja; ni izvedljiva
implementacija Azure SDK. Za nastavitev storitve uporabite povezani hitri začetek za Azure.

## Učni cilji

Po branju tega oblikovalskega vodnika boste znali:

- V potek zahteve umestite pregled vsebine in avtorizacijo.
- Opišite, kaj storiti, ko poteče časovna omejitev zahtevanega pregleda.

> **Naslovljen OWASP MCP tveganje**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Za krepitev varnosti MCP proti vbrizgavanju pozivov, zastrupljanju orodij in drugim ranljivostim, specifičnim za AI, je močno priporočena integracija Azure Content Safety. Ta vodnik za implementacijo je usklajen z [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O varnost.

## Integracija z MCP strežnikom

Za integracijo Azure Content Safety s svojim MCP strežnikom dodajte filter vsebinske varnosti kot vmesno programsko opremo v vašo obdelovalno verigo zahtev:

1. Med zagonom strežnika inicializirajte filter.
2. Avtenticirajte vsako zahtevo, preverite obsege in argumente ter preverite njene
   `Host`, `Origin`, rezervirane `_meta`, in zrcalne glave HTTP.
3. Pred izvajanjem orodja preglejte nezaupanja vredno vsebino. Dovoljenja za operacije ohranite
   neodvisna od odločitve klasifikatorja vsebine.
4. Preden vrnete izhodno vsebino, jo preglejte, vključno z vsebino, pridobljeno
   iz nadaljnjih orodij. Ohranite protokolarno `resultType` ovojnico.
5. Zabeležite redigirane varnostne dogodke in opozarjajte na kršitve pravilnikov, ne da bi
   beležili žetone, osebne podatke ali neobdelano občutljivo vsebino.
6. Če pregled ne uspe, ustavite zaščiteno dejanje in vrnite izrecno
   napako. Nikoli ne nadaljujte, kot da je bil varnostni pregled uspešen.

MCP `2026-07-28` nima začetnega usklajevanja ali seje protokola. Uporabite
`server/discover` ter izrecne argumente ali ročaje, vezane na principal. Za
MRTR znova avtorizirajte in preglejte vsebino ob vsakem ponovnem poskusu; preverite zaščiteno
`requestState` pred uporabo. Oglejte si
[kontrolni seznam modela zahtev](./README.md#secure-the-current-request-model).

Pregled vsebine lahko pomaga prepoznati nevarno ali zlonamerno besedilo, vendar ne more
zagotoviti zaznave zastrupljanja orodij, eksfiltracije podatkov ali škodljive vsebine.
Uporabljajte preverjanja celovitosti orodij, nadzor dostopa in obravnavo izhodov kot ločene
obrambne ukrepe.

## Preverite pot ob napaki

Predpostavimo, da storitvi za pregled poteče časovna omejitev, preden orodje izvede dejanje
ki ga mora po vaših pravilih pregledati. Ustavite to dejanje in vrnite
izrecno napako, namesto da bi časovno omejitev obravnavali kot uspešen rezultat. Poskus ponovite šele
ko je nova zahteva odobrena in je pregled uspešen.

## Priporočene prakse za integracijo Azure Content Safety

1. **Seznami blokiranih po meri**: Ustvarite sezname blokiranih po meri, posebej za vzorce vbrizgavanja MCP
2. **Prilagajanje stopenj resnosti**: Prilagodite pragove resnosti glede na svoj primer uporabe in toleranco do tveganja
3. **Celovita pokritost**: Preverjanja varnosti vsebine uporabite za vse vhode in izhode
4. **Predpomnjenje**: Rezultate pregledov razvrščajte po vsebini, pravilniku/različici modela in
   meji najemnika. Upoštevajte `ttlMs`/`cacheScope` za rezultate MCP; ne uporabite znova
   predpomnjene vsebine ali odločitev o avtorizaciji drugega principal-a.
5. **Ravnanje ob napakah**: Pri postopkih, ki zahtevajo pregled, ob napaki privzeto zavrnite
   če storitev poteče ali ni na voljo; vrnite izrecno napako
6. **Povratne informacije uporabnikov**: Uporabnikom jasno sporočite, ko je vsebina blokirana zaradi varnostnih pomislekov
7. **Nenehno izboljševanje**: Redno posodabljajte sezname blokiranih in vzorce glede na nove grožnje

Klasifikatorji ne preprečijo zanesljivo vsakega napada z vbrizgavanjem pozivov. Obravnavajte sprejeto
vsebino kot nezaupljivo, uveljavljajte najmanjše potrebne privilegije, omejite dostop do datotečnega sistema po
razrešitvi simbolnih povezav ter za občutljiva dejanja zahtevajte človeško odobritev.

## Dodatni viri

### OWASP MCP varnostna navodila
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Celovit vodič OWASP MCP Top 10 z implementacijo Azure  
- [MCP06 - Vbrizgavanje poziva](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Podrobni vzorci mitigacije vbrizgavanja poziva  
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Praktičen Camp 3: I/O varnost pokriva vsebinsko varnost  

### Dokumentacija Azure  
- [Pregled Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)  
- [Dokumentacija Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)  
- [Azure AI Content Safety Hitri začetek](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)  

## Ključna ugotovitev

Vsebino pregledujte kot ločeno plast in ustavite zaščitena dejanja, kadar zahtevani
pregled ne uspe. Še naprej odobravajte zahteve in omejujte dostop do orodij.

## Kaj sledi

- Prejšnje: [Koncepti storitve Azure Content Safety](./azure-content-safety.md)
- Nazaj na: [Varnostna lekcija](./README.md)
- Nadaljujte osrednjo pot: [Preprosto preverjanje pristnosti](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->