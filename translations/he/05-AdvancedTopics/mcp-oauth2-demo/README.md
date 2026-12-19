# ברכת MCP המוגנת באמצעות OAuth

השיעור הזה מיועד ל־ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
השתמשו ב־Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
וב־MCP Java SDK 2.2.0. אפשר למצוא את גרסת Spring Boot ב־ [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**שלב 3 · בינוני · זמן משוער: 60–120 דקות**, לא כולל התקנה,
הורדות והקצאת משאבי ענן. יש להשלים תחילה את [אבטחה במודול 02](../../02-Security/README.md)
ו־ [אימות פשוט](../../03-GettingStarted/11-simple-auth/README.md).

OAuth מאפשר ללקוח לקבל אסימון גישה עבור משאב מוגן. כאן ה
משאב הוא נקודת הקצה של MCP, והקהל של האסימון מזהה את אותה
נקודת קצה. בדוגמה זו נעשה שימוש בהענקת פרטי לקוח עבור תוכנית הפועלת
בשמה שלה; היא אינה מדגימה משתמש שנכנס למערכת.
אסימון הגישה הוא JSON Web Token (JWT): קבוצה חתומה של הצהרות, לרבות
המנפיק שלו, הקהל המיועד וההרשאות. היקף הרשאה מציין הרשאה
שהלקוח מבקש.

ה **מנפיק** הוא שרת ההרשאות שמנפיק את האסימון.
**אסימון נושא** מוצג על ידי לקוח כדי לגשת למשאב המיועד לו,
ולכן יש לשמור עליו בסוד. מטא־נתונים של משאב מוגן מציינים ללקוח איזה
משאב מוגן והיכן למצוא את שרת ההרשאות שלו.

> [!WARNING]
> זוהי דוגמת לימוד מקומית לתקשורת בין מכונות, ולא ספק זהויות לייצור.
> הלקוחות והאסימונים נשמרים בזיכרון, ומפתחות החתימה מתחלפים
> בכל הפעלה. לעולם אל תפרסו סוד לקוח משותף או כזה שנשמר בקוד המקור.

## מה תלמדו

- להנפיק אסימון גישה באמצעות הענקת פרטי הכניסה של OAuth ללקוח.
- לגלות מטא־נתונים של משאב מוגן באמצעות RFC 9728.
- לבקש אסימון עבור משאב MCP באמצעות `resource` הפרמטר של RFC 8707.
- לאמת את מנפיק ה-JWT, את הקהל ואת `mcp.access` ההיקף בבקשות MCP.
- לקרוא לכלי MCP אמיתי באמצעות ה-SDK הרשמי ואימות באמצעות אסימון נושא.

הכלי `hello` של MCP זמין בכתובת `/mcp`. אין לחיצת יד של הפעלה או של תחילת עבודה
מראש. ה-SDK מספק מטא־נתונים וכותרות HTTP לכל בקשה.

## הגדרה

פתחו PowerShell ב־ `05-AdvancedTopics\mcp-oauth2-demo`. הגדירו את
`OAUTH_CLIENT_SECRET` לערך מקומי ייחודי, והקפידו שלא לכלול אותו בקובצי מקור
ובהיסטוריית המעטפת. הזינו את הערך בהנחיה:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` מציג את ההגדרות;
Spring Boot אינו טוען אוטומטית את קובצי `.env` .

```powershell
mvn clean verify
```

הבדיקות מספקות סוד מקומי זמני, מפעילות שירות ביציאה מקומית אקראית, משיגות
אסימון ומשתמשות ב-SDK הרשמי כדי לגלות את כלי הברכה ולהפעיל אותו.
לא נעשה שימוש בפרטי גישה של Azure או בספק הרשאות חיצוני.
הבנייה אמורה להסתיים עם `BUILD SUCCESS`. אם Maven או Java לא נמצאים,
התקינו את הגרסאות שצוינו למעלה ופתחו מחדש את הטרמינל; אם הבנייה נכשלת,
קראו את שגיאת Maven הראשונה במקום להמשיך לפקודת השרת.

## הרצה מקומית

בתיקייה הזו, כאשר `OAUTH_CLIENT_SECRET` מוגדר:

```powershell
mvn spring-boot:run
```

השירות מאזין ב־ `127.0.0.1:8081`. תעבורת MCP מאפשרת רק כותרות Host ו-Origin של לולאת החזרה
. אסימון נושא חסר מחזיר 401 עם אתגר המקשר למטא־נתונים של משאב מוגן:
`WWW-Authenticate` בטרמינל PowerShell אחר, הגדירו את אותו סוד מקומי

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

ואז בקשו אסימון בלי לכתוב אותו לקובץ: `OAUTH_CLIENT_SECRET`,
שרת ההרשאות דוחה אינדיקטורים חסרים או שונים של משאב.

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

שרת המשאבים מקבל רק JWTs שנחתמו באמצעות המפתח של הדוגמה הזו, עם
המנפיק שהוגדר, משאב MCP בתור הקהל וההיקף הנדרש.
מדגים צירוף של האסימון לכל בקשה רשמית של

`OAuthMcpProtocolTest.java` ה-SDK:
הפעילו את

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

, ואז `client.discover()`, `client.tools().list()`. הברכה היא
`client.tool("hello").arguments(Map.of()).call()`; תוצאת הכלי כוללת
`Hello from MCP OAuth2 Demo!`. המשאבים וההנחיות ריקים. `resultType: "complete"`.
בעזרת אותו

שנמצא בזיכרון, בדקו את הברכה באמצעות Inspector: `$token`השלב האופציונלי הזה דורש Node.js
וגישה לרשת כדי להוריד את **26.14.0** חבילת Inspector שצוינה.
ציינו במפורש את תקופת הפרוטוקול והקפידו שלא לשמור את האסימון בקבצים או בקוד המקור

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

.
מונע כניסה אינטראקטיבית לא צפויה; הפקודה הזו `--stored-auth-only` מספקת את אסימון הנושא ישירות במקום להשתמש ב-OAuth בדפדפן.
צפו לקבל
בתוצאת כלי שהושלמה. אם מתקבלת שגיאת `Hello from MCP OAuth2 Demo!` 401, בדקו שהשרת פועל, ששני הטרמינלים משתמשים באותו סוד,
ושהאסימון התבקש עבור
. עצרו את השרת `http://127.0.0.1:8081/mcp`באמצעות Ctrl+C בסיום.
בדקו את הבנתכם

## למה אסימון גישה עבור API אחר אינו מספיק במקרה הזה? השרת

בודק את הקהל של האסימון מול משאב ה-MCP שלו. הדוגמה המקומית
מאמתת את הגבול הזה; היא אינה מקימה שירות זהויות לייצור.
קונטיינר

## הקונטיינר משתמש ב-Java 25. יציאת המארח שפורסמה נשארת מוגבלת ללולאת החזרה.

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

הרצה בקונטיינר נפרדת מבדיקות Maven. הפעילו אותה בטרמינל
שבו
עדיין מוגדר, ועצרו אותה באמצעות Ctrl+C. `OAUTH_CLIENT_SECRET` לאחר התרגיל המקומי או האופציונלי בקונטיינר, נקו את המשתנים ואת

הגדרת הסביבה בכל טרמינל PowerShell:
ייצור וכניסה אינטראקטיבית

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## השתמשו בשרת הרשאות OAuth 2.1 חיצוני עבור לקוחות אינטראקטיביים, עם

קוד הרשאה בתוספת PKCE, בדיקות מנפיק, מפתחות קבועים, אסימונים קצרי־תוקף
הקשורים למשאב ופרטי גישה מנוהלים. מענק פרטי הלקוח בדוגמה הזו
אינו מממש כניסה דרך דפדפן, PKCE, CIMD או DCR.
רישום לקוחות דינמי
DCR (רושם לקוח אצל שרת) הרשאות. ההדגמה הזו אינה מעבירה אסימונים של ספק מודלים לשרת MCP.
PKCE מקשר קוד הרשאה ללקוח שביקש אותו; שיטת S256 שלו
גוזרת אתגר באמצעות פונקציית הגיבוב SHA-256. CIMD
מסמכי מטא־נתונים של מזהה לקוח
(מתארים לקוח באמצעות מטא־נתונים שפורסמו.) השיעור על
Entra [מסביר את התהליך האינטראקטיבי](../mcp-security-entra/README.md) בפירוט רב יותר.
אם משנים את הכתובת המקומית, הגדירו את

וגם את `DEMO_OAUTH_ISSUER` בהתאם לבקשת האסימון ולמטא־נתונים, ו
`DEMO_OAUTH_RESOURCE` בדקו את רשימות ההיתרים של HTTP. אל תחשפו את שרת ההרשאות שפועל בתוך התהליך
כשירות ייצור. אימות פעיל מול Entra ID, ספק חיצוני, פריסה ב-Azure
ותהליכי קונטיינר נותרים תהליכי אימות נפרדים שתלויים בפרטי גישה.
עיינו ב

דרישות ההרשאה העדכניות [מה הלאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## הקודם

**אימות פשוט:** [הבא](../../03-GettingStarted/11-simple-auth/README.md) ·
**Microsoft Entra ID והרשאת MCP:** [ה](../mcp-security-entra/README.md).
תכנון הפריסה ב-Azure [הוא עיון חוזר מתקדם ואופציונלי.](./apimoauth.md) הוא עיון חוזר מתקדם ואופציונלי.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->