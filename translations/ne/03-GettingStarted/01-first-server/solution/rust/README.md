# Rust को पहिलो सर्भर

यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यो नमुनाले आधिकारिक Rust SDK प्रयोग गर्छ `rmcp` 3.12.1.

जोड्ने उपकरण उपलब्ध गराउने स्थानीय Rust सर्भर चलाउनुहोस्।

## तपाईंले के सिक्नुहुनेछ

stdio मार्फत सर्भर सुरु गर्नुहोस् र यसको उपकरण जाँच्नुहोस्।

## पूर्वापेक्षाहरू

Rust 1.100.1 प्रयोग गर्नुहोस् (संस्करण 2024); हेर्नुहोस् [rustup](https://rustup.rs/)। Inspector
आदेशहरूलाई पनि आवश्यक पर्छ [Node.js](https://nodejs.org/).
तलका आदेशहरू यही डाइरेक्टरीबाट चलाउनुहोस्।
पुनरावलोकन गर्नुहोस् [पहिलो-सर्भरको पाठ](../../README.md).

## -1- निर्भरताहरू स्थापना गर्नुहोस् र परियोजना निर्माण गर्नुहोस्

```bash
cargo build --locked
```

## -2- नमुना चलाउनुहोस्

```bash
cargo run --locked
```

सर्भरले stdio ट्रान्सपोर्ट प्रयोग गर्छ र stdin मा क्लाइन्टको प्रतीक्षा गर्छ। Cargo ले
निर्माणसम्बन्धी जानकारी देखाउन सक्छ। रोक्न `Ctrl+C` थिच्नुहोस्।

## -3- नमुना परीक्षण गर्नुहोस्

अंकगणित, आधिकारिक SDK क्लाइन्ट र कच्चा प्रोटोकल परीक्षणहरू चलाउनुहोस्:

```bash
cargo test --locked
```

क्लाइन्टले प्रयोग गर्छ `server/discover`त्यसपछि प्रत्येक
अनुरोधको `_meta`मा संस्करण र क्षमताहरू पठाउँछ। प्रारम्भिक ह्यान्डसेक आवश्यक छैन। परीक्षणहरूले
`resultType`सूची क्यास सङ्केतहरू र असमर्थित प्रोटोकल संस्करण अस्वीकार गरिएको कुरा पनि जाँच्छन्।

### MCP Inspector 2.18.0 तयार पार्नुहोस्

तलका आदेशहरूले यसबाट निर्माण गरिएको CLI प्रयोग गर्छन्
[आधिकारिक Inspector 2.18.0 स्रोत](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
यदि तपाईंको रजिस्ट्रीमा मिल्दो npm प्याकेज उपलब्ध छैन भने, स्रोतबाट निर्माण गर्नुहोस्।
अलग tools डाइरेक्टरीमा यी आदेशहरू चलाउनुहोस्:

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

PowerShell मा, प्रयोग गर्नुहोस् [स्रोतबाट निर्माण गर्ने मार्गदर्शिका](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
त्यसपछि सेट गर्नुहोस् `$env:INSPECTOR_CLI = $inspector`। प्रयोग गर्नुहोस् `$env:INSPECTOR_CLI` को सट्टा
को `"$INSPECTOR_CLI"` तल, र अन्त्यमा आउने प्रत्येक `\` लाई backtick ले बदल्नुहोस्।
Inspector का आदेशहरू चलाउनुअघि Rust नमुना डाइरेक्टरीमा फर्कनुहोस्।
Inspector ले सर्भरको वातावरण फिल्टर गर्छ। सत्रका लागि स्थानीय Rust
स्थापनाको अवस्थामा, पठाउनुहोस् `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, र
`CARGO_TARGET_DIR` बारम्बार दोहोरिने `-e KEY=VALUE` विकल्पहरू प्रयोग गरेर स्पष्ट रूपमा पठाउनुहोस् `--`.

Inspector ले सर्भरको आफ्नै प्रति सुरु गर्छ, त्यसैले चरण 2 को सर्भर
चलाइराख्नुपर्दैन।

उपकरणहरूको सूची हेर्न यो चलाउनुहोस्:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

तपाईंले `add` उपकरण यसको `a` र `b` संख्या प्यारामिटरहरूसहित देख्नुपर्छ।

उपकरण आह्वान गर्न यो चलाउनुहोस्:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

फर्काइएको उपकरण सामग्रीमा `3` समावेश हुनुपर्छ र उपकरणमा कुनै त्रुटि नभएको देखाउनुपर्छ।

Inspector ले पूर्ण wire envelope होइन, उपकरणको सामग्री देखाउँछ। कच्चा
प्रोटोकल परीक्षणहरूले छुट्टै पुष्टि गर्छन् `resultType: "complete"`।
`--protocol-era modern` विकल्पले खोजमा आधारित प्रोटोकल चयन गर्छ।

## तपाईंले के सिक्नुभयो

stdio मार्फत टाइप गरिएका क्याल्कुलेटर उपकरण उपलब्ध गराउनुहोस् र त्यसलाई
स्वतन्त्र MCP अनुरोधबाट पत्ता लगाउनुहोस्।

## समस्या निवारण

यदि Inspector ले सर्भर सुरु गर्न सकेन भने, Rust र Cargo स्थापना भएका छन्
र `cargo build --locked` यो डाइरेक्टरीमा सफलतापूर्वक चल्छ भन्ने जाँच्नुहोस्।

## आफ्नो बुझाइ जाँच्नुहोस्

के Inspector लाई चरण 2 को सर्भर चलिरहन आवश्यक छ? पर्दैन। देखाइएका
Inspector आदेशहरूले आफ्नै सर्भर सुरु गर्छन्।

## सारांश

Inspector ले सर्भर सुरु गर्छ र stdio मार्फत यसको जोड्ने उपकरण चलाउँछ।

## अब के गर्ने

जारी राख्नुहोस् [आफ्नो पहिलो क्लाइन्ट](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->