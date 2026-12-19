# Rust मधील पहिला सर्व्हर

हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

या नमुन्यात अधिकृत Rust SDK वापरले आहे `rmcp` 3.12.1.

बेरीजचे साधन उपलब्ध करून देणारा स्थानिक Rust सर्व्हर चालवा.

## तुम्ही काय शिकाल

सर्व्हर stdio वर सुरू करा आणि त्याचे साधन तपासा.

## पूर्वतयारी

Rust 1.100.1 वापरा (edition 2024); पाहा [rustup](https://rustup.rs/). Inspector
आदेशांसाठी देखील आवश्यक आहे [Node.js](https://nodejs.org/).
खालील आदेश या निर्देशिकेतून चालवा.
पाहा [पहिल्या सर्व्हरचा धडा](../../README.md).

## -1- अवलंबित्वे स्थापित करा आणि प्रकल्प बिल्ड करा

```bash
cargo build --locked
```

## -2- नमुना चालवा

```bash
cargo run --locked
```

सर्व्हर stdio transport वापरतो आणि stdin वर क्लायंटची वाट पाहतो. Cargo कदाचित
बिल्डची माहिती छापेल. थांबवण्यासाठी दाबा `Ctrl+C` ते.

## -3- नमुन्याची चाचणी करा

अंकगणित, अधिकृत SDK क्लायंट आणि कच्च्या प्रोटोकॉलच्या चाचण्या चालवा:

```bash
cargo test --locked
```

क्लायंट वापरतो `server/discover`, त्यानंतर प्रत्येकात आवृत्ती आणि क्षमता पाठवतो
विनंतीच्या `_meta`. initialization handshake आवश्यक नाही. चाचण्या हे देखील तपासतात
`resultType`, यादीतील cache hints, आणि असमर्थित protocol आवृत्ती नाकारली जाते का.

### MCP Inspector 2.18.0 तयार करा

खालील आदेश यापासून तयार केलेला CLI वापरतात
[अधिकृत Inspector 2.18.0 स्रोत](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
तुमच्या registry मध्ये जुळणारे npm package उपलब्ध नसल्यास, स्रोतापासून बिल्ड करा.
वेगळ्या tools निर्देशिकेत, हे चालवा:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

PowerShell मध्ये, वापरा [स्रोत-बिल्ड मार्गदर्शक](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
त्यानंतर सेट करा `$env:INSPECTOR_CLI = $inspector`. वापरा `$env:INSPECTOR_CLI` ऐवजी
खाली, आणि शेवटी असलेला प्रत्येक `"$INSPECTOR_CLI"` याऐवजी वापरा `\` backtick.
Inspector आदेश चालवण्यापूर्वी Rust नमुना निर्देशिकेत परत जा.
Inspector सर्व्हरचे environment फिल्टर करतो. सत्रापुरत्या Rust
स्थापनेसाठी, पुढे पाठवा `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, आणि
`CARGO_TARGET_DIR` वारंवार वापरलेल्या पर्यायांसह स्पष्टपणे `-e KEY=VALUE` च्या आधी `--`.

Inspector सर्व्हरची स्वतःची प्रत सुरू करतो, त्यामुळे तुम्हाला तो चालू ठेवण्याची गरज नाही
दुसऱ्या टप्प्यातून.

साधनांची यादी मिळवण्यासाठी चालवा:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

तुम्हाला दिसले पाहिजे `add` साधन, त्याच्या `a` आणि `b` संख्या-प्रकारच्या पॅरामीटर्ससह.

साधन वापरण्यासाठी चालवा:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

परत केलेल्या साधनाच्या मजकुरात हे समाविष्ट असावे `3` आणि साधनात त्रुटी नसल्याचे दाखवावे.

Inspector साधनाचा मजकूर दाखवतो, संपूर्ण wire envelope नाही. कच्च्या
प्रोटोकॉलच्या चाचण्या स्वतंत्रपणे पडताळतात `resultType: "complete"`.
`--protocol-era modern` पर्याय discovery-आधारित protocol निवडतो.

## तुम्ही काय शिकलात

stdio वर प्रकारित कॅल्क्युलेटर साधन उपलब्ध करून द्या आणि ते शोधा
स्वयंपूर्ण MCP विनंती.

## समस्या निवारण

Inspector सर्व्हर सुरू करू शकत नसल्यास, Rust आणि Cargo स्थापित आहेत का ते तपासा
आणि `cargo build --locked` या निर्देशिकेत यशस्वी होते.

## तुमचे आकलन तपासा

Inspector ला दुसऱ्या टप्प्यातील सर्व्हर चालू ठेवण्याची गरज आहे का? नाही. दाखवलेले
Inspector आदेश स्वतःचा सर्व्हर सुरू करतात.

## सारांश

Inspector सर्व्हर सुरू करतो आणि stdio वर त्याच्या बेरीज साधनाला कॉल करतो.

## पुढे काय

पुढे सुरू ठेवा [तुमच्या पहिल्या क्लायंटसह](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->