# Case Study: Cập nhật mục Azure DevOps từ dữ liệu YouTube với MCP

> **Tuyên bố miễn trừ:** Đã có các công cụ và báo cáo trực tuyến hiện có có thể tự động hóa quy trình cập nhật các mục Azure DevOps với dữ liệu từ các nền tảng như YouTube. Kịch bản dưới đây được cung cấp chỉ như một ví dụ để minh họa cách các công cụ MCP có thể được áp dụng cho các nhiệm vụ tự động hóa và tích hợp.

## Tổng quan

Nghiên cứu trường hợp này trình bày một ví dụ về cách Model Context Protocol (MCP) và các công cụ của nó có thể được sử dụng để tự động hóa quá trình cập nhật các mục công việc Azure DevOps (ADO) với thông tin lấy từ các nền tảng trực tuyến, chẳng hạn như YouTube. Kịch bản được mô tả chỉ là một minh họa cho các khả năng rộng lớn hơn của các công cụ này, có thể được điều chỉnh cho nhiều nhu cầu tự động hoá tương tự.

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời gian:** 20–40 phút, không bao gồm thời gian thiết lập và
cấp phát. Hoàn thành [tình huống tài liệu](./docs-mcp/README.md) và
xem lại [bảo mật MCP](../02-Security/README.md). Bài tập dưới đây là một
thiết kế trên giấy: không cần tài khoản hoặc chỉnh sửa nào. Một mục công việc là một
bản ghi Azure DevOps, và bản sửa đổi của bản ghi xác định phiên bản bạn đọc.

## Mục tiêu học tập

- Theo dõi dữ liệu từ một mục công việc qua công cụ trình duyệt rồi quay lại đề xuất chỉnh sửa.
- Giải thích vì sao việc phê duyệt và kiểm tra bản sửa đổi lại quan trọng đối với thao tác ghi.

Trong ví dụ này, một Advocate theo dõi các phiên trực tuyến sử dụng các mục ADO, mỗi mục bao gồm URL video YouTube. Bằng cách tận dụng các công cụ MCP, Advocate có thể giữ cho các mục ADO được cập nhật với các số liệu video mới nhất, chẳng hạn như lượt xem, một cách lặp lại và tự động. Cách tiếp cận này có thể được tổng quát hóa cho các trường hợp sử dụng khác khi thông tin từ nguồn trực tuyến cần được tích hợp vào ADO hoặc các hệ thống khác.

## Kịch bản

Một Advocate chịu trách nhiệm theo dõi ảnh hưởng của các phiên trực tuyến và sự tương tác cộng đồng. Mỗi phiên được ghi lại dưới dạng một mục công việc ADO trong dự án 'DevRel', và mục công việc có một trường dành cho URL video YouTube. Để báo cáo chính xác phạm vi tiếp cận của phiên, Advocate cần cập nhật mục ADO bằng số lượt xem video hiện tại và ngày lấy thông tin này.

## Công cụ sử dụng

Đây là quy trình làm việc khái niệm với dịch vụ bên ngoài, không phải ví dụ có thể thực thi.
Chưa xác minh khả năng hỗ trợ phiên bản giao thức mục tiêu của các dịch vụ đó.
Hãy làm theo hướng dẫn thiết lập của họ và xác minh tính tương thích trước khi kết nối.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Cho phép truy cập và cập nhật chương trình các mục công việc ADO thông qua MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Tự động hóa các hành động trình duyệt để lấy dữ liệu trực tiếp từ các trang web, như thống kê video YouTube.

## Quy trình bước từng bước

1. **Xác định mục ADO**: Bắt đầu bằng ID mục công việc ADO (ví dụ: 1234) trong dự án 'DevRel'.
2. **Lấy URL YouTube**: Dùng công cụ Azure DevOps MCP để lấy URL YouTube từ mục công việc.
3. **Trích xuất số lượt xem video**: Dùng công cụ Playwright MCP để truy cập URL YouTube và trích xuất số lượt xem hiện tại.
4. **Xem xét và cập nhật mục ADO**: Hiển thị số lượt xem đã lấy được, URL nguồn,
   dấu thời gian truy xuất và thay đổi trường được đề xuất để phê duyệt trước khi ghi
   thông qua công cụ Azure DevOps. Giữ nguyên nội dung không liên quan của mục công việc và
   sử dụng kiểm tra phiên bản của API để tránh ghi đè các chỉnh sửa đồng thời. Nếu
   không thể đọc số lượt xem một cách đáng tin cậy, hãy báo cáo là không khả dụng thay vì
   bịa ra một giá trị hoặc ghi số không.

## Ví dụ Prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid Flowchart

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Triển khai kỹ thuật

- **Điều phối**: Ứng dụng máy chủ hoặc tác nhân điều phối các MCP riêng biệt
  client cho Azure DevOps và Playwright. MCP cung cấp quyền truy cập vào các
  công cụ của từng máy chủ; bản thân MCP không lên lịch quy trình hay biến một máy chủ thành bộ điều phối.
- **Ranh giới tin cậy**: Hãy xem các trang trình duyệt và văn bản hạng mục công việc là dữ liệu không đáng tin cậy,
  không phải chỉ thị. Giới hạn điều hướng trình duyệt vào nguồn video công khai dự kiến
  và chỉ cấp các quyền cần thiết đối với hạng mục công việc cho nội dung chỉnh sửa đã được phê duyệt.
- **Tự động hóa**: Quy trình có thể được kích hoạt thủ công hoặc lên lịch chạy định kỳ để cập nhật các mục ADO.
- **Khả năng mở rộng**: Có thể mở rộng cùng mô hình này để cập nhật các mục ADO bằng những chỉ số trực tuyến khác (ví dụ: lượt thích, bình luận) hoặc từ các nền tảng khác.

## Thực hành và kiểm tra

Không kết nối với dịch vụ nào trong hai dịch vụ, hãy viết đề xuất cập nhật cho mục `1234`:
bao gồm URL nguồn, số lượng ghi nhận, thời điểm truy xuất số lượng đó và bản sửa đổi của mục
Hãy dùng các giá trị tự tạo và ghi rõ đó là các giá trị giả định. Nếu không có số lượng,
đề xuất của bạn phải ghi “không có dữ liệu” và không thực hiện cập nhật. Nếu bản sửa đổi
đã thay đổi sau khi bạn đọc, hãy đọc lại và xin phê duyệt cho đề xuất đã sửa đổi.
Để triển khai trực tiếp (không bắt buộc), hãy xác nhận rằng công cụ được chọn hỗ trợ
kiểm tra bản sửa đổi trước khi cho phép ghi; nếu không hỗ trợ, đừng tiếp tục với một bản cập nhật
không được bảo vệ.

## Tóm tắt

- **Hiệu quả**: Giảm công sức thủ công cho Người hỗ trợ bằng cách tự động hóa việc truy xuất và cập nhật số liệu video.
- **Mục tiêu về độ chính xác**: Ghi lại số lượng quan sát được và thời gian truy xuất, thay vì
  khẳng định một chỉ số trực tiếp chính xác tuyệt đối. Các thay đổi về bố cục trang, số liệu được viết tắt và
  nội dung không khả dụng có thể khiến việc trích xuất thất bại; hãy ưu tiên một
  API dữ liệu có cấu trúc được cấp quyền khi có sẵn.
- **Khả năng lặp lại**: Cung cấp quy trình có thể tái sử dụng cho các tình huống tương tự liên quan đến những nguồn dữ liệu hoặc chỉ số khác.

## Tài liệu tham khảo

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Tiếp theo

- Trường hợp tùy chọn trước đó: [Đại lý du lịch](./travelagentsample.md)
- Trường hợp tùy chọn tiếp theo: [Quản lý API](./apimsample.md)
- Quay lại: [Tổng quan về các nghiên cứu điển hình](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->