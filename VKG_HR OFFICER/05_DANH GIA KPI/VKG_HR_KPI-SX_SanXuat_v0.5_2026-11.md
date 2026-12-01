**BẢN NHÁP TRÌNH DUYỆT – CHƯA KÝ**

# KPI-SX Bộ KPI sản xuất (xưởng CN1, CN2 và thợ sản xuất)

Phiên bản v0.5 – 28/11/2026 (nháp; mục 4A: hai khoản thưởng KPI 1 và KPI 2 độc lập, chấm và trả từ 01/01/2027, sáu tháng đầu để đánh giá, điều chỉnh; trình Giám đốc, chưa chốt) · Mã `KPI-SX` (chờ ghi vào danh mục tài liệu) · Người viết: nhóm Nhân sự · Người duyệt: Giám đốc
**Cách dùng:** đọc cùng Khung KPI (`VKG_HR_KhungKPI_v0.5_2026-11.md`) – thang điểm, kỳ đo, nguyên tắc, hai khoản thưởng (mục 5A). Bảng tính: `VKG_HR_KPI-SX_SanXuat_v0.5_2026-11.xlsx`. Phiếu ghi tuần: NS-14.

**Nguồn chỉ số:** ST-05 Mục tiêu chất lượng 2027 **v0.3 nháp** (nhóm ISO, chưa duyệt). Chỉ số, công thức, nguồn, tần suất, người đo **chép nguyên từ ST-05**; chỗ ST-05 ghi [CẦN XÁC NHẬN] thì ở đây cũng vậy. Nhóm Nhân sự chỉ thêm: tách theo xưởng khi ST-05 ghi cấp công ty, KPI an toàn và đào tạo, tỷ trọng, cách tính điểm. **Không đặt mức chỉ tiêu.**

---

## 1. Áp cho ai

| Tầng | Ai | Số hiện có |
|---|---|---|
| Xưởng | Tổ sản xuất CN1, tổ sản xuất CN2 – **đội trưởng mỗi xưởng chịu** | 2 tổ, 2 đội trưởng |
| Cá nhân | Thợ sản xuất (laser, chấn, đột, hàn, mài, lắp ráp, phụ việc) | Công ty 15 người; số thợ mỗi xưởng [CẦN XÁC NHẬN – chờ danh mục chức danh chính thức] |

**Chức danh (Công ty chưa có chức danh chính thức):** "đội trưởng tổ sản xuất" = người được Giám đốc giao phụ trách tổ sản xuất CN1, CN2 – **đề xuất**, chưa bổ nhiệm; "Phó Giám đốc" – **đề xuất**, chờ QĐ-007.
KPI của đội trưởng = KPI xưởng (mục 2). Mô tả công việc (JD) của đội trưởng dẫn chiếu mục này.
**Mã từng KPI:** X-01 → X-07 (xưởng), X-P1, X-P2, X-P3 (phụ), T-01 → T-05 (thợ, bản v0.2), thêm ở mục 4A: K1-01 → K1-04 (KPI 1), T-06, T-07, T-08 (KPI 2, mới) và X-08, K-01, P-01 (lợi nhuận, mới). Không dùng "SX-01…" để khỏi trùng biểu mẫu SX-01 Lệnh sản xuất.

## 2. KPI xưởng (đội trưởng) – 7 KPI chính

| Mã | Tên | Nhóm | Công thức | Đơn vị | Nguồn dữ liệu | Tần suất | Người đo | Chỉ tiêu | Tỷ trọng (đề xuất) | Kiểu tính điểm | Từ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| X-01 | Giao đúng hẹn | Khách hàng | Số đơn giao đúng hoặc sớm hơn ngày hẹn ÷ tổng số đơn đã giao trong tháng × 100% | % | Ngày hẹn: DH-01 / hợp đồng / HS-01; ngày giao: GH-02 [CẦN XÁC NHẬN đơn lấy ngay]. Tuần thử 20–30/11: đội trưởng ghi ngày ở NS-14 Phần A. **Khi HS-01 chạy (01/12 hoặc 23/11):** NS-14 bỏ 3 cột ngày; Phó Giám đốc lọc số đơn giao, đơn đúng hẹn từ HS-01 sáng thứ Hai; không nối công thức sang HS-01 | Tháng | Theo ST-05 [CẦN XÁC NHẬN] – đề xuất người giữ sổ HS-01 | **Theo ST-05** | 25% | Càng cao càng tốt | ST-05 M1 (tách CN1, CN2 – ST-05 có) |
| X-02 | Không giao hàng chưa kiểm | Quy trình | Số đơn đã giao có ảnh QC cuối kèm mã hồ sơ ÷ tổng số đơn đã giao trong tháng × 100% | % | Ảnh QC `ISO_9001\05_HO_SO_VAN_HANH\QC_KIEM_TRA\<yyyy-mm>\<mã hồ sơ>`; danh sách đơn giao GH-02 / HS-01. Hằng tuần: NS-14 Phần A | Tháng | Theo ST-05 – đề xuất Đại diện ISO | **Theo ST-05** (ST-05 ghi 100% từ 04/2027, chưa duyệt) | 20% | Càng cao càng tốt | ST-05 M2 (cấp xưởng – ST-05 có) |
| X-03 | Ít làm lại | Tài chính | Số đơn có ít nhất 1 phiếu hàng lỗi do xưởng gây ra ÷ tổng số đơn hoàn thành trong tháng × 100% | % | Phiếu hàng lỗi `CL-xx` (chưa có); trước đó nhóm Zalo "HÀNG LỖI". Hằng tuần: NS-14 Phần A | Tháng | Theo ST-05 – đề xuất đội trưởng đếm, Đại diện ISO tổng hợp | **Theo ST-05** | 25% | Càng thấp càng tốt | ST-05 M3 (cấp xưởng, tổ theo công đoạn – ST-05 có) |
| X-04 | Sửa gốc, không lặp lại | Học hỏi | Số phiếu khắc phục đã đóng đúng hạn ÷ số phiếu khắc phục mở trong kỳ × 100%, **chỉ tính phiếu giao cho xưởng** | % | Phiếu khắc phục (chưa có mẫu); họp thứ Hai | **Quý** | Theo ST-05 – đề xuất Đại diện ISO | **Theo ST-05** | 10% | Càng cao càng tốt | ST-05 M5 (ST-05 ghi cấp công ty; **tách xưởng là đề xuất của nhóm Nhân sự**). Nếu Giám đốc bỏ M5: bỏ X-04, cộng 10% vào X-03 |
| X-05 | An toàn lao động | Quy trình | **Số vụ tai nạn lao động (TNLĐ)** trong tháng. **Sự cố không ai bị thương không trừ điểm** (xem KPI phụ X-P3). TNLĐ không báo, phát hiện sau: X-05 = 0 và xử lý theo nội quy | vụ | Sổ, phiếu báo cáo sự cố, TNLĐ (theo QĐ-004 – **cần xây dựng nguồn**, dự kiến 01/2027); NS-14 Phần B | Tháng | Đội trưởng ghi; người làm công tác ATVSLĐ xác nhận | Mục tiêu 0 vụ (MT7) | 10% | Mục tiêu bằng 0 (0 vụ → 100; có TNLĐ → 0) | **Nhóm Nhân sự thêm** (MT7; ISO 7.1.4) |
| X-06 | Kiểm tra cuối ca | Quy trình | Số ca có phiếu kiểm tra cuối ca NS-12 điền đủ ÷ số ca làm việc × 100% | % | NS-12; NS-14 Phần B | Tháng | Đội trưởng | [CẦN XÁC NHẬN] | 5% | Càng cao càng tốt | **Nhóm Nhân sự thêm** (thử 20–30/11 đích ≥ 80% số ca) |
| X-07 | Thợ đạt mức tay nghề yêu cầu | Học hỏi | Số thợ trong tổ đạt mức tay nghề yêu cầu của chức danh (HD-13) ÷ số thợ của tổ × 100% | % | Ma trận tay nghề NS-09 Phần A | 6 tháng (01, 07) | Đội trưởng + người chấm thứ hai | [CẦN XÁC NHẬN] | 5% | Càng cao càng tốt | **Nhóm Nhân sự thêm** (ISO 7.2) |
| | **Tổng** | | | | | | | | **100%** | | |

**KPI phụ (chỉ theo dõi, không cộng trừ điểm):**

| Mã | Tên | Công thức | Nguồn | Tần suất | Vì sao chỉ theo dõi |
|---|---|---|---|---|---|
| X-P1 | Phàn nàn của khách | Đếm số lần khách phản ánh hàng lỗi hoặc giao trễ trong tháng (mỗi lần một dòng sổ) | Sổ khiếu nại – **chưa có** (chủ sổ: QT bán hàng, nhóm ISO); NS-14 cột "khách phản ánh" | Tháng | ST-05 M4 ở cấp công ty; nhiều lỗi không do xưởng (giao, bán hàng). Tách được theo xưởng thì xét thành KPI chính |
| X-P2 | Đủ số liệu | Số ngày có ghi NS-14 ÷ số ngày làm việc | NS-14 | Tuần | Để biết số liệu tin được chưa; thử 20–30/11 đích ≥ 5/6 ngày |
| X-P3 | Sự cố không ai bị thương đã báo | Đếm số sự cố không ai bị thương được báo trong tháng (không trừ điểm; báo nhiều là tốt) | Phiếu báo cáo sự cố; NS-14 Phần B | Tháng | Khuyến khích báo, tránh giấu sự cố (Khung KPI mục 8); sau này có thể đổi thành "sự cố đã báo được xử lý đúng hạn" |

## 3. Ghi chú đếm (theo ST-05)

- "Đơn" tính theo mã hồ sơ đơn hàng (HS-01, từ 01/12/2026). **Trong thử 20–30/11 chưa có HS-01:** ghi số lệnh sản xuất hoặc tên đơn tạm.
- "Đúng hẹn": ngày giao thực tế ≤ ngày đã hẹn khách; khách tự dời ngày thì lấy ngày mới đã thống nhất [CẦN XÁC NHẬN – ST-05].
- Đơn có hàng của **cả hai xưởng**: tính cho xưởng giao cuối cùng [CẦN XÁC NHẬN – đề xuất của nhóm Nhân sự, ST-05 chưa nói].
- Lỗi "do xưởng gây ra" tách theo công đoạn (cắt, chấn, hàn, hoàn thiện) để biết đào tạo chỗ nào; **không ghi tên người** vào số liệu KPI (Khung KPI mục 8).

## 4. KPI cá nhân thợ (phương án A – đề xuất)

| Mã | Tên | Công thức | Nguồn | Tần suất | Chỉ tiêu | Tỷ trọng | Kiểu |
|---|---|---|---|---|---|---|---|
| T-01 | Kết quả của tổ | Trung bình điểm KPI xưởng (mục 2) của tổ mình trong 3 tháng của quý | Bảng tính KPI-SX | Quý | — (lấy điểm) | 40% | Lấy nguyên điểm, tối đa 120 |
| T-02 | Tay nghề | Số kỹ năng đạt mức yêu cầu (HD-13) ÷ số kỹ năng chức danh yêu cầu × 100% | NS-09 Phần A | 6 tháng | [CẦN XÁC NHẬN] | 20% | Càng cao càng tốt |
| T-03 | Tự kiểm và ghi phiếu | Số phiếu công đoạn mình làm có ghi tự kiểm ÷ số phiếu công đoạn mình làm × 100% | Phiếu công đoạn SX-01 (BM, chưa phát hành) – **cần xây dựng nguồn**: phiếu cần ô "người làm tự kiểm" [CẦN XÁC NHẬN với nhóm ISO] | Tháng | [CẦN XÁC NHẬN] | 15% | Càng cao càng tốt |
| T-04 | An toàn, 5S tại máy | Số ca máy của mình đạt kiểm tra cuối ca ÷ số ca làm × 100% | NS-12 (ghi theo máy) | Tháng | [CẦN XÁC NHẬN] | 15% | Càng cao càng tốt |
| T-05 | Báo lỗi, góp ý sửa | Số lần báo lỗi hoặc góp cách sửa được ghi nhận (nhóm "HÀNG LỖI", họp thứ Hai) | Nhóm Zalo "HÀNG LỖI"; biên bản họp thứ Hai | Quý | [CẦN XÁC NHẬN] | 10% | Càng cao càng tốt |
| | **Tổng** | | | | | **100%** | |

**Vì sao chọn phương án A:** thợ ít, việc liên hoàn (laser → chấn → hàn → mài), số liệu ST-05 đếm theo đơn, không theo người. Phương án B (KPI cá nhân theo số lỗi mình gây ra) **không đề xuất**: phải ghi tên người vào phiếu lỗi, trái cam kết ST-02 "báo lỗi không bị trách" mà Giám đốc đã chốt; thợ sẽ giấu lỗi.
**T-05 dễ bị "báo cho có":** đội trưởng chỉ ghi lần báo có ảnh hoặc có nội dung thật. Sau sáu tháng đầu (30/06/2027) xem lại.
**Chưa có nguồn (T-03):** không chấm, tỷ trọng tự chia lại cho T-01, T-02, T-04, T-05 (Khung KPI mục 5).

## 4A. Hai khoản thưởng KPI cộng thêm, độc lập (phương án, Giám đốc chưa duyệt từng chi tiết)

Theo Khung KPI mục 5A (thiết kế Giám đốc giao 28/11/2026): **KPI 1** (chuyên cần, tác phong, kỷ luật nội quy; theo tháng; mọi người thuộc quy chế) và **KPI 2** (hiệu suất, lợi nhuận, chính xác, đầu mục công việc theo quy trình; theo quý, theo tháng khi có số liệu SX-01; người có bộ KPI). Hai khoản **độc lập**, KPI 1 có mức cơ sở chung × hệ số lương, KPI 2 có mức cơ sở theo nhóm lương; KPI 1 có hệ số theo thang điểm (Phụ lục 2 Quy chế thưởng), KPI 2 có xếp loại riêng. Bảng T-01 → T-05 ở mục 4 là bản v0.2, giữ để chạy thử; khi Giám đốc duyệt hai khoản thì xếp lại như dưới đây. **Không có tỷ trọng, thang điểm, ngưỡng, mức tiền ở mục này**: các ô đó chờ Giám đốc.

**KPI 1 – việc đếm được, theo tháng, đội trưởng ghi, không chấm cảm nhận. Mỗi tiêu chí có điểm đủ, ngưỡng giảm, điểm khi vượt ngưỡng. Đầu ra: tỷ lệ % đạt KPI 1 của tháng = tổng điểm đạt ÷ điểm tối đa (0% đến 100%); không xếp loại KPI 1.**

| Mã | Việc đếm | Cách đếm | Nguồn dữ liệu | Ai ghi | Điểm đủ, ngưỡng, điểm khi vượt ngưỡng | Trạng thái nguồn |
|---|---|---|---|---|---|---|
| K1-01 | Đi trễ | Số lần đi trễ trong tháng | Sổ ghi đi trễ | Đội trưởng | [GĐ QUYẾT] | **Chưa có – cần xây dựng nguồn** |
| K1-02 | Nghỉ không phép, không báo | Số buổi trong tháng | Bảng chấm công | [CẦN XÁC NHẬN] | [GĐ QUYẾT] | [CẦN XÁC NHẬN có bảng chấm công chưa] |
| K1-03 | Vi phạm nội quy đã lập biên bản | Số biên bản đã có kết luận xử lý hoặc đã cho người lao động giải trình trong tháng (Quy chế thưởng Điều 9 khoản 5 – [Hiểu biết], đối chiếu nguyên văn) | Hồ sơ kỷ luật | Giám đốc | [GĐ QUYẾT] | Có (hồ sơ có tên, không đưa vào AI) |
| K1-04 | Không mang bảo hộ | Số lần bị ghi nhận trong tháng | Ghi nhận của đội trưởng | Đội trưởng | [GĐ QUYẾT] | **Chưa có – cần xây dựng nguồn** |

Quy tắc KPI 1: **không đặt điều kiện ngày công tối thiểu, không nhân tỷ lệ ngày công** (Quy chế thưởng bản v0.9, Điều 5 khoản 4); thưởng tính theo số ngày có hợp đồng trong kỳ; đi trễ, nghỉ chỉ xét ở KPI 1; ngày nghỉ có hưởng lương theo luật và nghỉ chế độ bảo hiểm xã hội (phép, ốm, thai sản) không tính vào việc đếm và không làm mất KPI 2 (Điều 9 khoản 2); đi trễ, nghỉ đã trừ ở lương nên không tính hai lần; mỗi sự việc chỉ tính một lần; không phạt tiền, không cắt lương thay kỷ luật (BLLĐ Đ.127 khoản 2); sự việc người lao động **tự báo ngay** không tính; hồ sơ kỷ luật là đầu vào, không làm ngược lại.

**KPI 2 – điểm theo quý, xếp loại A, B, C (D = 0). Đầu ra: hệ số xếp loại KPI 2. Tiêu chí chưa có nguồn thì chấm tạm trong sáu tháng đầu (Khung KPI mục 5A, bảng "Cách chấm tạm"), không bỏ trống tiền.**

| Nhóm | Mã | Tiêu chí | Công thức, cách đo | Nguồn dữ liệu | Ai ghi | Đối tượng | Tỷ trọng | Trạng thái nguồn |
|---|---|---|---|---|---|---|---|---|
| Hiệu suất | T-06 (mới) | Sản lượng so với định mức công đoạn | Sản lượng ghi được ÷ định mức công đoạn × 100% (càng cao càng tốt); chưa có định mức thì tạm dùng T-01 | Định mức công đoạn | Đội trưởng | Thợ | [GĐ QUYẾT] | Định mức **chưa có** |
| Lợi nhuận | X-08 (mới) | Lợi nhuận hoặc giá trị gia tăng của xưởng trong quý | Kết quả ÷ chỉ tiêu × 100% (càng cao càng tốt); cách tính: [GĐ QUYẾT], kế toán | Báo cáo kế toán theo xưởng | Kế toán | Đội trưởng tổ sản xuất | [GĐ QUYẾT] | **Chưa có** báo cáo theo xưởng |
| Lợi nhuận | K-01 (mới) | Lợi nhuận gộp của các đơn đã bán, tính trên tiền đã thu trong quý | Như trên | Sổ bán hàng, tiền đã thu | Kế toán | Người phụ trách kinh doanh (đề xuất, chưa có chức danh chính thức) | [GĐ QUYẾT] | **Chưa có** báo cáo lợi nhuận theo đơn |
| Lợi nhuận | P-01 (mới) | Lợi nhuận phần mình phụ trách trong quý | Như trên | Báo cáo kế toán | Kế toán | Phó Giám đốc | [GĐ QUYẾT] | **Chưa có** |
| Chính xác | T-07 (mới) | Lỗi do công đoạn sau hoặc khách phát hiện, **tính theo công đoạn, không theo tên người** | Số lỗi do công đoạn sau hoặc khách phát hiện ÷ số chi tiết, đơn qua công đoạn (càng thấp càng tốt); lỗi tự báo **không trừ** | Phiếu hàng lỗi, nhóm "HÀNG LỖI" | Đội trưởng | Thợ | [GĐ QUYẾT] | Phiếu hàng lỗi **chưa có mẫu** |
| Đầu mục công việc theo quy trình | T-03 | Tự kiểm và ghi phiếu | Như mục 4 | Phiếu công đoạn SX-01 | [CẦN XÁC NHẬN] | Thợ | [GĐ QUYẾT] | SX-01 **chưa phát hành** |
| Đầu mục công việc theo quy trình | T-04 | Kiểm cuối ca | Như mục 4 | NS-12 | [CẦN XÁC NHẬN] | Thợ | [GĐ QUYẾT] | Có (cần ghi người đứng máy theo ca) |
| Đầu mục công việc theo quy trình | T-08 (mới) | Đóng phiếu khắc phục đúng hạn | Số phiếu khắc phục đóng đúng hạn ÷ số phiếu giao cho mình × 100% | Phiếu khắc phục | Đội trưởng | Thợ | [GĐ QUYẾT] | Phiếu khắc phục **chưa có mẫu** |
| Đầu mục công việc theo quy trình | T-05 | Báo lỗi, góp cách sửa | Như mục 4 | Nhóm "HÀNG LỖI"; biên bản họp thứ Hai | Đội trưởng | Thợ | [GĐ QUYẾT] | Có |

**Cách chấm KPI 1 (Giám đốc chọn):** (a) **thang ngưỡng theo Phụ lục 2 Quy chế thưởng** (điểm đủ; từ ngưỡng giảm thì lấy điểm khi vượt ngưỡng) – sheet `HaiKhoan` đang làm cách này; (b) **trừ đều mỗi lần** (điểm đủ trừ số lần × điểm trừ mỗi lần, không âm) – sheet chưa làm, làm khi Giám đốc chọn. Tỷ lệ % đạt KPI 1 = tổng điểm đạt ÷ điểm tối đa trong cả hai cách.

**X-08 (lợi nhuận hoặc giá trị gia tăng của xưởng) ghép vào bộ KPI xưởng:** là KPI xưởng thứ 8 của đội trưởng, thêm vào bảng mục 2 (X-01 → X-07) khi có báo cáo kế toán theo xưởng; chưa có nguồn nên bảng tính `ChamXuong` chưa có dòng X-08, tỷ trọng [GĐ QUYẾT] và chia lại cho các KPI còn lại.

**Phân biệt từng người, nguồn số liệu, thứ tự dựng nguồn:** xem Khung KPI mục 5A (lưu ý khi trình Giám đốc; bảng thứ tự dựng nguồn). Giai đoạn đầu chỉ 3 trong 13 tiêu chí có nguồn (K1-03, T-04, T-05).

**Ngoài hai khoản:** T-02 Tay nghề dùng cho xét nâng bậc (Quy chế tiền lương Điều 17), không tính thưởng. T-01 Kết quả của tổ chỉ tạm thay hiệu suất (T-06) cho tới khi có định mức.

**Ghi nhận quyết định:** "chính xác" tính theo công đoạn, tay nghề T-02 ngoài hai khoản: **HR-00 đã đồng ý 28/11/2026**, Giám đốc chưa duyệt. Tiêu chí chưa có nguồn: thứ tự: (1) dùng **nguồn chính**; (2) chưa có nguồn chính thì **chấm tạm** theo bảng "Cách chấm tạm" trong sáu tháng đầu, không bỏ trống tiền; (3) chưa có cả cách chấm tạm thì **chưa chấm** và tỷ trọng chia lại cho tiêu chí chấm được (Khung KPI mục 5).
## 5. Thử 20–30/11/2026

| Thử gì | Ai, ở đâu | Đo | Đạt khi |
|---|---|---|---|
| Ghi NS-14 bằng bản in mẫu thử (chân trang NS-14.NHAP) | Đội trưởng CN1, 1 tuần (6 ngày làm việc [CẦN XÁC NHẬN ngày làm việc theo nội quy lao động]) | Số ngày có số liệu ÷ số ngày làm việc; thời gian ghi mỗi ngày; cột nào không ghi được | ≥ 5/6 ngày; **có số để Giám đốc thấy mức hiện tại** của X-01, X-02 (nếu đã thí điểm QC), X-03 |

Không chấm điểm trong đợt thử. Kết quả báo cáo Giám đốc để sửa NS-14 và bảng tính.

## Phần làm việc nội bộ (không in vào bản ký)

**Phục vụ ISO điều:** 6.2 (mục tiêu chất lượng chia xuống xưởng), 9.1.1, 9.1.3 (đo, phân tích), 7.2 (đánh giá năng lực, kết quả làm việc), 7.1.4 (môi trường làm việc an toàn).
**Căn cứ pháp luật (tra ngày 14/11/2026):** không bắt buộc. Chưa gắn lương, thưởng; khi gắn phải ghi trong quy chế lương, thưởng (BLLĐ Đ.93, 104) và rà soát pháp lý (Khung KPI mục 7).
**Trạng thái:** v0.5 · 28/11/2026 · mục 4A chưa được rà soát độc lập, các mục còn lại đã rà R4 ở v0.2; R4 đã rà cả `.md` và bảng tính `.xlsx` (vòng 2, 15/11/2026); chưa duyệt · Người viết: phiên HR-04 (gói G10).

### Việc cần xác nhận

| # | Nội dung | Ai |
|---|---|---|
| X1 | Tỷ trọng 7 KPI xưởng (25/20/25/10/10/5/5) và 5 KPI thợ (40/20/15/15/10) | Giám đốc |
| X2 | Phương án A cho KPI thợ | Giám đốc |
| X3 | Người đo X-01 → X-04 (ST-05 đang [CẦN XÁC NHẬN]) | Giám đốc qua nhóm ISO |
| X4 | Đơn của cả hai xưởng tính cho xưởng nào | Giám đốc, nhóm ISO |
| X5 | Phiếu công đoạn SX-01 có ô "người làm tự kiểm" không (nguồn T-03) | Nhóm ISO (ISO-03), nhóm BM |
| X6 | NS-14 và HS-01 ghi trùng ngày – đã chốt 14/11: thử giữ 3 cột ngày; khi HS-01 chạy bỏ cột, Phó Giám đốc lọc từ HS-01. Đã ghi vào cột "Nguồn dữ liệu" của X-01 (mục 2) | Xong |
| X7 | Giữ hay bỏ M5 (I7 c) – ảnh hưởng X-04 | Giám đốc |
| X8 | T-04: NS-12 ghi người đứng máy theo ca (để chấm "ca máy của mình") | HR-06 (G2) |
| X9 | Hai khoản thưởng KPI 1, KPI 2 (mục 4A): thang điểm, ngưỡng, tỷ trọng, hệ số, mức cơ sở, cách tính lợi nhuận, nguồn còn thiếu – xem X7–X17 của Khung KPI v0.5 | Giám đốc |

### Lịch sử phiên bản

| Phiên bản | Ngày | Nội dung | Người duyệt |
|---|---|---|---|
| v0.5 | 28/11/2026 | Theo Giám đốc 28/11 (quy chế thưởng, quy chế tiền lương bản v0.9): chấm và trả KPI 1, KPI 2 từ 01/01/2027, sáu tháng đầu để đánh giá, điều chỉnh; KPI 1 = tỷ lệ % đạt (mức cơ sở chung × hệ số lương × tỷ lệ % đạt); thêm cột "Đề xuất khởi điểm" ở sheet HaiKhoan; cách chấm tạm và đề xuất khởi điểm ở Khung KPI mục 5A. Bản v0.4 lưu `99_LUU TRU\HR-04_KPI_v0.4_truoc-tra-tu-01-2027_2026-11`. Cập nhật tại chỗ 28/11/2026 (sau rà soát R4 mục 17: thứ tự nguồn chính, chấm tạm, chưa chấm; mức cơ sở chung KPI 1; tỷ lệ % đạt 0% đến 100%): chỉ tiêu tạm quý 1/2027 theo Khung KPI mục 7 khoản 6 | Chưa duyệt |
| v0.4 | 28/11/2026 | Làm lại mục 4A theo thiết kế hai khoản thưởng KPI độc lập (KPI 1: K1-01 → K1-04; KPI 2: T-03 → T-08 và lợi nhuận X-08, K-01, P-01); ngoài hai khoản T-02, T-01; không nhân ngày công; bỏ hai khối, hai nhánh. Bảng tính `.xlsx` v0.4: sheet HaiKhoan thay HaiKhoi. Bản v0.3 lưu `99_LUU TRU\HR-04_KPI_v0.3_truoc-hai-khoan_2026-11`. Sau rà soát độc lập vòng 4 (mục 14): KPI 1 theo Phụ lục 2 Quy chế thưởng (điểm đủ, ngưỡng, điểm khi vượt ngưỡng; hệ số = điểm đạt ÷ điểm tối đa; bỏ xếp loại KPI 1); không đặt điều kiện ngày công tối thiểu (đã chốt theo Quy chế thưởng v0.8 Điều 5 khoản 4); thêm lưu ý khi trình Giám đốc, bảng thứ tự dựng nguồn, X-08 ghép vào bộ KPI xưởng; xóa cụm "ngày công tối thiểu" còn sót ở X9 (rà R4 mục 16.2); Đ.127 khoản 2; người phụ trách kinh doanh ghi "đề xuất" | Chưa duyệt |
| v0.3 | 28/11/2026 | Thêm mục 4A: tách tiêu chí thợ thành khối 1 (K1-01 → K1-04, điều kiện hưởng) và khối 2 (T-03 → T-08, điểm), ngoài hai khối T-02; ô ngưỡng, tỷ trọng, mức tiền để [GĐ QUYẾT]; chỗ chưa có nguồn ghi rõ. Theo Khung KPI v0.3 mục 5A. Bảng tính `.xlsx` v0.3 thêm sheet HaiKhoi. Bản v0.2 giữ nguyên | Chưa duyệt |
| v0.2 | 14/11/2026 | Sửa theo rà soát R4 (bản v0.1 lưu `99_LUU TRU\HR-04_G7G10_v0.1_truoc-R4_2026-11`): X-05 chỉ tính TNLĐ, sự cố không ai bị thương không trừ điểm, thêm KPI phụ X-P3; chức danh `đề xuất`; X-07 đổi tên; một nguồn in NS-14; bảng tính .xlsx v0.2 | Chưa duyệt |
| v0.1 | 14/11/2026 | Lập mới (gói G10, phiên HR-04) từ ST-05 v0.2. Cùng ngày: dẫn chiếu ST-05 v0.3 (các trường KPI dùng không đổi); X-01: thử ghi ngày ở NS-14, khi HS-01 chạy Phó Giám đốc lọc từ HS-01 (nhóm BM, HTQT-00 14/11) | Chưa duyệt |

### Đã sửa theo rà soát R4 (14/11/2026)

| Mã | Đã sửa / chưa | Ghi chú |
|---|---|---|
| R4-21 (Thấp) | Đã sửa | Dòng phiên bản ghi v0.2; trạng thái ghi đã rà soát R4; X6 ghi Xong (đã có ở cột Nguồn dữ liệu X-01) |
| R4-30 → R4-34 (vòng 3, v0.3) | Đã sửa ở v0.4 | Mục 4A làm lại theo hai khoản độc lập; biên bản chỉ tính khi đã có kết luận hoặc giải trình; ngày công tính thưởng; sheet HaiKhoan: ô trống không tính là 0, kiểm thứ tự ngưỡng; dòng Trạng thái, thứ tự Lịch sử và Việc cần xác nhận; mã D-0x đổi K1-0x |
| R4-25 (Thấp) | Đã sửa | 15/11/2026: bỏ mã nội bộ (HT-, I7, G2, G3, G4, G7, ISO-03, đường dẫn thư mục) khỏi thân, thay bằng chữ thường |
| R4-22 (TB) | Đã sửa | Bỏ mã rà soát (R4-03, R4-04) khỏi thân; khối Phục vụ ISO, Căn cứ, Trạng thái chuyển xuống phần nội bộ; đầu file ghi "BẢN NHÁP TRÌNH DUYỆT – CHƯA KÝ" |
| R4-03 (TB) | Đã sửa | Dòng Chức danh ở mục 1 |
| R4-04 (TB) | Đã sửa | X-05 mục 2; X-P3 mục 2; bảng tính ChamXuong, ChamTho đọc lại điểm; Khung KPI mục 5 |
| R4-06 (TB) | Đã sửa | Mục 5 ghi nguồn in duy nhất; bản .xltm, PDF gắn lại macro 14/11 |
| R4-07 (Thấp) | Đã sửa | X-07 đổi tên Thợ đạt mức tay nghề yêu cầu |
| Góp ý T-04 | Đã chuyển | X8 nhờ HR-06: NS-12 ghi người đứng máy theo ca |
| KPI-SX.xlsx (R4 vòng 2, 15/11/2026) | Đã rà | R4-18, R4-20 đạt; góp ý T-01 đã sửa ở mục 4 (trung bình 3 tháng trong quý); dòng trạng thái đã cập nhật; R4-25 đã bỏ mã nội bộ khỏi thân |
