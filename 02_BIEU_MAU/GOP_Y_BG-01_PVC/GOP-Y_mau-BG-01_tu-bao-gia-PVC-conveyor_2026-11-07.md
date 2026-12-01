# Góp ý cải tiến mẫu BG-01 v3.1

Nguồn: báo giá băng tải PVC, 17 mục, ngày 2026-11-07. Bản chính thức: `VKG_BaoGia_26110721-11-HLI_Huynh-Long`. Bản lỗi kèm theo: `VKG_BaoGia_CHUA-CO-SO_Huynh-Long_LOI-mo-lai.pdf`.

## A. Lỗi của mẫu, ảnh hưởng bản in

| # | Hiện tượng | Đã thấy khi | Cách đã xử lý | Đề xuất cho mẫu |
|---|---|---|---|---|
| 1 | Lưu file, mở lại, xuất PDF: vùng in công thức của mẫu mất, dòng TỔNG CỘNG tách sang trang 2. Đặt footer cũng làm mất vùng in này | Mở lại file đã lưu, xuất 2 lần đều lỗi | Bản lần 2: đặt ngắt trang tay trước mục cuối. Đã thử mở lại, xuất lại vẫn đúng | Giữ cách ngắt sớm (Giám đốc xác nhận hợp lý), nhưng làm bằng ngắt trang thay vì vùng in công thức |
| 2 | Ngưỡng 33 dòng (`SO_DONG_IN`). Đơn này vừa đúng 33. Vượt 33 thì mẫu bỏ ngắt trang tự động, gặp lỗi như mục 1 | Thử ghi thêm 1 dòng trong bảng | Không ghi thêm dòng trong bảng | Tăng ngưỡng, giữ phần tổng cùng trang với mọi độ dài |
| 3 | Khung vàng không báo khi dòng Bảo hành chưa điền. Chỉ tìm `[__]`, còn bảo hành dùng `[thời hạn...]` | Điền tên người ký, khung vàng chỉ còn 2 lỗi | Báo tay | Thêm kiểm tra dòng 4 |
| 4 | Công thức đếm dòng coi tên 27 ký tự là 1 dòng, thực tế xuống dòng từ 25 ký tự ("Pat Rulo Chủ Động MIR (*)") | Bản in trang 1 | Giữ nguyên | Giảm ngưỡng còn 24, hoặc mở rộng cột Hạng mục |
| 5 | Vật liệu "Thép CT3/SS400" luôn 2 dòng vì cột hẹp. 16 trên 17 dòng cao gấp đôi, làm đơn 17 mục tràn trang | Bản in trang 1 | Giữ nguyên, đúng danh sách của mẫu | Mở rộng cột Vật liệu hoặc rút gọn tên trong danh sách |
| 6 | Mẫu chỉ có một cách ngắt trang, chưa xét vị trí nhóm tổng tiền | Đơn 17 mục | Bản chính thức tự chọn theo 2 trường hợp của Giám đốc | Đưa quy tắc vào mẫu: tổng bị ngắt thì mục cuối và Lưu ý kỹ thuật ở trang 1, nhóm tổng sang trang 2. Tổng không bị ngắt thì Lưu ý kỹ thuật sau Bằng chữ, trước Điều khoản |
| 7 | Dòng thông tin công ty sau chữ ký sát dòng Chức danh, footer cũ lặp tên công ty, trang 1 không có footer | Trang 2 | Bản lần 2: chuyển dòng này xuống footer cả 2 trang, thay footer cũ, giữ số trang | Sửa thẳng vào mẫu theo cách này |

| 18 | Các ô Điều khoản đánh dấu khóa nhưng sheet chưa bật bảo vệ, nhân sự vẫn sửa, chèn dòng được. Mọi ô khác cũng đang đánh dấu khóa | Kiểm trên BG-01 v3.1 | Không sửa Điều khoản | Mở khóa ô nhập, bật Protect Sheet. Lưu ý chèn dòng hàng phải cho phép khi bật bảo vệ |

## B. Mẫu thiếu chỗ cho thông tin cần báo

| # | Thông tin | Cách đã xử lý | Đề xuất cho mẫu |
|---|---|---|---|
| 8 | Ghi chú riêng của đơn: đổi độ dày, lỗ ren, lỗ gờ | Không thêm vào Điều khoản. Ghi khối Lưu ý kỹ thuật theo 2 trường hợp, gộp ô A:I, xuống dòng trong ô, tự đặt chiều cao, viết gọn để vừa trang | Thêm khối Lưu ý kỹ thuật có sẵn ở cả 2 vị trí, tự giãn dòng |
| 9 | Dòng báo khách các chi tiết không tính giá | Dùng dòng trống dưới bảng, gộp ô A:I. Ghi trong bảng thì mẫu đếm sai dòng (lỗi 2) | Thêm dòng Phạm vi loại trừ dưới bảng |
| 10 | Đánh dấu mục có lỗ ren | Thêm "(*)" sau tên hạng mục, giải thích ở ghi chú | Thêm cột Ghi chú hoặc Công đoạn như BG-03 |
| 11 | Công đoạn từng mục: cắt, chấn, hàn | Không thể hiện. BG-01 không có cột này | Như mục 10 |
| 12 | Bản vẽ số: khách không đánh số bản vẽ | Ghi "Trang 2", "Trang 3" theo file PDF | Đổi tên cột thành "Bản vẽ, trang" |
| 13 | Ô Bản vẽ / RFQ rộng 2 cột hẹp, tên file bị cắt chữ | Ghi ngắn "Theo BV" | Mở rộng ô |

## C. Nội dung mẫu chưa khớp đơn này

| # | Điểm | Cách đã xử lý | Đề xuất |
|---|---|---|---|
| 14 | Điều khoản 5 "Gia công theo bản vẽ Quý khách đã xác nhận" chưa khớp việc đổi độ dày và lỗ định vị | Giữ nguyên chữ của mẫu, ghi rõ ở khối Lưu ý kỹ thuật | Thêm câu "và các lưu ý trong báo giá" |
| 15 | Đơn cắt, chấn có 7 mã hàn. Quy định gọi là Đơn sản xuất, Giám đốc chọn mảng 2 Đơn cắt, chấn. Mẫu tự in ưu đãi cho đơn này dù có hàn | Số mảng 2, tắt ưu đãi bằng tay | Quy định rõ đơn cắt, chấn có hàn nhỏ thuộc loại nào |
| 16 | Trước 01/12/2026 chưa có mã hồ sơ, mẫu không tự đọc loại đơn | Chọn tay ở khung vàng | Giữ đến khi áp dụng mã hồ sơ |
| 17 | Máy chưa cài font Saira. Tiêu đề BÁO GIÁ dùng Saira ExtraBold nên in thay bằng Arial | Giữ nguyên | Cài font hoặc nhúng tiêu đề thành ảnh |

| 19 | Gia công cắt, chấn không có mục bảo hành, nhưng dòng 4 luôn có | Giữ dòng 4, ghi "không áp dụng đối với hàng gia công cắt, chấn" để không đổi số thứ tự | Tự ẩn hoặc tự đổi chữ dòng 4 theo Loại đơn |
| 20 | Điều khoản 2 tính thời gian giao từ ngày nhận tạm ứng và bản vẽ đã xác nhận. Giám đốc báo 2 ngày sau khi xác nhận đặt hàng | Chỉ điền `02` vào `[__]`, không sửa câu mẫu | Quyết định mốc tính chung, hoặc cho chọn mốc trong khung vàng |

## D. Còn thiếu trước khi gửi khách

Người nhận, điện thoại, email, tên tiếng Việt của khách. Số báo giá 26110721-11-HLI cần ghi vào sổ hồ sơ trên máy triển khai biểu mẫu. Tên khách đang lấy theo khung tên bản vẽ.
