# Lời nhắc dán vào Claude chat: mô hình cơ cấu 25 người, quỹ lương, điểm hòa vốn (v0.2 – 23/11/2026, đồng bộ dữ liệu khởi tạo theo GIAO-VIEC-OPUS v0.1)

Cách dùng: mở một cuộc trò chuyện mới trong Claude chat, bật tìm kiếm web (nếu có, bật cả nghiên cứu sâu), dán toàn bộ phần trong khung dưới đây. Kết quả trả về, dán lại cho HR-00 ở Claude Code để ghi thành file, bảng tính và sơ đồ.

---

```text
Bạn là chuyên gia thiết kế tổ chức và tài chính vận hành cho xưởng gia công cơ khí. Hãy dựng cho tôi một mô hình cơ cấu nhân sự 25 người, tính quỹ lương và điểm hòa vốn, theo các bước dưới đây. Làm ngay với giả định ghi rõ, không hỏi lại từng bước; cuối bài gom mọi câu hỏi vào một danh sách.

NGUYÊN TẮC
- Dựng từ dưới lên: từ giờ máy, khối lượng việc và tiền. Không bắt đầu từ cơ cấu có sẵn hay một tỷ lệ quản lý định sẵn. 25 người là mức tôi đặt; nếu phân tích cho thấy số khác hợp lý hơn thì nói thẳng và nêu lý do.
- Số thị trường phải có nguồn và ngày tra. Không tìm được thì nói "không tìm được", cho khoảng ước tính và nêu độ tin cậy; không bịa nguồn.
- Phân biệt rõ ba loại: số tôi cung cấp, số tra từ nguồn, giả định của bạn.

BỐI CẢNH CÔNG TY (số tôi cung cấp, đã xác nhận; nguồn và ngày ghi trong ngoặc)
- Dịch vụ: gia công kim loại tấm theo bản vẽ (trụ cột), thiết bị inox chế tạo theo yêu cầu, bếp công nghiệp, thương mại phân phối. Vật liệu: thép carbon, inox 201/304/310/316, nhôm. (Hồ sơ chung)
- Doanh thu hiện tại: 15 tỷ đồng mỗi năm. (Giám đốc xác nhận 23/11/2026)
- Nhân sự hiện có: 15 người, chỉ để tính năng suất hiện tại; cơ cấu mới không phụ thuộc số này. (Hồ sơ chung)
- Quy mô mục tiêu: 25 người, không kể kế toán trưởng thuê dịch vụ kế toán ngoài. (Giám đốc xác nhận 23/11/2026)
- Kế toán trưởng: thuê dịch vụ kế toán ngoài ngay; người của công ty học bồi dưỡng sau. (Giám đốc đã chọn)
- Hai xưởng cùng vùng I: CN1 Đông Hòa (TP.HCM) 1.000 m², gồm văn phòng chính; CN2 Phước Tân (Đồng Nai) 1.000 m² xưởng và 500 m² kho bãi. (Hồ sơ chung)
- Máy CN1 (Phiếu năng lực máy): laser tấm 6 kW (1 máy, khổ 1,5 × 3 m); laser ống 3 kW (1 máy); chấn AMADA 3 máy (100 tấn dày 5 mm dài 2,5 m; 80 tấn dày 5 mm dài 2 m; 20 tấn dày 2 mm dài 1,2 m); đột CNC AMADA PEGA 244 (1 máy, dày tới 2 mm); hàn laser COSTAR CS-1500W; hàn TIG, MIG, điểm (máy Weldcom 200–300 A, số máy chưa có); mài, đánh bóng 10 máy nhỏ.
- Máy CN2 (Phiếu năng lực máy; bản phác 18/11/2026): laser tấm 12 kW (1 máy, khổ khoảng 2,5 × 12 m); cầu trục hút chân không (số lượng chưa có); hàn, mài. Có thể nhận một máy chấn nhỏ từ CN1 (chưa chắc chắn).
- Tình trạng máy: tất cả đang dùng. (Giám đốc xác nhận 23/11/2026)
- Lịch làm việc: một ca 07h30–16h30, Thứ Hai đến Thứ Bảy, 48 giờ mỗi tuần; tăng ca tối đa 40 giờ mỗi tháng. (Quyết định 02/11/2026)
- Lương tối thiểu vùng I: 5.310.000 đồng (2026), 5.700.000 đồng từ 01/01/2027. (Hồ sơ nền)
- Kinh doanh: lương cứng thấp, trả chủ yếu theo doanh thu; thêm người không làm quỹ lương cố định tăng nhiều. (Giám đốc xác nhận 23/11/2026)
- Giám đốc: giữ hướng đi, khách lớn, duyệt chi, nhân sự; kiêm nhiệm phần chưa giao. (Giám đốc xác nhận 22/11/2026)
- Chưa có: chi phí cố định khác (thuê xưởng, điện, khấu hao máy, bảo trì, xe, bảo hiểm, phí thuê kế toán ngoài), cơ cấu doanh thu theo loại việc, số máy hàn và số cầu trục.
- Không dùng tên người thật; số do tôi cho ghi "Giám đốc xác nhận ngày…".

BƯỚC A. TÌM SỐ THỊ TRƯỜNG
1. Lương thị trường 2026, vùng TP.HCM, Đồng Nai, Bình Dương, theo vị trí: thợ hàn TIG/MIG, thợ vận hành laser, thợ chấn, thợ đột, thợ mài đánh bóng, thợ lắp ráp inox, lao động phổ thông, kỹ thuật thiết kế, QC, kế toán, nhân viên kinh doanh, quản đốc hoặc quản lý sản xuất. Lấy khoảng (thấp, trung bình, cao) kèm nguồn, không lấy một con số.
2. Lợi nhuận gộp bình quân của ngành gia công kim loại tấm, cơ khí chế tạo theo đơn hàng ở Việt Nam (từ báo cáo tài chính công ty cùng ngành, báo cáo ngành). Nếu không có số chính thức, nói rõ khoảng bạn dùng và vì sao.
3. Chi phí công ty phải trả thêm trên lương đóng BHXH (BHXH, BHYT, BHTN, kinh phí công đoàn): tra tỷ lệ hiện hành, nêu nguồn.

BƯỚC B. DỰNG CƠ CẤU TỪ DƯỚI LÊN
1. Giờ máy: mỗi máy chủ lực (laser 6 kW, laser 12 kW, laser ống, chấn 100 và 80 tấn) có bao nhiêu giờ khả dụng mỗi năm ở một ca; tỷ lệ chạy hợp lý; ai vận hành; cần người dự phòng và người phụ máy (nạp tấm, tách chi tiết) không.
2. Khâu không có máy chủ lực (hàn, lắp ráp, mài, hoàn thiện): suy khối lượng từ cơ cấu sản phẩm; nếu thiếu thì nêu giả định.
3. Việc gián tiếp: báo giá, bản vẽ kỹ thuật, kế hoạch, mua hàng, kho, QC, giao hàng, kế toán (hóa đơn, bút toán, lương, BHXH, công nợ, kho, giá thành), hành chính nhân sự. Câu hỏi riêng: một kế toán nội bộ có đủ cho 25 người và doanh thu này không? Trả lời bằng khối lượng việc cụ thể (số hóa đơn, bút toán, công việc theo tháng), không bằng ý kiến.
4. Kết quả: bảng vị trí, số người, nơi làm việc, báo cáo cho ai, tổng số người. Số người từng vị trí phải có lý do tính được.
5. Kinh doanh: đề xuất mô hình lương cứng cộng hoa hồng theo doanh thu và số nhân viên kinh doanh hợp lý.

BƯỚC C. QUỸ LƯƠNG VÀ ĐIỂM HÒA VỐN
1. Quỹ lương = lương thị trường theo từng vị trí cộng 15% (đây là chỉ đạo của tôi), cộng chi phí phía công ty (bước A.3), nhân số người ở bước B. Ba kịch bản: thấp, trung bình, cao.
2. Doanh thu hòa vốn = (quỹ lương cộng chi phí cố định khác) chia lợi nhuận gộp. Chi phí cố định khác chưa có số: tính hai lần, một lần chỉ quỹ lương, một lần có ô giả định để tôi điền.
3. So với 15 tỷ hiện tại: cần tăng bao nhiêu. Với 25 người, doanh thu bình quân mỗi lao động trực tiếp và mỗi giờ máy laser phải bằng bao nhiêu. Đặt mục tiêu doanh thu và nêu điều kiện (công suất máy, tăng ca).
4. Dùng kết quả bước C để kiểm tỷ lệ lao động trực tiếp và gián tiếp, không dùng tỷ lệ định sẵn.

CÁCH TRẢ LỜI
Trả về theo thứ tự: (1) tóm tắt 10 dòng; (2) bảng số thị trường có nguồn và ngày; (3) bảng cơ cấu và cách tính từng vị trí; (4) bảng quỹ lương ba kịch bản; (5) bảng điểm hòa vốn và mục tiêu doanh thu; (6) danh sách giả định; (7) danh sách câu hỏi tôi cần trả lời, gom một lần; (8) điểm yếu của mô hình. Dùng bảng markdown để tôi sao chép được. Nếu muốn có bảng tính, xuất thêm một file Excel có công thức, ô giả định tô màu.
```

---

Sau khi có kết quả: dán lại cho HR-00 kèm các số bạn trả lời cho danh sách câu hỏi. HR-00 sẽ ghi thành file đề xuất, bảng tính và cập nhật sơ đồ 25 người.
