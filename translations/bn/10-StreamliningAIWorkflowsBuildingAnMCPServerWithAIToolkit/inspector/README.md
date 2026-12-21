# কর্মশালার সার্ভারগুলো পরিদর্শন করুন

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector হলো কোনো সার্ভারের তালিকা দেখা ও কল করার জন্য একটি ঐচ্ছিক ক্লায়েন্টের
সক্ষমতাগুলো। এটি ব্যবহার করুন [ল্যাব ২–৪](../README.md#learning-path) এর পর
মডিউলের Python পরিবেশ ইনস্টল করার। আপনার Inspector দরকার **2.18.0**,
Node.js **26.14.0 LTS**, Git, এবং সোর্স রিপোজিটরি ও npm-এ প্রবেশাধিকার।
Inspector-কে Python সার্ভারগুলোর রানটাইম নির্ভরতা থেকে আলাদা রাখুন।
এই পদ্ধতিতে অপরিবর্তনীয় রিভিশনে থাকা অফিসিয়াল সোর্স ব্যবহার করা হয়েছে
`20660ba5501e9a2637f46301782fdb4c595cad7e`-এ ট্যাগ করা `2.18.0`.

এই সোর্স বিল্ডটি মিলে যাওয়া Inspector প্যাকেজের রেজিস্ট্রিতে উপলভ্যতার ওপর নির্ভরতা এড়ায়।
কোনো নির্ভরতা পর্যালোচনা বা ইনস্টল ব্যর্থ হলে,
পুরোনো Inspector ব্যবহার না করে এগিয়ে যাওয়ার আগে সমস্যাটি সমাধান করুন।

## অফিসিয়াল CLI তৈরি করুন

PowerShell-এ Module 10 ডিরেক্টরি থেকে চালান। আপনার Windows checkout যদি
পাথের সর্বোচ্চ সীমার কাছাকাছি পৌঁছে যায়, তাহলে এর বদলে ছোট checkout path ব্যবহার করুন:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

প্রত্যাশা করুন `2.18.0`। সোর্স রিভিশন অপরিবর্তিত থাকে। স্পষ্টভাবে নির্দিষ্ট স্থানীয়
নির্ভরতা ওভাররাইডগুলো কর্মশালার অপরিবর্তনীয় অফিসিয়াল cross-spawn
7.1.1 সোর্স পিন এবং shell-quote পিন অক্ষুণ্ণ রাখে, এবং minimatch আপডেট করে। সীমিত পরিসরের
লক আপডেটটি তাদের আর্টিফ্যাক্টের অখণ্ডতা নথিবদ্ধ করে, তার আগে `npm ci`; তৈরি হওয়া
স্থানীয় lockfile-টি রেখে দিন। ইনস্টল প্রক্রিয়ায় lifecycle script বন্ধ রাখা হয়; বিল্ডটি
পর্যালোচনা করা একটি স্পষ্ট ধাপ। চালাবেন না `npm audit fix` অথবা অখণ্ডতা যাচাই শিথিল করবেন না
সেটআপ সম্পন্ন করার জন্য। অডিট ব্যর্থ হলে বা উপলভ্য না থাকলে পর্যালোচনা করতে হবে; অডিট পরিষ্কার হয়েছে এমন দাবি করা যাবে না।
অফিসিয়াল রেজিস্ট্রিতে পৌঁছানো না গেলে অনুমোদিত npm registry ব্যবহার করুন।
।

## stdio-র মাধ্যমে তিনটি ল্যাবই পরীক্ষা করুন

সেট করুন `$python` এ [মডিউল যাচাইকরণ পরিবেশ](../README.md#install-and-test-the-complete-module).
Module 10 থেকে চালান, এই `inspector` ডকুমেন্টেশন ডিরেক্টরি থেকে নয়:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

আধুনিক সংস্করণে ব্যবহার করা হয় `server/discover`, নয় `initialize`। ব্রাউজারের
ফলাফলে অন্তর্ভুক্ত থাকবে `MCP browser lesson`, এবং আবহাওয়ার ফলাফলে শনাক্ত করা হবে
সিয়াটলের কৃত্রিম আবহাওয়া। Inspector CLI ফলাফল স্বাভাবিকীকরণ করে এবং wire envelope-এর
`resultType: "complete"`বাদ দিতে পারে; real-SDK পরীক্ষাগুলো ওই raw field যাচাই করে।
Git/সম্পাদকের উদাহরণ
ইচ্ছাকৃতভাবে পার্শ্বপ্রতিক্রিয়া ঘটানোর অনুমতি না দিয়ে টুলগুলোর তালিকা দেয়। এর
[বিচ্ছিন্ন পরীক্ষাগুলো](../lab4/code/github_mcp_server/README.md#debug-and-test)
অস্থায়ী fixture-এর প্রকৃত ক্লোনিং পরীক্ষা করে এবং এডিটর চালু করার প্রক্রিয়া ধারণ করে।

## Streamable HTTP পরীক্ষা করুন

নথিভুক্ত `http` কমান্ড ব্যবহার করে একবারে একটি সার্ভার চালু করুন। অন্য একটি
টার্মিনালে, Module 10-এ ফিরে যান এবং সেট করুন `$inspector` এবং `$modern` আবার, তারপর
চালান:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ব্রাউজার, আবহাওয়া ও Git/এডিটর সার্ভারগুলোর জন্যও একইভাবে করুন। প্রতিটি লিসেনার বন্ধ করুন
এর পোর্ট পুনরায় ব্যবহারের আগে।
[real-SDK HTTP পরীক্ষাগুলোতে](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)রাউটিং হেডার ও মেটাডেটা পরীক্ষা করুন; শুধু HTTP 200 প্রতিক্রিয়া
প্রোটোকল-সঙ্গতি প্রমাণ করে না।

## ঐচ্ছিক ওয়েব UI এবং দৃশ্যমান ডিবাগিং

উপরের CLI-শুধু বিল্ডে ওয়েব UI বা লঞ্চার অন্তর্ভুক্ত নেই। সেগুলো তৈরি করতে
একই যাচাইকৃত সোর্স থেকে, তাদের সাবপ্রজেক্ট ইনস্টল করুন এবং আপস্ট্রিম
বিল্ড স্ক্রিপ্ট চালান:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Inspector-এর দেখানো সম্পূর্ণ স্থানীয় URL খুলুন, টোকেনসহ।
টোকেন ও প্রক্সি গোপন রাখুন, loopback
এন্ডপয়েন্টে সংযোগ করুন, সক্ষমতাগুলোর তালিকা দেখুন এবং fixture টুলটি চালান। বন্ধ করবেন না
Inspector authentication, কিংবা প্রক্সিটি সর্বসাধারণের জন্য উন্মুক্ত করবেন না।

ওয়েবের ওভাররাইডগুলো root-এর ওভাররাইড থেকে আলাদা, কারণ npm
ওই ডিরেক্টরিটিকে আলাদা প্রজেক্ট হিসেবে বিবেচনা করে। ঐচ্ছিক UI উপলভ্য না থাকলে,
উপরের CLI কমান্ডগুলো ব্যবহার করুন। কাজ শেষ হলে লঞ্চার ও সার্ভার বন্ধ করুন।

## সমস্যা সমাধান

- সোর্স রিভিশন ভিন্ন হলে থামুন এবং ট্যাগ ও নেটওয়ার্ক সোর্স যাচাই করুন।
- ইনস্টল বা অডিট ব্যর্থ হলে, রিপোর্ট করা নির্ভরতা বা রেজিস্ট্রির
  ত্রুটি পর্যালোচনা করুন; যাচাই এড়িয়ে যাবেন না।
- ক্লায়েন্ট HTTP-র মাধ্যমে সংযোগ করতে না পারলে, সার্ভারটি দেখানো
  URL-এ চলছে এবং অন্য কোনো প্রক্রিয়া পোর্টটি ব্যবহার করছে না তা যাচাই করুন।

ফিরে যান [ল্যাব ২](../lab2/README.md), [ল্যাব ৩](../lab3/README.md)অথবা
[ল্যাব ৪](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->