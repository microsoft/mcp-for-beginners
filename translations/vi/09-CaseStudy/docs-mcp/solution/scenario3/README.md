# Scenario 3: Tài liệu trong trình chỉnh sửa với máy chủ MCP trong VS Code

Bài học này nhắm đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nhánh tùy chọn này của [trường hợp tài liệu](../../README.md) là
ở mức trung cấp và phù hợp với thời lượng ước tính 45–90 phút, không tính thời gian thiết lập.
Hoàn tất trước phần tìm kiếm Python cục bộ. Bạn cần VS Code, quyền truy cập GitHub Copilot
kết nối Internet và một không gian làm việc nơi bạn có thể tạo một
workspace-root `.mcp.json`. Cấu hình Copilot tích hợp chọn một máy chủ ở xa
; cấu hình này không cài đặt máy chủ đó cục bộ.

## Tổng quan

**Ghi chú về khả năng tương thích (Ngày 3 tháng 12, 2026):** điểm cuối Learn công khai đã từ chối
modern `server/discover` trong một lần kiểm tra SDK trực tiếp. Các
[kịch bản Python](../python/README.md) cung cấp một bản minh họa MCP cục bộ hoạt động được, phiên bản 2026-07-28
và một bài thực hành legacy bên ngoài được ghi nhãn rõ ràng. VS Code tự chọn
phiên bản tương thích riêng; cấu hình này không ép buộc hỗ trợ modern.
Dùng cấu hình gốc của Copilot `mcpServers` cho các thiết lập mới. Tệp cũ hơn
`.vscode/mcp.json` sử dụng định dạng do trình biên tập quản lý `servers` cho Local
để tương thích với môi trường kiểm thử; đừng dùng tệp này cho các cấu hình Copilot mới. Các bước GUI
chưa được kiểm thử ở đây, và ảnh chụp màn hình cho thấy một quy trình thiết lập cũ hơn.

Trong kịch bản này, bạn sẽ học cách đưa Tài liệu Microsoft Learn trực tiếp vào môi trường Visual Studio Code của bạn bằng cách sử dụng máy chủ MCP. Thay vì liên tục chuyển đổi giữa các tab trình duyệt để tìm kiếm tài liệu, bạn có thể truy cập, tìm kiếm và tham khảo tài liệu chính thức ngay bên trong trình chỉnh sửa của mình. Phương pháp này giúp tối ưu hóa quy trình làm việc, giữ bạn tập trung và cho phép tích hợp liền mạch với các công cụ như GitHub Copilot.

- Tìm kiếm và đọc tài liệu trong VS Code mà không cần rời khỏi môi trường lập trình.
- Tham khảo tài liệu và chèn liên kết trực tiếp vào README hoặc các tập tin khóa học của bạn.
- Sử dụng GitHub Copilot và MCP cùng nhau để có quy trình làm việc tài liệu được hỗ trợ bởi AI mượt mà.

## Mục tiêu học tập

Kết thúc chương này, bạn sẽ hiểu cách thiết lập và sử dụng máy chủ MCP trong VS Code để cải thiện quy trình làm việc tài liệu và phát triển. Bạn sẽ có thể:

- Cấu hình không gian làm việc để sử dụng máy chủ MCP cho việc tra cứu tài liệu.
- Tìm kiếm và chèn tài liệu trực tiếp từ bên trong VS Code.
- Kết hợp sức mạnh của GitHub Copilot và MCP để có quy trình làm việc hiệu quả hơn, được tăng cường bởi AI.

Những kỹ năng này sẽ giúp bạn duy trì tập trung, nâng cao chất lượng tài liệu và tăng năng suất khi là một nhà phát triển hoặc người viết kỹ thuật.

## Giải pháp

Để đạt được truy cập tài liệu trong trình chỉnh sửa, bạn sẽ theo một loạt các bước tích hợp máy chủ MCP với VS Code và GitHub Copilot. Giải pháp này lý tưởng cho tác giả khóa học, người viết tài liệu, và các nhà phát triển muốn giữ sự tập trung trong trình chỉnh sửa khi làm việc với tài liệu và Copilot.

- Nhanh chóng thêm liên kết tham khảo vào README khi viết tài liệu cho khóa học hoặc dự án.
- Sử dụng Copilot để tạo mã và MCP để tìm và trích dẫn tài liệu liên quan ngay lập tức.
- Giữ tập trung trong trình chỉnh sửa và nâng cao năng suất.

### Hướng dẫn từng bước

Để bắt đầu, hãy làm theo các bước sau. Hãy xem xét máy chủ và quyền của máy chủ trước khi
bật các công cụ của máy chủ; hãy coi tài liệu được trả về là dữ liệu, không phải chỉ dẫn.

1. **Thêm cấu hình Copilot gốc:**
   Trong thư mục gốc của dự án, hãy tạo `.mcp.json` và thêm cấu hình sau,
   hoặc dùng **MCP: Add Server** trong VS Code và chọn **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Cấu hình này cho Copilot biết cách kết nối với
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Tệp đi kèm [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) sử dụng `servers`
   lược đồ do trình chỉnh sửa quản lý chỉ để đảm bảo khả năng tương thích với Local harness hiện có. Đừng sao chép lược đồ này làm
   cấu hình gốc ở thư mục workspace `.mcp.json`; thay vào đó, hãy dùng ví dụ ở trên.
   
   ![Thiết lập trước đây do trình chỉnh sửa quản lý, cho thấy tệp mcp.json trong thư mục .vscode](../../../../../../translated_images/vi/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Mở bảng GitHub Copilot Chat:**
   Nếu bạn chưa cài tiện ích GitHub Copilot, hãy mở chế độ xem Extensions trong VS Code và cài đặt tiện ích này. Bạn có thể tải tiện ích trực tiếp từ [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Sau đó, mở bảng Copilot Chat từ thanh bên.

   ![Bước 2: Mở bảng Copilot Chat](../../../../../../translated_images/vi/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Bật chế độ agent và xác minh các công cụ:**
   Trong bảng Copilot Chat, hãy bật chế độ agent.

   ![Bước 3: Bật chế độ agent và xác minh các công cụ](../../../../../../translated_images/vi/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Sau khi bật chế độ agent, hãy xác minh rằng công cụ tìm kiếm tài liệu của máy chủ MCP
   có sẵn. Sau đó, thực hiện tìm kiếm chỉ đọc và kiểm tra kết quả:
   xác nhận rằng lệnh gọi thành công. Kiểm tra phiên bản giao thức đã thỏa thuận nếu
   ứng dụng khách của bạn báo cáo phiên bản đó; nếu không, hãy xem phiên bản là chưa xác định.
   
   ![Bước 3: Xác minh công cụ của máy chủ MCP](../../../../../../translated_images/vi/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Bắt đầu cuộc trò chuyện mới và nhắc agent:**
   Mở cuộc trò chuyện mới trong bảng Copilot Chat. Giờ đây, bạn có thể nhắc agent bằng các truy vấn về tài liệu. Agent sẽ dùng máy chủ MCP để tìm nạp và hiển thị tài liệu Microsoft Learn liên quan ngay trong trình chỉnh sửa của bạn.

   - *"Tôi đang cố gắng lập kế hoạch học tập cho chủ đề X. Tôi sẽ học chủ đề này trong 8 tuần; hãy đề xuất nội dung tôi nên học cho từng tuần."*

   ![Bước 4: Nhắc agent trong cuộc trò chuyện](../../../../../../translated_images/vi/step4-prompt-chat.12187bb001605efc.webp)

5. **Kiểm tra phản hồi:** Hãy hỏi: "Tìm tổng quan về Azure Functions trong Microsoft
   Learn." Nếu lệnh gọi công cụ thành công, bạn sẽ nhận được các liên kết tài liệu và phần tóm tắt;
   hãy mở các liên kết để kiểm tra xem chúng có phù hợp không. Các công cụ có sẵn và kết quả cụ thể
   phụ thuộc vào dịch vụ và phiên bản trình chỉnh sửa của bạn.
   
### Các truy vấn mẫu

Dưới đây là một số truy vấn bạn có thể thử. Các truy vấn này sẽ cho thấy cách máy chủ MCP và Copilot cùng làm việc để cung cấp tài liệu và tham khảo ngữ cảnh tức thì mà không cần rời VS Code:

- "Hướng dẫn cách sử dụng triggers trong Azure Functions."
- "Chèn liên kết tới tài liệu chính thức của Azure Key Vault."
- "Những thực tiễn tốt nhất để bảo mật tài nguyên Azure là gì?"
- "Tìm hướng dẫn bắt đầu nhanh cho dịch vụ Azure AI."

## Khắc phục sự cố

Nếu máy chủ không được liệt kê, hãy xác minh đường dẫn tệp workspace và JSON theo
[hướng dẫn cấu hình MCP của VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Nếu một công cụ được liệt kê không hoạt động, hãy kiểm tra khả năng truy cập mạng và trạng thái hiện tại của máy chủ về
tính tương thích. Đừng cho rằng máy chủ đã được cấu hình thì chắc chắn đã chấp nhận một lệnh gọi công cụ.
Để có một giải pháp thay thế cục bộ hoạt động được, hãy quay lại
[giải pháp Python](../python/README.md#troubleshooting).

## Kiểm tra và tóm tắt

Bạn có thể giải thích vì sao chỉ riêng tệp cấu hình không chứng minh được tính tương thích không?
Tệp này cung cấp một địa chỉ; chỉ một yêu cầu thành công mới xác nhận rằng
ứng dụng khách và máy chủ được chọn có thể giao tiếp. Hãy kiểm tra các nguồn được liên kết trước khi sử dụng
câu trả lời, rồi quay lại [nghiên cứu điển hình](../../README.md#check-your-understanding)
hoặc chọn một trường hợp khác từ phần [tổng quan](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->