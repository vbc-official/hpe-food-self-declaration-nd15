---
name: hpe-food-self-declaration-nd15
description: >-
  Kích hoạt khi: Doanh nghiệp sản xuất hoặc nhập khẩu thực phẩm bao gói sẵn, đồ uống, bánh kẹo, gia vị, dụng cụ tiếp xúc thực phẩm chuẩn bị đưa hàng ra thị trường. Lập hồ sơ Tự công bố sản phẩm đối với thực phẩm thường đã qua chế biến bao gói sẵn, phụ gia thực phẩm, chất hỗ trợ chế biến và dụng cụ chứa đựng thực phẩm theo đúng quy trình hậu kiểm Nghị định 15/2018/NĐ-CP. Đầu ra: Bản tự công bố sản phẩm theo đúng Mẫu số 01 Phụ lục I Nghị định 15/2018/NĐ-CP.
---

# Thực hiện Tự công bố sản phẩm thực phẩm theo Nghị định 15/2018/NĐ-CP

> **Nhóm chuyên môn:** Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục | **Repository:** `vbc-official/hpe-food-self-declaration-nd15`

## 1. Khi nào kích hoạt
- Doanh nghiệp sản xuất hoặc nhập khẩu thực phẩm bao gói sẵn, đồ uống, bánh kẹo, gia vị, dụng cụ tiếp xúc thực phẩm chuẩn bị đưa hàng ra thị trường.
- Cần kiểm tra xem sản phẩm thuộc diện Tự công bố (được bán ngay sau khi nộp) hay thuộc diện Đăng ký bản công bố (TPCN, thực phẩm dinh dưỡng y học).
- Cần xây dựng chỉ tiêu kiểm nghiệm an toàn thực phẩm tại phòng Lab đạt chuẩn ISO/IEC 17025.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật An toàn thực phẩm 55/2010/QH12 và Nghị định 15/2018/NĐ-CP quy định chi tiết thi hành một số điều của Luật An toàn thực phẩm.
- Các Quy chuẩn kỹ thuật quốc gia (QCVN) về giới hạn ô nhiễm kim loại nặng (QCVN 8-2:2011/BYT), vi sinh vật (QCVN 8-3:2012/BYT), độc tố vi nấm (QCVN 8-1:2011/BYT).
- Nghị định 43/2017/NĐ-CP và Nghị định 111/2021/NĐ-CP về ghi nhãn hàng hóa, bao gồm hướng dẫn ghi nhãn dinh dưỡng (Thông tư 29/2023/TT-BYT).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin chi tiết sản phẩm** | Tên sản phẩm, bảng thành phần cấu tạo (%), quy cách đóng gói, chất liệu bao bì tiếp xúc trực tiếp, thời hạn sử dụng. |
| **Mẫu sản phẩm để kiểm nghiệm** | Mẫu thành phẩm đại diện lô sản xuất hoặc nhập khẩu để gửi phòng thí nghiệm được chỉ định/công nhận ISO 17025. |
| **Giấy chứng nhận cơ sở đủ điều kiện ATTP** | Giấy chứng nhận ATTP hoặc chứng nhận tương đương (ISO 22000, HACCP, FSSC 22000, GMP) của nhà máy sản xuất. |
| **Mẫu nhãn sản phẩm dự kiến** | File thiết kế nhãn chính (và nhãn phụ tiếng Việt nếu là hàng nhập khẩu) thể hiện đầy đủ thông tin bắt buộc. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Phân loại nhóm sản phẩm và xác định thẩm quyền tiếp nhận
  - Xác minh sản phẩm thuộc nhóm Tự công bố (Điều 4 Nghị định 15/2018/NĐ-CP) và không chứa dược liệu/tác dụng hỗ trợ điều trị thuộc nhóm TPCN.
  - Xác định cơ quan tiếp nhận tại địa phương (Ban Quản lý ATTP hoặc Chi cục ATVSTP / Sở Công Thương / Sở NN&PTNT tùy ngành hàng).

### Bước 2: Xây dựng chỉ tiêu và thực hiện kiểm nghiệm an toàn thực phẩm
  - Lập danh mục chỉ tiêu kiểm nghiệm gồm: chỉ tiêu cảm quan, chỉ tiêu chất lượng chủ yếu, kim loại nặng, vi sinh vật và độc tố vi nấm theo QCVN tương ứng.
  - Gửi mẫu đến phòng kiểm nghiệm đạt chuẩn ISO/IEC 17025 hoặc được Bộ Y tế chỉ định; lưu ý phiếu kết quả phải còn hiệu lực trong vòng 12 tháng.

### Bước 3: Soạn thảo Bản tự công bố và hoàn thiện nhãn sản phẩm
  - Điền Mẫu số 01 Phụ lục I ban hành kèm Nghị định 15/2018/NĐ-CP đảm bảo khớp 100% tên sản phẩm, thành phần, hạn sử dụng với nhãn và phiếu kiểm nghiệm.
  - Rà soát nhãn hàng hóa theo Nghị định 111/2021/NĐ-CP và bảng thông tin dinh dưỡng theo Thông tư 29/2023/TT-BYT (nếu thuộc diện áp dụng).

### Bước 4: Công khai thông tin và nộp hồ sơ cho cơ quan quản lý
  - Đăng tải Bản tự công bố trên trang thông tin điện tử của doanh nghiệp hoặc niêm yết công khai tại trụ sở chính.
  - Nộp 01 bản qua đường bưu điện hoặc trực tiếp/trực tuyến đến cơ quan quản lý nhà nước có thẩm quyền để lưu trữ và đưa lên hệ thống dữ liệu.

### Bước 5: Kích hoạt lưu hành và chuẩn bị hồ sơ hậu kiểm
  - Ngay sau khi tự công bố, doanh nghiệp được quyền sản xuất, kinh doanh và chịu hoàn toàn trách nhiệm về an toàn của sản phẩm.
  - Lưu giữ trọn bộ hồ sơ gốc (Bản tự công bố, Phiếu kiểm nghiệm, Nhãn, Giấy ATTP) tại trụ sở; cập nhật tự công bố mới nếu thay đổi tên, xuất xứ hoặc thành phần.

## 5. Công thức & Quy tắc kiểm soát
- Hiệu lực Phiếu kết quả kiểm nghiệm dùng để tự công bố <= 12 tháng tính đến ngày nộp hồ sơ.
- Ngôn ngữ hồ sơ tự công bố phải bằng tiếng Việt; tài liệu nước ngoài phải được dịch thuật công chứng và còn hiệu lực tại thời điểm tự công bố.
- Quy tắc đổi mới hồ sơ: Thay đổi tên sản phẩm, xuất xứ, thành phần cấu tạo -> Bắt buộc Tự công bố lại; thay đổi khác -> Thông báo bằng văn bản.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Kiểm nghiệm thiếu chỉ tiêu an toàn bắt buộc theo QCVN hoặc sử dụng phòng Lab chưa được công nhận ISO/IEC 17025 trong phạm vi chỉ tiêu đó.
- [!] Tên sản phẩm, quy cách bao gói hoặc địa chỉ nhà sản xuất trên Bản tự công bố không trùng khớp với Phiếu kiểm nghiệm và Nhãn thực tế.
- [!] Đưa nhầm Thực phẩm bổ sung có công bố công dụng sức khỏe hoặc Thực phẩm bảo vệ sức khỏe vào diện Tự công bố thay vì Đăng ký bản công bố.

### Checklist đầu ra bắt buộc
- [ ] Bản tự công bố sản phẩm theo đúng Mẫu số 01 Phụ lục I Nghị định 15/2018/NĐ-CP.
- [ ] Phiếu kết quả kiểm nghiệm an toàn thực phẩm (còn hạn 12 tháng, chuẩn ISO/IEC 17025).
- [ ] Bản thiết kế nhãn chính/nhãn phụ đã kiểm tra tuân thủ quy định ghi nhãn và dinh dưỡng.
- [ ] Biên nhận nộp hồ sơ và bằng chứng đăng tải công khai trên website/trụ sở doanh nghiệp.
