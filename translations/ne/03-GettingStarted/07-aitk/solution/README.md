# 📘 असाइनमेन्ट समाधान: स्क्वायर रुट टुल थपेर आफ्नो Calculator MCP Server विस्तार गर्नुहोस्

यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

पहिले [Foundry Toolkit अभ्यास](../README.md) पूरा गर्नुहोस्। तलको Python
खण्डले calculator server विस्तार गर्छ; स्टार्टअप ब्लक नथपेसम्म यो पूर्ण एप्लिकेसन
हुँदैन।

## तपाईंले के सिक्नुहुनेछ

स्क्वायर रुट टुल दर्ता गर्ने र ऋणात्मक इनपुटहरू सम्हाल्ने।

## पूर्वापेक्षाहरू

Python 3.13.17 र
[Python calculator setup](../../samples/python/README.md).

## अवलोकन
यस असाइनमेन्टमा, तपाईंले सङ्ख्याको वर्गमूल निकाल्ने नयाँ टुल थपेर आफ्नो calculator MCP server लाई अझ उन्नत बनाउनुभयो। यसले तपाईंको AI agent लाई प्राकृतिक भाषाका प्रम्प्ट प्रयोग गरेर “16 को वर्गमूल कति हो?” वा “√49 गणना गर्नुहोस्” जस्ता अझ उन्नत गणितीय प्रश्नहरू सम्हाल्न सक्षम बनाउँछ।

## 🛠️ स्क्वायर रुट टुल कार्यान्वयन
यो कार्यक्षमता थप्न, तपाईंले आफ्नो server.py फाइलमा नयाँ टुल फङ्सन परिभाषित गर्नुभयो। यसको कार्यान्वयन यस्तो छ:

```python
"""
Sample MCP Calculator Server implementation in Python.

This module demonstrates how to create a simple MCP server with calculator tools
that can perform basic arithmetic operations (add, subtract, multiply, divide).
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
import math

server = MCPServer("calculator")

@server.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a + b

@server.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a and return the result."""
    return a - b

@server.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together and return the result."""
    return a * b

@server.tool()
def divide(a: float, b: float) -> float:
    """
    Divide a by b and return the result.

    Raises:
        ToolError: If b is zero
    """
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b

@server.tool()
def sqrt(a: float) -> float:
    """
    Return the square root of a.

    Raises:
        ToolError: If a is negative.
    """
    if a < 0:
        raise ToolError("Cannot compute the square root of a negative number.")
    return math.sqrt(a)
```

यो उदाहरणलाई stdio server का रूपमा चलाउन, कोडलाई यस नाममा सेभ गर्नुहोस् `server.py` र यो थप्नुहोस्:

```python
if __name__ == "__main__":
    server.run()
```

प्रयोग गर्नुहोस् [Python calculator setup](../../samples/python/README.md) बनाउन
virtual environment र निश्चित SDK स्थापना गर्न। सुरु गर्नुहोस् `python server.py` बाट
तपाईंको फाइल भएको डाइरेक्टरी। यसले standard
इनपुटमा MCP client को प्रतीक्षा गर्छ; यसले वेब पेज खोल्दैन।

## 🔍 यसले कसरी काम गर्छ

- **इम्पोर्ट गर्नुहोस् `math` मोड्युल**: आधारभूत अंकगणितभन्दा परका गणितीय कार्यहरू गर्न, Python मा अन्तर्निर्मित `math` मोड्युल उपलब्ध छ। यस मोड्युलमा विभिन्न गणितीय फङ्सन र स्थिराङ्कहरू समावेश छन्। यसलाई `import math`प्रयोग गरेर इम्पोर्ट गर्दा, तपाईंले `math.sqrt()`जस्ता फङ्सनहरू प्रयोग गर्न सक्नुहुन्छ, जसले सङ्ख्याको वर्गमूल निकाल्छ।
- **फङ्सन परिभाषा**: यो `@server.tool()` डेकोरेटरले `sqrt` फङ्सनलाई तपाईंको AI agent ले प्रयोग गर्न सक्ने टुलका रूपमा दर्ता गर्छ।
- **इनपुट प्यारामिटर**: फङ्सनले एउटा मात्र आर्गुमेन्ट `a` प्रकारको `float`.
- **त्रुटि व्यवस्थापन**: यदि `a` ऋणात्मक छ भने, फङ्सनले `ToolError`
  लाई असमर्थित मानसहित कल गर्नुको सट्टा त्रुटि उत्पन्न गर्छ। `math.sqrt()` सँग
  टुलको नतिजा जाँचेर यसले त्रुटि कसरी देखाउँछ भन्ने हेर्नुहोस्।
- **फिर्ता मान**: गैर-ऋणात्मक इनपुटका लागि, फङ्सनले `a` को वर्गमूल Python को अन्तर्निर्मित `math.sqrt()` मेथड प्रयोग गरेर फर्काउँछ।

## 🔄 सर्भर पुनः सुरु गर्ने
नयाँ `sqrt` टुल थपेपछि, agent ले नयाँ कार्यक्षमता पहिचान गरी प्रयोग गर्न सकोस् भनेर आफ्नो MCP server पुनः सुरु गर्नु आवश्यक छ।

## 💬 नयाँ टुल परीक्षण गर्ने उदाहरण प्रम्प्टहरू
वर्गमूलसम्बन्धी कार्यक्षमता परीक्षण गर्न तपाईंले प्रयोग गर्न सक्ने केही प्राकृतिक भाषाका प्रम्प्टहरू यहाँ छन्:

- “25 को वर्गमूल कति हो?”
- “81 को वर्गमूल गणना गर्नुहोस्।”
- “0 को वर्गमूल पत्ता लगाउनुहोस्।”
- “2.25 को वर्गमूल कति हो?”

agent ले `sqrt`कल गर्ने निर्णय गर्न सक्छ; जाँच गर्न टुल-कलका विवरणहरू हेर्नुहोस्।
उदाहरणका लागि, `sqrt(25)` ले `5.0`फर्काउँछ; ऋणात्मक इनपुटले `ToolError`.

## समस्या निवारण

यदि client ले `sqrt`नदेखेमा, आफ्ना परिवर्तनहरू सेभ गरेपछि सर्भर पुनः सुरु गर्नुहोस्
र client ले अद्यावधिक गरिएको `server.py`.

## आफ्नो बुझाइ जाँच्नुहोस्

के हुन्छ यदि `sqrt` ले ऋणात्मक सङ्ख्या पाउँछ? यसले सङ्ख्यात्मक नतिजा फर्काउनुको सट्टा `ToolError`
उत्पन्न गर्छ।

## ✅ सारांश
यो असाइनमेन्ट पूरा गरेर, तपाईंले:

- आफ्नो calculator MCP server लाई नयाँ `sqrt` टुलसहित विस्तार गर्नुभयो।
- प्राकृतिक भाषाका प्रम्प्टमार्फत तपाईंको AI agent लाई वर्गमूल गणना गर्न सक्षम बनाउनुभयो।
- थप कार्यक्षमता समावेश गर्न नयाँ टुल थप्ने र सर्भर पुनः सुरु गर्ने अभ्यास गर्नुभयो।

आफ्नो agent को क्षमता थप उकास्न घाताङ्क वा लघुगणकीय फङ्सनजस्ता अरू गणितीय टुलहरू थपेर प्रयोग गर्न नहिचकिचाउनुहोस्!

## अब के गर्ने

फर्कनुहोस् [Foundry Toolkit पाठमा](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->