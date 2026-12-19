# এই টোকেনটি কে ইস্যু করেছে, আর কার জন্য?

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

প্রতিটি অ্যাক্সেস টোকেন দুটি প্রশ্নের উত্তর দেয়: এটি কে ইস্যু করেছে, আর এটি কার জন্য।
এই ল্যাবে আপনি পাশাপাশি তিনটি উপায়ে একটি MCP সার্ভারের জন্য টোকেন পাবেন,
স্থানীয় ফিক্সচারের বিরুদ্ধে। তারপর প্রতিটি টোকেনের ইস্যুকারী (`iss`), বিষয়
(`sub`), এবং অডিয়েন্স (`aud`)পড়বেন, আর দেখবেন সার্ভারগুলো সেই টোকেন প্রত্যাখ্যান করে, যেগুলো
যেকোনো একটি প্রশ্নের ভুল উত্তর দেয়।

একটি অফিস ভবনের কথা ভাবুন। একটি **দর্শনার্থীর ব্যাজ** হলো ব্যবহারকারী অর্পণ: অভ্যর্থনা ডেস্ক
একজন অতিথির জন্য, একটি তলার জন্য, অতিথি সাইন ইন করার পর ব্যাজটি **ডেলিভারি
ভ্যানের পাস** হলো ক্লায়েন্ট ক্রেডেনশিয়াল: এটি একটি গাড়িকে ভেতরে ঢুকতে দেয়, কিন্তু এর পেছনে কোনো ব্যক্তি থাকে না
তাই এটি কারও অফিস খুলতে পারে না। একটি **কর্মচারীর ব্যাজ** প্রধান কার্যালয় থেকে ইস্যু করা
হলো Enterprise-Managed Authorization (EMA): প্রধান কার্যালয়
কর্মচারীর পক্ষে নিশ্চয়তা দেয়, আর স্থানীয় অভ্যর্থনা ডেস্ক সেই চিঠির বদলে তলার ব্যাজ দেয়। কেউ
সরাসরি দরজা খোলার জন্য প্রধান কার্যালয়ের চিঠি ব্যবহার করে না।

এই ল্যাবে রয়েছে দুটি Stable অনুমোদন এক্সটেনশন, ক্লায়েন্টরা কীভাবে মেটাডেটা
খুঁজে পায় তার একটি পরিবর্তন, এবং টোকেনের অপব্যবহার রোধের যাচাইগুলো:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [পথসহ ইস্যুকারীদের জন্য](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  অনুমোদন সার্ভার আবিষ্কার (SEP-2351)
- [রিফ্রেশ টোকেন](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  যা ইস্যু করতে অনুমোদন সার্ভার অস্বীকার করতে পারে (SEP-2207)
- অনুমোদন প্রতিক্রিয়ায় ইস্যুকারী যাচাই
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), এবং ক্লায়েন্ট
  প্রতি ইস্যুকারীর জন্য সংরক্ষিত ক্রেডেনশিয়াল

> [!IMPORTANT]
> এখানকার সবকিছুই শেখানোর ফিক্সচার। পরিচয় প্রদানকারী, অনুমোদন
> সার্ভার এবং MCP সার্ভারগুলো হলো Python অবজেক্ট, যেগুলো অস্থায়ী
> ES256 কী এবং একটি স্থির ঘড়ি দিয়ে টোকেন সাইন করে। কোনো অনুরোধই প্রক্রিয়ার বাইরে যায় না।
> ফিক্সচারগুলো প্রোডাকশনে ব্যবহার করবেন না। তার বদলে আপনার পরিচয় প্রদানকারী ও MCP SDK ব্যবহার করুন।

## শেখার লক্ষ্য

- তিনটি প্রবাহের চিত্র আঁকুন: authorization code ও PKCE দিয়ে ব্যবহারকারী অর্পণ,
  মেশিন-টু-মেশিন (M2M) ক্লায়েন্ট ক্রেডেনশিয়াল এক্সটেনশনসহ, এবং EMA
  পরিচয় অ্যাসারশনকে অ্যাক্সেস টোকেনে বিনিময়।
- প্রতিটি প্রবাহে প্রতিটি টোকেনের ইস্যুকারী, বিষয় এবং অডিয়েন্স শনাক্ত করুন, এবং
  ব্যাখ্যা করুন কেন ID টোকেন, ID-JAG, এবং অ্যাক্সেস টোকেনের অডিয়েন্স
  তিনটি আলাদা।
- একটি সার্ভিস পরিচয়ের সঙ্গে এন্টারপ্রাইজ পরিচয় প্রদানকারীর মাধ্যমে অর্পিত
  ব্যবহারকারীর তুলনা করুন (IdP).
- অনুমোদন সার্ভার কোনো এক্সটেনশন ঘোষণা করছে না—এটি শনাক্ত করুন, এবং
  মূল প্রবাহে ফিরে যান অথবা পরিচ্ছন্নভাবে ব্যর্থ হন।
- MCP-এর নির্দেশিত ক্রমে, পথসহ ইস্যুকারীর জন্য মেটাডেটা URL তৈরি করুন।
- রিফ্রেশ টোকেন ইস্যু করতে অস্বীকার করা অনুমোদন সার্ভার সামলান,
  আরও অ্যাক্সেস না চেয়েই।
- তিনটি ইস্যুকারী যাচাইয়ের পার্থক্য বুঝুন: মেটাডেটা ইস্যুকারী, অনুমোদন প্রতিক্রিয়ার
  ইস্যুকারী, এবং অ্যাক্সেস টোকেনের ইস্যুকারী।
- ক্লায়েন্ট ক্রেডেনশিয়াল অনুমোদন সার্ভারের ইস্যুকারী অনুসারে সংরক্ষণ করুন, এবং
  প্রস্তাবিত ক্রমে নিবন্ধন করুন।

## পূর্বশর্ত

OAuth-এর অংশগুলো পড়ুন [MCP নিরাপত্তা](../../02-Security/README.md)।
[Entra ID পাঠ](../mcp-security-entra/README.md) এবং
[OAuth 2.0 ডেমো](../mcp-oauth2-demo/README.md) একটি বাস্তব টেন্যান্ট এবং Spring
অনুমোদন সার্ভার দেখায়। এই ল্যাবে কোনোটিই দরকার নেই।

| ভাষা | রানটাইম | পিন করা SDK | নির্দেশনা |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python সমাধান](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | কোনোটিই নয়; TypeScript `6.0.3` বিল্ডের জন্য | [TypeScript সমাধান](solution/typescript/README.md) |
| HTTP | যেকোনো Markdown ভিউয়ার | কোনোটিই নয় | [ট্রান্সক্রিপ্ট](#run-the-lab) |

ক্লাউড রিসোর্স, অ্যাকাউন্ট বা নেটওয়ার্ক অ্যাক্সেসের প্রয়োজন নেই। TypeScript
পোর্টটি একই স্থানীয় ইস্যুকারীদের দিয়ে মূল চুক্তি চালায়। এটি পুনরাবৃত্তি করে না
Python-এর প্রতিটি পরীক্ষা; এর README দেখুন।

৬০ থেকে ৯০ মিনিট সময় রাখুন।

## অংশগ্রহণকারীদের পরিচিত হোন

| অংশগ্রহণকারী | শনাক্তকারী | ভূমিকা |
| --- | --- | --- |
| এন্টারপ্রাইজ IdP | `https://idp.example.com` | ব্যবহারকারীদের সাইন ইন করায় এবং ID টোকেন ও ID-JAG ইস্যু করে |
| MCP অনুমোদন সার্ভার, টেন্যান্ট ১ | `https://auth.example.com/tenant1` | দুটি MCP সার্ভারের জন্য অ্যাক্সেস টোকেন ইস্যু করে। এর ইস্যুকারীতে একটি পথ আছে। |
| MCP অনুমোদন সার্ভার, টেন্যান্ট ২ | `https://auth.example.com/tenant2` | শুধু তখনই ব্যবহৃত হয়, যখন নোটস সার্ভার স্থানান্তরিত হয় |
| MCP সার্ভার A | `https://mcp.example.com/notes` | নোটস টুল: `list_my_notes`, `create_note`, `index_stats` |
| MCP সার্ভার B | `https://mcp.example.com/reports` | রিপোর্টস টুল: `nightly_summary` |
| ব্যবহারকারী | `00u-alice` (ফাইন্যান্স), `00u-bob` (সেলস) | এন্টারপ্রাইজ নীতি ফাইন্যান্সকে পড়া ও লেখার অনুমতি দেয়, সেলসকে শুধু পড়ার |

ক্লায়েন্টগুলো হলো `notes-desktop` (একটি ডেস্কটপ অ্যাপ, যেখানে ব্যবহারকারী সাইন ইন করেন),
`notes-agent` (একটি AI এজেন্ট, যার পক্ষে এন্টারপ্রাইজ IdP নিশ্চয়তা দেয়), এবং দুটি সার্ভিস
যাদের কোনো ব্যবহারকারী নেই: `notes-indexer` এবং `nightly-report-bot`.

## অ্যাক্সেস টোকেন পাওয়ার তিনটি উপায়

### authorization code ও PKCE দিয়ে ব্যবহারকারী অর্পণ

এটিই মূল MCP প্রবাহ। অ্যালিস একটি ডেস্কটপ অ্যাপ ব্যবহার করেন। অ্যাপটি তাঁর ব্রাউজারকে
PKCE চ্যালেঞ্জসহ MCP অনুমোদন সার্ভারে পাঠায়
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) এবং একটি `resource`
প্যারামিটার ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) যা নাম উল্লেখ করে
MCP সার্ভারটির। ফেরত আসা অ্যাক্সেস টোকেনটি অ্যালিসকে নির্দেশ করে এবং সেই একটি
সার্ভারের জন্য।

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

যখন `create_note` ফেরত আসে `403 insufficient_scope`, অ্যাপটি চালায়
[স্টেপ-আপ প্রবাহ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
এবং আগে যা চেয়েছিল ও চ্যালেঞ্জে যা
নাম উল্লেখ করা হয়েছে, তার সম্মিলিত অনুমতি চায় (SEP-2350)। দেখুন [ট্রান্সক্রিপ্ট 01](transcripts/01-user-delegation.md).

### ক্লায়েন্ট ক্রেডেনশিয়াল এক্সটেনশনসহ মেশিন-টু-মেশিন

একটি রাতের কাজের কোনো ব্যবহারকারী নেই। এটি সাইন করা ক্লায়েন্ট
অ্যাসারশন দিয়ে নিজের পরিচয় প্রমাণ করে ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) এবং ব্যবহার করে
অনুদান `client_credentials` । কোনো ব্রাউজার বা সম্মতি জানানোর পর্দা নেই।

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

দেখুন [ট্রান্সক্রিপ্ট 02](transcripts/02-client-credentials.md)। এতে দেখানো হয়েছে
`notes-indexer`, দ্বিতীয় একটি সার্ভিস, যা ক্লায়েন্ট সিক্রেট দিয়ে প্রমাণীকরণ করে।

### এন্টারপ্রাইজ-পরিচালিত অনুমোদন

অ্যালিস ইতিমধ্যেই তাঁর কোম্পানির IdP-এর মাধ্যমে একটি AI এজেন্টে সাইন ইন করেছেন, তাই এজেন্টটির কাছে
তাঁর ID টোকেন আছে। এজেন্টটি IdP-কে ওই ID টোকেন বিনিময় করে
Identity Assertion JWT Authorization Grant (ID-JAG) টোকেন বিনিময় ব্যবহার করে
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))। এরপর এটি
JWT bearer grant দিয়ে MCP অনুমোদন সার্ভারে ID-JAG উপস্থাপন করে। অ্যালিস কোনো
সম্মতির পর্দা দেখেন না, আর এজেন্টটি কী করতে পারবে তা IdP-এর নীতি নির্ধারণ করে।

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

দেখুন [ট্রান্সক্রিপ্ট 03](transcripts/03-enterprise-managed-authorization.md)। এর
শেষ অনুরোধে ID-JAG সরাসরি MCP সার্ভারে পাঠানো হয়, আর সার্ভারটি তা প্রত্যাখ্যান করে।

## প্রতিটি টোকেনের ইস্যুকারী ও অডিয়েন্স পড়ুন

### ID-JAG বিনিময়ে ইস্যুকারী ও অডিয়েন্স

তিনটি টোকেন, দুটি ইস্যুকারী, তিনটি অডিয়েন্স। প্রতিটি টোকেন কেবল
পরবর্তী ধাপেই কার্যকর। লেবেলগুলো ফিক্সচারের প্রকৃত ক্লেইম মান, এবং একটি পরীক্ষা
তারগুলোর ওপর পাঠানো টোকেনের সঙ্গে সেগুলোর তুলনা করে।

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- এর **ID টোকেনের**'অডিয়েন্স হলো SSO ক্লায়েন্ট (`notes-agent-sso`)। এটি প্রমাণ করে
  অ্যালিস এজেন্টে সাইন ইন করেছেন। অন্য কোথাও এটি কাজে লাগে না।
- এর **ID-JAG-এর**'অডিয়েন্স হলো MCP অনুমোদন সার্ভারের ইস্যুকারী। EMA
  স্পেসিফিকেশন বলছে, টোকেন বিনিময়ের `audience` "**অবশ্যই** ইস্যুকারী হতে হবে
  Resource Authorization Server-এর শনাক্তকারী", এবং `resource`যদি সেট করা থাকে,
  "**অবশ্যই** MCP Server-এর Resource Identifier হতে হবে"
  ([EMA section 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- এর **অ্যাক্সেস টোকেনের**'অডিয়েন্স হলো MCP সার্ভার। অনুমোদন সার্ভারকে
  "**অবশ্যই**" এটিকে " `resource` ক্লেইমে চিহ্নিত MCP Server-এর মধ্যেই সীমাবদ্ধ রাখতে হবে
  ID-JAG-এ" (EMA section 5.1).

MCP সার্ভার কেবল গ্রহণ করে `at+jwt` টোকেন
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) তার নিজস্ব
অনুমোদন সার্ভার থেকে, যেখানে অডিয়েন্স হিসেবে সার্ভারটিই থাকে। সে কারণেই এটি কখনো
ID-JAG গ্রহণ করে না, যদিও উভয় টোকেনের বিষয় অ্যালিস।

### ক্লায়েন্ট ক্রেডেনশিয়াল চুক্তিতে ইস্যুকারী ও অডিয়েন্স

M2M-এ ক্লায়েন্ট নিজস্ব অ্যাসারশন ইস্যু করে, আর কোথাও কোনো ব্যবহারকারী থাকে না।

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

ক্লায়েন্ট ক্রেডেনশিয়াল এক্সটেনশন বলছে, অ্যাসারশনের `iss` এবং `sub` হলো
ক্লায়েন্ট ID, আর এর `aud` হলো অনুমোদন সার্ভারের ইস্যুকারী শনাক্তকারী—
"একমাত্র মান" হিসেবে, টোকেন এন্ডপয়েন্ট URL নয়
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
ফিক্সচারটি টোকেন এন্ডপয়েন্টকে লক্ষ্য করে পাঠানো অ্যাসারশন প্রত্যাখ্যান করে, এবং
পুনরায় চালানো অ্যাসারশনও প্রত্যাখ্যান করে।

### ল্যাবের প্রতিটি টোকেন

| টোকেন | ইস্যুকারী (`iss`) | বিষয় (`sub`) | অডিয়েন্স (`aud`) | কার পক্ষে কাজ করে | যে যাচাই করে |
| --- | --- | --- | --- | --- | --- |
| ব্যবহারকারী অর্পণের অ্যাক্সেস টোকেন | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | অ্যালিস, এর মাধ্যমে `notes-desktop` | MCP সার্ভার A |
| ক্লায়েন্ট অ্যাসারশন | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | কেউ নয়। এটি ক্লায়েন্টের পরিচয় প্রমাণ করে। | MCP অনুমোদন সার্ভার |
| ক্লায়েন্ট ক্রেডেনশিয়াল অ্যাক্সেস টোকেন | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | সার্ভিসটি নিজেই | MCP সার্ভার B |
| ID টোকেন | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | অ্যালিস, এজেন্টে সাইন ইন করছেন | এজেন্ট |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | অ্যালিস, এর মাধ্যমে `notes-agent` | MCP অনুমোদন সার্ভার |
| EMA অ্যাক্সেস টোকেন | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | অ্যালিস, এর মাধ্যমে `notes-agent` | MCP সার্ভার A |

সার্ভার B-এর জন্য টোকেন সার্ভার A-তে প্রত্যাখ্যাত হয়; একইভাবে প্রত্যাখ্যাত হয় এমন টোকেনও, যার অডিয়েন্সে উভয়
সার্ভার আছে, টেন্যান্ট ২ থেকে আসা টোকেন, মূল ইস্যুকারীকে নাম দেওয়া টোকেন
`https://auth.example.com`এবং মেয়াদোত্তীর্ণ টোকেন। প্রতিটিই পায়
`401 invalid_token`.

## সার্ভিস পরিচয় বনাম ব্যবহারকারী অর্পণ

দুটি এক্সটেনশনই ব্রাউজার এড়িয়ে চলে, তাই এগুলো গুলিয়ে ফেলা সহজ। পার্থক্য হলো,
টোকেনটি কাকে নির্দেশ করে। এখানে, `notes-indexer` ক্লায়েন্ট ক্রেডেনশিয়াল ব্যবহার করে এবং
`notes-agent` একই নোটস সার্ভারে EMA ব্যবহার করে।

| প্রশ্ন | ক্লায়েন্ট ক্রেডেনশিয়াল (সার্ভিস পরিচয়) | এন্টারপ্রাইজ-পরিচালিত অনুমোদন (ব্যবহারকারী অর্পণ) |
| --- | --- | --- |
| এক্সটেনশন | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| কে শুরু করে | একটি নির্ধারিত কাজ, যেখানে কোনো ব্যবহারকারী উপস্থিত নেই | অ্যালিস, এমন একটি AI এজেন্টের মাধ্যমে, যেখানে তিনি সাইন ইন করেছেন |
| কলারের পক্ষে কে নিশ্চয়তা দেয় | ক্লায়েন্ট নিজেই, একটি সিক্রেট বা সাইন করা অ্যাসারশন দিয়ে | এন্টারপ্রাইজ IdP, অ্যালিসকে নির্দেশ করা ID-JAG দিয়ে |
| MCP অনুমোদন সার্ভারে গ্রান্ট | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| ব্রাউজার রিডাইরেক্ট | কোনোটিই নয় | কোনোটিই নয়। এজেন্টটি কখনো MCP অনুমোদন সার্ভারের অনুমোদন এন্ডপয়েন্টে যায় না। |
| অ্যাক্সেস টোকেন `sub` | `notes-indexer`, ক্লায়েন্ট | `00u-alice`, ব্যবহারকারী |
| অ্যাক্সেস টোকেন `client_id` | `notes-indexer` | `notes-agent` |
| অ্যাক্সেস টোকেন `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| স্কোপের সীমা কে নির্ধারণ করে | ওই ক্লায়েন্টের জন্য অনুমোদন সার্ভারের অনুমোদিত সীমা (`notes:read`) | ব্যবহারকারীর গ্রুপের জন্য IdP নীতি, তারপর অনুমোদন সার্ভার |
| `list_my_notes` (একজন ব্যবহারকারীর পক্ষে কাজ করে) | 403 `user_delegation_required` | 200, পক্ষে কাজ করছে `00u-alice` |
| `index_stats` (সার্ভিস টুল) | ২০০, কোনো ব্যবহারকারী নেই: সার্ভিসটি নিজেই হিসেবে কাজ করে | ২০০, পক্ষ হয়ে কাজ করছে `00u-alice` |
| রিফ্রেশ টোকেন | কিছুই নয়। একই শংসাপত্র দিয়ে নতুন টোকেনের অনুরোধ করুন। | কিছুই নয়। IdP থেকে নতুন ID-JAG নিন। |

ক্লায়েন্ট ক্রেডেনশিয়ালস টোকেনের মান `sub` সমান `client_id`। নোটস সার্ভার
এটিকে “কোনো ব্যবহারকারী নেই” হিসেবে ধরে এবং কারও পক্ষ হয়ে কাজ করে এমন টুল প্রত্যাখ্যান করে। এটি সার্ভারের
এই ল্যাবের নীতি, এক্সটেনশনের নিয়ম নয়। কোন
টুল কোনো সার্ভিস ব্যবহার করতে পারবে, তা আপনার সার্ভার নির্ধারণ করে। কোনো ব্যবহারকারীর
subject-এর সঙ্গে মিলে যায় এমন ক্লায়েন্ট ID-কে কখনো সেই ব্যবহারকারী হিসেবে কাজ করতে দেবেন না; এই ল্যাবের অথরাইজেশন সার্ভার
এমন ক্লায়েন্ট নিবন্ধন করতে দেয় না।

EMA-এর মাধ্যমেও একই নীতি কাজ করে। Bob বিক্রয় বিভাগে আছে, তাই IdP তাকে দেয়
`notes:read` শুধুমাত্র। যখন `create_note` চায় `notes:write`, এজেন্ট ধাপে
এগোয়, IdP তখনও শুধু-পড়ার অনুমতি দেয়, আর এজেন্ট থেমে যায়
`403 insufficient_scope` পুনরায় চেষ্টা না করে।

## এক্সটেনশন নিয়ে সমঝোতা করুন, আর না থাকলে বিকল্প পথে যান

এক্সটেনশন ঐচ্ছিকভাবে চালু করা হয়: “এক্সটেনশন ঐচ্ছিক এবং ডিফল্টভাবে কখনো সক্রিয় থাকে না”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
প্রতিটি পক্ষ জানায় তারা কী সমর্থন করে:

- ক্লায়েন্ট প্রতিটি অনুরোধের
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`-এ এক্সটেনশনটি তালিকাভুক্ত করে।
  ট্রান্সক্রিপ্টে এটি প্রতিটি `tools/call`.
- EMA-এর ক্ষেত্রে, ক্লায়েন্ট MCP authorization server-এর মেটাডেটায় খোঁজে
  `urn:ietf:params:oauth:grant-profile:id-jag` -এ
  `authorization_grant_profiles_supported` (EMA section 6)-এর, এবং IdP-এর
  মেটাডেটায় খোঁজে `urn:ietf:params:oauth:token-type:id-jag` -এ
  `identity_chaining_requested_token_types_supported`.
- ক্লায়েন্ট ক্রেডেনশিয়ালসের ক্ষেত্রে, authorization server তালিকাভুক্ত করে `client_credentials`
  -এ `grant_types_supported`। MCP server এক্সটেনশনটি
  তার `server/discover` capabilities-এও ঘোষণা করতে পারে; এক্সটেনশন একে ঐচ্ছিক, তবে
  সুপারিশকৃত বলে।

কোনো একটি পক্ষ এক্সটেনশন সমর্থন না করলে, “সমর্থনকারী পক্ষকে
হয় মূল প্রোটোকলের আচরণে ফিরে যেতে হবে, নয়তো এক্সটেনশনটি বাধ্যতামূলক হলে
উপযুক্ত ত্রুটি দিয়ে অনুরোধ প্রত্যাখ্যান করতে হবে”
([ব্যর্থতা সামলে চলা](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
ল্যাবটি দুটি ফলাফলই পরীক্ষা করে:

| পরিস্থিতি | ক্লায়েন্ট কী করে | অনুমতি দেওয়া হয়েছে |
| --- | --- | --- |
| Authorization server ID-JAG প্রোফাইল ঘোষণা করে না, এবং এজেন্টের বিকল্প ব্যবস্থা আছে | মূল authorization code flow ব্যবহার করে। এটি কখনো IdP-কে কল করে না। | একই `notes:read` যা এটি চাইত |
| একই, কিন্তু এজেন্টের EMA আবশ্যক | ত্রুটি দেয় `ExtensionUnavailable` কোনো token request পাঠানোর আগে | কিছুই নয় |
| Authorization server সমর্থন করে না `client_credentials` | ত্রুটি দেয় `ExtensionUnavailable`। কোনো শংসাপত্র পাঠানো হয় না। | কিছুই নয় |
| MCP server client credentials extension ঘোষণা করে না | তবুও কাজ করে: authorization server-এর মেটাডেটা নির্ধারণ করে | `reports:read` শুধুমাত্র |

বিকল্প পথে যাওয়ার অর্থ কখনোই বেশি কিছু চাওয়া নয়। বিকল্প পথে যাওয়া ক্লায়েন্ট অনুরোধ করে
MCP server যে scope-গুলো নির্দিষ্ট করেছে, এক্সটেনশন যা অনুমোদন করতে পারত তা নয়। দেখুন
[ট্রান্সক্রিপ্ট 04](transcripts/04-extension-not-advertised.md).

## পাথ-সহ issuer-এর মেটাডেটা খুঁজুন

Tenant 1-এর issuer-এ একটি পাথ আছে: `https://auth.example.com/tenant1`। একটি URL-এ
নাম বসানোর `/.well-known/` দুটি উপায় আছে:

- **পাথে সন্নিবেশ** host এবং path-এর মাঝে well-known নামটি বসায়।
- **পাথের শেষে যোগ** পাথের পরে well-known নামটি যোগ করে।

পাথ উপাদানসহ issuer URL-এর ক্ষেত্রে, “ক্লায়েন্টদের **অবশ্যই** এই অগ্রাধিকারক্রমে endpoint-গুলো
চেষ্টা করতে হবে”
([Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. পাথ সন্নিবেশসহ OAuth 2.0 authorization server metadata:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. পাথ সন্নিবেশসহ OpenID Connect discovery:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. পাথের শেষে যোগসহ OpenID Connect discovery:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP-এর মতো পাথবিহীন issuer-এর ক্ষেত্রে, ক্লায়েন্ট প্রথমে চেষ্টা করে
`/.well-known/oauth-authorization-server` এবং তারপর
`/.well-known/openid-configuration` root-এ।

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

ফিক্সচারটি তিনটি URL-এর যেকোনোটিতে tenant 1-এর মেটাডেটা দিতে পারে। এটি
host root-এ একটি বিভ্রান্তিকর নথিও দেয়, যার issuer `https://auth.example.com`
এবং একটি `notes:admin` scope দেওয়া আছে। ক্লায়েন্ট প্রথম `200`-এ থামে, কখনোই
root URL-এর অনুরোধ করে না এবং যার `issuer` যার মান ঠিক
যে issuer খুঁজেছিল তার সমান নয়, এমন কোনো নথি প্রত্যাখ্যান করে। স্পেসিফিকেশনে বলা হয়েছে, issuer-গুলো আলাদা হলে,
“ক্লায়েন্ট **কোনোভাবেই** মেটাডেটা ব্যবহার করবে না”। MCP Python SDK একই
তালিকা তৈরি করে, এবং একটি পরীক্ষা দুটিকে তুলনা করে। দেখুন
[ট্রান্সক্রিপ্ট 05](transcripts/05-pathful-issuer-discovery.md), যেখানে প্রথম দুটি
URL-এ ফেরত আসে `404`.

## রিফ্রেশ টোকেনের ওপর নির্ভর করবেন না

এই [রিফ্রেশ টোকেনের নিয়মগুলো](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) ক্লায়েন্টকে অনুমতি দেয়, প্রতিশ্রুতি নয়। কোনো ক্লায়েন্ট "**পারতে পারে** যোগ করতে
`offline_access` -কে `scope` প্যারামিটারে”, যখন authorization server তালিকাভুক্ত করে
এটিকে `scopes_supported`-এ, এবং এটি "**কোনোভাবেই** ধরে নিতে পারবে না যে রিফ্রেশ টোকেন
দেওয়া হবে; সিদ্ধান্ত নেওয়ার অধিকার AS-এরই থাকে”। MCP server-গুলোর "**উচিত নয়**" তালিকাভুক্ত করা
`offline_access` তাদের protected resource metadata-তে।

Tenant 1 তালিকাভুক্ত করে `offline_access` এবং `refresh_token` grant, কিন্তু এই
পরিস্থিতিতে এটি রিফ্রেশ টোকেন দেয় না। এটি দেয় `notes:read` এবং বাদ দেয়
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

ক্লায়েন্ট অতিরিক্ত scope দিয়ে আবার চেষ্টা করে না, এবং যে রিফ্রেশ টোকেন তার কাছে নেই সেটি দিয়ে রিফ্রেশ
অনুরোধও পাঠায় না। অ্যাক্সেস টোকেনের মেয়াদ শেষ হলে, প্রথমবার যে scope-গুলো চেয়েছিল ঠিক সেগুলো দিয়েই আবার অনুমোদন নেয়। দেখুন
ট্রান্সক্রিপ্ট 06
[ট্রান্সক্রিপ্ট 06](transcripts/06-refresh-token-declined.md).

ল্যাবের সর্বত্র দুটি সম্পর্কিত নিয়ম প্রযোজ্য:

- রিফ্রেশ কখনো scope বাড়ায় না। মূল অনুমতির চেয়ে বেশি scope চাওয়া রিফ্রেশ অনুরোধ
  প্রত্যাখ্যাত হয় `invalid_scope`
  ([RFC 6749 section 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  রিফ্রেশ টোকেন অন্য resource-এ স্থানান্তর করা যায় না, এবং প্রতিটি ঘূর্ণিত রিফ্রেশ টোকেন
  একবারই কাজ করে। বেশি scope চাইলে সবসময় ব্যবহারকারীর কাছে আবার অনুমতি চাইতে হয়।
- EMA অ্যাক্সেস টোকেনের সঙ্গে কোনো রিফ্রেশ টোকেন থাকে না। Authorization server
  ID-JAG-এর জন্য “রিফ্রেশ টোকেন ফেরত দেওয়া উচিত নয়”, এবং অ্যাক্সেস টোকেনের মেয়াদ শেষ হলে ক্লায়েন্ট নতুন
  ID-JAG পায়
  ([ID-JAG section 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## তিনটি ভিন্ন issuer যাচাই করুন

“Issuer” তিনটি পৃথক যাচাইয়ে আসে, এবং প্রতিটি ভিন্ন ধরনের
আক্রমণ থামায়:

| যাচাই | তুলনা করুন | যার সঙ্গে | নিয়ম | না মিললে |
| --- | --- | --- | --- | --- |
| মেটাডেটার issuer | `issuer` মেটাডেটা নথিতে | URL তৈরির সময় যে issuer ব্যবহার করেছেন | [RFC 8414 section 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | মেটাডেটা ব্যবহার করবেন না |
| Authorization response issuer | `iss` আপনার অ্যাপে ফেরত পাঠানো redirect-এ | যে issuer-এ ব্যবহারকারীকে পাঠিয়েছিলেন | [RFC 9207 section 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | কোড redeem করবেন না, এবং ত্রুটিটি দেখাবেন না |
| অ্যাক্সেস টোকেন issuer | `iss` টোকেনের claim | MCP server-এর নিজস্ব authorization server | [RFC 9068 section 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

দ্বিতীয় যাচাইটি mix-up আক্রমণ ঠেকায়, যেখানে ক্ষতিকর authorization server
আপনার অ্যাপকে প্রতারিত করে অন্য সার্ভারের কোড তার কাছে পাঠাতে বাধ্য করে। MCP ক্লায়েন্টদের "**অবশ্যই**
প্রেরণের আগে RFC9207 Section 2.4-এ বর্ণিত যাচাই
যে কোনো token endpoint-এ authorization code পাঠানোর আগে করতে হবে”, এবং তারা সাধারণ string
তুলনা করে; বড়-ছোট অক্ষর এক করে না বা শেষে থাকা slash স্বাভাবিক করে না
([Authorization response validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` response-এ | ক্লায়েন্টের করণীয় |
| --- | --- | --- |
| `true` | আছে | সংরক্ষিত issuer-এর সঙ্গে তুলনা করুন |
| `true` | নেই | response প্রত্যাখ্যান করুন |
| `false` অথবা নেই | আছে | সংরক্ষিত issuer-এর সঙ্গে তুলনা করুন |
| `false` অথবা নেই | নেই | এগিয়ে যান |

ল্যাবের পরীক্ষাগুলো MCP Python SDK-এর
`validate_authorization_response_iss`-এর বিরুদ্ধে ওই সারণির প্রতিটি সারি চালায়, এবং নিশ্চিত করে যে অমিল হলে
কোনো token request পাঠানোর আগেই ক্লায়েন্ট থেমে যায়। এর মধ্যে থাকা TypeScript নমুনা
[MCP security](../../02-Security/samples/cimd-dcr-auth/README.md) একই
যাচাইগুলো রেখেছে
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“issuer না মিললে token exchange-এর আগেই থামতে হবে”।

> [!WARNING]
> টোকেনের subject দেখে বোঝা যায় না কে সেটি ইস্যু করেছে। ID-JAG এবং অ্যাক্সেস
> টোকেন—দুটিই `00u-alice`সম্পর্কে। সবসময় যাচাই করুন `iss`, `aud`, এবং `typ`
> একসঙ্গে; আর শুধু আপনার কনফিগার করা issuer-গুলোকেই বিশ্বাস করুন।

## প্রতি authorization server-এ একবার নিবন্ধন করুন

সব বিকল্প সমর্থনকারী ক্লায়েন্টদের "**উচিত**" এই ক্রমে নিবন্ধন করা
([ক্লায়েন্ট নিবন্ধন](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. সেই authorization server-এর জন্য আগে থেকে নিবন্ধিত ক্লায়েন্ট তথ্য।
2. একটি Client ID Metadata Document (CIMD), যখন authorization server সেটি নির্ধারণ করে
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR), যা অবচিত এবং রাখা হয়েছে
   পেছনের দিকের সামঞ্জস্যের জন্য।
4. ব্যবহারকারীকে জিজ্ঞাসা করুন।

শংসাপত্র যে authorization server সেগুলো ইস্যু করেছে, তারই জন্য। ক্লায়েন্টদের
"**অবশ্যই** সেই নির্দিষ্ট authorization server-এর সঙ্গে শংসাপত্রগুলো যুক্ত করতে হবে
যেটি সেগুলো ইস্যু করেছে; authorization server-এর `issuer` identifier অনুযায়ী”, এবং
"**কখনোই** ভিন্ন authorization server-এর শংসাপত্র পুনর্ব্যবহার করা যাবে না”
(একই পৃষ্ঠা, Authorization Server Binding).

এখানে [ট্রান্সক্রিপ্ট 07](transcripts/07-client-registration.md), নোটস সার্ভার
tenant 1 থেকে tenant 2-তে যায়। তিনটি ডেস্কটপ ক্লায়েন্টের কাছে আছে `notes-desktop`,
tenant 1-এর ইস্যু করা, তাই কোনোটিই সেগুলো tenant 2-তে পাঠায় না:

- CIMD ক্লায়েন্ট তার HTTPS client ID ব্যবহার করে, যা CIMD সমর্থনকারী যেকোনো authorization
  server-এ কাজ করে। এটি কখনো registration endpoint-এ কল করে না।
- যে DCR ক্লায়েন্ট `application_type` বাদ দেয়, তাকে প্রত্যাখ্যান করা হয়, কারণ OIDC
  এটিকে `web` হিসেবে ধরে এবং একটি `web` অ্যাপ loopback redirect URI ব্যবহার করতে পারে না। DCR
  ক্লায়েন্টদের "**অবশ্যই** উপযুক্ত একটি নির্দিষ্ট করতে হবে `application_type`".
- যে DCR ক্লায়েন্ট পাঠায় `application_type: "native"` সফল হয়, এবং সংরক্ষণ করে
  নতুন client ID-টি tenant 2-এর issuer-এর অধীনে।

DCR দিয়ে সার্ভিস পরিচয়ও তৈরি করা যায় না। এই
ল্যাবের authorization server কেবল public client নিবন্ধন করে, যাদের `authorization_code` এবং
`refresh_token` grant আছে; আর CIMD document নিজেকে দিতে পারে না
`client_credentials`.

## সার্ভার যাচাই করতে পারে এমন অনুরোধের মেটাডেটা পাঠান

ট্রান্সক্রিপ্টের প্রতিটি MCP অনুরোধে থাকে `Mcp-Method` এবং `Mcp-Name`
JSON-RPC body-এর পাশাপাশি header
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
ফিক্সচার MCP server টোকেন পরীক্ষা করে, তারপর এমন অনুরোধ প্রত্যাখ্যান করে যার header
body-এর সঙ্গে মেলে না—HTTP `400` এবং JSON-RPC error দিয়ে `-32020`, কোনো টুল
চালানোর আগেই।
ক্লায়েন্ট প্রতিটি `_meta` অনুরোধে protocol version এবং client info-ও পাঠায়
অনুরোধে, কারণ কোনো session এগুলো মনে রাখে না।

## ল্যাব চালান

অনুসরণ করুন [Python solution](solution/python/README.md) সেটআপ করতে, তারপর চালান
ডেমোটি `solution/python`:

```powershell
python -W error demo.py
```

ডেমোটি আটটি scenario চালায় এবং একটি JSON প্রতিবেদন ছাপে। সংরক্ষিত HTTP
ট্রান্সক্রিপ্টগুলোতে একই অনুরোধগুলো wire-এ দেখানো হয়েছে:

| ট্রান্সক্রিপ্ট | কী দেখতে হবে |
| --- | --- |
| [01 ব্যবহারকারীর প্রতিনিধিত্ব](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` redirect-এ, ধাপে ধাপে উন্নীত করে `notes:read notes:write` |
| [02 ক্লায়েন্ট ক্রেডেনশিয়ালস](transcripts/02-client-credentials.md) | ক্লায়েন্ট assertion, `sub` এর সমান `client_id`, `403 user_delegation_required` |
| [03 এন্টারপ্রাইজ-পরিচালিত অনুমোদন](transcripts/03-enterprise-managed-authorization.md) | টোকেন বিনিময় `audience`, JWT bearer grant, MCP server ID-JAG প্রত্যাখ্যান করে |
| [04 এক্সটেনশন ঘোষণা করা হয়নি](transcripts/04-extension-not-advertised.md) | কোনো IdP অনুরোধ নেই, বিকল্প হিসেবে authorization code flow |
| [05 পাথ-সহ issuer আবিষ্কার](transcripts/05-pathful-issuer-discovery.md) | দুটি `404` উত্তর, তারপর তৃতীয় URL-এ মেটাডেটা |
| [06 রিফ্রেশ টোকেন প্রত্যাখ্যাত](transcripts/06-refresh-token-declined.md) | `offline_access` অনুরোধ করা হয়েছে, `notes:read` মঞ্জুর হয়েছে, পুনরায় অনুমোদন |
| [07 ক্লায়েন্ট নিবন্ধন](transcripts/07-client-registration.md) | CIMD, একটি প্রত্যাখ্যাত DCR অনুরোধ, তারপর `application_type` `native` |

### প্রত্যাশিত আউটপুট

এখানে প্রতিবেদনটি সংক্ষিপ্ত করা হয়েছে: কিছু কী বাদ রাখা হয়েছে, এবং দেখানো প্রতিটি মান
ডেমোর সঙ্গে হুবহু মেলে। একটি পরীক্ষা এই ব্লকটিকে `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## আচরণ যাচাই করুন

থেকে `solution/python`, চালান:

```powershell
python -W error -m pytest -q
```

৩৩টি পরীক্ষা সফল হবে বলে প্রত্যাশা করুন। প্রতিটি পরীক্ষা শেষে একটি অডিট করা হয়, যা অনুরোধের
লগ পড়ে, ইস্যু করা বা গৃহীত প্রতিটি টোকেন যাচাই করে এবং সেটিকে
কনফিগারেশন থেকে নেওয়া সীমার সঙ্গে মিলিয়ে দেখে: প্রতিটি MCP সার্ভারের নির্ধারিত স্কোপ, প্রতিটি
সার্ভিসের অনুমোদিত সীমা এবং প্রতিটি গ্রুপের IdP নীতি। রিফ্রেশও যাচাই করা হয়
যে গ্রান্ট থেকে এটি এসেছে, তার বিপরীতে। ফলে কোনো ফ্লো গোপনে
অ্যাক্সেস বাড়ালেও কোনো পরীক্ষা সফল হতে পারে না, এবং একটি মেটা-পরীক্ষা প্রমাণ করে যে অডিটটি প্রতিটি ধরনের অ্যাক্সেস বৃদ্ধি শনাক্ত করে।

| মানদণ্ড | পরীক্ষা |
| --- | --- |
| ID-JAG বিনিময় চিত্রের ইস্যুকারী ও অডিয়েন্স বাস্তব টোকেনের সঙ্গে মেলে | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ক্লায়েন্ট ক্রেডেনশিয়াল চুক্তির চিত্রের ইস্যুকারী ও অডিয়েন্স বাস্তব টোকেনের সঙ্গে মেলে | `test_c1_client_credentials_contract_issuers_and_audiences` |
| সার্ভিস পরিচয় বনাম ব্যবহারকারী প্রতিনিধিত্বের সারণি ফিক্সচারের সঙ্গে মেলে | `test_c2_service_identity_versus_user_delegation_table` |
| শুধু স্থানীয় মেটাডেটা, সকেট নিষ্ক্রিয় রেখে | `test_c3_all_metadata_comes_from_local_fixtures` |
| পাথযুক্ত ইস্যুকারী: SEP-2351-এর ক্রমে প্রথমে সংযোজন, তারপর শেষে যোগ | `test_c4_pathful_issuer_insertion_then_appending_order` |
| অনুমোদন সার্ভার একটি রিফ্রেশ টোকেন প্রত্যাখ্যান করে, এবং ক্লায়েন্ট একই স্কোপ নিয়ে পুনরায় অনুমোদন করে | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE-সহ ব্যবহারকারী প্রতিনিধিত্ব এবং `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| তিনটি স্বতন্ত্র অডিয়েন্স, এবং MCP সার্ভার কখনো ID-JAG গ্রহণ করে না | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ভুল অডিয়েন্সের টোকেন প্রত্যাখ্যাত হয় | `test_wrong_audience_token_rejected` |
| EMA বিজ্ঞাপিত না হলে বিকল্প ব্যবস্থা | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| ক্লায়েন্ট ক্রেডেনশিয়াল সমর্থিত নয় | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` টোকেন অনুরোধের আগেই অমিল প্রত্যাখ্যাত হয় | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| তিনটি ইস্যুকারী যাচাই স্বতন্ত্র | `test_three_issuer_checks_are_distinct` |
| রিফ্রেশ কখনো স্কোপ বাড়ায় না | `test_refresh_never_broadens_scope` |
| EMA রিফ্রেশ টোকেন নয়, নতুন ID-JAG দিয়ে নবায়ন করে | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| অনুমোদন সার্ভার ত্রুটিপূর্ণ ID-JAG প্রত্যাখ্যান করে: ভুল `aud`, `resource`, `client_id`, `typ`, অথবা সাইনিং কী, মেয়াদোত্তীর্ণ, বিষয় অনুপস্থিত, কিংবা ID-JAG-এর চেয়ে বেশি স্কোপ | `test_as_rejects_id_jag_claim_violations` |
| টোকেন বিনিময়ের সময় IdP গ্রুপ নীতি এবং অডিয়েন্সের নিয়ম প্রয়োগ করে | `test_idp_enforces_policy_on_token_exchange` |
| ক্লায়েন্ট ক্রেডেনশিয়াল প্রতিটি সার্ভিসের অনুমোদিত সীমার মধ্যে থাকে | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| উভয় টোকেন এন্ডপয়েন্ট একাধিক ক্লায়েন্ট প্রমাণীকরণ পদ্ধতি HTTP 400 দিয়ে প্রত্যাখ্যান করে `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` এবং `Mcp-Name` বডির সঙ্গে মিলতে হবে | `test_mcp_request_headers_must_match_body` |
| ইস্যুকারী অনুযায়ী কী করা ক্রেডেনশিয়াল | `test_credentials_keyed_by_issuer_after_server_moves` |
| নিবন্ধনের ক্রম, CIMD এবং DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK প্রোভাইডারগুলো ফিক্সচারের সঙ্গে কাজ করে | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| অডিট অ্যাক্সেস বৃদ্ধি শনাক্ত করে | `test_audit_detects_each_kind_of_broadening` |
| ট্রান্সক্রিপ্টগুলো এবং এই README ফিক্সচারের সঙ্গে মেলে | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

এই [TypeScript পোর্ট](solution/typescript/README.md) পরীক্ষাগুলো চালায়
একই অডিট দিয়ে। `solution/typescript`থেকে চালান `npm ci`, `npm run build`, এবং
`npm test`। এগুলো তিনটি অডিয়েন্স, ভুল-অডিয়েন্স প্রত্যাখ্যান,
বিকল্প ব্যবস্থা এবং তার যথাযথ ব্যর্থতা, RFC 9207 `iss` অমিল, প্রত্যাখ্যাত
রিফ্রেশ টোকেন, পাথযুক্ত ডিসকভারি এবং ইস্যুকারী অনুযায়ী কী করা ক্রেডেনশিয়াল পরীক্ষা করে।

## বাস্তব টেন্যান্টে পরীক্ষা করে দেখুন

বাস্তব পরিচয় প্রদানকারীর সঙ্গে ল্যাবটি পুনরায় চালাতে, প্রথমে তার প্রকাশিত
মেটাডেটা দেখুন। খুঁজে দেখুন `authorization_grant_profiles_supported` MCP-তে
অনুমোদন সার্ভারে এবং `identity_chaining_requested_token_types_supported`
IdP-তে। এর কোনোটি না থাকলে, প্রোভাইডার EMA সমর্থন করে না এবং আপনার
ক্লায়েন্টের ট্রান্সক্রিপ্ট 04-এর মতো বিকল্প ব্যবস্থায় যাওয়া উচিত। এরপর ডিকোড করা টোকেনগুলো
সারণির সঙ্গে তুলনা করুন [ল্যাবের প্রতিটি টোকেন](#every-token-in-the-lab).

> [!NOTE]
> এই ল্যাবটি Microsoft Entra ID, Okta বা অন্য কোনো
> হোস্টেড IdP-তে চালানো হয়নি। কোনো নির্দিষ্ট প্রোভাইডার ID-JAG ইস্যু করে কি না, এবং করলে কোন কোন ক্লেইমসহ, তা
> **যাচাই করা হয়নি** এখানে। [Entra ID-এর পাঠ](../mcp-security-entra/README.md)
> বাস্তব টেন্যান্ট ব্যবহার করে কার্যকর ব্যবহারকারী প্রতিনিধিত্বের সেটআপ দেখায়।

## এই ল্যাব যা যাচাই করে না

এগুলো পরীক্ষায় চালানো হয়নি, এবং প্রতিটির পাশে **যাচাই করা হয়নি**:

- বাস্তব পরিচয় প্রদানকারীদের আচরণ, যার মধ্যে Microsoft Entra ID এবং Okta-ও রয়েছে।
- বাস্তব নেটওয়ার্কিং এবং TLS। সব অনুরোধ ইন-প্রসেস ফাংশন কল।
- TypeScript পোর্টে পুনরাবৃত্তি করা হয়নি এমন Python ল্যাবের অংশ, যেমন
  SDK প্রোভাইডার পরীক্ষা এবং CIMD ও DCR নিবন্ধন। README-তে সেগুলোর তালিকা আছে।
- এই README-এর Markdown লিন্টিং এবং Mermaid রেন্ডারিং।
- সম্পূর্ণ MCP সার্ভার কনফরম্যান্স। ফিক্সচার সার্ভারটি শুধু `tools/call` -এর উত্তর দেয়।
  এর capabilities অবজেক্টটি সেই অবজেক্ট, যা একটি `server/discover` ফলাফলে থাকতে পারে,
  কিন্তু এটি `server/discover` পদ্ধতিটি পরিবেশন করে না।
- টোকেন বিনিময়ের বিষয় হিসেবে SAML assertion বা IdP রিফ্রেশ টোকেন।
- প্রোডাকশনের কী ব্যবস্থাপনা। ফিক্সচারগুলো চালুর সময় সাময়িক কী তৈরি করে।

## অন্যান্য পাঠের সঙ্গে এর সম্পর্ক

- [MCP নিরাপত্তা](../../02-Security/README.md) MCP-এর জন্য OAuth পরিচয় করিয়ে দেয় এবং এতে রয়েছে
  TypeScript CIMD ও DCR নমুনা।
- [Entra ID](../mcp-security-entra/README.md) ব্যবহারকারী প্রতিনিধিত্বের জন্য সাধারণ Entra অ্যাক্সেস
  টোকেন ইস্যু করে। এতে ID-JAG বিনিময় দেখানো হয় না।
- [OAuth 2.0 ডেমো](../mcp-oauth2-demo/README.md) একটি Spring অনুমোদন
  সার্ভার চালায়, যেখানে `client_credentials`রয়েছে। এটি ক্লায়েন্ট ক্রেডেনশিয়াল
  এক্সটেনশনের চুক্তির আগের, যেমন ক্লায়েন্ট অ্যাসারশনের অডিয়েন্স।

## উৎসের উৎস-নির্দেশ

নিচের প্রকাশিত পৃষ্ঠাগুলোর সঙ্গে 2026-12-03 তারিখে যাচাই করা হয়েছে। উভয় অনুমোদন
এক্সটেনশনকে **স্থিতিশীল** হিসেবে
[এক্সটেনশনগুলোর সারসংক্ষেপে](https://modelcontextprotocol.io/extensions/overview).

### আদর্শিক উৎস

| বিষয় | উৎস | অবস্থা |
| --- | --- | --- |
| EMA: টোকেন বিনিময় `audience` এবং `resource` (MUST), অ্যাক্সেস টোকেন অডিয়েন্স (MUST), ডিসকভারি এর মাধ্যমে `authorization_grant_profiles_supported` | [EMA সারসংক্ষেপ](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA স্পেসিফিকেশন 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) অনুচ্ছেদ 4, 5.1, 6 | SEP-990, স্থিতিশীল |
| ID-JAG ফরম্যাট, `typ` `oauth-id-jag+jwt`, রিফ্রেশ টোকেন নেই (SHOULD NOT), IdP মেটাডেটা | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) অনুচ্ছেদ 4.4.1, 4.4.3, 7 | IETF ইন্টারনেট-খসড়া |
| ক্লায়েন্ট ক্রেডেনশিয়াল: অ্যাসারশন `iss`, `sub`, এবং `aud` (শুধু ইস্যুকারী), ক্লায়েন্টের সক্ষমতা `_meta`, ঐচ্ছিক সার্ভার বিজ্ঞাপন | [OAuth ক্লায়েন্ট ক্রেডেনশিয়াল](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [স্পেসিফিকেশন 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, স্থিতিশীল |
| এক্সটেনশনগুলো ঐচ্ছিক; সমর্থিত না হলে বিকল্প ব্যবস্থা নিন বা প্রত্যাখ্যান করুন | [এক্সটেনশনগুলোর সারসংক্ষেপ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | বর্তমান |
| পাথযুক্ত ইস্যুকারী ডিসকভারির ক্রম (MUST), মেটাডেটার ইস্যুকারী হুবহু মেলা (MUST) | [অনুমোদন সার্ভার ডিসকভারি](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), রিফ্রেশ টোকেন ধরে নেওয়া যাবে না (MUST NOT), রিসোর্স মেটাডেটায় নেই (SHOULD NOT) | [রিফ্রেশ টোকেন](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| স্টেপ-আপে স্কোপগুলোর সমন্বিত সেট চাওয়া হয় | [স্টেপ-আপ অনুমোদন প্রবাহ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| অনুমোদন প্রতিক্রিয়া `iss` যাচাইকরণ (MUST), স্বাভাবিকীকরণ নয় (MUST NOT) | [অনুমোদন প্রতিক্রিয়া যাচাইকরণ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| নিবন্ধনের ক্রম (SHOULD), `application_type` (MUST), ইস্যুকারী অনুযায়ী কী করা ক্রেডেনশিয়াল (MUST) | [ক্লায়েন্ট নিবন্ধন](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR অবচিত |
| রিফ্রেশে স্কোপ বাড়ানো যায় না | [RFC 6749-এর অনুচ্ছেদ 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| মেটাডেটা URL এবং ইস্যুকারী মেলে | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) অনুচ্ছেদ 3.1 এবং 3.3 | RFC |
| অ্যাক্সেস টোকেন `typ` `at+jwt` এবং `iss` এবং `aud` যাচাই | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) অনুচ্ছেদ 4 | RFC |
| টোকেন বিনিময়, JWT bearer grant ও ক্লায়েন্ট অ্যাসারশন, PKCE, রিসোর্স ইন্ডিকেটর, সুরক্ষিত রিসোর্স মেটাডেটা | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### ল্যাবের অনুশীলন, স্পেসিফিকেশন নয়

- এই `user_delegation_required` ত্রুটি এবং সার্ভিস টোকেন দিয়ে ব্যবহারকারীর টুলে কল করা যায় না—এই নিয়ম
  এই ল্যাবের সার্ভার নীতি।
- IdP-এর গ্রুপ নীতি, প্রতি-সার্ভিস স্কোপ সীমা এবং
  বাদ দেওয়ার অনুমোদন সার্ভারের সিদ্ধান্ত `offline_access` ফিক্সচারের সেটিংস।
- রিফ্রেশ টোকেন প্রত্যাখ্যাত হলে একই স্কোপ নিয়ে পুনরায় অনুমোদন করা একটি নিরাপদ
  অনুশীলন, যা উপরের MUST NOT থেকে অনুসৃত। স্পেসিফিকেশন
  এরপর ক্লায়েন্ট কী করবে তা নির্ধারণ করে না।
- ব্যবহারকারী বিষয়ের সঙ্গে মিলে যায় এমন ক্লায়েন্ট ID প্রত্যাখ্যান করা, পুনর্ব্যবহৃত
  অ্যাসারশন প্রত্যাখ্যান করা এবং অ্যাসারশনের মেয়াদ 300 সেকেন্ডে সীমিত রাখা—এসব শক্তিশালীকরণের
  পছন্দ।
- `X-Fixture-User` ব্রাউজার সেশনের বিকল্প হিসেবে ব্যবহৃত হয়। বাস্তব অনুমোদন সার্ভার
  কুকি এবং সাইন-ইন পৃষ্ঠা ব্যবহার করে।

ফিরে যান [উন্নত বিষয়](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->