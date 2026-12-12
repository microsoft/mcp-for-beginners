# 📘 असाइनमेंट समाधान: अपने Calculator MCP Server में वर्गमूल टूल जोड़ना

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

पहले पूरा करें [Foundry Toolkit अभ्यास](../README.md) । Python
का नीचे दिया गया अंश calculator server का विस्तार करता है; स्टार्टअप ब्लॉक जोड़ने तक
यह एक पूर्ण एप्लिकेशन नहीं है।

## आप क्या सीखेंगे

वर्गमूल टूल पंजीकृत करना और ऋणात्मक इनपुट संभालना।

## आवश्यकताएँ

Python 3.13.17 और इसमें बताए गए परिवेश का उपयोग करें
[Python calculator सेटअप](../../samples/python/README.md).

## अवलोकन
इस असाइनमेंट में, आपने किसी संख्या का वर्गमूल निकालने वाला एक नया टूल जोड़कर अपने calculator MCP server को बेहतर बनाया। इस जोड़ से आपका AI agent प्राकृतिक भाषा के प्रॉम्प्ट का उपयोग करके अधिक उन्नत गणितीय प्रश्नों, जैसे "16 का वर्गमूल क्या है?" या "√49 की गणना करें," का उत्तर दे सकता है।

## 🛠️ वर्गमूल टूल लागू करना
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

इस उदाहरण को stdio server के रूप में चलाने के लिए, कोड को इस नाम से सहेजें `server.py` और यह जोड़ें:

```python
if __name__ == "__main__":
    server.run()
```

इसका उपयोग करें [Python calculator सेटअप](../../samples/python/README.md) बनाने के लिए
वर्चुअल एनवायरनमेंट बनाएँ और पिन किया गया SDK इंस्टॉल करें। इसे शुरू करें `python server.py` उस डायरेक्टरी से
जिसमें आपकी फ़ाइल है। यह मानक
इनपुट पर MCP क्लाइंट की प्रतीक्षा करता है; यह वेब पेज नहीं खोलता।

## 🔍 यह कैसे काम करता है

- **इम्पोर्ट करें `math` मॉड्यूल**: बुनियादी अंकगणित से आगे गणितीय संक्रियाएँ करने के लिए, Python में अंतर्निहित `math` मॉड्यूल उपलब्ध है। इस मॉड्यूल में कई गणितीय फ़ंक्शन और स्थिरांक शामिल हैं। इसे `import math`से इम्पोर्ट करने पर, आपको ऐसे फ़ंक्शन मिलते हैं जैसे `math.sqrt()`जो किसी संख्या का वर्गमूल निकालता है।
- **फ़ंक्शन की परिभाषा**: यह `@server.tool()` डेकोरेटर `sqrt` फ़ंक्शन को आपके AI agent के लिए उपलब्ध टूल के रूप में पंजीकृत करता है।
- **इनपुट पैरामीटर**: फ़ंक्शन एक तर्क स्वीकार करता है `a` प्रकार का `float`.
- **त्रुटि प्रबंधन**: यदि `a` ऋणात्मक है, तो फ़ंक्शन एक `ToolError`
  उठाता है, न कि `math.sqrt()` को असमर्थित मान के साथ कॉल करता है। अपने क्लाइंट में
  टूल का परिणाम देखें कि वह त्रुटि को कैसे दर्शाता है।
- **रिटर्न वैल्यू**: गैर-ऋणात्मक इनपुट के लिए, फ़ंक्शन इसका वर्गमूल लौटाता है `a` Python के अंतर्निहित `math.sqrt()` मेथड का उपयोग करके।

## 🔄 Server को पुनः प्रारंभ करना
नया `sqrt` टूल जोड़ने के बाद, अपने MCP server को पुनः प्रारंभ करना ज़रूरी है, ताकि agent नई जोड़ी गई कार्यक्षमता को पहचान सके और उसका उपयोग कर सके।

## 💬 नए टूल को जाँचने के लिए उदाहरण प्रॉम्प्ट
यहाँ कुछ प्राकृतिक भाषा के प्रॉम्प्ट दिए गए हैं, जिनका उपयोग आप वर्गमूल की कार्यक्षमता जाँचने के लिए कर सकते हैं:

- "25 का वर्गमूल क्या है?"
- "81 का वर्गमूल निकालें।"
- "0 का वर्गमूल ज्ञात करें।"
- "2.25 का वर्गमूल क्या है?"

एजेंट संभवतः `sqrt`को कॉल करना चुन सकता है; जाँचने के लिए टूल-कॉल का विवरण देखें।
उदाहरण के लिए, `sqrt(25)` लौटाता है `5.0`; ऋणात्मक इनपुट पर `ToolError`.

## समस्या निवारण

यदि क्लाइंट को `sqrt`दिखाई नहीं देता, तो बदलाव सहेजने के बाद server को पुनः प्रारंभ करें
और जाँचें कि क्लाइंट अपडेट किया हुआ `server.py`.

## अपनी समझ जाँचें

क्या होता है यदि `sqrt` को ऋणात्मक संख्या मिलती है? यह `ToolError`
लौटाने के बजाय एक त्रुटि उठाता है।

## ✅ सारांश
इस असाइनमेंट को पूरा करके, आपने:

- अपने calculator MCP server को एक नए `sqrt` टूल के साथ विस्तारित किया।
- अपने AI agent को प्राकृतिक भाषा के प्रॉम्प्ट के ज़रिए वर्गमूल की गणना करने में सक्षम बनाया।
- नई कार्यक्षमताएँ जोड़ने के लिए नए टूल शामिल करने और server को पुनः प्रारंभ करने का अभ्यास किया।

अपने agent की क्षमताओं को और बेहतर बनाने के लिए, घातांक या लघुगणकीय फ़ंक्शन जैसे और गणितीय टूल जोड़कर प्रयोग करते रहें!

## आगे क्या

इस पर लौटें [Foundry Toolkit पाठ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->