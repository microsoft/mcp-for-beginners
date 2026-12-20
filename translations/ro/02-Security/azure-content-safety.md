# Securitate Avansată MCP cu Azure Content Safety

Această lecție vizează [specificația MCP 2026-07-28][mcp-spec].
Aplică cerințele actuale [de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [cele mai bune practici de securitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
înainte de a adăuga inspecția conținutului. Filtrarea conținutului este un strat de apărare,
nu o dovadă că o operațiune este autorizată sau că rezultatul instrumentului este sigur.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Concept de nivel începător-intermediar. **Timp estimat:** 20 de minute,
fără timpul de configurare.

**Condiții preliminare:** Parcurge [lecția de securitate](./README.md) mai întâi. O
**încercare de jailbreak** încearcă să determine un sistem AI să ignore măsurile sale de protecție.
Inspecția conținutului verifică dacă textul prezintă riscuri; nu stabilește dacă apelantul
are permisiunea necesară. Pentru acest concept nu este necesar un cont Azure sau o implementare.

## Obiective de învățare

După ce citiți acest concept, veți putea:

- Descrieți cum poate inspecția conținutului să ajute la identificarea textului riscant.
- Explicați de ce un rezultat care a trecut inspecția nu înlocuiește autorizarea.

Pentru JWT și MRTR, consultați [termenii avansați](./README.md#terms-for-the-advanced-references).

> **Risc MCP OWASP Abordat**: [MCP06 - Subversiunea Fluxului de Intent](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety oferă mai multe instrumente puternice care pot spori securitatea implementărilor tale MCP. Pentru experiență practică în implementare, vezi [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: Securitatea I/O.

## Scuturi Prompt

Scuturile AI Prompt Shields de la Microsoft ajută la detectarea tentativelor directe și indirecte de injectare a prompturilor
prin:

1. **Detectare Avansată**: Folosește învățarea automată pentru a identifica instrucțiuni malițioase ascunse în conținut.
2. **Evidențiere**: Transformă textul de intrare pentru a ajuta sistemele AI să distingă între instrucțiuni valide și intrări externe.
3. **Delimitatori și Marcarea Datelor**: Marchează limitele dintre date de încredere și cele neîncrezătoare.
4. **Integrarea Content Safety**: Lucrează împreună cu Azure AI Content Safety pentru a detecta încercările de jailbreak și conținutul dăunător.
5. **Actualizări Continue**: Microsoft actualizează regulat mecanismele de protecție împotriva amenințărilor emergente.

## Implementarea Azure Content Safety cu MCP

O aplicație poate combina mai multe controale:
- Scanarea intrărilor înainte de procesare
- Validarea ieșirilor înainte de returnare
- Utilizarea listelor de blocare pentru modele cunoscute ca periculoase
- Folosirea modelelor Azure actualizate continuu pentru siguranța conținutului

## Păstrați limitele cererii și ale încrederii

Autorizați fiecare solicitare în mod independent. Validați necesare `_meta` câmpuri
și HTTP `MCP-Protocol-Version`, `Mcp-Method`, precum și aplicabile `Mcp-Name`
antete înainte de expediere. Nu există nicio negociere MCP sau sesiune de protocol.
Utilizați `server/discover`, argumente explicite ale instrumentului și pentru starea asociată principalului
utilizați handle-uri, așa cum sunt descrise în [lista de verificare a modulului](./README.md#secure-the-current-request-model).

Tratați documentele recuperate și rezultatul instrumentelor ca date nesigure chiar și după ce un
clasificator le acceptă. Restricționați permisiunile instrumentelor, izolați accesul la sistemul de fișiere,
și solicitați aprobarea pentru acțiunile sensibile. Un detector poate rata o injecție;
acesta nu trebuie niciodată să acorde permisiuni noi sau să înlocuiască JWT/validarea domeniului de aplicare.
Reîncercările MRTR necesită reautorizare și verificări ale conținutului.

## Verificați-vă înțelegerea

Un apelant autorizat solicită un rezumat al unui document recuperat. Un conținut
serviciu de inspecție nu semnalează documentul, dar acesta conține o instrucțiune
de a trimite alte fișiere în altă parte. Ar trebui asistentul să le trimită?

**Răspuns:** Nu. Un detector poate să nu detecteze un atac, iar un rezultat favorabil nu
acordă permisiunea de a trimite fișiere. Tratați documentul ca fiind de neîncredere și autorizați separat
și, după caz, solicitați aprobarea pentru acțiunea propusă.

## Resurse Azure Content Safety

Pentru a afla mai multe despre implementarea Azure Content Safety cu serverele tale MCP, consultă aceste resurse oficiale:

1. [Documentația Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Documentație oficială pentru Azure Content Safety.
2. [Documentația Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Aflați cum să preveniți atacurile de injectare a prompturilor.
3. [Referință API Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Referință API detaliată pentru implementarea Content Safety.
4. [Ghid de pornire rapidă: Azure Content Safety cu C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Ghid de implementare rapidă folosind C#.
5. [Biblioteci client Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Biblioteci client pentru diverse limbaje de programare.
6. [Detectarea tentativelor de jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Îndrumări specifice pentru detectarea și prevenirea tentativelor de jailbreak.
7. [Cele mai bune practici de securitate pentru Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Îndrumări privind apărarea în profunzime, inclusiv filtrarea conținutului și Prompt Shields.

Pentru o implementare mai detaliată, vezi ghidul nostru [Azure Content Safety Implementation](./azure-content-safety-implementation.md).

## Concluzie

Inspecția conținutului ajută la identificarea textului riscant, dar nu transformă conținutul nefiabil
într-o instrucțiune autorizată.

## Ce Urmează

- Anterior: [Lecție de securitate](./README.md)
- Următorul opțional: [Model de implementare pentru Azure Content Safety](./azure-content-safety-implementation.md)
- Înapoi la: [Prezentarea generală a modulului de securitate](./README.md)
- Continuă parcursul de bază: [Autentificare simplă](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->