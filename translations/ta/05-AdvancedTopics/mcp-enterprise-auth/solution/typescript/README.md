# Enterprise அங்கீகார ஆய்வகம்: TypeScript தீர்வு

> இந்தப் பாடம் இலக்காகக் கொண்டது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

இந்தப் பதிப்பு, ஆய்வகத்தின் முக்கிய ஒப்பந்தத்தைச் செயல்முறைக்குள் இயக்குகிறது; அதே உள்ளூர் வழங்குநர்கள்,
audience-கள் மற்றும் client ID-களைப் பயன்படுத்துகிறது; அவை [Python தீர்விலும் உள்ளன](../python/README.md). இதற்கு
MCP போக்குவரத்தை அல்லாமல் டோக்கன் வழங்கல் மற்றும் சரிபார்ப்புகளை உள்ளடக்குவதால், MCP SDK தேவையில்லை. ஒவ்வொரு இயக்கத்திலும் கையொப்பமிடும் விசைகள் உருவாக்கப்படுகின்றன; எனவே களஞ்சியத்தில்
எந்த விசைகளும்
இருப்பதில்லை.

## முன்தேவைகள்

- Node.js 26.14.0
- மேக வளங்கள், கணக்குகள் அல்லது பிணைய அணுகல் தேவையில்லை

## இயக்குவது

இந்தக் கோப்புறையிலிருந்து இயக்கவும்:

```powershell
npm ci
npm run build
npm test
```

எதிர்பார்க்கவும் `tests 13`, `pass 13`ம், மற்றும் `fail 0`. ஒவ்வொரு சூழ்நிலையின்
டோக்கன் இல்லாத சுருக்கத்தை அச்சிட, இயக்கவும் `npm start`.

## சோதனைகள் எதை நிரூபிக்கின்றன

ஒவ்வொரு சோதனையும் தணிக்கையுடன் முடிவடைகிறது; அது `src/audit.ts`ஒவ்வொரு வழங்கப்பட்ட அல்லது ஏற்கப்பட்ட டோக்கனையும் சரிபார்க்கிறது
மேலும் அணுகல் எதுவும் விரிவடையவில்லை என்பதை உறுதிசெய்கிறது. நிறுத்தப்பட வேண்டிய ஒரு செயலோட்டத்தில்
டோக்கன் பதிலும் கருவி முடிவும் இருக்காது.

| அளவுகோல் | சோதனை |
| --- | --- |
| ID-JAG பரிமாற்றத்தில் மூன்று தனித்துவமான audience மதிப்புகள்; MCP சேவையகம் ID-JAG-ஐ நிராகரிக்கிறது | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| client credentials டோக்கனில் பயனர் பொருள் இல்லை; மேலும் அது பயனர் ஒப்படைத்த கருவியை அழைக்க முடியாது | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| தவறான audience கொண்ட டோக்கன் நிராகரிக்கப்படுகிறது; சரியான audience கொண்ட கட்டுப்பாட்டு டோக்கன் ஏற்கப்படுகிறது | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA விளம்பரப்படுத்தப்படாதபோது பயனர் ஒப்படைப்புக்குத் திரும்புகிறது | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA கட்டாயமாக்கப்பட்டிருக்கும்போது அல்லது மாற்று வழி இல்லாதபோது சரியான தோல்வி | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207-இல் `iss` பொருந்தாமை ஏற்பட்டால், எந்த டோக்கன் கோரிக்கையும் விடுப்பதற்கு முன்பே கிளையண்ட் நிறுத்தப்படுகிறது | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| நிராகரிக்கப்பட்ட புதுப்பிப்பு டோக்கன், அதே scope-களுடன் மீண்டும் அங்கீகரிக்க வழிவகுக்கிறது | `handles a declined refresh token by re-authorizing with the same scopes` |
| இல்லை `offline_access` AS அதை பட்டியலிடாவிட்டால் கோரிக்கை விடுக்கப்படாது | `doesn't ask for offline_access when the AS doesn't list it` |
| புதுப்பிப்பு ஒருபோதும் scope-களைச் சேர்க்காது | `never lets a refresh add scopes` |
| SEP-2351 வரிசையில் பாதையைக் கொண்ட metadata URL-கள் | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| சான்றுகள் வழங்குநரின் அடிப்படையில் விசைப்படுத்தப்படுகின்றன | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE உடனான பயனர் ஒப்படைப்பு, `resource`, மற்றும் கூடுதல் அங்கீகார நிலை | `user delegation steps up to notes:write and acts for Alice` |

நீங்கள் `iss` ஒப்பீட்டை `checkAuthorizationResponse` இலிருந்து
`src/client.ts`நீக்கினால், இரண்டு RFC 9207 சோதனைகளும் தோல்வியடையும்.

## இந்தப் பதிப்பு மீண்டும் உள்ளடக்காதவை

Python ஆய்வகத்திலும் இவை உள்ளன; இந்தப் பதிப்பில் இல்லை:

- fixtures-க்கு எதிராக MCP Python SDK அங்கீகார வழங்குநர்களைச் சோதிப்பது
- சேவையகம் நகர்ந்த பிறகு CIMD மற்றும் DCR பதிவுசெய்தல், மேலும் DCR `application_type`
- ID-JAG உரிமைகோரல் மீறல்கள் மற்றும் IdP குழுக் கொள்கைக்கான அட்டவணைகள்
- பொருந்தாத `Mcp-Method` அல்லது `Mcp-Name` தலைப்புகள். அவற்றை
  வள சேவையகம் சரிபார்க்கிறது; ஆனால் இந்தப் பதிப்பில் எந்தச் சோதனையும் பொருந்தாமையை அனுப்புவதில்லை.
- உரையாடல் பதிவு மற்றும் README ஒத்திசைவுச் சரிபார்ப்புகள்

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->