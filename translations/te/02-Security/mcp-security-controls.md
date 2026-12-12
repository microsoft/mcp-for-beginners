# MCP భద్రతా నియంత్రణలు

ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP స్పెసిఫికేషన్ 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**స్థాయి:** అధునాతన సూచిక. **అంచనా సమయం:** సెటప్ సమయం మినహా 40 నిమిషాలు.

**ముందస్తు అవసరాలు:** ముందుగా పూర్తి చేయండి [భద్రతా పాఠం](./README.md) మరియు
[భద్రతా ఉత్తమ పద్ధతుల సూచిక](./mcp-security-best-practices.md) .
టోకెన్ యొక్క **ఆడియన్స్** దాని ఉద్దేశిత సేవను గుర్తిస్తుంది; **స్కోప్** అనుమతించబడిన ఆపరేషన్‌ను
పేర్కొంటుంది. దిగువన ఉపయోగించిన OAuth మరియు అభ్యర్థన-నమూనా పదాలను [అధునాతన పదాలు](./README.md#terms-for-the-advanced-references)
నిర్వచిస్తాయి. YAML బ్లాక్‌లు
అమలు చేయదగిన కాన్ఫిగరేషన్‌లు కాకుండా ఉదాహరణ విధానాలు.

## అభ్యసన లక్ష్యాలు

ఈ సూచికను చదివిన తర్వాత, మీరు చేయగలిగేవి:

- అభ్యర్థించిన ఆపరేషన్‌ను ఆథరైజేషన్, స్థితి, మరియు కంటెంట్ నిర్వహణ నియంత్రణలతో అనుసంధానించడం.
- ఒక నియంత్రణ ఏమి చేస్తుందో, ఇంకా దేనికి స్వతంత్ర ధృవీకరణ అవసరమో గుర్తించడం.

## నియంత్రణలను ఉపయోగించడం

మొదటి సమీక్ష కోసం, 1–4 విభాగాలను చదవండి: అభ్యర్థన ఆథరైజేషన్, టోకెన్‌లు, స్థితి,
మరియు నమ్మదగని కంటెంట్. నిజమైన ఆపరేషన్‌ను ఎంచుకుని, కాలర్,
రిసోర్స్, అవసరమైన అనుమతి, మరియు ధృవీకరణ విఫలమైనప్పుడు ఏమి జరుగుతుందో నమోదు చేయండి.
5–9 విభాగాల్లో మరింత సంక్లిష్టమైన సిస్టమ్‌ల కోసం అదనపు ప్రాక్సీ, ఐసోలేషన్, సరఫరా-శృంఖల, మరియు ఆపరేషన్ల
నియంత్రణలు ఉన్నాయి.

**పరిశీలించండి:** ఒక కాలర్ వద్ద చెల్లుబాటు అయ్యే టోకెన్ ఉంది; కానీ హ్యాండిల్ మరొక వినియోగదారుకు చెందింది.
సర్వర్ ఆ వినియోగదారుడి డేటాను తిరిగి ఇవ్వగలదా? లేదు. ప్రామాణీకరించబడిన
కాలర్ ఆ హ్యాండిల్‌ను ఉపయోగించడానికి అధికారం కలిగి ఉన్నాడో సర్వర్ తనిఖీ చేయాలి; ఊహించడం కష్టమైన హ్యాండిల్ ఉండటం
యాజమాన్యానికి రుజువు కాదు. ఉదాహరణ YAML‌ను ఉత్పత్తి కాన్ఫిగరేషన్‌లోకి కాపీ చేయవద్దు.

> **ప్రస్తుత ప్రమాణం:** ఈ పత్రం అనుగుణంగా ఉంది
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> మరియు అధికారిక
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

ఈ నియంత్రణలతో పాటు [ప్రస్తుత ఆథరైజేషన్ అవసరాలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
మరియు మాడ్యూల్‌లోని [అభ్యర్థన-నమూనా మరియు OAuth చెక్‌లిస్ట్‌ను](./README.md#secure-the-current-request-model)
ఉపయోగించండి. అమలు చేయదగిన [ఆథరైజేషన్ ఉదాహరణ](./samples/cimd-dcr-auth/README.md)
ఆధునిక HTTP సర్వింగ్‌తో SDK 2.4.0ను ఉపయోగిస్తుంది.

## అభ్యర్థన సరిహద్దులు

ప్రతి POST అభ్యర్థనను విడిగా ఆథరైజ్ చేయండి. రిజర్వ్ చేసిన ప్రతి-అభ్యర్థన `_meta`
ఫీల్డ్‌లు మరియు సరిపోలే `MCP-Protocol-Version`, `Mcp-Method`అలాగే వర్తించే
`Mcp-Name` హెడర్‌లను తప్పనిసరి చేసి, ధృవీకరించండి. `Host` మరియు ఉన్న `Origin`ను ధృవీకరించండి; ఇందులో
ప్రాక్సీ వెనుక ఉన్న సందర్భం కూడా ఉంటుంది. ఫార్వర్డ్ చేసిన హెడర్‌లను స్పష్టంగా విశ్వసనీయమైన ప్రాక్సీ నుంచే వచ్చినప్పుడు మాత్రమే నమ్మండి.
MCPలో initialization handshake, session ID, GET event endpoint, లేదా
సెషన్ మొత్తానికి వర్తించే అనుమతి మంజూరు ఉండదు `2026-07-28`.

ఉపయోగించండి `server/discover` సామర్థ్యాల కోసం. కాలర్‌పై ఆధారపడే కాష్ చేసిన ఫలితాలను
ప్రైవేట్‌గా ఉంచండి (`cacheScope: "private"`); `ttlMs` ఇది తాజాదనాన్ని సూచించే సూచన మాత్రమే, అనుమతి కాదు
ఆథరైజేషన్‌ను దాటవేయడానికి. ఫలితాలు ఉపయోగించేది `resultType`; MRTR మళ్లీ ప్రయత్నించినప్పుడు
`inputResponses` మరియు అపారదర్శకమైన `requestState` వస్తాయి; వీటికి అసలు కాల్‌కు చేసినట్లే ఆథరైజేషన్ తనిఖీలు అవసరం.
సున్నితమైన స్థితిని మార్పులు చేయడం, వేర్వేరు వినియోగదారుల మధ్య మళ్లీ ఉపయోగించడం, గడువు ముగియడం, మరియు రీప్లే నుంచి రక్షించండి.
రక్షణను కల్పించండి.

మోడల్ కాంటెక్స్ట్ ప్రోటోకాల్ (MCP) సాంప్రదాయ సాఫ్ట్‌వేర్ భద్రతతో పాటు AI-నిర్దిష్ట ముప్పులనూ పరిష్కరించే మెరుగైన భద్రతా నియంత్రణలతో గణనీయంగా అభివృద్ధి చెందింది. OWASP MCP Top 10 ఫ్రేమ్‌వర్క్‌కు అనుగుణంగా సురక్షిత MCP అమలుల కోసం ఈ పత్రం సమగ్ర భద్రతా నియంత్రణలను అందిస్తుంది.

## 🏔️ ప్రాయోగిక భద్రతా శిక్షణ

భద్రతను అమలు చేయడంలో ఆచరణాత్మక అనుభవం కోసం, మేము సిఫార్సు చేసేది **[MCP Security Summit Workshop (షెర్పా)](https://azure-samples.github.io/sherpa/)** — "అసురక్షితం → దాడి → పరిష్కారం → ధృవీకరణ" విధానాన్ని ఉపయోగించి Azureలో MCP సర్వర్‌లను సురక్షితం చేయడానికి మార్గనిర్దేశిత సమగ్ర యాత్ర.

ఈ పత్రంలోని అన్ని భద్రతా నియంత్రణలు అనుగుణంగా ఉన్నాయి **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, ఇది OWASP MCP Top 10 ముప్పుల కోసం రిఫరెన్స్ ఆర్కిటెక్చర్‌లు మరియు Azure-నిర్దిష్ట అమలు మార్గదర్శకాలను అందిస్తుంది.

## **తప్పనిసరి భద్రతా అవసరాలు**

### **MCP స్పెసిఫికేషన్‌లోని కీలక నిషేధాలు:**

> **నిషేధం**: MCP సర్వర్‌లు **చేయకూడదు** MCP సర్వర్ కోసం స్పష్టంగా జారీ చేయని ఏ టోకెన్‌లనూ అంగీకరించడం
>
> **నిషేధితం**: MCP సర్వర్‌లు **చేయకూడదు** స్టేట్ హ్యాండిల్ కలిగి ఉండటాన్ని ప్రామాణీకరణగా పరిగణించడం
>
> **తప్పనిసరి**: ఆథరైజేషన్ అమలు చేసే MCP సర్వర్‌లు **తప్పనిసరిగా** అన్ని ఇన్‌బౌండ్ అభ్యర్థనలను ధృవీకరించాలి
>
> **తప్పనిసరి**: స్థిరమైన మూడవ-పక్ష క్లయింట్ IDను ఉపయోగించే MCP ప్రాక్సీ సర్వర్‌లు
> **తప్పనిసరిగా** ఆథరైజేషన్‌ను ఫార్వర్డ్ చేయడానికి ముందు ప్రతి MCP క్లయింట్‌కు సమ్మతి పొందాలి

---

## 1. **ప్రామాణీకరణ మరియు ఆథరైజేషన్ నియంత్రణలు**

### **బాహ్య గుర్తింపు ప్రదాతతో అనుసంధానం**

**MCP స్పెసిఫికేషన్ `2026-07-28`** MCP సర్వర్‌లకు అప్పగించడానికి అనుమతిస్తుంది
బాహ్య గుర్తింపు ప్రదాతలకు ప్రామాణీకరణను. HTTP
ట్రాన్స్‌పోర్ట్‌ల కోసం ఆథరైజేషన్ ప్రతి అభ్యర్థనకూ పరిశీలించబడుతుంది; స్థానిక stdio సర్వర్‌లు ఆధారాలను
తమ పరిసరాల నుంచి పొందుతాయి.

**పరిష్కరించబడే OWASP MCP ప్రమాదం**: [MCP07 - తగినంత లేని ప్రామాణీకరణ మరియు ఆథరైజేషన్](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**భద్రతా ప్రయోజనాలు:**
1. **కస్టమ్ ప్రామాణీకరణ ప్రమాదాలను తగ్గిస్తుంది**: గుర్తింపు ప్రదాతను మీరే అమలు చేయాల్సిన అవసరాన్ని నివారిస్తుంది; అయినప్పటికీ మీ సర్వర్ టోకెన్‌లను ధృవీకరించి, అనుమతులను అమలు చేయాలి
2. **ఎంటర్‌ప్రైజ్-స్థాయి భద్రత**: అధునాతన భద్రతా ఫీచర్‌లతో Microsoft Entra ID వంటి స్థిరపడిన గుర్తింపు ప్రదాతలను ఉపయోగిస్తుంది
3. **కేంద్రీకృత గుర్తింపు నిర్వహణ**: వినియోగదారు జీవితచక్ర నిర్వహణ, యాక్సెస్ నియంత్రణ, మరియు అనుగుణత ఆడిటింగ్‌ను సులభతరం చేస్తుంది
4. **బహుళ-దశల ప్రామాణీకరణ**: ఎంటర్‌ప్రైజ్ గుర్తింపు ప్రదాతల MFA సామర్థ్యాలను పొందుతుంది
5. **షరతులతో కూడిన యాక్సెస్ విధానాలు**: ప్రమాద-ఆధారిత యాక్సెస్ నియంత్రణలు మరియు అనుకూల ప్రామాణీకరణ నుంచి ప్రయోజనం పొందుతుంది

**అమలు అవసరాలు:**
- **క్లయింట్ నమోదు**: Client ID Metadata Documents లేదా
  ముందస్తు నమోదుకు ప్రాధాన్యత ఇవ్వండి; అనుకూలత కోసం మాత్రమే పాతబడిన Dynamic Client Registrationను
  ఉపయోగించండి
- **టోకెన్ ఆడియన్స్ ధృవీకరణ**: అన్ని టోకెన్‌లు MCP సర్వర్ కోసం స్పష్టంగా జారీ అయ్యాయని ధృవీకరించండి
- **ఇష్యూయర్ ధృవీకరణ**: టోకెన్ ఇష్యూయర్ ఆశించిన గుర్తింపు ప్రదాతతో సరిపోలుతుందో ధృవీకరించండి
- **సంతకం ధృవీకరణ**: టోకెన్ సమగ్రతను క్రిప్టోగ్రాఫిక్‌గా ధృవీకరించడం
- **గడువు అమలు**: టోకెన్ చెల్లుబాటు కాల పరిమితులను కఠినంగా అమలు చేయడం
- **స్కోప్ ధృవీకరణ**: అభ్యర్థించిన ఆపరేషన్‌లకు తగిన అనుమతులు టోకెన్‌లలో ఉన్నాయని నిర్ధారించండి
- **డిస్కవరీ**: RFC 9728 Protected Resource Metadataను ప్రచురించి, దాని
  URLను `WWW-Authenticate`లో ప్రకటించండి; ఆథరైజేషన్ సర్వర్ మెటాడేటాను
  ధృవీకరించని టోకెన్ నుంచి కాకుండా రిసోర్స్ నుంచే కనుగొనండి
- **ఆథరైజేషన్ కోడ్ ఫ్లో**: PKCEని తప్పనిసరి చేయండి **S256**, ఖచ్చితమైన redirect URIలు, మరియు
  RFC 8707 `resource` ను ఆథరైజేషన్ మరియు టోకెన్ అభ్యర్థనల్లో రెండింటిలోనూ ఉపయోగించండి
- **రెస్పాన్స్ ఇష్యూయర్**: RFC 9207 విలువ ఉన్నప్పుడు దాన్ని `iss` ఇష్యూయర్‌తో ఖచ్చితంగా సరిపోల్చండి
  ప్రకటన చేయకపోయినా, దారిమళ్లించే ముందు నమోదు చేసిన దానితో; దాని మద్దతు ప్రకటించినప్పుడు కోడ్‌ను మార్పిడి చేయడానికి ముందు అది లేకపోతే అభ్యర్థనను తిరస్కరించండి
  సర్వర్ మద్దతు ప్రకటించినప్పుడు, కోడ్‌ను మార్పిడి చేయడానికి ముందు దాని గైర్హాజరీని తిరస్కరించండి
- **ఆధారాల బైండింగ్**: ఇష్యూయర్ ఆధారంగా రిజిస్ట్రేషన్‌లు మరియు టోకెన్‌లను నిల్వ చేయండి;
  ఆథరైజేషన్ సర్వర్ మారినప్పుడు కొత్త రిజిస్ట్రేషన్ పొందండి
- **మెటాడేటా ఫెచ్‌లు**: CIMDను అమలు చేయండి/OAuth ఎగ్రెస్ అనుమతి-జాబితాలు, resolve చేసిన చిరునామా
  ధృవీకరణ, దారిమళ్లింపుల మళ్లీ ధృవీకరణ, మరియు పరిమాణ/మరియు సమయ పరిమితులు విధించి SSRFను నిరోధించండి

### **ఆథరైజేషన్ లాజిక్ భద్రత**

**కీలక నియంత్రణలు:**
- **సమగ్ర ఆథరైజేషన్ ఆడిట్‌లు**: అన్ని ఆథరైజేషన్ నిర్ణయ బిందువులపై క్రమమైన భద్రతా సమీక్షలు
- **విఫల-సురక్షిత డిఫాల్ట్‌లు**: ఆథరైజేషన్ లాజిక్ ఖచ్చితమైన నిర్ణయం తీసుకోలేనప్పుడు యాక్సెస్‌ను నిరాకరించండి
- **అనుమతి సరిహద్దులు**: విభిన్న ప్రత్యేకాధికార స్థాయిలు మరియు రిసోర్స్ యాక్సెస్ మధ్య స్పష్టమైన విభజన
- **ఆడిట్ లాగింగ్**: భద్రతా పర్యవేక్షణ కోసం అన్ని ఆథరైజేషన్ నిర్ణయాల పూర్తి లాగింగ్
- **క్రమమైన యాక్సెస్ సమీక్షలు**: వినియోగదారు అనుమతులు మరియు ప్రత్యేకాధికార కేటాయింపుల కాలానుగుణ ధృవీకరణ

## 2. **టోకెన్ భద్రత మరియు పాస్‌త్రూ నిరోధం**

**పరిష్కరించబడే OWASP MCP ప్రమాదం**: [MCP01 - టోకెన్‌ల దుర్వినియోగం మరియు రహస్యాల బహిర్గతం](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **టోకెన్ పాస్‌త్రూ నిరోధం**

**టోకెన్ పాస్‌త్రూను స్పష్టంగా నిషేధించారు** తీవ్రమైన భద్రతా ప్రమాదాల కారణంగా MCP ఆథరైజేషన్ స్పెసిఫికేషన్‌లో:

**పరిష్కరించబడే భద్రతా ప్రమాదాలు:**
- **నియంత్రణలను తప్పించుకోవడం**: రేట్ లిమిటింగ్, అభ్యర్థన ధృవీకరణ, మరియు ట్రాఫిక్ పర్యవేక్షణ వంటి ముఖ్యమైన భద్రతా నియంత్రణలను దాటవేస్తుంది
- **జవాబుదారీతన ప్రమాదం**: ఏ క్లయింట్ మరియు మధ్యవర్తి చర్య చేశారో అస్పష్టపరచి, ఆడిట్ మరియు సంఘటన దర్యాప్తును కష్టతరం చేయవచ్చు
- **ప్రాక్సీ ఆధారిత డేటా వెలికితీత**: అనధికార డేటా యాక్సెస్ కోసం సర్వర్‌లను ప్రాక్సీలుగా ఉపయోగించడానికి హానికర వ్యక్తులకు వీలు కల్పిస్తుంది
- **విశ్వాస సరిహద్దుల ఉల్లంఘన**: టోకెన్ మూలాలపై దిగువస్థాయి సేవల విశ్వాస అంచనాలను భంగం చేస్తుంది
- **పార్శ్వ కదలిక**: బహుళ సేవల్లో రాజీపడిన టోకెన్‌లు దాడిని మరింత విస్తరించడానికి వీలు కల్పిస్తాయి

**అమలు నియంత్రణలు:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **సురక్షిత టోకెన్ నిర్వహణ నమూనాలు**

**ఉత్తమ పద్ధతులు:**
- **తక్కువ జీవితకాలం ఉన్న టోకెన్‌లు**: టోకెన్‌లను తరచుగా మార్చడం ద్వారా బహిర్గతమయ్యే సమయాన్ని తగ్గించండి
- **అవసరమైనప్పుడు జారీ**: నిర్దిష్ట ఆపరేషన్‌లకు అవసరమైనప్పుడే టోకెన్‌లను జారీ చేయండి
- **సురక్షిత నిల్వ**: హార్డ్‌వేర్ భద్రతా మాడ్యూల్‌లను (HSMలు) లేదా సురక్షిత కీ వాల్ట్‌లను ఉపయోగించండి
- **టోకెన్ బైండింగ్**: ఉద్దేశించిన MCP కోసం టోకెన్ ఆడియన్స్ మరియు ఇష్యూయర్‌ను ధృవీకరించండి
  రిసోర్స్, క్లయింట్, మరియు ఆపరేషన్
- **పర్యవేక్షణ మరియు హెచ్చరికలు**: టోకెన్ దుర్వినియోగం లేదా అనధికార యాక్సెస్ నమూనాలను నిజ సమయంలో గుర్తించడం

## 3. **అప్లికేషన్ స్థితి భద్రతా నియంత్రణలు**

### **స్టేట్ హ్యాండిల్ హైజాకింగ్ నిరోధం**

**పరిష్కరించాల్సిన దాడి మార్గాలు:**
- **హ్యాండిల్ ఊహించడం**: ఊహించగల ఐడెంటిఫైయర్‌లు మరొక కాలర్ స్థితిని బహిర్గతం చేస్తాయి
- **వినియోగదారుల మధ్య మళ్లీ ఉపయోగించడం**: దొంగిలించిన హ్యాండిల్‌ను వేరే గుర్తింపుతో ఉపయోగించడం
- **అవ్యక్త ఆథరైజేషన్**: హ్యాండిల్ కలిగి ఉండటాన్ని తప్పుగా
  యాక్సెస్‌కు రుజువుగా పరిగణించడం

**స్టేట్ హ్యాండిల్ నియంత్రణలు:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**ట్రాన్స్‌పోర్ట్ భద్రత:**
- **HTTPS అమలు**: రిమోట్ HTTP ట్రాన్స్‌పోర్ట్‌ల కోసం HTTPSను తప్పనిసరి చేయండి
- **ఆధారాల నిర్వహణ**: ప్రతి HTTP అభ్యర్థనలోనూ ఆథరైజేషన్‌ను పంపి ధృవీకరించండి
- **stdio ఐసోలేషన్**: ప్రాసెస్ ఐసోలేషన్ మరియు
  పరిసర ఆధారాల నియంత్రణలతో స్థానిక stdio సర్వర్‌లను రక్షించండి

### **స్టేట్‌ఫుల్ మరియు స్టేట్‌లెస్ అంశాలు**

MCP `2026-07-28` ప్రోటోకాల్ స్థాయిలో స్టేట్‌లెస్‌గా ఉంటుంది. అయినప్పటికీ అప్లికేషన్‌లు
ఒక టూల్ కాల్ నుంచి స్పష్టమైన హ్యాండిల్‌ను తిరిగి ఇచ్చి, తర్వాతి కాల్‌లలో దాన్ని
సాధారణ ఆర్గ్యుమెంట్‌గా స్వీకరించడం ద్వారా స్థితిని నిర్వహించవచ్చు.

- ఏ ఒక్క ట్రాన్స్‌పోర్ట్ కనెక్షన్‌పై ఆధారపడకుండా స్థితిని నిల్వ చేయండి.
- సర్వర్ వైపు స్టేట్ హ్యాండిల్‌లను ప్రామాణీకరించిన ప్రిన్సిపల్‌తో బైండ్ చేయండి.
- హ్యాండిల్‌ను పేరు లాగా పరిగణించండి, బేరర్ ఆధారంగా కాదు.
- పాతబడిన హ్యాండిల్‌ల కోసం గడువు ముగింపు మరియు పునరుద్ధరణ ప్రవర్తనను నిర్వచించండి.

## 4. **AI-నిర్దిష్ట భద్రతా నియంత్రణలు**

**పరిష్కరించబడే OWASP MCP ప్రమాదాలు**:
- [MCP06 - ఉద్దేశ ప్రవాహాన్ని వక్రీకరించడం](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - టూల్ పాయిజనింగ్](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - కమాండ్ ఇంజెక్షన్ మరియు అమలు](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **ప్రాంప్ట్ ఇంజెక్షన్ రక్షణ**

**Microsoft Prompt Shields అనుసంధానం:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**అమలు నియంత్రణలు:**

- **ఇన్‌పుట్ ధృవీకరణ**: ఆర్గ్యుమెంట్‌లపై స్కీమాలు మరియు వ్యాపార పరిమితులను అమలు చేయండి;
  టూల్ అవుట్‌పుట్, తిరిగి పొందిన కంటెంట్, మరియు మెటాడేటాను నమ్మదగని డేటాగా పరిగణించండి; వాటిని ఎప్పుడూ
  సూచనలుగా లేదా అధికారంగా పరిగణించవద్దు
- **కంటెంట్ సరిహద్దు నిర్వచనం**: సిస్టమ్ సూచనలు మరియు వినియోగదారు కంటెంట్ మధ్య స్పష్టమైన విభజన
- **సూచనల క్రమశ్రేణి**: విరుద్ధమైన సూచనల కోసం సరైన ప్రాధాన్యత నియమాలు
- **అవుట్‌పుట్ పర్యవేక్షణ**: హానికరమైన లేదా తారుమారు చేసిన అవుట్‌పుట్‌లను గుర్తించడం

### **టూల్ పాయిజనింగ్ నిరోధం**

**టూల్ భద్రతా ఫ్రేమ్‌వర్క్:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**డైనమిక్ టూల్ నిర్వహణ:**
- **ఆమోద వర్క్‌ఫ్లోలు**: టూల్ మార్పుల కోసం స్పష్టమైన వినియోగదారు సమ్మతి
- **రోల్‌బ్యాక్ సామర్థ్యాలు**: మునుపటి టూల్ సంస్కరణలకు తిరిగి వెళ్లగల సామర్థ్యం
- **మార్పుల ఆడిటింగ్**: టూల్ నిర్వచన మార్పుల పూర్తి చరిత్ర
- **ప్రమాద అంచనా**: టూల్ భద్రతా స్థితి యొక్క స్వయంచాలక మూల్యాంకనం

## 5. **గందరగోళంలో పడిన ప్రతినిధి దాడి నిరోధం**

### **OAuth ప్రాక్సీ భద్రత**

**దాడి నివారణ నియంత్రణలు:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**అమలు అవసరాలు:**
- **క్లయింట్ నమోదు**: ముందస్తు నమోదు లేదా Client ID Metadata
  Documentsకు ప్రాధాన్యత ఇవ్వండి; Dynamic Client Registrationను అనుకూలత కోసం ప్రత్యామ్నాయంగా మాత్రమే పరిగణించండి
- **వినియోగదారు సమ్మతి ధృవీకరణ**: స్థిరమైన మూడవ-పక్ష క్లయింట్ IDను ఉపయోగించే
  MCP ప్రాక్సీలు ఆథరైజేషన్‌ను ఫార్వర్డ్ చేసే ముందు ప్రతి క్లయింట్ నుంచి సమ్మతి పొందాలి
- **దారిమళ్లింపు URI ధృవీకరణ**: దారిమళ్లింపు గమ్యస్థానాలను కఠినమైన అనుమతి-జాబితా ఆధారంగా ధృవీకరించండి
- **ఆథరైజేషన్ కోడ్ రక్షణ**: ఒక్కసారి మాత్రమే వినియోగాన్ని అమలు చేసే, తక్కువ జీవితకాలం గల కోడ్‌లు
- **క్లయింట్ గుర్తింపు ధృవీకరణ**: క్లయింట్ ఆధారాలు మరియు మెటాడేటాను బలంగా ధృవీకరించడం

## 6. **టూల్ అమలు భద్రత**

### **సాండ్‌బాక్సింగ్ మరియు ఐసోలేషన్**

**కంటైనర్ ఆధారిత ఐసోలేషన్:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**ప్రాసెస్ ఐసోలేషన్:**
- **ప్రత్యేక ప్రాసెస్ సందర్భాలు**: ప్రతి టూల్ అమలును ఐసోలేట్ చేసిన ప్రాసెస్ స్థలంలో నిర్వహించండి
- **ప్రాసెస్‌ల మధ్య కమ్యూనికేషన్**: ధృవీకరణతో కూడిన సురక్షిత IPC విధానాలు
- **ప్రాసెస్ పర్యవేక్షణ**: రన్‌టైమ్ ప్రవర్తన విశ్లేషణ మరియు అసాధారణతల గుర్తింపు
- **రిసోర్స్ పరిమితుల అమలు**: CPU, మెమరీ, మరియు I/O ఆపరేషన్‌లపై కఠిన పరిమితులు

### **కనిష్ట ప్రత్యేకాధికార అమలు**

**అనుమతుల నిర్వహణ:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **సరఫరా శృంఖల భద్రతా నియంత్రణలు**

**పరిష్కరించబడే OWASP MCP ప్రమాదం**: [MCP04 - సాఫ్ట్‌వేర్ సరఫరా శృంఖల దాడులు మరియు డిపెండెన్సీ తారుమారు](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **డిపెండెన్సీ ధృవీకరణ**

**సమగ్ర కాంపోనెంట్ భద్రత:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **నిరంతర పర్యవేక్షణ**

**సరఫరా శృంఖల ముప్పుల గుర్తింపు:**
- **డిపెండెన్సీల ఆరోగ్య పర్యవేక్షణ**: భద్రతా సమస్యల కోసం అన్ని డిపెండెన్సీలను నిరంతరం అంచనా వేయడం
- **ముప్పు సమాచార అనుసంధానం**: కొత్తగా వెలువడే సరఫరా శృంఖల ముప్పులపై నిజ-సమయ నవీకరణలు
- **ప్రవర్తనా విశ్లేషణ**: బాహ్య కాంపోనెంట్‌లలో అసాధారణ ప్రవర్తనను గుర్తించడం
- **స్వయంచాలక ప్రతిస్పందన**: రాజీ పడిన కాంపోనెంట్‌లను వెంటనే నిర్బంధించడం

## 8. **పర్యవేక్షణ మరియు గుర్తింపు నియంత్రణలు**

**పరిష్కరించబడే OWASP MCP ప్రమాదం**: [MCP08 - ఆడిట్ మరియు టెలిమెట్రీ లేకపోవడం](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **భద్రతా సమాచారం మరియు ఈవెంట్ నిర్వహణ (SIEM)**

**సమగ్ర లాగింగ్ వ్యూహం:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **నిజ-సమయ ముప్పు గుర్తింపు**

**ప్రవర్తనా విశ్లేషణలు:**
- **వినియోగదారు ప్రవర్తనా విశ్లేషణలు (UBA)**: అసాధారణ వినియోగదారు యాక్సెస్ నమూనాలను గుర్తించడం
- **ఎంటిటీ ప్రవర్తనా విశ్లేషణలు (EBA)**: MCP సర్వర్ మరియు టూల్ ప్రవర్తనను పర్యవేక్షించడం
- **మెషీన్ లెర్నింగ్ క్రమరాహిత్య గుర్తింపు**: AI ఆధారిత భద్రతా ముప్పుల గుర్తింపు
- **ముప్పు సమాచారం పరస్పర సంబంధీకరణ**: గమనించిన కార్యకలాపాలను తెలిసిన దాడి నమూనాలతో సరిపోల్చడం

## 9. **సంఘటన ప్రతిస్పందన మరియు పునరుద్ధరణ**

### **స్వయంచాలక ప్రతిస్పందన సామర్థ్యాలు**

**తక్షణ ప్రతిస్పందన చర్యలు:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **ఫోరెన్సిక్ సామర్థ్యాలు**

**దర్యాప్తుకు మద్దతు:**
- **ఆడిట్ ట్రయిల్‌ను భద్రపరచడం**: క్రిప్టోగ్రాఫిక్ సమగ్రతతో మార్చలేని లాగింగ్
- **సాక్ష్యాల సేకరణ**: సంబంధిత భద్రతా ఆర్టిఫాక్ట్‌లను స్వయంచాలకంగా సేకరించడం
- **కాలక్రమ పునర్నిర్మాణం**: భద్రతా సంఘటనలకు దారితీసిన ఘటనల వివరణాత్మక క్రమం
- **ప్రభావ అంచనా**: చొరబాటు పరిధి మరియు డేటా బహిర్గతం అంచనా

## **భద్రతా నిర్మాణంలోని కీలక సూత్రాలు**

### **బహుళ-పొరల రక్షణ**
- **బహుళ భద్రతా పొరలు**: భద్రతా నిర్మాణంలో వైఫల్యానికి ఒకే కేంద్రం ఉండదు
- **అదనపు నియంత్రణలు**: కీలక విధుల కోసం పరస్పరం అతివ్యాప్తి చెందే భద్రతా చర్యలు
- **వైఫల్య సమయంలోనూ సురక్షితంగా ఉండే విధానాలు**: సిస్టమ్‌లు లోపాలు లేదా దాడులను ఎదుర్కొన్నప్పుడు సురక్షిత డిఫాల్ట్‌లు

### **జీరో ట్రస్ట్ అమలు**
- **ఎప్పుడూ నమ్మవద్దు, ఎల్లప్పుడూ ధృవీకరించండి**: అన్ని ఎంటిటీలు మరియు అభ్యర్థనలను నిరంతరం ధృవీకరించడం
- **కనిష్ట ప్రివిలేజ్ సూత్రం**: అన్ని భాగాలకు కనీస యాక్సెస్ హక్కులు
- **మైక్రో-సెగ్మెంటేషన్**: సూక్ష్మమైన నెట్‌వర్క్ మరియు యాక్సెస్ నియంత్రణలు

### **నిరంతర భద్రతా పరిణామం**
- **ముప్పుల పరిస్థితులకు అనుగుణంగా మారడం**: కొత్తగా ఉద్భవించే ముప్పులను ఎదుర్కొనేందుకు క్రమం తప్పని నవీకరణలు
- **భద్రతా నియంత్రణల ప్రభావశీలత**: నియంత్రణలను నిరంతరం మూల్యాంకనం చేసి మెరుగుపరచడం
- **స్పెసిఫికేషన్‌కు అనుగుణత**: పరిణామం చెందుతున్న MCP భద్రతా ప్రమాణాలకు అనుగుణంగా ఉండడం

---

## **అమలు వనరులు**

### **అధికారిక MCP డాక్యుమెంటేషన్**
- [MCP స్పెసిఫికేషన్ (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP భద్రతకు సంబంధించిన ఉత్తమ పద్ధతులు](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP ఆథరైజేషన్ స్పెసిఫికేషన్](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP భద్రతా వనరులు**
- [OWASP MCP Azure భద్రతా మార్గదర్శి](https://microsoft.github.io/mcp-azure-security-guide/) - Azure అమలుతో కూడిన సమగ్ర OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - అధికారిక OWASP MCP భద్రతా ప్రమాదాలు
- [MCP భద్రతా సమ్మిట్ వర్క్‌షాప్ (షెర్పా)](https://azure-samples.github.io/sherpa/) - Azureలో MCP కోసం ప్రాయోగిక భద్రతా శిక్షణ

### **Microsoft భద్రతా పరిష్కారాలు**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **భద్రతా ప్రమాణాలు**
- [OAuth 2.0 భద్రతకు సంబంధించిన ఉత్తమ పద్ధతులు (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [పెద్ద భాషా నమూనాల కోసం OWASP Top 10](https://genai.owasp.org/)
- [NIST సైబర్‌భద్రతా ఫ్రేమ్‌వర్క్](https://www.nist.gov/cyberframework)

---

> **ముఖ్యమైనది:** ఈ భద్రతా నియంత్రణలు MCP స్పెసిఫికేషన్‌ను ప్రతిబింబిస్తాయి
> `2026-07-28`. ప్రమాణాలు నిరంతరం పరిణామం చెందుతున్నందున, ఎల్లప్పుడూ
> [ప్రస్తుత అధికారిక డాక్యుమెంటేషన్‌ను](https://modelcontextprotocol.io/specification/2026-07-28/)
> ధృవీకరించండి.

## సారాంశం

ప్రతి ట్రస్ట్ సరిహద్దుకు నియంత్రణలను ఎంచుకుని, ఆపై అమలును ధృవీకరించండి;
ఉదాహరణ విధాన జాబితాలు నియంత్రణలను అమలు చేయడానికి ప్రత్యామ్నాయం కావు.

## తర్వాత ఏమిటి

- మునుపటి పాఠం: [MCP భద్రతకు సంబంధించిన ఉత్తమ పద్ధతులు](./mcp-security-best-practices.md)
- తిరిగి వెళ్లండి: [భద్రతా పాఠం](./README.md)
- ప్రధాన ప్రయాణాన్ని కొనసాగించండి: [సరళమైన ప్రామాణీకరణ](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->