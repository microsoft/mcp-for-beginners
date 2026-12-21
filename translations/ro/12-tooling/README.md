# Instrumente MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ultima etapă: mergi mai departe

**Anterior:** [Laboratoare MCP de baze de date și RAG](../11-MCPServerHandsOnLabs/README.md)

**Nivel:** Intermediar. **Durată:** 20–40 de minute pentru a explora această prezentare generală și
resursele sale, excluzând instalarea, descărcările și configurarea cloudului.

Folosiți această etapă finală opțională după laboratoarele despre baze de date și RAG pentru a conecta MCP
servere la o aplicație gazdă: un
program care pune la dispoziția unui agent AI instrumentele serverului. Nu aveți nevoie de o
implementare Azure sau de o bază de date în funcțiune pentru exercițiile de aici.

Ar trebui să înțelegeți deja clienții, serverele, instrumentele și utilizarea sigură a instrumentelor din
[conceptele de bază](../01-CoreConcepts/README.md) și
[securitate](../02-Security/README.md). Dacă vreunul dintre acești termeni nu vă este familiar,
consultați mai întâi modulele respective.

## Alege următorul pas

1. Urmați [Utilizarea serverelor MCP în aplicația GitHub Copilot](./01-copilot-app/README.md)
   pentru a conecta un server public de documentație și un calculator local, apoi inspectați
   un rezultat real al unui instrument. Parcurgerea ghidului durează 45–90 de minute, fără a include configurarea.
2. Comparați comportamentul gazdei și al serverului cu specificația actuală. Un
   simplu apel reușit al unui instrument nu dovedește ce revizie a protocolului a fost utilizată.
3. Folosiți resursele de mai jos pentru a explora un server relevant pentru activitatea dvs. Verificați
   editorul, permisiunile și recomandările de securitate ale acestuia înainte de a-l conecta.

## Verifică-ți înțelegerea

Înainte de a continua, explică diferența dintre un răspuns al IA și un instrument
rezultat. Un răspuns poate fi generat fără a apela un server; un rezultat al unui instrument
arată o invocare a serverului și datele returnate de acesta.

## Resurse MCP oficiale

- 📘 [Documentația MCP](https://modelcontextprotocol.io/) –
  Tutoriale detaliate și ghiduri pentru utilizatori
- 📜 [Specificația MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Arhitectura protocolului și referințe tehnice
- 🧑‍💻 [Organizația MCP de pe GitHub](https://github.com/modelcontextprotocol) –
  SDK-uri open-source, instrumente și exemple de cod
- 🌐 [Comunitatea MCP](https://modelcontextprotocol.io/community/communication) –
  Alăturați-vă discuțiilor și contribuiți la comunitate
- 🔒 [Ghidul de securitate MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Cele mai bune practici de securitate și măsuri de atenuare a riscurilor

## Comunitate și asistență

### Obține ajutor

- **Discord Azure AI**: [Alăturați-vă pentru asistență de specialitate](https://discord.com/invite/ByRwuEEgH4)
- **Comunitatea MCP**: [Alăturați-vă discuțiilor mai ample despre MCP](https://modelcontextprotocol.io/community/communication)

## Încheie călătoria

După prezentare, alege o sarcină pe care vrei să o îmbunătățești cu MCP și identifică
instrumentele și datele minime de care are nevoie, apoi verifică permisiunile acestora înainte de a conecta
un server. Revino la [pagina principală a curriculumului](../README.md) pentru a relua un subiect sau a
împărtăși ceea ce ai învățat cu comunitatea de mai sus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->