# Skills, Server Cards এবং Events-এর তুলনা

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards এবং Events হলো MCP-এর আনুষ্ঠানিক এক্সটেনশন। তিনটিই
এখন **বেটা**: "বাস্তব ব্যবহারে স্বাগত। পরিবর্তন-ব্রেকিং পরিবর্তনগুলো নথিভুক্ত করা হয়।” প্রতিটি
সহজেই অন্য কিছুর সঙ্গে গুলিয়ে ফেলা যায়, এবং এগুলোর কোনোটিই
কোনো কাজ করার অনুমতি দেয় না। এই পৃষ্ঠায় বলা হয়েছে প্রতিটি কী মানসম্মত করে, এর প্রবাহ
কীভাবে কাজ করে, এবং এটি কী প্রমাণ করে না।

একটি হোটেলের কথা ভাবুন। Skill হলো একটি মুদ্রিত পদ্ধতি, যা সামনের ডেস্ক আপনাকে
দেয়, আর তাতে থাকে কোন ডেস্ক এটি দিয়েছে তার সিল। Server Card হলো সামনের
সাইনবোর্ড। কোনো পার্সেল এলে Event হলো ডেস্ক থেকে আপনার ঘরে ফোন করা। আপনি
পদ্ধতিটি অনুসরণ করার আগে পড়বেন, ডেস্কের ব্যক্তির সঙ্গে সাইনবোর্ড মিলিয়ে দেখবেন,
তবুও পার্সেল নিতে নিচে যাবেন কি না, তা নিজেই সিদ্ধান্ত নেবেন।

এক্সটেনশনগুলো ডিফল্টভাবে বন্ধ থাকে। একটি সার্ভার এক্সটেনশনের ঘোষণা দেয়
`server/discover`, এবং ক্লায়েন্ট কেবল তখনই এটি ব্যবহার করে, যখন সেটিতে সম্মতি দেয় ও সেই
এই ল্যাবে নির্দিষ্ট করা Python SDK, `mcp==2.3.0`-এ কোনো অন্তর্নির্মিত
তিনটির কোনোটির জন্যই সমর্থন নেই: এর সোর্সে খুঁজলে কোনো `skills/list`,
`skills/get`, `events/list`, `events/poll`বা `server-card`পাওয়া যায় না। তাই
এই পৃষ্ঠার একমাত্র চালানো যায় এমন অংশ হলো Server Card-এর ঐচ্ছিক পাঠ, যা ল্যাবটি
নিজ হাতে বাস্তবায়ন করে।

## এক নজরে

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **এক্সটেনশন** | `io.modelcontextprotocol/skills` | MCP Server Card, মিডিয়া টাইপ `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **পর্যায়** | বেটা, গন্তব্য এখনো নির্দিষ্ট নয় | বেটা, গন্তব্য এখনো নির্দিষ্ট নয় | বেটা, গন্তব্য এখনো নির্দিষ্ট নয় |
| **থেকে এক্সটেনশনগুলোর সারসংক্ষেপে বেটা লেবেল** | 2026-10-29 (স্পেসিফিকেশনটিও সেদিন `specification/beta/` সেই পর্যায়ে গেছে) | 2026-10-29 | 2026-11-20 (স্পেসিফিকেশনটি 2026-11-19-এ বেটা পর্যায়ে যুক্ত হয়েছিল) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), চূড়ান্ত। খোলা হয়েছে 2026-04-23, মার্জ হয়েছে 2026-09-13। | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), চূড়ান্ত। খোলা হয়েছে 2026-01-21, মার্জ হয়েছে 2026-10-06। | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), চূড়ান্ত। খোলা হয়েছে 2026-10-05, মার্জ হয়েছে 2026-11-19। |
| **এটি যা মানসম্মত করে** | MCP-এর মাধ্যমে Agent Skills পরিবেশন: `skills/list`, `skills/get`, ঐচ্ছিক `resources/directory/read`, এবং frontmatter-সহ একটি skill এন্ট্রি, সঙ্গে ফাইল ডাইজেস্টের একটি manifest। ফাইল পড়া হয় `resources/read`. | একটি JSON নথি, যা সংযোগ স্থাপনের আগে একটি সার্ভারের পরিচয় ও সংযোগের বিবরণ দেয়; এটি পাওয়া যায় AI Catalog-এর মাধ্যমে `/.well-known/ai-catalog.json` | আর্গুমেন্টসহ আপস্ট্রিম ইভেন্টে সাবস্ক্রাইব করা: `events/list`, এরপর পোল (`events/poll`), পুশ (`events/stream`)বা webhook (`events/subscribe`) পুনরায় চালু করা যায় এমন কার্সরসহ ডেলিভারি |
| **এটি কে পরিবেশন করে** | আপনার MCP সংযোগের মাধ্যমে সংযুক্ত MCP সার্ভার | HTTP origin-এ সার্ভার অপারেটর। একটি ক্যাটালগ অন্য ডোমেইনের কার্ডের দিকে নির্দেশ করতে পারে। | একটি সংযুক্ত MCP সার্ভার, যা মেইল বা ইনসিডেন্টের মতো আপস্ট্রিম সিস্টেমের সঙ্গে সংযোগ স্থাপন করে |
| **আপনি কখন এটি পড়েন** | এর পরে `server/discover` এক্সটেনশনের ঘোষণা দেয়, যখন হোস্ট তার skill তালিকা তৈরি করে বা মডেল কিংবা ব্যবহারকারী কোনো skill বেছে নেয় | দূরবর্তী HTTP সার্ভারে সংযোগ করার আগে, যেমন সংযোগ কনফিগার করার সময় | এর পরে `server/discover` এক্সটেনশনের ঘোষণা দেয়, যখন আপনি সাবস্ক্রাইব করেন এবং প্রতিবার কোনো ইভেন্ট এলে |
| **এটি যা প্রমাণ করে না** | skill-টি নিরাপদ, বা আপনার ধারণামতো কারও লেখা—তা নয়। ডাইজেস্ট প্রমাণ করে ফাইলটি এন্ট্রির সঙ্গে মেলে, কিন্তু কোনোটিই বিশ্বাসযোগ্য—তা প্রমাণ করে না। skill-এর নাম লেখকত্ব বা সমর্থনের পরিচয় বহন করে না। | কর্তৃত্বপূর্ণ কিছুই নয়। নিরাপত্তা বা অ্যাক্সেস-নিয়ন্ত্রণের সিদ্ধান্তে ক্লায়েন্টদের অবশ্যই কার্ডের বিষয়বস্তুকে কর্তৃত্বপূর্ণ বলে গণ্য করা যাবে না। ব্যবহারকারীভেদে এক্সটেনশন সমর্থন ভিন্ন হতে পারে। কার্ডে কোনো টুলের তালিকা থাকে না। | পেলোড সত্য বা নিরাপদ—তা নয়। টুলের ফলাফলের মতো পেলোডও অবিশ্বস্ত। ইভেন্ট পাওয়া কখনোই এজেন্টকে কাজ করার অনুমতি দেয় না। |
| **এর সঙ্গে এক নয়** | ভেন্ডরের skills, যেমন [Microsoft Foundry agents-এর skills (প্রিভিউ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), যা আপনি ওই পণ্যের ভেতরে লিখে সংস্করণ নিয়ন্ত্রণ করেন। স্থানীয় ফাইলসিস্টেমের skills, যেগুলোর অনুকরণ MCP-পরিবেশিত কোনো skill-কে হোস্টদের অবশ্যই করতে দেওয়া যাবে না। একটি tool, যা মডেলকে নির্দেশ দেওয়ার বদলে সার্ভারে চলে। | একটি registry `server.json`, যেখানে প্রকাশক একটি প্রমাণীকৃত namespace-এর অধীনে MCP Registry-তে জমা দেন। `server/discover`, যা সংযোগভিত্তিক ও তাৎক্ষণিক। আপনার ব্যবহারের অনুমতি থাকা টুলগুলোর ব্যবহারকারীভিত্তিক ক্যাটালগ। | `notifications/tools/list_changed` এবং বাকি `list_changed` গোত্র, যেগুলো শুধু জানায় যে একটি তালিকা বদলেছে; এতে কোনো আর্গুমেন্ট, পেলোড বা কার্সর থাকে না। `notifications/resources/updated`. Tasks, যা ক্লায়েন্ট নিজে শুরু করা কোনো অপারেশনের অগ্রগতি অনুসরণ করে। |
| **এই ল্যাবে সমর্থন `mcp==2.3.0`** | কোনোটিই নয় | কোনোটিই নয়। এই ল্যাব নিজস্ব কোড দিয়ে কার্ড আনে ও যাচাই করে। | কোনোটিই নয় |
| **এই ল্যাবে** | এখানে তুলনা করা হয়েছে, চালানো হয়নি | বেটা [ঐচ্ছিক পাঠ](README.md#elective-check-a-server-card-against-serverdiscover) | এখানে তুলনা করা হয়েছে, চালানো হয়নি |

registry তালিকা, Server Card, `server/discover`এবং `tools/list`
পাশাপাশি দেখতে দেখুন
[সার্ভার সম্পর্কে জানার চারটি উপায়](README.md#four-ways-to-learn-about-a-server).

## Origin-সীমাবদ্ধ Skills আবিষ্কার

একটি skill-এর পরিচয় হলো সেটি পরিবেশন করা সার্ভারটির জন্য হোস্টের দেওয়া লেবেল
এবং skill-এর URI-এর জোড়া। দুটি সার্ভারই পরিবেশন করতে পারে
`skill://refunds/SKILL.md`, কিন্তু সেগুলো পরস্পর সম্পর্কহীন দুটি skill।

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. সার্ভার ঘোষণা করে `resources` এবং `io.modelcontextprotocol/skills` -কে
   `server/discover`ক্লায়েন্টরা কেবল তখনই কল করে `skills/list` এবং `skills/get` এর পরেই
   তারা সেই ঘোষণা দেখতে পায়।
2. `skills/list` প্রতিটি skill-এর frontmatter এবং তার ফাইলগুলোর পূর্ণ manifest ফেরত দেয়
   SHA-256 ডাইজেস্ট ও আকারসহ। হোস্টের কাছে শুধু URI থাকলে,
   `skills/get` সেই একটি এন্ট্রি ফেরত দেয়। অজানা URI ফেরত দেয় `-32602`.
3. হোস্ট তালিকাভুক্ত কোনো ফাইল পড়লে, তার আকার ও ডাইজেস্ট অবশ্যই যাচাই করতে হবে, এবং
   মেলে না এমন বিষয়বস্তু অবশ্যই ব্যবহার করা যাবে না। এন্ট্রির সঙ্গে
   `SKILL.md` frontmatter-ও অবশ্যই মিলিয়ে দেখতে হবে।
4. মডেলের প্রসঙ্গে প্রবেশের সময় হোস্টদের অবশ্যই skill-এর বিষয়বস্তুতে তার উৎস-সার্ভারের ট্যাগ দিতে হবে, এবং সার্ভার শনাক্ত করতে হবে হোস্ট-নির্ধারিত লেবেল দিয়ে,
   এবং সার্ভারগুলো শনাক্ত করতে হবে হোস্ট-নির্ধারিত লেবেল দিয়ে,
   দিয়ে নয় `serverInfo.name`.
5. হোস্ট কোনো অনুমোদন সংরক্ষণ করলে, সেটিকে অবশ্যই প্রতিটি `uri` এবং
   `digest` এন্ট্রির সঙ্গে আবদ্ধ করতে হবে। ভিন্ন সেট হলে অনুমোদন বাতিল হয়, এবং
   লোড বা চালানোর আগে হোস্টকে অবশ্যই আবার জিজ্ঞাসা করতে হবে।

আবিষ্কার মানেই অনুমতি নয়। হোস্টদের অবশ্যই skill-এর বিষয়বস্তুকে অবিশ্বস্ত ইনপুট হিসেবে গণ্য করতে হবে
এবং এটিকে অন্য প্রসঙ্গের চেয়ে উচ্চতর কর্তৃত্ব দিতে পারবে না। হোস্ট-পক্ষের কোড
নির্বাহ এবং `allowed-tools` ফিল্ডের জন্য প্রতিটি skill-এর স্পষ্ট অনুমোদন প্রয়োজন।
স্পেসিফিকেশন হোস্টকে অনুমোদন না পাওয়া পর্যন্ত লোডিং আটকে রাখার সুযোগ দেয়; এই ল্যাবে আমরা তা করি, এবং
manifest বদলালেই আবার জিজ্ঞাসা করি।

Skills [ঐচ্ছিক পাঠ](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
রেকর্ড করা snapshot-এর বিপরীতে প্রতিটি নম্বরযুক্ত ধাপ পরীক্ষা করে
`SkillsElectiveTests` এর মধ্যে
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
এই ল্যাবে কোনো লাইভ `skills/list` সার্ভার নেই।

## সর্বজনীন Server Card আনা

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. ডোমেইন-স্তরের আবিষ্কার করা ক্লায়েন্টদের চেষ্টা করা উচিত
   `/.well-known/ai-catalog.json`.
2. একটি Server Card এন্ট্রিতে থাকে `identifier`, একটি `type` -এর
   `application/mcp-server-card+json`এবং ঠিক একটি `url` অথবা `data`.
3. ক্লায়েন্টের পাঠানো উচিত `Accept: application/mcp-server-card+json` যখন এটি
   কার্ডটি পায়। সার্ভার তার কার্ড হোস্ট করতে পারে
   `<streamable-http-url>/server-card`.
4. প্রোডাকশনে হোস্ট করা কার্ডে অবশ্যই HTTPS ব্যবহার করতে হবে। HTTP শুধু স্থানীয় ডেভেলপমেন্টের জন্য
   —তাই এই ঐচ্ছিক পাঠ কেবল `127.0.0.1`.
5. ক্লায়েন্টদের কার্ডের দাবিগুলো লাইভ সংযোগের সঙ্গে যাচাই করা উচিত, এবং
   দুটির মধ্যে অমিল হলে রানটাইমের মানকে অগ্রাধিকার দেওয়া উচিত। নিরাপত্তা বা অ্যাক্সেস-নিয়ন্ত্রণের সিদ্ধান্তে ক্লায়েন্টদের অবশ্যই কার্ডের
   বিষয়বস্তুকে কর্তৃত্বপূর্ণ বলে গণ্য করা যাবে না।

আবিষ্কার মানেই অনুমতি নয়। কার্ড হলো আগাম দেওয়া সর্বজনীন বিবরণ। এতে
টুলের তালিকা নেই, এটি ব্যবহারকারীভিত্তিক নয়, এবং এক্সটেনশন সমর্থন
আলোচনার মাধ্যমে নির্ধারিত হয় `server/discover`.

## আপস্ট্রিম Events ডেলিভারি

এই ধারায় পোল ডেলিভারি দেখানো হয়েছে। পুশ ও webhook-ও একই
ঘটনার কাঠামো ডেলিভার করে।

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. ক্লায়েন্টের অবশ্যই পাঠানো যাবে না `events/*` অনুরোধ, এমন সার্ভারে যা
   এক্সটেনশনের ঘোষণা দেয়নি।
2. `events/list` প্রতিটি ইভেন্টের ধরন বর্ণনা করে। ক্লায়েন্ট একটি নাম
   ও আর্গুমেন্ট দিয়ে সাবস্ক্রাইব করে, এবং একটি `null` কার্সরের অর্থ “এখন থেকে শুরু করো”।
3. প্রতিটি ঘটনা হলো `{eventId, name, timestamp, data, cursor}`. ক্লায়েন্ট
   কার্সর সংরক্ষণ করে এবং সেখান থেকে পুনরায় শুরু করে।
4. `truncated: true` মানে কিছু ইভেন্ট বাদ পড়ে থাকতে পারে। ক্লায়েন্টদের উচিত
   এটিকে একটি ফাঁক হিসেবে গণ্য করা এবং নতুন কার্সরটি সংরক্ষণ করা।
5. পেলোডকে টুলের ফলাফলের মতোই সতর্কতার সঙ্গে গণ্য করতে হবে, এবং
   মডেলের কাছে পৌঁছানোর আগে ক্লায়েন্টদের সেগুলো পরিষ্কার করা বা sandbox-এ চালানো উচিত।

আবিষ্কার মানেই অনুমতি নয়। কোনো ইভেন্ট পাওয়া এজেন্টকে
কাজ করার অনুমতি দেয় না। এর পরবর্তী tool কলগুলো স্বাভাবিক MCP অনুমোদন-প্রক্রিয়ার মধ্য দিয়ে যায়, এবং
এই ল্যাবের মতো হোস্টে একই tool অনুমোদন-নিয়ন্ত্রণের মধ্য দিয়ে যায়।

> [!NOTE]
> এই তিনটি প্রবাহই বেটা পর্যায়ের এবং ঐচ্ছিক। ল্যাব শেষ করতে এগুলোর দরকার নেই।
> যেকোনোটির ওপর কাজ শুরু করার আগে বর্তমান পর্যায় জানতে [এক্সটেনশনগুলোর সারসংক্ষেপ](https://modelcontextprotocol.io/extensions/overview)
> দেখুন।

## উৎসের সত্যতা

পর্যায় ও পর্যায়ের তারিখ:

- [এক্সটেনশনগুলোর সারসংক্ষেপ](https://modelcontextprotocol.io/extensions/overview),
  প্রতিটি পর্যায়-লেবেল ও বেটা বিবরণের উৎস। এর ইতিহাসে
  `modelcontextprotocol/modelcontextprotocol` লেবেলগুলোর তারিখ দেওয়া আছে:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills এবং Server
  Cards) এবং `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “Skills specification-কে specification/বেটা/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “Events extension specification-কে বেটা পর্যায়ে যোগ করা”, 2026-11-19।
- SEP-এর pull request-এর তারিখ GitHub থেকে নেওয়া হয়েছে:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  এবং [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

প্রবাহ ও নিয়ম:

- Skills:
  [সারসংক্ষেপ](https://modelcontextprotocol.io/extensions/skills/overview) এবং
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (সক্ষমতা নিয়ে আলোচনা L35-67, skill URI L196-205, অখণ্ডতা L476-512,
  নিরাপত্তা বিবেচনা L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) এবং
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, ক্যাটালগ এন্ট্রি L33-43, ক্লায়েন্টের প্রবাহ L102-126,
  সামঞ্জস্য L146-179, হোস্ট করা অবস্থান L181-200, পরিবহন নিরাপত্তা
  L287-290).
- Events:
  [সারসংক্ষেপ](https://modelcontextprotocol.io/extensions/events/overview) এবং
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (ভূমিকা L11-17, বিকল্প L78, পোল কার্সর L281, ফাঁক L689,
  অবিশ্বস্ত পেলোড L823-831, অনুমোদন L837-843).
- ভেন্ডরের skills:
  [Microsoft Foundry agents-এর সঙ্গে skills ব্যবহার (প্রিভিউ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  ওই ফিচার MCP-পরিবেশিত skills ব্যবহার করতে পারে কি না, তা যাচাই করা হয়নি।
- SDK সমর্থন: ইনস্টল করা `mcp==2.3.0` প্যাকেজে পদ্ধতির নাম
  এবং ওপরের এক্সটেনশন শনাক্তকারীগুলো খুঁজে কোনো মিল পাওয়া যায়নি।

ফিরে যান [ল্যাবে](README.md) অথবা [কমিউনিটি অবদানে](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->