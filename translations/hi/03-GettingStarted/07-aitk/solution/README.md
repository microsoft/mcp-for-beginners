# 📘 असाइनमेंट समाधान: अपने Calculator MCP सर्वर में Square Root टूल जोड़ना

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

पहले [Foundry Toolkit अभ्यास](../README.md) पूरा करें। नीचे दिया गया Python
फ़्रैगमेंट Calculator सर्वर का विस्तार करता है; स्टार्टअप ब्लॉक जोड़ने तक यह पूरा एप्लिकेशन नहीं है
।

## आप क्या सीखेंगे

Square-root टूल पंजीकृत करना और ऋणात्मक इनपुट को संभालना।

## पूर्वापेक्षाएँ

Python 3.13.17 और इसमें बताए गए परिवेश का उपयोग करें
[Python Calculator सेटअप](../../samples/python/README.md).

## अवलोकन
इस असाइनमेंट में, आपने किसी संख्या का वर्गमूल निकालने वाला नया टूल जोड़कर अपने Calculator MCP सर्वर को बेहतर बनाया। इस जोड़ से आपका AI एजेंट प्राकृतिक भाषा के प्रॉम्प्ट का उपयोग करके अधिक उन्नत गणितीय सवालों को संभाल सकता है, जैसे "16 का वर्गमूल क्या है?" या "√49 की गणना करें।"

## 🛠️ Square Root टूल लागू करना
यह कार्यक्षमता जोड़ने के लिए, आपने अपनी server.py फ़ाइल में एक नया टूल फ़ंक्शन परिभाषित किया। इसका कार्यान्वयन यह है:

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

इस उदाहरण को stdio सर्वर के रूप में चलाने के लिए, कोड को इस नाम से सहेजें `server.py` और यह जोड़ें:

```python
if __name__ == "__main__":
    server.run()
```

इसका उपयोग करें [Python Calculator सेटअप](../../samples/python/README.md) बनाने के लिए
वर्चुअल एनवायरनमेंट और पिन किया गया SDK इंस्टॉल करें। इसे शुरू करें `python server.py` से
उस डायरेक्टरी से जिसमें आपकी फ़ाइल है। यह मानक इनपुट पर MCP क्लाइंट की प्रतीक्षा करता है
; यह कोई वेब पेज नहीं खोलता।

## 🔍 यह कैसे काम करता है

- **इंपोर्ट करें `math` मॉड्यूल**: बुनियादी अंकगणित से आगे गणितीय संक्रियाएँ करने के लिए, Python में अंतर्निहित `math` मॉड्यूल उपलब्ध है। इस मॉड्यूल में कई गणितीय फ़ंक्शन और कॉन्स्टेंट शामिल हैं। इसे इस तरह इंपोर्ट करके `import math`, आपको ऐसे फ़ंक्शन मिलते हैं जैसे `math.sqrt()`, जो किसी संख्या का वर्गमूल निकालता है।
- **फ़ंक्शन परिभाषा**: यह `@server.tool()` डेकोरेटर `sqrt` फ़ंक्शन को आपके AI एजेंट के लिए सुलभ टूल के रूप में पंजीकृत करता है।
- **इनपुट पैरामीटर**: फ़ंक्शन एक ही आर्ग्युमेंट स्वीकार करता है `a` प्रकार का `float`.
- **त्रुटि प्रबंधन**: यदि `a` ऋणात्मक है, तो फ़ंक्शन एक `ToolError`
  को कॉल करने के बजाय `math.sqrt()` अनुमर्थित मान के साथ। त्रुटि को कैसे दिखाया जाता है, यह देखने के लिए अपने क्लाइंट में
  टूल परिणाम देखें।
- **रिटर्न वैल्यू**: गैर-ऋणात्मक इनपुट के लिए, फ़ंक्शन इसका वर्गमूल लौटाता है `a` Python के अंतर्निहित `math.sqrt()` मेथड का उपयोग करके।

## 🔄 सर्वर रीस्टार्ट करना
नया `sqrt` टूल जोड़ने के बाद, अपने MCP सर्वर को रीस्टार्ट करना ज़रूरी है, ताकि एजेंट नई जोड़ी गई कार्यक्षमता को पहचान सके और उसका उपयोग कर सके।

## 💬 नए टूल को परखने के लिए उदाहरण प्रॉम्प्ट
यहाँ कुछ प्राकृतिक भाषा के प्रॉम्प्ट हैं जिनका उपयोग आप वर्गमूल की कार्यक्षमता परखने के लिए कर सकते हैं:

- "25 का वर्गमूल क्या है?"
- "81 का वर्गमूल निकालें।"
- "0 का वर्गमूल ज्ञात करें।"
- "2.25 का वर्गमूल क्या है?"

एजेंट संभवतः इसे चलाने का विकल्प चुन सकता है `sqrt`; इसकी जाँच के लिए टूल-कॉल के विवरण देखें।
उदाहरण के लिए, `sqrt(25)` लौटाता है `5.0`; ऋणात्मक इनपुट से `ToolError`.

## समस्या निवारण

यदि क्लाइंट को यह दिखाई नहीं देता `sqrt`, तो बदलाव सहेजने के बाद सर्वर रीस्टार्ट करें
और जाँचें कि क्लाइंट अपडेट किया हुआ `server.py`.

## अपनी समझ जाँचें

यदि `sqrt` को ऋणात्मक संख्या मिलती है, तो यह `ToolError`
लौटाने के बजाय त्रुटि उठाता है।

## ✅ सारांश
इस असाइनमेंट को पूरा करके, आपने:

- अपने Calculator MCP सर्वर में नया `sqrt` टूल जोड़ा।
- अपने AI एजेंट को प्राकृतिक भाषा के प्रॉम्प्ट के ज़रिए वर्गमूल की गणनाएँ करने में सक्षम बनाया।
- नई कार्यक्षमताएँ जोड़ने के लिए नए टूल जोड़ने और सर्वर रीस्टार्ट करने का अभ्यास किया।

अपने एजेंट की क्षमताओं को और बेहतर बनाने के लिए, घातांक या लघुगणकीय फ़ंक्शन जैसे अन्य गणितीय टूल जोड़कर बेझिझक प्रयोग करें!

## आगे क्या

पर लौटें [Foundry Toolkit पाठ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->