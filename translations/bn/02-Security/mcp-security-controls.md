# MCP নিরাপত্তা নিয়ন্ত্রণসমূহ

এই পাঠটি লক্ষ্য করে [MCP Specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**স্তর:** উন্নততর রেফারেন্স। **আনুমানিক সময়:** সেটআপ বাদে ৪০ মিনিট।

**পূর্বশর্ত:** সম্পন্ন করুন [নিরাপত্তা পাঠ](./README.md) এবং
[নিরাপত্তার সর্বোত্তম অনুশীলনের রেফারেন্স](./mcp-security-best-practices.md) আগে।
কোনো টোকেনের **অডিয়েন্স** এর উদ্দেশ্যপ্রণোদিত পরিষেবাকে শনাক্ত করে; আর **স্কোপ** একটি
অনুমোদিত কার্যক্রমের নাম উল্লেখ করে। [উন্নত পরিভাষাগুলো](./README.md#terms-for-the-advanced-references)
নিচে ব্যবহৃত OAuth এবং অনুরোধ-মডেলের পরিভাষা সংজ্ঞায়িত করে। YAML ব্লকগুলো
উদাহরণমূলক নীতি, কার্যকরযোগ্য কনফিগারেশন নয়।

## শিক্ষণ-উদ্দেশ্য

এই রেফারেন্স পড়ার পর, আপনি পারবেন:

- অনুরোধকৃত কার্যক্রমকে অনুমোদন, স্টেট এবং কনটেন্ট পরিচালনার নিয়ন্ত্রণের সঙ্গে মেলাতে।
- কোনো নিয়ন্ত্রণ কী করে এবং কোন বিষয়গুলোর স্বাধীন যাচাই এখনও প্রয়োজন, তা শনাক্ত করতে।

## নিয়ন্ত্রণগুলো ব্যবহার করুন

প্রথম পর্যালোচনার জন্য, ১–৪ নম্বর বিভাগ পড়ুন: অনুরোধের অনুমোদন, টোকেন, স্টেট,
এবং অবিশ্বস্ত কনটেন্ট। একটি বাস্তব কার্যক্রম বেছে নিয়ে নথিভুক্ত করুন কে অনুরোধ করছে,
রিসোর্সটি কী, প্রয়োজনীয় অনুমতি কী এবং যাচাই ব্যর্থ হলে কী ঘটে।
৫–৯ নম্বর বিভাগে আরও জটিল সিস্টেমের জন্য অতিরিক্ত প্রক্সি, আইসোলেশন, সাপ্লাই-চেইন এবং কার্যক্রম-সংক্রান্ত
নিয়ন্ত্রণ রয়েছে।

**যাচাই করুন:** একজন অনুরোধকারীর বৈধ টোকেন আছে এবং সেটি অন্য ব্যবহারকারীর একটি হ্যান্ডেলের সঙ্গে সম্পর্কিত।
সার্ভার কি সেই ব্যবহারকারীর ডেটা ফেরত দিতে পারে? না। প্রমাণীকৃত
অনুরোধকারী হ্যান্ডেলটি ব্যবহার করার জন্য অনুমোদিত কি না, সার্ভারকে তা যাচাই করতে হবে; অনুমান করা কঠিন এমন হ্যান্ডেল মালিকানার প্রমাণ নয়।
উদাহরণমূলক YAML উৎপাদন পরিবেশের কনফিগারেশনে কপি করবেন না।

> **বর্তমান মান:** এই নথিটি প্রতিফলিত করে
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> এবং আনুষ্ঠানিক
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

ব্যবহার করুন [বর্তমান অনুমোদন-সংক্রান্ত প্রয়োজনীয়তা](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
এবং মডিউলের [অনুরোধ-মডেল ও OAuth যাচাইতালিকা](./README.md#secure-the-current-request-model)
এই নিয়ন্ত্রণগুলোর পাশাপাশি। কার্যকরযোগ্য [অনুমোদন নমুনা](./samples/cimd-dcr-auth/README.md)
আধুনিক HTTP পরিবেশন-ব্যবস্থাসহ SDK 2.4.0 ব্যবহার করে।

## অনুরোধের সীমানা

প্রতিটি POST অনুরোধ আলাদাভাবে অনুমোদন করুন। প্রতি-অনুরোধের সংরক্ষিত `_meta`
ক্ষেত্র এবং মিলে যাওয়া `MCP-Protocol-Version`, `Mcp-Method`ও প্রযোজ্য
`Mcp-Name` হেডার আবশ্যক করুন। যাচাই করুন `Host` এবং উপস্থিত `Origin`সহ, এমনকি একটি
প্রক্সির পেছনেও; ফরোয়ার্ড করা হেডার কেবল স্পষ্টভাবে বিশ্বস্ত প্রক্সি থেকেই বিশ্বাস করুন।
MCP-তে কোনো ইনিশিয়ালাইজেশন হ্যান্ডশেক, সেশন ID, GET ইভেন্ট এন্ডপয়েন্ট বা
সেশন-জুড়ে অনুমতি প্রদান নেই `2026-07-28`.

ব্যবহার করুন `server/discover` সক্ষমতার জন্য। অনুরোধকারীনির্ভর ক্যাশ করা ফলাফলগুলো
ব্যক্তিগত রাখুন (`cacheScope: "private"`); `ttlMs` এটি ডেটার সাম্প্রতিকতা নির্দেশ করে, অনুমোদন এড়িয়ে যাওয়ার অনুমতি নয়
। ফলাফল ব্যবহার করে `resultType`; MRTR পুনঃচেষ্টায় থাকে
`inputResponses` এবং অপরিচিত `requestState` এবং মূল কলের মতোই একই অনুমোদন
যাচাই প্রয়োজন। সংবেদনশীল স্টেটকে বিকৃতি,
ভিন্ন ব্যবহারকারীর পুনর্ব্যবহার, মেয়াদোত্তীর্ণ হওয়া এবং পুনরায় চালানো থেকে সুরক্ষিত রাখুন।

মডেল কনটেক্সট প্রোটোকল (MCP) প্রচলিত সফটওয়্যার নিরাপত্তা এবং AI-নির্দিষ্ট হুমকি—উভয় মোকাবিলায় উন্নত নিরাপত্তা নিয়ন্ত্রণসহ উল্লেখযোগ্যভাবে পরিণত হয়েছে। এই নথিতে OWASP MCP Top 10 কাঠামোর সঙ্গে সামঞ্জস্যপূর্ণ, নিরাপদ MCP বাস্তবায়নের জন্য বিস্তৃত নিরাপত্তা নিয়ন্ত্রণ দেওয়া হয়েছে।

## 🏔️ হাতে-কলমে নিরাপত্তা প্রশিক্ষণ

নিরাপত্তা বাস্তবায়নের ব্যবহারিক, হাতে-কলমে অভিজ্ঞতার জন্য আমরা সুপারিশ করি **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** — “দুর্বল → কাজে লাগানো → ঠিক করা → যাচাই করা” পদ্ধতিতে Azure-এ MCP সার্ভার সুরক্ষিত করার একটি বিস্তৃত নির্দেশিত অভিযান।

এই নথির সব নিরাপত্তা নিয়ন্ত্রণ সামঞ্জস্যপূর্ণ **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, এর সঙ্গে, যেখানে OWASP MCP Top 10 ঝুঁকির জন্য রেফারেন্স আর্কিটেকচার এবং Azure-নির্দিষ্ট বাস্তবায়ন নির্দেশনা রয়েছে।

## **বাধ্যতামূলক নিরাপত্তা আবশ্যকতা**

### **MCP স্পেসিফিকেশন থেকে গুরুত্বপূর্ণ নিষেধাজ্ঞা:**

> **নিষিদ্ধ**: MCP সার্ভারগুলো **কোনোভাবেই গ্রহণ করা যাবে না** এমন কোনো টোকেন, যা MCP সার্ভারের জন্য স্পষ্টভাবে ইস্যু করা হয়নি
>
> **নিষিদ্ধ**: MCP সার্ভারগুলো **কোনোভাবেই বিবেচনা করা যাবে না** স্টেট হ্যান্ডেলের দখলকে প্রমাণীকরণ হিসেবে
>
> **আবশ্যক**: অনুমোদন বাস্তবায়নকারী MCP সার্ভারগুলোকে **অবশ্যই** সমস্ত আগত অনুরোধ যাচাই করতে হবে
>
> **বাধ্যতামূলক**: স্থির তৃতীয়-পক্ষের ক্লায়েন্ট ID ব্যবহারকারী MCP প্রক্সি সার্ভারগুলোকে
> **অবশ্যই** অনুমোদন ফরোয়ার্ড করার আগে প্রতিটি MCP ক্লায়েন্টের সম্মতি নিতে হবে

---

## 1. **প্রমাণীকরণ ও অনুমোদন নিয়ন্ত্রণ**

### **বহিঃস্থ পরিচয় প্রদানকারী সংস্থার সমন্বয়**

**MCP স্পেসিফিকেশন `2026-07-28`** MCP সার্ভারগুলোকে অর্পণ করার অনুমতি দেয়
বহিঃস্থ পরিচয় প্রদানকারী সংস্থার কাছে প্রমাণীকরণ। HTTP
ট্রান্সপোর্টের ক্ষেত্রে অনুমোদন প্রতি অনুরোধে মূল্যায়ন করা হয়; স্থানীয় stdio সার্ভারগুলো পরিচয়পত্র সংগ্রহ করে
এর পরিবেশ থেকে।

**OWASP MCP ঝুঁকি মোকাবিলা করা হয়েছে**: [MCP07 - অপর্যাপ্ত প্রমাণীকরণ ও অনুমোদন](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**নিরাপত্তাগত সুবিধা:**
1. **নিজস্ব প্রমাণীকরণ বাস্তবায়নের ঝুঁকি কমায়**: নিজে পরিচয় প্রদানকারী বাস্তবায়ন করা এড়ায়; তবে আপনার সার্ভারকে এখনও টোকেন যাচাই ও অনুমতি কার্যকর করতে হবে
2. **এন্টারপ্রাইজ-মানের নিরাপত্তা**: উন্নত নিরাপত্তা বৈশিষ্ট্যসহ Microsoft Entra ID-এর মতো প্রতিষ্ঠিত পরিচয় প্রদানকারী ব্যবহার করে
3. **কেন্দ্রীভূত পরিচয় ব্যবস্থাপনা**: ব্যবহারকারীর জীবনচক্র ব্যবস্থাপনা, প্রবেশাধিকার নিয়ন্ত্রণ এবং সম্মতি নিরীক্ষা সহজ করে
4. **বহু-ধাপের প্রমাণীকরণ**: এন্টারপ্রাইজ পরিচয় প্রদানকারীর MFA সক্ষমতা কাজে লাগায়
5. **শর্তসাপেক্ষ প্রবেশাধিকার নীতি**: ঝুঁকিভিত্তিক প্রবেশাধিকার নিয়ন্ত্রণ এবং অভিযোজিত প্রমাণীকরণের সুবিধা দেয়

**বাস্তবায়নের আবশ্যকতা:**
- **ক্লায়েন্ট নিবন্ধন**: Client ID Metadata Documents অথবা
  পূর্ব-নিবন্ধনকে অগ্রাধিকার দিন; অবচিত Dynamic Client Registration কেবল
  সামঞ্জস্যের জন্য ব্যবহার করুন
- **টোকেন অডিয়েন্স যাচাই**: যাচাই করুন, সব টোকেন MCP সার্ভারের জন্য স্পষ্টভাবে ইস্যু করা হয়েছে কি না
- **ইস্যুকারী যাচাই**: টোকেনের ইস্যুকারী প্রত্যাশিত পরিচয় প্রদানকারীর সঙ্গে মেলে কি না যাচাই করুন
- **স্বাক্ষর যাচাই**: টোকেনের অখণ্ডতার ক্রিপ্টোগ্রাফিক যাচাই
- **মেয়াদোত্তীর্ণ হওয়া কার্যকর করা**: টোকেনের মেয়াদের সীমা কঠোরভাবে কার্যকর করা
- **স্কোপ যাচাই**: টোকেনে অনুরোধকৃত কার্যক্রমের জন্য উপযুক্ত অনুমতি আছে কি না নিশ্চিত করুন
- **আবিষ্কার**: RFC 9728 Protected Resource Metadata প্রকাশ করুন এবং এর
  URL ঘোষণা করুন `WWW-Authenticate`; অনুমোদন সার্ভারের মেটাডেটা আবিষ্কার করুন
  রিসোর্স থেকে, যাচাইবিহীন টোকেন থেকে নয়
- **অনুমোদন কোড প্রবাহ**: PKCE আবশ্যক করুন **S256**, নির্ভুল রিডাইরেক্ট URI, এবং
  RFC 8707 `resource` অনুমোদন ও টোকেন—উভয় অনুরোধেই
- **প্রতিক্রিয়ার ইস্যুকারী**: উপস্থিত RFC 9207-এর মান `iss` ইস্যুকারীর সঙ্গে হুবহু মিলিয়ে দেখুন
  রিডাইরেক্টের আগে নথিভুক্ত করা ইস্যুকারীর সঙ্গে, ঘোষণা না থাকলেও;
  সার্ভার সমর্থনের ঘোষণা দিলে, কোড বিনিময়ের আগে এর অনুপস্থিতি প্রত্যাখ্যান করুন
- **পরিচয়পত্রের বাঁধন**: ইস্যুকারী অনুসারে নিবন্ধন ও টোকেন সংরক্ষণ করুন;
  অনুমোদন সার্ভার বদলালে নতুন নিবন্ধন সংগ্রহ করুন
- **মেটাডেটা আনা**: CIMD কার্যকর করুন/OAuth বহির্গামী সংযোগের অনুমোদিত তালিকা, সমাধানকৃত ঠিকানার
  যাচাই, রিডাইরেক্ট পুনরায় যাচাই এবং আকারের/ও সময়সীমা—SSRF প্রতিরোধের জন্য

### **অনুমোদন-যুক্তির নিরাপত্তা**

**গুরুত্বপূর্ণ নিয়ন্ত্রণ:**
- **ব্যাপক অনুমোদন নিরীক্ষা**: অনুমোদন-সংক্রান্ত সব সিদ্ধান্তের নিয়মিত নিরাপত্তা পর্যালোচনা
- **নিরাপদ ব্যর্থতার ডিফল্ট**: অনুমোদন-যুক্তি নিশ্চিত সিদ্ধান্তে পৌঁছাতে না পারলে প্রবেশাধিকার অস্বীকার করুন
- **অনুমতির সীমানা**: বিভিন্ন বিশেষাধিকার স্তর ও রিসোর্সে প্রবেশাধিকারের মধ্যে স্পষ্ট বিভাজন
- **নিরীক্ষা লগিং**: নিরাপত্তা পর্যবেক্ষণের জন্য সব অনুমোদন সিদ্ধান্তের সম্পূর্ণ লগিং
- **নিয়মিত প্রবেশাধিকার পর্যালোচনা**: ব্যবহারকারীর অনুমতি ও বিশেষাধিকার বরাদ্দের পর্যায়ক্রমিক যাচাই

## 2. **টোকেন নিরাপত্তা ও পাস-থ্রু প্রতিরোধ নিয়ন্ত্রণ**

**OWASP MCP ঝুঁকি মোকাবিলা করা হয়েছে**: [MCP01 - টোকেনের অব্যবস্থাপনা ও গোপন তথ্য ফাঁস](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **টোকেন পাস-থ্রু প্রতিরোধ**

**টোকেন পাস-থ্রু স্পষ্টভাবে নিষিদ্ধ** গুরুতর নিরাপত্তা ঝুঁকির কারণে MCP Authorization Specification-এ:

**মোকাবিলা করা নিরাপত্তা ঝুঁকি:**
- **নিয়ন্ত্রণ পাশ কাটানো**: রেট লিমিটিং, অনুরোধ যাচাই এবং ট্রাফিক পর্যবেক্ষণের মতো অপরিহার্য নিরাপত্তা নিয়ন্ত্রণ পাশ কাটায়
- **জবাবদিহির ঝুঁকি**: কোন ক্লায়েন্ট ও মধ্যস্থতাকারী কোনো কাজ করেছে তা অস্পষ্ট করতে পারে, ফলে নিরীক্ষা ও ঘটনা তদন্ত কঠিন হয়
- **প্রক্সিভিত্তিক তথ্য পাচার**: দুর্বৃত্ত ব্যক্তিদের অননুমোদিত ডেটা প্রবেশাধিকারের জন্য সার্ভারকে প্রক্সি হিসেবে ব্যবহারের সুযোগ দেয়
- **বিশ্বাসের সীমানা লঙ্ঘন**: টোকেনের উৎস সম্পর্কে নিম্নধারার পরিষেবাগুলোর বিশ্বাস-সংক্রান্ত অনুমান ভঙ্গ করে
- **পার্শ্বীয় গতিবিধি**: একাধিক পরিষেবায় আপসকৃত টোকেন আক্রমণকে আরও বিস্তৃত হতে দেয়

**বাস্তবায়ন নিয়ন্ত্রণ:**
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

### **নিরাপদ টোকেন ব্যবস্থাপনার ধরন**

**সর্বোত্তম অনুশীলন:**
- **স্বল্পমেয়াদি টোকেন**: ঘন ঘন টোকেন পরিবর্তনের মাধ্যমে উন্মুক্ত থাকার সময়সীমা কমান
- **প্রয়োজনমতো ইস্যু**: নির্দিষ্ট কার্যক্রমের জন্য প্রয়োজন হলেই টোকেন ইস্যু করুন
- **নিরাপদ সংরক্ষণ**: হার্ডওয়্যার নিরাপত্তা মডিউল (HSM) অথবা সুরক্ষিত কী ভল্ট ব্যবহার করুন
- **টোকেন বাঁধাই**: উদ্দিষ্ট MCP-এর জন্য টোকেনের অডিয়েন্স ও ইস্যুকারী যাচাই করুন
  রিসোর্স, ক্লায়েন্ট এবং কার্যক্রম
- **পর্যবেক্ষণ ও সতর্কীকরণ**: টোকেনের অপব্যবহার বা অননুমোদিত প্রবেশাধিকারের ধরন রিয়েল-টাইমে শনাক্ত করা

## 3. **অ্যাপ্লিকেশন স্টেট নিরাপত্তা নিয়ন্ত্রণ**

### **স্টেট হ্যান্ডেল ছিনতাই প্রতিরোধ**

**মোকাবিলা করা আক্রমণের ধরন:**
- **হ্যান্ডেল অনুমান**: অনুমানযোগ্য শনাক্তকারী অন্য অনুরোধকারীর স্টেট প্রকাশ করে
- **ভিন্ন ব্যবহারকারীর পুনর্ব্যবহার**: চুরি করা হ্যান্ডেল ভিন্ন পরিচয়ের সঙ্গে ব্যবহার করা হয়
- **পরোক্ষ অনুমোদন**: হ্যান্ডেলের দখলকে ভুলভাবে বিবেচনা করা হয়
  প্রবেশাধিকারের প্রমাণ হিসেবে

**স্টেট হ্যান্ডেল নিয়ন্ত্রণ:**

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

**ট্রান্সপোর্ট নিরাপত্তা:**
- **HTTPS বাধ্যতামূলক করা**: দূরবর্তী HTTP ট্রান্সপোর্টের জন্য HTTPS আবশ্যক করুন
- **পরিচয়পত্র পরিচালনা**: প্রতিটি HTTP অনুরোধে অনুমোদন পাঠান ও যাচাই করুন
- **stdio আইসোলেশন**: প্রসেস আইসোলেশন এবং
  পরিবেশের পরিচয়পত্র নিয়ন্ত্রণের মাধ্যমে স্থানীয় stdio সার্ভার সুরক্ষিত করুন

### **স্টেটফুল বনাম স্টেটলেস বিবেচনা**

MCP `2026-07-28` প্রোটোকল স্তরে স্টেটলেস। তবু অ্যাপ্লিকেশনগুলো
একটি টুল কল থেকে স্পষ্ট হ্যান্ডেল ফেরত দিয়ে এবং পরবর্তী কলগুলোতে
সাধারণ আর্গুমেন্ট হিসেবে সেটি গ্রহণ করে স্টেট বজায় রাখতে পারে।

- কোনো একটি ট্রান্সপোর্ট সংযোগের ওপর নির্ভর না করে স্টেট সংরক্ষণ করুন।
- সার্ভার-সাইডে স্টেট হ্যান্ডেলকে প্রমাণীকৃত প্রিন্সিপালের সঙ্গে বাঁধুন।
- হ্যান্ডেলকে একটি নাম হিসেবে বিবেচনা করুন, বাহক পরিচয়পত্র হিসেবে নয়।
- মেয়াদোত্তীর্ণ হ্যান্ডেলের জন্য মেয়াদ শেষ হওয়া ও পুনরুদ্ধারের আচরণ নির্ধারণ করুন।

## 4. **AI-নির্দিষ্ট নিরাপত্তা নিয়ন্ত্রণ**

**OWASP MCP ঝুঁকিগুলো মোকাবিলা করা হয়েছে**:
- [MCP06 - অভিপ্রায় প্রবাহের বিকৃতি](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - টুল বিষপ্রয়োগ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - কমান্ড ইনজেকশন ও কার্যকরকরণ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **প্রম্পট ইনজেকশন প্রতিরক্ষা**

**Microsoft Prompt Shields সমন্বয়:**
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

**বাস্তবায়ন নিয়ন্ত্রণ:**

- **ইনপুট যাচাই**: আর্গুমেন্টের স্কিমা ও ব্যবসায়িক সীমাবদ্ধতা কার্যকর করুন;
  টুলের আউটপুট, পুনরুদ্ধার করা কনটেন্ট এবং মেটাডেটাকে অবিশ্বস্ত ডেটা হিসেবে ধরুন, কখনোই
  নির্দেশনা বা কর্তৃত্ব হিসেবে নয়
- **কনটেন্টের সীমানা নির্ধারণ**: সিস্টেম নির্দেশনা ও ব্যবহারকারীর কনটেন্টের মধ্যে স্পষ্ট বিভাজন
- **নির্দেশনার স্তরবিন্যাস**: পরস্পরবিরোধী নির্দেশনার জন্য যথাযথ অগ্রাধিকার নিয়ম
- **আউটপুট পর্যবেক্ষণ**: সম্ভাব্য ক্ষতিকর বা কারসাজি করা আউটপুট শনাক্তকরণ

### **টুল বিষপ্রয়োগ প্রতিরোধ**

**টুল নিরাপত্তা কাঠামো:**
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

**গতিশীল টুল ব্যবস্থাপনা:**
- **অনুমোদন কর্মপ্রবাহ**: টুল পরিবর্তনের জন্য ব্যবহারকারীর স্পষ্ট সম্মতি
- **পূর্বাবস্থায় ফেরানোর সক্ষমতা**: টুলের আগের সংস্করণে ফিরে যাওয়ার সক্ষমতা
- **পরিবর্তন নিরীক্ষা**: টুল সংজ্ঞার পরিবর্তনের সম্পূর্ণ ইতিহাস
- **ঝুঁকি মূল্যায়ন**: টুলের নিরাপত্তা অবস্থার স্বয়ংক্রিয় মূল্যায়ন

## 5. **বিভ্রান্ত ডেপুটি আক্রমণ প্রতিরোধ**

### **OAuth প্রক্সি নিরাপত্তা**

**আক্রমণ প্রতিরোধের নিয়ন্ত্রণ:**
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

**বাস্তবায়নের আবশ্যকতা:**
- **ক্লায়েন্ট নিবন্ধন**: পূর্ব-নিবন্ধন বা Client ID Metadata-কে অগ্রাধিকার দিন
  Documents; Dynamic Client Registration-কে সামঞ্জস্যের বিকল্প হিসেবে বিবেচনা করুন
- **ব্যবহারকারীর সম্মতি যাচাই**: স্থির তৃতীয়-পক্ষের ক্লায়েন্ট ব্যবহারকারী MCP প্রক্সিগুলোকে
  অনুমোদন ফরোয়ার্ড করার আগে প্রতিটি ক্লায়েন্টের সম্মতি নিতে হবে
- **রিডাইরেক্ট URI যাচাই**: রিডাইরেক্ট গন্তব্যের অনুমোদিত তালিকাভিত্তিক কঠোর যাচাই
- **অনুমোদন কোড সুরক্ষা**: একবার ব্যবহারের বাধ্যবাধকতাসহ স্বল্পমেয়াদি কোড
- **ক্লায়েন্ট পরিচয় যাচাই**: ক্লায়েন্টের পরিচয়পত্র ও মেটাডেটার নির্ভরযোগ্য যাচাই

## 6. **টুল কার্যকরকরণ নিরাপত্তা**

### **স্যান্ডবক্সিং ও আইসোলেশন**

**কনটেইনারভিত্তিক আইসোলেশন:**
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

**প্রসেস আইসোলেশন:**
- **পৃথক প্রসেস কনটেক্সট**: প্রতিটি টুল কার্যকরকরণ আইসোলেট করা প্রসেস স্পেসে
- **আন্তঃপ্রসেস যোগাযোগ**: যাচাইসহ নিরাপদ IPC ব্যবস্থা
- **প্রসেস পর্যবেক্ষণ**: রানটাইম আচরণ বিশ্লেষণ এবং অস্বাভাবিকতা শনাক্তকরণ
- **রিসোর্স সীমা কার্যকর করা**: CPU, মেমরি এবং I/O কার্যক্রমের কঠোর সীমা

### **সর্বনিম্ন বিশেষাধিকার বাস্তবায়ন**

**অনুমতি ব্যবস্থাপনা:**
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

## 7. **সাপ্লাই-চেইন নিরাপত্তা নিয়ন্ত্রণ**

**OWASP MCP ঝুঁকি মোকাবিলা করা হয়েছে**: [MCP04 - সফটওয়্যার সাপ্লাই-চেইন আক্রমণ ও নির্ভরতা বিকৃতি](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **নির্ভরতা যাচাই**

**উপাদানের ব্যাপক নিরাপত্তা:**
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

### **ক্রমাগত পর্যবেক্ষণ**

**সাপ্লাই-চেইন হুমকি শনাক্তকরণ:**
- **নির্ভরতার স্বাস্থ্য পর্যবেক্ষণ**: নিরাপত্তা সমস্যার জন্য সব নির্ভরতার ক্রমাগত মূল্যায়ন
- **হুমকি-সংক্রান্ত গোয়েন্দা তথ্যের সমন্বয়**: উদীয়মান সাপ্লাই-চেইন হুমকির রিয়েল-টাইম আপডেট
- **আচরণ বিশ্লেষণ**: বহিঃস্থ উপাদানগুলোর অস্বাভাবিক আচরণ শনাক্তকরণ
- **স্বয়ংক্রিয় প্রতিক্রিয়া**: আপসকৃত উপাদান অবিলম্বে নিয়ন্ত্রণে আনা

## 8. **পর্যবেক্ষণ ও শনাক্তকরণ নিয়ন্ত্রণ**

**OWASP MCP ঝুঁকি মোকাবিলা করা হয়েছে**: [MCP08 - নিরীক্ষা ও টেলিমেট্রির অভাব](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **নিরাপত্তা তথ্য ও ইভেন্ট ব্যবস্থাপনা (SIEM)**

**ব্যাপক লগিং কৌশল:**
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

### **রিয়েল-টাইম হুমকি শনাক্তকরণ**

**আচরণগত বিশ্লেষণ:**
- **ব্যবহারকারীর আচরণ বিশ্লেষণ (UBA)**: ব্যবহারকারীর অস্বাভাবিক অ্যাক্সেসের ধরন শনাক্তকরণ
- **এনটিটির আচরণ বিশ্লেষণ (EBA)**: MCP সার্ভার ও টুলের আচরণ পর্যবেক্ষণ
- **মেশিন লার্নিংভিত্তিক অস্বাভাবিকতা শনাক্তকরণ**: AI-চালিত নিরাপত্তা হুমকি শনাক্তকরণ
- **হুমকি-সংক্রান্ত গোয়েন্দা তথ্যের পারস্পরিক সম্পর্ক নির্ণয়**: পর্যবেক্ষিত কার্যকলাপের সঙ্গে পরিচিত আক্রমণের ধরন মেলানো

## 9. **ঘটনা মোকাবিলা ও পুনরুদ্ধার**

### **স্বয়ংক্রিয় প্রতিক্রিয়া সক্ষমতা**

**তাৎক্ষণিক প্রতিক্রিয়ামূলক পদক্ষেপ:**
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

### **ফরেনসিক সক্ষমতা**

**তদন্তে সহায়তা:**
- **নিরীক্ষা ট্রেইল সংরক্ষণ**: ক্রিপ্টোগ্রাফিক অখণ্ডতাসহ অপরিবর্তনীয় লগিং
- **প্রমাণ সংগ্রহ**: প্রাসঙ্গিক নিরাপত্তা আর্টিফ্যাক্ট স্বয়ংক্রিয়ভাবে সংগ্রহ
- **সময়রেখা পুনর্গঠন**: নিরাপত্তা-সংক্রান্ত ঘটনার দিকে পরিচালিত ঘটনাগুলোর বিস্তারিত ক্রম
- **প্রভাব মূল্যায়ন**: আপসের পরিধি ও তথ্য প্রকাশের মূল্যায়ন

## **নিরাপত্তা স্থাপত্যের মূল নীতিমালা**

### **বহুস্তরীয় প্রতিরক্ষা**
- **একাধিক নিরাপত্তা স্তর**: নিরাপত্তা স্থাপত্যে ব্যর্থতার কোনো একক বিন্দু নেই
- **অতিরিক্ত নিয়ন্ত্রণব্যবস্থা**: গুরুত্বপূর্ণ কাজের জন্য পরস্পর-আচ্ছাদিত নিরাপত্তামূলক ব্যবস্থা
- **ব্যর্থতা-নিরাপদ ব্যবস্থা**: সিস্টেমে ত্রুটি বা আক্রমণ ঘটলে নিরাপদ ডিফল্ট

### **জিরো ট্রাস্ট বাস্তবায়ন**
- **কখনো বিশ্বাস নয়, সর্বদা যাচাই**: সকল সত্তা ও অনুরোধের ধারাবাহিক যাচাই
- **সর্বনিম্ন বিশেষাধিকারের নীতি**: সকল উপাদানের জন্য ন্যূনতম অ্যাক্সেস অধিকার
- **মাইক্রো-সেগমেন্টেশন**: সূক্ষ্মভাবে নির্ধারিত নেটওয়ার্ক ও অ্যাক্সেস নিয়ন্ত্রণ

### **নিরাপত্তার ধারাবাহিক বিবর্তন**
- **হুমকির পরিস্থিতির সঙ্গে খাপ খাওয়ানো**: উদীয়মান হুমকি মোকাবিলায় নিয়মিত হালনাগাদ
- **নিরাপত্তা নিয়ন্ত্রণের কার্যকারিতা**: নিয়ন্ত্রণব্যবস্থার চলমান মূল্যায়ন ও উন্নতি
- **স্পেসিফিকেশন অনুসরণ**: বিকাশমান MCP নিরাপত্তা মানদণ্ডের সঙ্গে সামঞ্জস্য

---

## **বাস্তবায়ন-সংক্রান্ত রিসোর্স**

### **MCP-এর আনুষ্ঠানিক নথিপত্র**
- [MCP স্পেসিফিকেশন (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP নিরাপত্তার সর্বোত্তম অনুশীলন](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP অনুমোদন স্পেসিফিকেশন](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP নিরাপত্তা রিসোর্স**
- [OWASP MCP Azure নিরাপত্তা নির্দেশিকা](https://microsoft.github.io/mcp-azure-security-guide/) - Azure-এ বাস্তবায়নসহ OWASP MCP Top 10-এর ব্যাপক নির্দেশিকা
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP-এর আনুষ্ঠানিক MCP নিরাপত্তা ঝুঁকি
- [MCP নিরাপত্তা সামিট কর্মশালা (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure-এ MCP-এর জন্য হাতে-কলমে নিরাপত্তা প্রশিক্ষণ

### **Microsoft নিরাপত্তা সমাধান**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **নিরাপত্তা মানদণ্ড**
- [OAuth 2.0 নিরাপত্তার সর্বোত্তম অনুশীলন (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [বৃহৎ ভাষা মডেলের জন্য OWASP Top 10](https://genai.owasp.org/)
- [NIST সাইবার নিরাপত্তা কাঠামো](https://www.nist.gov/cyberframework)

---

> **গুরুত্বপূর্ণ:** এই নিরাপত্তা নিয়ন্ত্রণগুলো MCP Specification প্রতিফলিত করে
> `2026-07-28`. মানদণ্ডের পরিবর্তন অব্যাহত থাকায়, সর্বদা যাচাই করুন
> [বর্তমান আনুষ্ঠানিক নথিপত্র](https://modelcontextprotocol.io/specification/2026-07-28/)
> কারণ মানদণ্ডের বিবর্তন অব্যাহত রয়েছে।

## মূল কথা

প্রতিটি আস্থার সীমানার জন্য নিয়ন্ত্রণ বেছে নিন, তারপর বাস্তবায়ন যাচাই করুন;
উদাহরণস্বরূপ দেওয়া নীতির তালিকা প্রয়োগের বিকল্প নয়।

## এরপর কী

- আগেরটি: [MCP নিরাপত্তার সর্বোত্তম অনুশীলন](./mcp-security-best-practices.md)
- ফিরে যান: [নিরাপত্তা পাঠ](./README.md)
- মূল ধারাবাহিকতা চালিয়ে যান: [সরল প্রমাণীকরণ](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->