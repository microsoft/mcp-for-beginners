# جانچ اور خرابیوں کی تلاش

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** درمیانی۔ **منصوبہ بندی کا تخمینہ:** 45–90 منٹ، سیٹ اپ کے وقت کے علاوہ۔
**شرطِ لازم:** [Inspector](../13-mcp-inspector/README.md) اور سیکیورٹی کے
مرحلے کی وضاحت [تعلیمی راستے میں](../README.md#your-learning-path).

**سفر:**
[پچھلا: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[اگلا: تعیناتی](../09-deployment/README.md).

اپنے MCP سرور کی جانچ شروع کرنے سے پہلے، ڈیبگنگ کے لیے دستیاب ٹولز اور بہترین طریقۂ کار کو سمجھنا اہم ہے۔ مؤثر جانچ یقینی بناتی ہے کہ آپ کا سرور توقع کے مطابق کام کرے، اور مسائل کی فوری شناخت اور حل میں مدد دیتی ہے۔ درج ذیل حصے میں آپ کے MCP نفاذ کی توثیق کے لیے تجویز کردہ طریقوں کا خاکہ پیش کیا گیا ہے۔

## جائزہ

اس سبق میں بتایا گیا ہے کہ جانچ کا درست طریقہ اور مؤثر ترین جانچ ٹول کیسے منتخب کریں۔

مقررہ [اپ اسٹریم گیٹ](../../.github/conformance/README.md) اب
دونوں کرداروں کی جانچ کرتا ہے: سرور کے لیے 37 لازمی منظرنامے اور Python SDK کلائنٹ کے لیے 32 لازمی
منفی کنٹرولز اور محفوظ شدہ وائر شواہد کے ساتھ۔ کامیاب
بیس لائن سے آگاہ سرور جاب اب بھی اپنی معلوم ناکامیوں کی اطلاع دیتی ہے؛ یہ کامیاب
مطابقتی جانچ نہیں ہے۔ کلائنٹ گیٹ میں ناکامیوں کی کوئی بیس لائن نہیں، اور اس میں دستاویزی
لیگیسی-موک استثنا جولائی کے وائر شواہد کا حصہ نہیں ہے۔

## سیکھنے کے مقاصد

اس سبق کے اختتام تک، آپ یہ کر سکیں گے:

- جانچ کے مختلف طریقے بیان کرنا۔
- اپنے کوڈ کو مؤثر طور پر جانچنے کے لیے مختلف ٹولز استعمال کرنا۔


## MCP سرورز کی جانچ

MCP آپ کے سرورز کی جانچ اور ڈیبگنگ میں مدد کے لیے ٹولز فراہم کرتا ہے:

- **MCP Inspector**: کمانڈ لائن ٹول جسے CLI ٹول اور بصری ٹول، دونوں کے طور پر چلایا جا سکتا ہے۔
- **دستی جانچ**: آپ ویب درخواستیں بھیجنے کے لیے curl جیسے ٹول کا استعمال کر سکتے ہیں، لیکن HTTP چلانے کے قابل کوئی بھی ٹول کام کرے گا۔
- **یونٹ ٹیسٹنگ**: سرور اور کلائنٹ، دونوں کی خصوصیات جانچنے کے لیے اپنا پسندیدہ ٹیسٹنگ فریم ورک استعمال کرنا ممکن ہے۔

### MCP Inspector کا استعمال

Inspector کو Node.js کے ساتھ بنایا گیا ہے۔ `npx` کمانڈ ایک پیکیج ڈاؤن لوڈ کر سکتی ہے
اگر وہ پہلے سے مقامی طور پر دستیاب نہ ہو؛ npm ڈاؤن لوڈ کیے گئے پیکیج کو کیش کر سکتا ہے۔

یہ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) آپ کی مدد کرتا ہے:

- **سرور کی صلاحیتیں دریافت کریں**: دستیاب وسائل، ٹولز اور پرامپٹس کا خودکار طور پر پتا لگائیں
- **ٹول کے اجرا کی جانچ کریں**: مختلف پیرامیٹرز آزمائیں اور حقیقی وقت میں جوابات دیکھیں
- **سرور کا میٹا ڈیٹا دیکھیں**: سرور کی معلومات، اسکیماؤں اور کنفیگریشنز کا معائنہ کریں

بنائے گئے [TypeScript کا پہلا سرور](../01-first-server/solution/typescript/README.md)
کو کھولیں اور اس کی ڈائریکٹری سے درج ذیل کمانڈ چلائیں:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

یہ کمانڈ Inspector اور منتخب کردہ مقامی سرور شروع کرتی ہے۔ دکھائے گئے
ویب انٹرفیس کے لنک پر جائیں، جدید پروٹوکول دور منتخب کریں، اور
سرور کے ٹولز، وسائل اور پرامپٹس کا معائنہ کرنے کے لیے منسلک ہوں۔

مندرجہ ذیل تصویر میں مقامی سرور سے منسلک ہونے سے پہلے Inspector 0.10.2 دکھایا گیا ہے؛
موجودہ انٹرفیس مختلف ہو سکتا ہے۔

![پرانا Inspector، جس میں Node stdio سرور منقطع دکھایا گیا ہے۔](../../../../translated_images/ur/connect.141db0b2bd05f096.webp)

آپ اس ٹول کو CLI موڈ میں بھی چلا سکتے ہیں؛ اس صورت میں آپ `--cli` خصوصیت شامل کرتے ہیں۔ یہاں ٹول کو "CLI" موڈ میں چلانے کی مثال ہے، جو سرور کے تمام ٹولز کی فہرست دکھاتی ہے:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

اگر آپ کی npm رجسٹری کو Inspector 2.18.0 نہ ملے تو
[سورس سے بنانے کی ہدایات](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
کو CLI تک محدود متبادل کے طور پر استعمال کریں۔

### دستی جانچ

سرور کی صلاحیتیں جانچنے کے لیے Inspector ٹول چلانے کے علاوہ، ایک اور ملتا جلتا طریقہ یہ ہے کہ HTTP استعمال کرنے کے قابل کلائنٹ چلائیں، مثلاً curl۔

جدید HTTP درخواستیں ایک دوسرے سے آزاد ہوتی ہیں۔ کوئی آغاز کا مصافحہ یا
پروٹوکول سیشن ID نہیں ہوتا۔ شروع کریں [بنیادی توثیق والا TypeScript سرور](../11-simple-auth/code/basic/typescript/README.md)
، `http://127.0.0.1:8000/mcp`کو سیٹ کرتے ہوئے `MCP_TOKEN` مقامی طور پر بنایا گیا ایک
خفیہ قدر دونوں شیلز میں استعمال کریں۔ درج ذیل Bash مثال curl استعمال کرتی ہے؛ PowerShell میں،
استعمال کریں `curl.exe` اور متعلقہ ماحولیاتی متغیر کی نحو۔

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

کامیاب وائر نتائج میں `resultType: "complete"`شامل ہوتا ہے۔ دریافت اور فہرستوں میں
کیش کا میٹا ڈیٹا بھی ہوتا ہے، مثلاً `ttlMs` اور `cacheScope`۔ Inspector اور SDK کے
سہولت بخش طریقے ان فیلڈز کو معمول کے مطابق ہٹا سکتے ہیں: وائر معاہدے کی
توثیق کرتے وقت خام جوابات دیکھیں۔ غیر معاون نظرثانیوں پر خرابی
`-32022`آتی ہے۔ اسناد غائب ہوں تو HTTP 401 ملتا ہے؛ مسترد کردہ Hosts اور Origins
پر 403 ملتا ہے۔ اس نمونے میں علیحدہ GET stream فراہم نہیں کی گئی۔

استعمال کریں [خودکار JS/TS پروٹوکول سویٹ](../tests/javascript/README.md) تاکہ
کلاؤڈ اسناد کے بغیر ان معاہدوں کی قابلِ تکرار جانچ کر سکیں۔

### یونٹ ٹیسٹنگ

اپنے ٹولز اور وسائل کے لیے یونٹ ٹیسٹ بنائیں تاکہ یقین ہو کہ وہ توقع کے مطابق کام کرتے ہیں۔ جانچ کے کوڈ کی ایک مثال یہ ہے۔
انسٹال کریں [مشترکہ Python ٹیسٹ کی ضروریات](../tests/python/README.md),
اس مثال کو بطور `test_example.py`محفوظ کریں، اور اسے اسی ماحول میں چلائیں:

```sh
python -m pytest -q test_example.py
```

کامیاب رن میں ایک ٹیسٹ کی اطلاع ملتی ہے۔

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

پچھلا کوڈ یہ کام کرتا ہے:

- pytest فریم ورک استعمال کرتا ہے، جو آپ کو فنکشنز کے طور پر ٹیسٹ بنانے اور assert اسٹیٹمنٹس استعمال کرنے دیتا ہے۔
- ایک MCP سرور بناتا ہے جس میں `add` ٹول شامل ہوتا ہے۔
- استعمال کرتا ہے `assert` اسٹیٹمنٹ تاکہ جانچا جا سکے کہ مخصوص شرائط پوری ہوتی ہیں۔

مزید مثالوں کے لیے دیکھیں [Python SDK کے فہرست طریقوں کے ٹیسٹ](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

اوپر دی گئی فائل کی مدد سے، آپ اپنے سرور کی جانچ کر سکتے ہیں تاکہ یقین ہو کہ صلاحیتیں حسبِ توقع بنائی گئی ہیں۔

تمام بڑے SDKs میں جانچ کے ملتے جلتے حصے ہیں، اس لیے آپ انہیں اپنے منتخب کردہ رن ٹائم کے مطابق ڈھال سکتے ہیں۔

### تین ٹولز، تین سوالات

ایک ٹول کا کامیاب نتیجہ دوسرے ٹول کے سوال کا جواب نہیں دیتا:

| شواہد | یہ کس سوال کا جواب دیتا ہے | یہ کیا ثابت نہیں کرتا |
| --- | --- | --- |
| Inspector 2.18.0 میں ایک کامیاب کال | کیا یہ کلائنٹ اس سرور تک پہنچ سکتا ہے اور ایک بار نتیجہ حاصل کر سکتا ہے؟ | کون سی پروٹوکول نظرثانی چلی، یا سرور غلط اِن پٹ کو کیسے سنبھالتا ہے |
| پیکیج کی بحالی | کیا مقرر کردہ SDK ورژن انسٹال ہوا؟ | یہ کہ کوڈ جدید API استعمال کرتا ہے یا مذاکرات کرتا ہے `2026-07-28` |
| اپ اسٹریم مطابقت کے منظرنامے میں کامیابی | کیا سرور کسی مخصوص نام زدہ spec تقاضے پر پورا اترتا ہے؟ | یہ کہ آپ کے ٹولز درست ہیں، یا وہ منظرنامے کامیاب ہوتے ہیں جنہیں آپ نے نہیں چلایا |

یہ ریپوزٹری CI میں مقررہ اپ اسٹریم مطابقتی گیٹ چلاتی ہے۔
[مطابقتی گیٹ کی رہنما دستاویز](../../.github/conformance/README.md) عین
پیکیج ورژن، کمٹ اور منظرناموں کے نام بتاتی ہے، اور اس میں جان بوجھ کر خراب بنایا گیا
سرور بھی شامل ہے جسے جاب ناکام کرنا ضروری ہے۔ اسے اپنی CI کے لیے نمونے کے طور پر استعمال کریں:
سویٹ کا ورژن مقرر کریں، ریکارڈ رکھیں کہ کون سے منظرنامے چلے، اور ایک منفی فکسچر برقرار رکھیں۔

## اپنی سمجھ جانچیں

غلط ٹول آرگیومنٹ کی جانچ کیوں کریں؟ اس سے پتا چلتا ہے کہ غلط اِن پٹ
کامیاب نتیجہ سمجھے جانے کے بجائے خرابی پیدا کرتا ہے۔

## خلاصہ

باہمی تلاش کے لیے Inspector، وائر کی تفصیلات کے لیے خام HTTP، اور
قابلِ تکرار جانچ کے لیے خودکار ٹیسٹ استعمال کریں۔

## نمونے 

- [Java کیلکولیٹر](../samples/java/calculator/README.md)
- [.NET کیلکولیٹر](../samples/csharp/README.md)
- [JavaScript کیلکولیٹر](../samples/javascript/README.md)
- [TypeScript کیلکولیٹر](../samples/typescript/README.md)
- [Python کیلکولیٹر](../samples/python/README.md)

## اضافی وسائل

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## اگلا کیا ہے

- اگلا: [تعیناتی](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->