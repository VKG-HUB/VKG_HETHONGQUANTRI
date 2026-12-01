# Giao việc: dựng mô hình cơ cấu 25 người độc lập, kèm quỹ lương và điểm hòa vốn (23/11/2026)

Người giao: HR-00 theo yêu cầu của Giám đốc Đỗ Việt Khoa. Dành cho một phiên mới (model mạnh hơn) làm từ đầu.

## 1. Vì sao làm lại

Bản v0.1 (`HR-00_DeXuatCoCau25_DocLap_v0.1.md`) **chưa phải mô hình độc lập**, dù đầu file ghi vậy. Bằng chứng:
1. Số lao động sản xuất trực tiếp là 17, trùng số của sơ đồ ST-04 v0.5 (15 thợ và 2 phụ trách tổ). Số này được đặt trước, mục ghép máy với người viết sau để khớp.
2. Một kế toán nội bộ lấy từ việc giảm 3 xuống để vừa 25 người, không tính từ khối lượng việc kế toán.
3. Kỹ thuật 2, QC 1, thu mua 1, ba tổ là chọn theo kinh nghiệm chung, chưa tính từ giờ máy, đơn hàng, doanh thu.
4. Tỷ lệ 68% trực tiếp, 12% quản lý là chỉ tiêu tự đặt, chưa kiểm bằng tiền.

**Nhiệm vụ của phiên mới: không đọc v0.1, ST-04, JD, kế hoạch tuyển dụng trước khi dựng xong bản của mình.** Dựng xong mới đối chiếu để báo chỗ trùng, chỗ khác và lý do.

## 2. Dữ liệu đầu vào (đã xác nhận, ghi ngày)

| Mục | Dữ liệu | Nguồn |
|---|---|---|
| Doanh thu hiện tại | 15 tỷ đồng mỗi năm | Giám đốc 23/11/2026 |
| Nhân sự hiện có | 15 người (chỉ để tính năng suất hiện tại; cơ cấu mới không phụ thuộc số này) | Hồ sơ chung |
| Quy mô mục tiêu | 25 người, không kể kế toán trưởng thuê dịch vụ ngoài | Giám đốc 23/11/2026 |
| Hai xưởng | CN1 Đông Hòa 1.000 m² (gồm văn phòng chính); CN2 Phước Tân 1.000 m² xưởng và 500 m² kho bãi. Cùng vùng I | Hồ sơ chung |
| Máy CN1 | Laser tấm 6 kW (1 máy, khổ 1,5 × 3 m); laser ống 3 kW (1); chấn AMADA 100 tấn (dày 5 mm, dài 2,5 m), 80 tấn (5 mm, 2 m), 20 tấn (2 mm, 1,2 m); đột CNC AMADA PEGA 244 (1 máy, dày tới 2 mm); hàn laser COSTAR CS-1500W; hàn TIG, MIG, điểm (máy Weldcom 200–300 A, số máy chưa có); mài, đánh bóng (10 máy nhỏ) | Phiếu năng lực máy |
| Máy CN2 | Laser tấm 12 kW (1 máy, khổ khoảng 2,5 × 12 m); cầu trục hút chân không (chưa rõ số lượng); hàn, mài; có thể nhận một máy chấn nhỏ từ CN1 | Phiếu năng lực máy; bản phác 18/11 |
| Tình trạng máy | Tất cả đang dùng | Giám đốc 23/11/2026 |
| Lịch làm việc | Một ca 07h30–16h30, Thứ Hai đến Thứ Bảy, 48 giờ mỗi tuần, tăng ca tối đa 40 giờ mỗi tháng | Quyết định 02/11 |
| Kế toán trưởng | Thuê dịch vụ kế toán ngoài ngay; người của công ty học bồi dưỡng sau | Giám đốc đã chọn |
| Kinh doanh | Lương cứng thấp, trả chủ yếu theo doanh thu; thêm người không làm quỹ lương cố định tăng nhiều | Giám đốc 23/11/2026 |
| Giám đốc | Giữ hướng đi, khách lớn, duyệt chi, nhân sự; kiêm nhiệm phần chưa giao | Giám đốc 22/11/2026 |
| Lương tối thiểu vùng I | 5.310.000 đồng (2026); 5.700.000 đồng từ 01/01/2027 | Hồ sơ nền |
| Dịch vụ | Gia công kim loại tấm theo bản vẽ (trụ cột), thiết bị inox chế tạo theo yêu cầu, bếp công nghiệp, thương mại phân phối | Hồ sơ chung |

## 3. Việc phải làm, theo thứ tự

**Bước A. Tìm số thị trường (có nguồn, ngày tra, nêu độ tin cậy).**
1. Lương thị trường 2026 theo vị trí, vùng TP.HCM, Đồng Nai, Bình Dương: thợ hàn TIG, MIG; thợ vận hành laser; thợ chấn; thợ đột; thợ mài, đánh bóng; lao động phổ thông; kỹ thuật thiết kế; QC; kế toán; nhân viên kinh doanh; quản đốc, quản lý sản xuất. Lấy khoảng (thấp, trung bình, cao), không lấy một con số.
2. Lợi nhuận gộp bình quân của ngành gia công kim loại tấm, cơ khí chế tạo theo đơn hàng ở Việt Nam: lấy từ báo cáo tài chính công ty cùng ngành, báo cáo ngành. Ghi rõ không có số chính thức thì dùng khoảng nào và vì sao.
3. Tỷ lệ chi phí lao động công ty phải trả thêm trên lương đóng BHXH (BHXH, BHYT, BHTN, kinh phí công đoàn): tra tỷ lệ hiện hành, không dùng trí nhớ.

**Bước B. Dựng cơ cấu từ dưới lên, không từ con số 25.**
1. Giờ máy: mỗi máy chủ lực có bao nhiêu giờ khả dụng mỗi năm ở một ca, tỷ lệ chạy hợp lý, ai vận hành, cần người dự phòng không.
2. Khối lượng khâu không có máy chủ lực (hàn, lắp ráp, mài, hoàn thiện): suy từ cơ cấu sản phẩm; nếu chưa có thì nêu giả định và hỏi Giám đốc.
3. Khối lượng việc gián tiếp: báo giá, kỹ thuật bản vẽ, kế hoạch, mua hàng, kho, QC, giao hàng, kế toán (số hóa đơn, bút toán, lương, BHXH, công nợ, kho, giá thành), hành chính nhân sự. **Giám đốc đặt câu hỏi: một kế toán nội bộ có đủ cho 25 người không?** Trả lời bằng khối lượng việc cụ thể, không bằng ý kiến.
4. Ra một cơ cấu số người từng vị trí, tổng bao nhiêu; nếu không ra 25 thì nói thẳng bao nhiêu và vì sao. Cơ cấu 25 chỉ là mức Giám đốc đặt, phiên phải nói nếu thấy sai.
5. Phần kinh doanh: mô hình lương cứng cộng hoa hồng theo doanh thu; tính số nhân viên kinh doanh hợp lý.

**Bước C. Quỹ lương và điểm hòa vốn.**
1. Quỹ lương = (lương thị trường theo khoảng) cộng 15% theo chỉ đạo của Giám đốc, cộng chi phí phía công ty (bước A.3), theo số người từng vị trí ở bước B. Cho ba kịch bản (thấp, trung bình, cao).
2. Doanh thu hòa vốn = (quỹ lương + chi phí cố định khác) chia lợi nhuận gộp. Chi phí cố định khác (thuê xưởng, điện, khấu hao máy, bảo trì, xe, bảo hiểm, thuê kế toán ngoài…) **chưa có số**: nếu Giám đốc chưa cung cấp, tính hai lần, một lần chỉ quỹ lương, một lần có ô giả định để Giám đốc điền.
3. So với doanh thu hiện tại 15 tỷ: cần tăng bao nhiêu, và với 25 người thì doanh thu bình quân mỗi lao động trực tiếp, mỗi giờ máy laser phải bằng bao nhiêu. Đặt **mục tiêu doanh thu** và nêu rõ điều kiện (công suất máy, tăng ca).
4. Kiểm lại tỷ lệ lao động trực tiếp và gián tiếp bằng kết quả bước C, không dùng tỷ lệ định sẵn.

## 4. Đầu ra

Một file đề xuất (md) và một file bảng tính (xlsx, công thức sống, ô giả định tô màu) trong thư mục này; sơ đồ cập nhật theo kết quả (dùng lại bản dựng `dung_so_do.py`). Có bảng "Giám đốc cần cung cấp" liệt kê đúng số liệu còn thiếu. Không sửa ST-04, JD, kế hoạch tuyển dụng, quy chế lương.

## 5. Quy tắc

Tiếng Việt có dấu; không tên người thật; mọi con số thị trường ghi nguồn và ngày; số không tìm được thì nói không tìm được, không bịa; số do Giám đốc cho ghi "Giám đốc xác nhận ngày…". Báo cáo cho HR-00 (`local_4504629e-860a-4cb4-adba-0b3d293efc59`) tối đa 10 dòng.
