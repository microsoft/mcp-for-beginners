# MCP భద్రతా నియంత్రణలు

ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**స్థాయి:** అధునాతన సూచన. **అంచనా సమయం:** 40 నిమిషాలు, సెటప్ సమయం మినహా.

**ముందస్తు అవసరాలు:** ముందుగా పూర్తి చేయండి [భద్రతా పాఠాన్ని](./README.md) మరియు
[భద్రతా ఉత్తమ పద్ధతుల సూచనను](./mcp-security-best-practices.md) పూర్తి చేయండి.
టోకెన్ యొక్క **ఆడియన్స్** అది ఉద్దేశించిన సేవను గుర్తిస్తుంది; **స్కోప్** ఒక
అనుమతించబడిన ఆపరేషన్‌ను పేర్కొంటుంది. దిగువన ఉపయోగించిన OAuth మరియు అభ్యర్థన-మోడల్ పదాలను [అధునాతన పదాలు](./README.md#terms-for-the-advanced-references)
నిర్వచిస్తాయి. YAML బ్లాక్‌లు
ఉదాహరణ విధానాలు మాత్రమే; అమలు చేయదగిన కాన్ఫిగరేషన్‌లు కావు.

## అభ్యాస లక్ష్యాలు

ఈ సూచనను చదివిన తర్వాత, మీరు చేయగలిగేవి:

- అభ్యర్థించిన ఆపరేషన్‌ను అధీకరణ, స్థితి, కంటెంట్ నిర్వహణ నియంత్రణలతో అనుసంధానించడం.
- ఒక నియంత్రణ ఏమి చేస్తుందో, ఇంకా దేనిని స్వతంత్రంగా ధృవీకరించాలో గుర్తించడం.

## నియంత్రణలను ఉపయోగించడం

ప్రాథమిక సమీక్ష కోసం, 1–4 విభాగాలను చదవండి: అభ్యర్థన అధీకరణ, టోకెన్‌లు, స్థితి,
మరియు విశ్వసనీయంకాని కంటెంట్. ఒక వాస్తవ ఆపరేషన్‌ను ఎంచుకుని, దాన్ని పిలిచేవారు,
వనరు, అవసరమైన అనుమతి, ధృవీకరణ విఫలమైనప్పుడు ఏమి జరుగుతుందో నమోదు చేయండి.
5–9 విభాగాలు మరింత సంక్లిష్టమైన వ్యవస్థల కోసం అదనపు ప్రాక్సీ, ఐసోలేషన్, సరఫరా-గొలుసు, కార్యకలాపాల
నియంత్రణలను వివరిస్తాయి.

**పరిశీలించండి:** ఒక పిలిచేవారికి చెల్లుబాటు అయ్యే టోకెన్ ఉంది, అలాగే మరొక వినియోగదారునికి చెందిన హ్యాండిల్ ఉంది.
సర్వర్ ఆ వినియోగదారుని డేటాను తిరిగి ఇవ్వగలదా? కాదు. ప్రామాణీకరించబడిన
పిలిచేవారికి ఆ హ్యాండిల్‌ను ఉపయోగించే అధికారం ఉందో అది తప్పనిసరిగా తనిఖీ చేయాలి; ఊహించలేని హ్యాండిల్ ఉండటం
యాజమాన్యానికి రుజువు కాదు. ఉదాహరణ YAML‌ను ఉత్పత్తి కాన్ఫిగరేషన్‌లోకి కాపీ చేయవద్దు.

> **ప్రస్తుత ప్రమాణం:** ఈ పత్రం దీనిని అనుసరిస్తుంది
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> మరియు అధికారిక
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

ఈ నియంత్రణలతో పాటు [ప్రస్తుత అధీకరణ అవసరాలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
మరియు మాడ్యూల్‌లోని [అభ్యర్థన-మోడల్ మరియు OAuth తనిఖీ జాబితాను](./README.md#secure-the-current-request-model)
ఉపయోగించండి. అమలు చేయదగిన [అధీకరణ నమూనా](./samples/cimd-dcr-auth/README.md)
ఆధునిక HTTP సర్వింగ్‌తో SDK 2.4.0ను ఉపయోగిస్తుంది.

## అభ్యర్థన సరిహద్దులు

ప్రతి POST అభ్యర్థనను విడిగా అధీకరించండి. ప్రతి అభ్యర్థనకు కేటాయించిన `_meta`
ఫీల్డ్‌లు మరియు సరిపోలే `MCP-Protocol-Version`, `Mcp-Method`తో పాటు వర్తించే
`Mcp-Name` హెడర్‌లు అవసరం. వీటిని ధృవీకరించండి: `Host` మరియు అందుబాటులో ఉన్న `Origin`,
ప్రాక్సీ వెనుక ఉన్నప్పుడు కూడా; స్పష్టంగా విశ్వసనీయమైన ప్రాక్సీ నుంచే ఫార్వార్డ్ చేయబడిన హెడర్‌లను నమ్మండి.
MCPలో ప్రారంభ హ్యాండ్‌షేక్, సెషన్ ID, GET ఈవెంట్ ఎండ్‌పాయింట్ లేదా
సెషన్ అంతటా వర్తించే అనుమతి మంజూరు ఉండదు `2026-07-28`.

ఉపయోగించండి `server/discover` సామర్థ్యాల కోసం. పిలిచేవారిపై ఆధారపడే కాష్ చేసిన ఫలితాలను
ప్రైవేట్‌గా ఉంచండి (`cacheScope: "private"`); `ttlMs` ఇది తాజాదనానికి సూచన మాత్రమే; అనుమతిని
దాటవేయడానికి కాదు. ఫలితాలు `resultType`ను ఉపయోగిస్తాయి; MRTR మళ్లీ ప్రయత్నాల్లో
`inputResponses` మరియు అపారదర్శక `requestState` వస్తాయి; అసలు కాల్‌కు చేసినట్లే వాటికీ అధీకరణ తనిఖీలు అవసరం.
సున్నితమైన స్థితిని మార్పులు, వేర్వేరు వినియోగదారుల మధ్య పునర్వినియోగం, గడువు ముగియడం, మళ్లీ పంపడం నుండి రక్షించండి.
విరుద్ధమైన

మోడల్ కాంటెక్స్ట్ ప్రోటోకాల్ (MCP) సాంప్రదాయ సాఫ్ట్‌వేర్ భద్రతతో పాటు AI-ప్రత్యేక ముప్పులను కూడా పరిష్కరించే మెరుగైన భద్రతా నియంత్రణలతో గణనీయంగా పరిపక్వమైంది. OWASP MCP Top 10 ఫ్రేమ్‌వర్క్‌కు అనుగుణమైన సురక్షిత MCP అమలుల కోసం ఈ పత్రం సమగ్ర భద్రతా నియంత్రణలను అందిస్తుంది.

## 🏔️ ప్రత్యక్ష భద్రతా శిక్షణ

ఆచరణాత్మక, ప్రత్యక్ష భద్రతా అమలు అనుభవం కోసం, మేము ఈ కార్యక్రమాన్ని సిఫార్సు చేస్తున్నాము: **[MCP Security Summit Workshop (షెర్పా)](https://azure-samples.github.io/sherpa/)** — “లోపభూయిష్టం → దాడి → సరిచేయడం → ధృవీకరించడం” పద్ధతిలో Azureలో MCP సర్వర్‌లను సురక్షితం చేసే సమగ్ర మార్గదర్శక యాత్ర.

ఈ పత్రంలోని అన్ని భద్రతా నియంత్రణలు దీనికి అనుగుణంగా ఉంటాయి: **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, ఇది OWASP MCP Top 10 ప్రమాదాల కోసం సూచన నిర్మాణాలు, Azure-ప్రత్యేక అమలు మార్గదర్శకాలను అందిస్తుంది.

## **తప్పనిసరి భద్రతా అవసరాలు**

### **MCP స్పెసిఫికేషన్‌లోని కీలక నిషేధాలు:**

> **నిషేధించబడింది**: MCP సర్వర్‌లు **తప్పనిసరిగా చేయకూడదు** MCP సర్వర్ కోసం స్పష్టంగా జారీ చేయని ఏ టోకెన్‌నైనా స్వీకరించడం
>
> **నిషేధించబడింది**: MCP సర్వర్‌లు **తప్పనిసరిగా చేయకూడదు** స్టేట్ హ్యాండిల్ కలిగి ఉండటాన్నే ప్రామాణీకరణగా పరిగణించడం
>
> **తప్పనిసరి**: అధీకరణను అమలు చేసే MCP సర్వర్‌లు **తప్పనిసరిగా** అన్ని ఇన్‌బౌండ్ అభ్యర్థనలను ధృవీకరించాలి
>
> **తప్పనిసరి**: స్థిరమైన మూడవ పక్ష క్లయింట్ IDని ఉపయోగించే MCP ప్రాక్సీ సర్వర్‌లు
> **తప్పనిసరిగా** అధీకరణను ఫార్వార్డ్ చేయడానికి ముందు ప్రతి MCP క్లయింట్ నుండి సమ్మతి పొందాలి

---

## 1. **ప్రామాణీకరణ మరియు అధీకరణ నియంత్రణలు**

### **బాహ్య గుర్తింపు ప్రదాత సమీకరణ**

**MCP స్పెసిఫికేషన్ `2026-07-28`** MCP సర్వర్‌లకు అప్పగించడానికి అనుమతిస్తుంది
బాహ్య గుర్తింపు ప్రదాతలకు ప్రామాణీకరణను అప్పగించవచ్చు. HTTP
రవాణాల కోసం అధీకరణ ప్రతి అభ్యర్థనకు విడిగా మూల్యాంకనం చేయబడుతుంది; స్థానిక stdio సర్వర్‌లు ఆధారాలను
తమ పరిసరాల నుంచి పొందుతాయి.

**పరిష్కరించే OWASP MCP ప్రమాదం**: [MCP07 - సరిపోని ప్రామాణీకరణ మరియు అధీకరణ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**భద్రతా ప్రయోజనాలు:**
1. **కస్టమ్ ప్రామాణీకరణ ప్రమాదాలను తగ్గిస్తుంది**: గుర్తింపు ప్రదాతను మీరే అమలు చేయాల్సిన అవసరాన్ని తప్పిస్తుంది; అయినా మీ సర్వర్ టోకెన్‌లను ధృవీకరించి అనుమతులను అమలు చేయాలి
2. **ఎంటర్‌ప్రైజ్-స్థాయి భద్రత**: అధునాతన భద్రతా లక్షణాలతో Microsoft Entra ID వంటి స్థిరపడిన గుర్తింపు ప్రదాతలను ఉపయోగిస్తుంది
3. **కేంద్రీకృత గుర్తింపు నిర్వహణ**: వినియోగదారు జీవితచక్ర నిర్వహణ, యాక్సెస్ నియంత్రణ, అనుగుణత ఆడిటింగ్‌ను సులభతరం చేస్తుంది
4. **బహుళ-కారక ప్రామాణీకరణ**: ఎంటర్‌ప్రైజ్ గుర్తింపు ప్రదాతల MFA సామర్థ్యాలను వారసత్వంగా పొందుతుంది
5. **షరతులతో కూడిన యాక్సెస్ విధానాలు**: ప్రమాద-ఆధారిత యాక్సెస్ నియంత్రణలు, అనుకూల ప్రామాణీకరణ ప్రయోజనాలను పొందుతుంది

**అమలు అవసరాలు:**
- **క్లయింట్ నమోదు**: Client ID Metadata Documents లేదా
  ముందస్తు నమోదుకు ప్రాధాన్యత ఇవ్వండి; అనుకూలత కోసం మాత్రమే పాత Dynamic Client Registrationను ఉపయోగించండి
  అనుకూలత
- **టోకెన్ ఆడియన్స్ ధృవీకరణ**: అన్ని టోకెన్‌లు MCP సర్వర్ కోసం స్పష్టంగా జారీ అయ్యాయని ధృవీకరించండి
- **జారీదారు ధృవీకరణ**: టోకెన్ జారీదారు ఆశించిన గుర్తింపు ప్రదాతతో సరిపోతున్నాడో ధృవీకరించండి
- **సంతకం ధృవీకరణ**: టోకెన్ సమగ్రతను క్రిప్టోగ్రాఫిక్‌గా ధృవీకరించండి
- **గడువు అమలు**: టోకెన్ జీవితకాల పరిమితులను కఠినంగా అమలు చేయండి
- **స్కోప్ ధృవీకరణ**: అభ్యర్థించిన ఆపరేషన్‌లకు తగిన అనుమతులు టోకెన్‌లలో ఉన్నాయని నిర్ధారించండి
- **డిస్కవరీ**: RFC 9728 Protected Resource Metadataను ప్రచురించి, దాని
  URLను `WWW-Authenticate`గా ప్రకటించండి; అధీకరణ సర్వర్ మెటాడేటాను
  ధృవీకరించని టోకెన్ నుంచి కాకుండా వనరు నుంచే కనుగొనండి
- **అధీకరణ కోడ్ ప్రవాహం**: PKCEని తప్పనిసరి చేయండి **S256**, ఖచ్చితమైన రీడైరెక్ట్ URIలు, అలాగే
  RFC 8707 `resource` ను అధీకరణ మరియు టోకెన్ అభ్యర్థనలు రెండింటిలోనూ ఉపయోగించండి
- **ప్రతిస్పందన జారీదారు**: RFC 9207 ఉన్నట్లయితే దానిని `iss` జారీదారుతో ఖచ్చితంగా సరిపోల్చండి
  ప్రకటన లేకపోయినా, రీడైరెక్ట్‌కు ముందు నమోదు చేసిన దానితో పోల్చండి; అది లేనప్పుడు తిరస్కరించండి
  సర్వర్ మద్దతు ఉందని ప్రకటించినట్లయితే, కోడ్‌ను మార్పిడి చేయడానికి ముందే అది లేదని తిరస్కరించండి
- **ఆధారాల బంధనం**: నమోదులు, టోకెన్‌లను జారీదారు ఆధారంగా నిల్వ చేయండి;
  అధీకరణ సర్వర్‌ను మార్చేటప్పుడు కొత్త నమోదు పొందండి
- **మెటాడేటా పొందడం**: CIMDను అమలు చేయండి/OAuth బయటికెళ్లే అభ్యర్థనల అనుమతించిన జాబితాలు, పరిష్కరించిన చిరునామాల
  ధృవీకరణ, రీడైరెక్ట్‌ల మళ్లీ ధృవీకరణ, పరిమాణం మరియు/సమయ పరిమితులను అమలు చేసి SSRFను నిరోధించండి

### **అధీకరణ తర్క భద్రత**

**కీలక నియంత్రణలు:**
- **సమగ్ర అధీకరణ ఆడిట్‌లు**: అన్ని అధీకరణ నిర్ణయ బిందువులపై క్రమమైన భద్రతా సమీక్షలు
- **సురక్షిత వైఫల్య డిఫాల్ట్‌లు**: అధీకరణ తర్కం ఖచ్చితమైన నిర్ణయం తీసుకోలేనప్పుడు యాక్సెస్‌ను నిరాకరించండి
- **అనుమతి సరిహద్దులు**: వేర్వేరు ప్రత్యేక హక్కుల స్థాయులు, వనరు యాక్సెస్‌ల మధ్య స్పష్టమైన విభజన
- **ఆడిట్ లాగింగ్**: భద్రతా పర్యవేక్షణ కోసం అన్ని అధీకరణ నిర్ణయాలను సంపూర్ణంగా లాగ్ చేయడం
- **క్రమమైన యాక్సెస్ సమీక్షలు**: వినియోగదారు అనుమతులు, ప్రత్యేక హక్కుల కేటాయింపులను క్రమానుగతంగా ధృవీకరించడం

## 2. **టోకెన్ భద్రత మరియు పాస్‌త్రూ నిరోధం**

**పరిష్కరించే OWASP MCP ప్రమాదం**: [MCP01 - టోకెన్ దుర్వినియోగం మరియు రహస్యాల బహిర్గతం](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **టోకెన్ పాస్‌త్రూ నిరోధం**

**టోకెన్ పాస్‌త్రూ స్పష్టంగా నిషేధించబడింది** కీలక భద్రతా ప్రమాదాల కారణంగా MCP Authorization Specificationలో:

**పరిష్కరించే భద్రతా ప్రమాదాలు:**
- **నియంత్రణలను తప్పించుకోవడం**: రేట్ లిమిటింగ్, అభ్యర్థన ధృవీకరణ, ట్రాఫిక్ పర్యవేక్షణ వంటి అవసరమైన భద్రతా నియంత్రణలను తప్పించుకుంటుంది
- **జవాబుదారీతన ప్రమాదం**: ఏ క్లయింట్, మధ్యవర్తి చర్య చేశారో అస్పష్టం చేసి, ఆడిట్ మరియు సంఘటన దర్యాప్తును కష్టతరం చేయవచ్చు
- **ప్రాక్సీ ఆధారిత డేటా వెలికితీత**: అనధికార డేటా యాక్సెస్ కోసం సర్వర్‌లను ప్రాక్సీలుగా ఉపయోగించేందుకు దుష్టులకి వీలు కల్పిస్తుంది
- **విశ్వాస సరిహద్దుల ఉల్లంఘన**: టోకెన్ మూలాలపై దిగువ సేవల విశ్వాస అంచనాలను భంగం చేస్తుంది
- **పార్శ్వ కదలిక**: అనేక సేవల్లో రాజీపడిన టోకెన్‌లు విస్తృత దాడులకు దోహదం చేస్తాయి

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
- **తక్కువ జీవితకాలం ఉన్న టోకెన్‌లు**: టోకెన్‌లను తరచుగా మార్చడం ద్వారా బహిర్గతమయ్యే వ్యవధిని తగ్గించండి
- **అవసరమైనప్పుడు జారీ చేయడం**: నిర్దిష్ట ఆపరేషన్‌ల కోసం అవసరమైనప్పుడే టోకెన్‌లను జారీ చేయండి
- **సురక్షిత నిల్వ**: హార్డ్‌వేర్ భద్రతా మాడ్యూళ్లను (HSMలు) లేదా సురక్షిత కీ వాల్ట్‌లను ఉపయోగించండి
- **టోకెన్ బంధనం**: ఉద్దేశించిన MCP కోసం టోకెన్ ఆడియన్స్, జారీదారును ధృవీకరించండి
  వనరు, క్లయింట్, ఆపరేషన్
- **పర్యవేక్షణ మరియు హెచ్చరికలు**: టోకెన్ దుర్వినియోగం లేదా అనధికార యాక్సెస్ నమూనాలను నిజ సమయంలో గుర్తించడం

## 3. **అప్లికేషన్ స్థితి భద్రతా నియంత్రణలు**

### **స్టేట్ హ్యాండిల్ హైజాకింగ్ నివారణ**

**పరిష్కరించే దాడి మార్గాలు:**
- **హ్యాండిల్‌ను ఊహించడం**: ఊహించదగిన ఐడెంటిఫయర్‌లు మరొక పిలిచేవారి స్థితిని బహిర్గతం చేస్తాయి
- **వేర్వేరు వినియోగదారుల మధ్య పునర్వినియోగం**: దొంగిలించిన హ్యాండిల్‌ను వేరే గుర్తింపుతో ఉపయోగించడం
- **పరోక్ష అధీకరణ**: హ్యాండిల్ కలిగి ఉండటాన్ని తప్పుగా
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

**రవాణా భద్రత:**
- **HTTPS అమలు**: దూరస్థ HTTP రవాణాల కోసం HTTPSను తప్పనిసరి చేయండి
- **ఆధారాల నిర్వహణ**: ప్రతి HTTP అభ్యర్థనలోనూ అధీకరణను పంపి ధృవీకరించండి
- **stdio ఐసోలేషన్**: ప్రాసెస్ ఐసోలేషన్,
  పరిసర ఆధారాల నియంత్రణల ద్వారా స్థానిక stdio సర్వర్‌లను రక్షించండి

### **స్టేట్‌ఫుల్ మరియు స్టేట్‌లెస్ పరిగణనలు**

MCP `2026-07-28` ప్రోటోకాల్ స్థాయిలో స్టేట్‌లెస్‌గా ఉంటుంది. అయినప్పటికీ అప్లికేషన్‌లు
ఒక టూల్ కాల్ నుంచి స్పష్టమైన హ్యాండిల్‌ను తిరిగి ఇచ్చి, తరువాతి కాల్‌లలో దానిని
సాధారణ ఆర్గ్యుమెంట్‌గా స్వీకరించడం ద్వారా స్థితిని నిర్వహించవచ్చు.

- ఏ ఒక్క రవాణా కనెక్షన్‌పై ఆధారపడకుండా స్థితిని నిల్వ చేయండి.
- సర్వర్ వైపు స్టేట్ హ్యాండిల్‌లను ప్రామాణీకరించిన ప్రిన్సిపల్‌తో బంధించండి.
- హ్యాండిల్‌ను పేరుగా పరిగణించండి; బేరర్ ఆధారంగా కాదు.
- గడువు ముగిసిన హ్యాండిల్‌ల కోసం గడువు, పునరుద్ధరణ ప్రవర్తనలను నిర్వచించండి.

## 4. **AI-ప్రత్యేక భద్రతా నియంత్రణలు**

**పరిష్కరించే OWASP MCP ప్రమాదాలు**:
- [MCP06 - ఉద్దేశ ప్రవాహాన్ని వక్రీకరించడం](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - టూల్ విషపూరితం](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - కమాండ్ ఇంజెక్షన్ మరియు అమలు](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **ప్రాంప్ట్ ఇంజెక్షన్ రక్షణ**

**Microsoft Prompt Shields సమీకరణ:**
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

- **ఇన్‌పుట్ ధృవీకరణ**: ఆర్గ్యుమెంట్‌లపై స్కీమాలు, వ్యాపార పరిమితులను అమలు చేయండి;
  టూల్ అవుట్‌పుట్, పొందిన కంటెంట్, మెటాడేటాను విశ్వసించరాని డేటాగా పరిగణించండి; వాటిని ఎప్పుడూ
  సూచనలుగా లేదా అధికారంగా పరిగణించవద్దు
- **కంటెంట్ సరిహద్దు నిర్వచనం**: సిస్టమ్ సూచనలు, వినియోగదారు కంటెంట్ మధ్య స్పష్టమైన విభజన
- **సూచనల క్రమశ్రేణి**: విరుద్ధమైన సూచనలకు సరైన ప్రాధాన్యత నియమాలు
- **అవుట్‌పుట్ పర్యవేక్షణ**: సంభావ్యంగా హానికరమైన లేదా తారుమారు చేయబడిన అవుట్‌పుట్‌లను గుర్తించడం

### **టూల్ విషపూరితాన్ని నిరోధించడం**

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
- **ఆమోద ప్రక్రియలు**: టూల్ మార్పులకు వినియోగదారు స్పష్టమైన సమ్మతి
- **వెనక్కి మార్చే సామర్థ్యాలు**: మునుపటి టూల్ సంచికలకు తిరిగి వెళ్లగల సామర్థ్యం
- **మార్పుల ఆడిటింగ్**: టూల్ నిర్వచన మార్పుల పూర్తి చరిత్ర
- **ప్రమాద అంచనా**: టూల్ భద్రతా స్థితిని స్వయంచాలకంగా మూల్యాంకనం చేయడం

## 5. **గందరగోళ ప్రతినిధి దాడి నివారణ**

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
  Documentsకు ప్రాధాన్యత ఇవ్వండి; Dynamic Client Registrationను అనుకూలత కోసం మాత్రమే ప్రత్యామ్నాయంగా పరిగణించండి
- **వినియోగదారు సమ్మతి ధృవీకరణ**: స్థిరమైన మూడవ పక్ష క్లయింట్‌ను ఉపయోగించే MCP ప్రాక్సీలు
  అధీకరణను ఫార్వార్డ్ చేయడానికి ముందు ప్రతి క్లయింట్ నుంచి సమ్మతి పొందాలి
- **రీడైరెక్ట్ URI ధృవీకరణ**: రీడైరెక్ట్ గమ్యస్థానాలను కఠినమైన అనుమతించిన జాబితా ఆధారంగా ధృవీకరించడం
- **అధీకరణ కోడ్ రక్షణ**: ఒక్కసారి మాత్రమే వినియోగించగల, తక్కువ జీవితకాలం ఉన్న కోడ్‌లు
- **క్లయింట్ గుర్తింపు ధృవీకరణ**: క్లయింట్ ఆధారాలు, మెటాడేటాను పటిష్ఠంగా ధృవీకరించడం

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
- **ప్రత్యేక ప్రాసెస్ సందర్భాలు**: ప్రతి టూల్ అమలును వేరుచేసిన ప్రాసెస్ స్థలంలో నిర్వహించడం
- **ప్రాసెస్‌ల మధ్య సంభాషణ**: ధృవీకరణతో కూడిన సురక్షిత IPC విధానాలు
- **ప్రాసెస్ పర్యవేక్షణ**: రన్‌టైమ్ ప్రవర్తన విశ్లేషణ, అసాధారణతల గుర్తింపు
- **వనరుల పరిమితులు**: CPU, మెమరీ, I/Oపై కఠిన పరిమితులు/ఆపరేషన్‌లు

### **కనిష్ఠ ప్రత్యేక హక్కు అమలు**

**అనుమతి నిర్వహణ:**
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

## 7. **సరఫరా గొలుసు భద్రతా నియంత్రణలు**

**పరిష్కరించే OWASP MCP ప్రమాదం**: [MCP04 - సాఫ్ట్‌వేర్ సరఫరా గొలుసు దాడులు మరియు డిపెండెన్సీ తారుమారు](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **డిపెండెన్సీ ధృవీకరణ**

**సమగ్ర భాగాల భద్రత:**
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

**సరఫరా గొలుసు ముప్పుల గుర్తింపు:**
- **డిపెండెన్సీ ఆరోగ్య పర్యవేక్షణ**: భద్రతా సమస్యల కోసం అన్ని డిపెండెన్సీలను నిరంతరం అంచనా వేయడం
- **ముప్పు సమాచార సమీకరణ**: ఉద్భవిస్తున్న సరఫరా గొలుసు ముప్పులపై నిజ-సమయ నవీకరణలు
- **ప్రవర్తనా విశ్లేషణ**: బాహ్య భాగాల్లో అసాధారణ ప్రవర్తనను గుర్తించడం
- **స్వయంచాలక ప్రతిస్పందన**: రాజీ పడిన భాగాలను తక్షణమే నిర్బంధించడం

## 8. **పర్యవేక్షణ మరియు గుర్తింపు నియంత్రణలు**

**పరిష్కరించే OWASP MCP ప్రమాదం**: [MCP08 - ఆడిట్ మరియు టెలిమెట్రీ లేకపోవడం](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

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
- **వినియోగదారు ప్రవర్తన విశ్లేషణలు (UBA)**: అసాధారణ వినియోగదారు యాక్సెస్ నమూనాల గుర్తింపు
- **ఎంటిటీ ప్రవర్తన విశ్లేషణలు (EBA)**: MCP సర్వర్ మరియు సాధనాల ప్రవర్తన పర్యవేక్షణ
- **మెషిన్ లెర్నింగ్ ద్వారా క్రమరాహిత్యాల గుర్తింపు**: AI ఆధారిత భద్రతా ముప్పుల గుర్తింపు
- **ముప్పు సమాచారంతో పరస్పర సంబంధం**: గమనించిన కార్యకలాపాలను తెలిసిన దాడి నమూనాలతో సరిపోల్చడం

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
- **సాక్ష్యాల సేకరణ**: సంబంధిత భద్రతా కళాఖండాలను స్వయంచాలకంగా సేకరించడం
- **కాలక్రమ పునర్నిర్మాణం**: భద్రతా సంఘటనలకు దారితీసిన సంఘటనల వివరణాత్మక క్రమం
- **ప్రభావ అంచనా**: చొరబాటు పరిధి మరియు డేటా బహిర్గతం అంచనా

## **భద్రతా నిర్మాణానికి సంబంధించిన ముఖ్య సూత్రాలు**

### **బహుళ-పొరల రక్షణ**
- **బహుళ భద్రతా పొరలు**: భద్రతా నిర్మాణంలో వైఫల్యానికి దారితీసే ఏకైక స్థానం ఉండదు
- **పునరావృత నియంత్రణలు**: ముఖ్యమైన విధుల కోసం ఒకదానిపై మరొకటి పనిచేసే భద్రతా చర్యలు
- **వైఫల్య-సురక్షిత యంత్రాంగాలు**: వ్యవస్థలు లోపాలు లేదా దాడులను ఎదుర్కొన్నప్పుడు సురక్షితమైన డిఫాల్ట్‌లు

### **జీరో ట్రస్ట్ అమలు**
- **ఎప్పుడూ నమ్మవద్దు, ఎల్లప్పుడూ ధృవీకరించండి**: అన్ని ఎంటిటీలు మరియు అభ్యర్థనలను నిరంతరం ధృవీకరించడం
- **కనీస అధికార సూత్రం**: అన్ని భాగాలకు కనిష్ఠ యాక్సెస్ హక్కులు
- **మైక్రో-సెగ్మెంటేషన్**: సూక్ష్మ స్థాయి నెట్‌వర్క్ మరియు యాక్సెస్ నియంత్రణలు

### **నిరంతర భద్రతా పరిణామం**
- **మారుతున్న ముప్పు పరిస్థితులకు అనుగుణంగా మారడం**: కొత్తగా ఉద్భవిస్తున్న ముప్పులను ఎదుర్కొనేందుకు క్రమం తప్పని నవీకరణలు
- **భద్రతా నియంత్రణల ప్రభావశీలత**: నియంత్రణలను నిరంతరం మూల్యాంకనం చేసి మెరుగుపరచడం
- **స్పెసిఫికేషన్‌కు అనుగుణంగా ఉండటం**: అభివృద్ధి చెందుతున్న MCP భద్రతా ప్రమాణాలకు అనుగుణంగా ఉండటం

---

## **అమలు వనరులు**

### **అధికారిక MCP డాక్యుమెంటేషన్**
- [MCP స్పెసిఫికేషన్ (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP భద్రతకు సంబంధించిన ఉత్తమ పద్ధతులు](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP ఆథరైజేషన్ స్పెసిఫికేషన్](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP భద్రతా వనరులు**
- [OWASP MCP Azure భద్రతా మార్గదర్శి](https://microsoft.github.io/mcp-azure-security-guide/) - Azure అమలుతో కూడిన సమగ్ర OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - అధికారిక OWASP MCP భద్రతా ప్రమాదాలు
- [MCP భద్రతా సదస్సు వర్క్‌షాప్ (షెర్పా)](https://azure-samples.github.io/sherpa/) - Azureలో MCP కోసం ఆచరణాత్మక భద్రతా శిక్షణ

### **Microsoft భద్రతా పరిష్కారాలు**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **భద్రతా ప్రమాణాలు**
- [OAuth 2.0 భద్రతకు సంబంధించిన ఉత్తమ పద్ధతులు (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [పెద్ద భాషా నమూనాల కోసం OWASP Top 10](https://genai.owasp.org/)
- [NIST సైబర్ భద్రతా ఫ్రేమ్‌వర్క్](https://www.nist.gov/cyberframework)

---

> **ముఖ్యమైనది:** ఈ భద్రతా నియంత్రణలు MCP Specification‌ను ప్రతిబింబిస్తాయి
> `2026-07-28`. ప్రమాణాలు మారుతూ ఉంటాయి కాబట్టి, ఎల్లప్పుడూ వీటిని తనిఖీ చేయండి:
> [ప్రస్తుత అధికారిక డాక్యుమెంటేషన్‌ను](https://modelcontextprotocol.io/specification/2026-07-28/)
> ప్రమాణాలు నిరంతరం అభివృద్ధి చెందుతున్నందున.

## సారాంశం

ప్రతి విశ్వాస సరిహద్దుకు తగిన నియంత్రణలను ఎంచుకుని, ఆపై అమలును ధృవీకరించండి;
ఉదాహరణ విధానాల జాబితాలు అమలు నియంత్రణకు ప్రత్యామ్నాయం కావు.

## తర్వాత ఏమిటి

- మునుపటి: [MCP భద్రతకు సంబంధించిన ఉత్తమ పద్ధతులు](./mcp-security-best-practices.md)
- తిరిగి వెళ్లండి: [భద్రతా పాఠం](./README.md)
- ప్రధాన మార్గాన్ని కొనసాగించండి: [సరళమైన ప్రామాణీకరణ](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->