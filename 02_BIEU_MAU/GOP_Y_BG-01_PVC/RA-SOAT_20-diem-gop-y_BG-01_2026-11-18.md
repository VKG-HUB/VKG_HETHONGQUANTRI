# Rà soát 20 điểm góp ý BG-01 (báo giá PVC conveyor, 07/11/2026)

Soạn 18/11/2026 bởi BM-00. Góp ý gốc viết cho BG-01 v3.1. Đối chiếu với **BG-01 v4.1 đang dùng** (`AN-PHAM\01-DANG-DUNG\BG-BAO-GIA\BG-01_Tieu-chuan_v4.1.xltm`), chỉ đọc chữ, công thức, khóa ô trong file. **Chưa chạy macro, chưa in.** Chưa sửa mẫu nào. Cột "Cần thử" nghĩa là phải mở file thật hoặc in mới biết.

| # | Điểm | Tình trạng trong v4.1 | Ai quyết |
|---|---|---|---|
| 1 | Lưu, mở lại, xuất PDF mất vùng in, TỔNG CỘNG sang trang 2 | Vùng in cố định `A7:I57`, không có ngắt trang tay; v4.0 đổi sang macro tự ngắt (QĐ-122). Cần thử: lưu, mở lại, xuất 2 lần | BM thử |
| 2 | Ngưỡng 33 dòng | Mẫu hiện có 10 dòng hạng mục sẵn, macro nhận từ 3 đến 70 dòng (ghi ở bảng điều khiển). Cần thử với 17 dòng | BM thử |
| 3 | Khung vàng không báo dòng Bảo hành chưa điền | Ô kiểm tra tìm "[" trong điều khoản nên bắt được `[thời hạn…]`. Cần thử | BM thử |
| 4 | Đếm dòng sai khi tên dài 25–27 ký tự | Chưa rõ, cần thử với tên "Pat Rulo Chủ Động MIR (*)" | BM thử |
| 5 | Vật liệu "Thép CT3/SS400" luôn 2 dòng | Cần thử bản in | BM thử |
| 6 | Quy tắc ngắt trang nhóm tổng tiền | Có macro tự ngắt, chưa biết có theo quy tắc 2 trường hợp của Giám đốc | BM thử, Giám đốc xem |
| 7 | Dòng thông tin công ty sát chữ ký, footer lặp | v4.0 đã áp header, footer chân trang B (QĐ-122). Cần xem bản in | BM thử |
| 8 | Khối Lưu ý kỹ thuật | **Chưa có** (không thấy khối này trong mẫu) | Giám đốc chọn có thêm không |
| 9 | Phạm vi loại trừ dưới bảng | **Chưa có** | Giám đốc |
| 10 | Cột Ghi chú | **Chưa có**: bảng 9 cột: STT, Hạng mục, Bản vẽ số, Vật liệu, Dày, ĐVT, SL, Đơn giá, Thành tiền | Giám đốc (BG-03 đã có cột này) |
| 11 | Cột Công đoạn | **Chưa có**, như mục 10 | Giám đốc |
| 12 | Cột "Bản vẽ số" nên đổi "Bản vẽ, trang" | **Chưa đổi** (`C20` vẫn "Bản vẽ số") | BM, nhỏ |
| 13 | Ô Bản vẽ / RFQ hẹp | Chưa rõ, cần xem bản in | BM thử |
| 14 | Điều khoản 5 không nhắc "lưu ý trong báo giá" | **Chưa đổi** (điều khoản theo DK-01, QĐ-86) | Giám đốc, vì sửa điều khoản |
| 15 | Đơn cắt, chấn có hàn nhỏ thuộc loại nào, ưu đãi | **Chưa đổi**: ưu đãi in theo "Đơn cắt, chấn" (loại 2). Cần Giám đốc quy định | Giám đốc |
| 16 | Trước 01/12 chưa có mã hồ sơ | Giữ chọn tay đến 01/12 (QĐ-75/76) | Không cần làm |
| 17 | Font Saira chưa cài | **Chưa đổi** (hướng dẫn ghi tiêu đề Saira, cần cài trên máy lập báo giá) | BM đề xuất nhúng tiêu đề thành ảnh |
| 18 | Điều khoản đánh dấu khóa nhưng sheet chưa Protect | **Chưa đổi**: sheet Báo giá `protect=False`, ô A21, B21, C21 đều khóa | BM, cần cẩn thận để vẫn chèn được dòng |
| 19 | Dòng 4 bảo hành với đơn cắt, chấn | **Chưa đổi**: dòng 4 luôn có, chưa tự ẩn theo Loại đơn | Giám đốc |
| 20 | Điều khoản 2 mốc giao hàng | **Chưa đổi** (vẫn tính từ ngày nhận tạm ứng và bản vẽ đã xác nhận) | Giám đốc |

## Tóm tắt
- **Chưa xử lý, nhưng chỉ do BM tự sửa được:** 12, 17, 18 (tổng 3).
- **Chờ Giám đốc quyết:** 8, 9, 10, 11, 14, 15, 19, 20 (tổng 8). Các điểm này đổi nội dung điều khoản hoặc thêm cột, không tự sửa.
- **Cần thử trên bản chạy macro hoặc in:** 1–7, 13 (tổng 8).
- **Không cần làm:** 16 (1).

Chưa sửa mẫu nào. Sửa BG-01 đang dùng cần Giám đốc duyệt (đổi điều khoản, thêm cột) và xếp lịch sau đợt đánh giá 05–08/12 (QĐ-141), BM chưa xác minh QĐ-141 có áp cho sửa mẫu cũ hay không.
