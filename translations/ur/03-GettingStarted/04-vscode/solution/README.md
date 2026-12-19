# VS Code کی تشکیل کی مثال

یہ سبق اس تصریح کے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

VS Code میں Copilot کے لیے مقامی سرور ترتیب دیں، پھر پرانے
ایڈیٹر کے زیرِ انتظام تشکیل کے فارمیٹ کا موازنہ کریں۔

## آپ کیا سیکھیں گے

stdio سرور شامل کریں اور ٹول کال کا نتیجہ دیکھیں۔

## ضروریات

Copilot کے ساتھ VS Code اور [TypeScript کا پہلا سرور](../../01-first-server/solution/typescript/README.md)
استعمال کریں، جو مکمل repository clone میں بنایا گیا ہے۔

## Copilot کی موجودہ ترتیب

بنائیں [TypeScript کا پہلا سرور](../../01-first-server/solution/typescript/README.md).
Copilot سیشن میں چلائیں **MCP: Add Server**, منتخب کریں **Command (stdio)**,
اور درج کریں `node` اور اس کے بعد بنائی گئی فائل کا مطلق راستہ `build/index.js`.
اسے یہ نام دیں `hello-mcp` اور منتخب کریں **Global** > **Copilot Global**. Copilot سے کہیں
کہ وہ اس کا `add` ٹول استعمال کرے اور ٹول کا نتیجہ دیکھیں۔ مکمل مراحل کے لیے [سبق](../README.md)
ملاحظہ کریں۔

## پرانے فارمیٹ کی تشکیل کی مثال

ذیل کی تشکیل، متروک
Local harness
کے لیے ایڈیٹر کے زیرِ انتظام پرانی مثال ہے۔ اہل اندراجات Copilot کو بھیجے جا سکتے ہیں، لیکن .NET مثال میں موجود
[تشکیل کا حوالہ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
دوبارہ استعمال کرنے سے پہلے دیکھیں۔

### پرانا ایڈیٹر کے زیرِ انتظام mcp.json

حوالے کے لیے یہ فائل استعمال کریں، [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)۔ اسے کاپی کرکے ایک `.vscode` ایسے فولڈر میں رکھیں جسے آپ VS Code میں کھولتے ہیں۔

سرور کے اندراج کو ضرورت کے مطابق تبدیل کریں تاکہ وہ آپ کے سرور کی طرف اشارہ کرے، اس میں اسے چلانے کی مکمل کمانڈ بھی شامل ہو۔ مطلق راستہ استعمال کریں یا `${workspaceFolder}`: مثلاً نسبتی راستہ جیسا کہ `build/index.js` صرف اسی وقت کام کرتا ہے جب آپ نے سرور کا اپنا فولڈر ورک اسپیس کے طور پر کھولا ہو۔

اوپر دی گئی مثال کی فائل میں سرور کا اندراج کچھ اس طرح ہے۔ اس میں فرض کیا گیا ہے کہ آپ نے اس repository کو ورک اسپیس کے طور پر کھولا ہے اور TypeScript سرور کو [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)سے شروع کیا ہے، لہٰذا پہلے وہ سرور بنائیں:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

آپ کو GitHub repository کی جڑ درج کرنے کی ضرورت پڑ سکتی ہے، جسے اس کمانڈ سے حاصل کیا جا سکتا ہے، `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

node.js کا اندراج اسے چلانے کے مطابق ہے `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`۔ .NET کا اندراج بھی اس کے بجائے `${workspaceFolder}` استعمال کرنے پر کام کرتا ہے `${input:repository-root}` جب آپ نے repository کو ورک اسپیس کے طور پر کھولا ہو۔

- سرور کے اس اندراج کو اس جگہ کے مطابق تبدیل کریں جہاں آپ کی سرور فائل موجود ہے، یا اپنے منتخب کردہ رن ٹائم اور سرور کے مقام کے لحاظ سے سرور شروع کرنے کے لیے درکار طریقے کے مطابق ڈھالیں۔

## پرانے سرور کی خصوصیات استعمال کریں

- آئیکن پر کلک کریں، `play` جب آپ شامل کر لیں *mcp.json* کو *.vscode* فولڈر میں،

    دیکھیں کہ دستیاب ٹولز کی تعداد بڑھنے کے ساتھ ٹولز کا آئیکن بدل جاتا ہے۔ ٹولز کا آئیکن GitHub Copilot میں چیٹ کے خانے کے عین اوپر ہوتا ہے۔

## پرانے انٹرفیس میں ٹول چلائیں

- چیٹ ونڈو میں ایسا پرامپٹ لکھیں جو آپ کے ٹول کی وضاحت سے مطابقت رکھتا ہو۔ مثال کے طور پر، ٹول چلانے کے لیے `add` کچھ اس طرح لکھیں: "add 3 to 20"۔

    آپ کو چیٹ کے متن والے خانے کے اوپر ایک ٹول دکھائی دینا چاہیے، جسے منتخب کرکے چلایا جا سکتا ہے، جیسا کہ اس تصویر میں ہے:

    ![پرانا چیٹ انٹرفیس، جس میں add ٹول چلانے کی منظوری مانگی گئی ہے۔](../../../../../translated_images/ur/vscode-agent.d5a0e0b897331060.webp)

    ٹول منتخب کرنے پر عددی نتیجہ "23" آنا چاہیے، اگر آپ کا پرامپٹ وہی تھا جس کا ہم نے پہلے ذکر کیا ہے۔

## مسائل کا ازالہ

اگر Copilot سرور شروع نہیں کر سکتا تو تصدیق کریں کہ سرور بنایا گیا ہے اور
ترتیب دیا گیا مطلق راستہ اس طرف اشارہ کرتا ہے `build/index.js`.

## اپنی سمجھ کا جائزہ لیں

ایڈیٹر کے زیرِ انتظام مثال میں `${workspaceFolder}` سے کیا مراد ہے؟ یہ وہ
فولڈر ہے جسے آپ نے VS Code میں کھولا ہے، لہٰذا سرور کا راستہ اسی فولڈر کے حوالے سے ہونا چاہیے۔ Copilot کی مقامی تشکیل میں ایک مختلف فارمیٹ استعمال ہوتا ہے۔
فارمیٹ۔

## خلاصہ

Copilot کی موجودہ ترتیب اور پرانی ایڈیٹر کے زیرِ انتظام تشکیل، سرور رجسٹر کرنے کے لیے
مختلف فارمیٹس استعمال کرتی ہیں۔

## اگلا مرحلہ

اگلا سبق جاری رکھیں، جس میں [stdio ٹرانسپورٹ](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->