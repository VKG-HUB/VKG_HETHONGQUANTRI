**BẢN NHÁP TRÌNH DUYỆT – CHƯA KÝ**

# KPI-SX Bộ KPI sản xuất (xưởng CN1, CN2 và thợ sản xuất)

Phiên bản v0.3 – 28/11/2026 (nháp; thêm mục 4A tách tiêu chí thưởng của thợ thành hai khối, trình Giám đốc, chưa chốt) · Mã `KPI-SX` (chờ ghi vào danh mục tài liệu) · Người viết: nhóm Nhân sự · Người duyệt: Giám đốc
**Cách dùng:** đọc cùng Khung KPI (`VKG_HR_KhungKPI_v0.3_2026-11.md`) – thang điểm, kỳ đo, nguyên tắc, hai khối thưởng (mục 5A). Bảng tính: `VKG_HR_KPI-SX_SanXuat_v0.3_2026-11.xlsx`. Phiếu ghi tuần: NS-14.

**Nguồn chỉ số:** ST-05 Mục tiêu chất lượng 2027 **v0.3 nháp** (nhóm ISO, chưa duyệt). Chỉ số, công thức, nguồn, tần suất, người đo **chép nguyên từ ST-05**; chỗ ST-05 ghi [CẦN XÁC NHẬN] thì ở đây cũng vậy. Nhóm Nhân sự chỉ thêm: tách theo xưởng khi ST-05 ghi cấp công ty, KPI an toàn và đào tạo, tỷ trọng, cách tính điểm. **Không đặt mức chỉ tiêu.**

---

## 1. Áp cho ai

| Tầng | Ai | Số hiện có |
|---|---|---|
| Xưởng | Tổ sản xuất CN1, tổ sản xuất CN2 – **đội trưởng mỗi xưởng chịu** | 2 tổ, 2 đội trưởng |
| Cá nhân | Thợ sản xuất (laser, chấn, đột, hàn, mài, lắp ráp, phụ việc) | Công ty 15 người; số thợ mỗi xưởng [CẦN XÁC NHẬN – chờ danh mục chức danh chính thức] |

**Chức danh (Công ty chưa có chức danh chính thức):** "đội trưởng tổ sản xuất" = người được Giám đốc giao phụ trách tổ sản xuất CN1, CN2 – **đề xuất**, chưa bổ nhiệm; "Phó Giám đốc" – **đề xuất**, chờ QĐ-007.
KPI của đội trưởng = KPI xưởng (mục 2). Mô tả công việc (JD) của đội trưởng dẫn chiếu mục này.
**Mã từng KPI:** X-01 → X-07 (xưởng), X-P1, X-P2, X-P3 (phụ), T-01 → T-05 (thợ, bản v0.2), thêm ở mục 4A: D-01 → D-04 (khối 1, điều kiện hưởng) và T-06 → T-08 (khối 2, mới). Không dùng "SX-01…" để khỏi trùng biểu mẫu SX-01 Lệnh sản xuất.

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
**T-05 dễ bị "báo cho có":** đội trưởng chỉ ghi lần báo có ảnh hoặc có nội dung thật. Sau quý 2/2027 xem lại.
**Chưa có nguồn (T-03):** không chấm, tỷ trọng tự chia lại cho T-01, T-02, T-04, T-05 (Khung KPI mục 5).

## 4A. Hai khối tiêu chí thưởng cho thợ (phương án trình Giám đốc, chưa chốt)

Theo Khung KPI mục 5A (tách theo hướng Giám đốc giao 28/11/2026). Bảng T-01 → T-05 ở mục 4 là bản v0.2, giữ để chạy thử; khi Giám đốc duyệt hai khối thì xếp lại như dưới đây. **Không có tỷ trọng, ngưỡng, mức tiền ở mục này**: các ô đó chờ Giám đốc.

**Khối 1 – kỷ luật, tác phong, tuân thủ nội quy: điều kiện hưởng, không chấm điểm. Kỳ: tháng. Đầu ra: hệ số tuân thủ (đủ, giảm, không xét).**

| Mã | Việc đếm | Cách đếm | Nguồn dữ liệu | Ai ghi | Ngưỡng giảm | Ngưỡng không xét | Trạng thái nguồn |
|---|---|---|---|---|---|---|---|
| D-01 | Ngày công | Công thực tế ÷ công chuẩn của tháng; nhân thẳng vào thưởng (hoặc ở khoản chuyên cần, không cả hai) | Bảng chấm công | [CẦN XÁC NHẬN] | — | — | [CẦN XÁC NHẬN] |
| D-02 | Đi trễ | Số lần đi trễ trong tháng | Sổ ghi đi trễ | Đội trưởng | [GĐ QUYẾT] | [GĐ QUYẾT] | **Chưa có – cần xây dựng nguồn** |
| D-03 | Vi phạm nội quy đã lập biên bản | Số biên bản trong tháng | Hồ sơ kỷ luật | Giám đốc | [GĐ QUYẾT] | [GĐ QUYẾT] | Có (hồ sơ có tên, không đưa vào AI) |
| D-04 | Không mang bảo hộ | Số lần bị ghi nhận trong tháng | Ghi nhận của đội trưởng | Đội trưởng | [GĐ QUYẾT] | [GĐ QUYẾT] | **Chưa có – cần xây dựng nguồn** |

**Hai nhánh theo việc Công ty có trả khoản chuyên cần không (Khung KPI mục 5A, điều 2; chờ Giám đốc):** nếu **có**, ngày công (D-01) thuộc chuyên cần, khối 1 chỉ còn D-03 và D-04; nếu **không**, khối 1 giữ D-02 (đi trễ) và thêm D-05 vắng không phép (số buổi vắng không phép trong tháng, nguồn bảng chấm công, ngưỡng [GĐ QUYẾT]), ngày công D-01 nhân thẳng vào thưởng. Chưa chọn nhánh thì bảng ở trên giữ cả hai.

Quy tắc: không chấm tác phong theo cảm nhận; người tự báo ngay không bị giảm; ngày công và đi trễ chỉ nằm một nơi; chỉ một hệ số tuân thủ (gộp HS-CA của quy chế thưởng); chỉ tác động vào thưởng, không phạt tiền, không cắt lương.

**Khối 2 – hiệu suất, chính xác, trách nhiệm, quy trình: điểm quyết định mức thưởng. Kỳ: quý. Đầu ra: xếp loại khối 2 (A–D).**

| Nhóm | Mã | Tiêu chí | Công thức, cách đo | Nguồn dữ liệu | Ai ghi | Tỷ trọng | Trạng thái nguồn |
|---|---|---|---|---|---|---|---|
| Hiệu suất | T-06 (mới) | Sản lượng so với định mức công đoạn | Sản lượng ghi được ÷ định mức công đoạn × 100% (càng cao càng tốt) | Định mức công đoạn; chưa có thì tạm dùng T-01 (kết quả tổ) | Đội trưởng | [GĐ QUYẾT] | Định mức **chưa có** |
| Chính xác | T-07 (mới) | Lỗi do công đoạn sau hoặc khách phát hiện, quy về công đoạn | Số lỗi do công đoạn sau hoặc khách phát hiện ÷ số chi tiết, đơn qua công đoạn (càng thấp càng tốt); **lỗi tự báo không trừ** | Phiếu hàng lỗi, nhóm "HÀNG LỖI" | Đội trưởng | [GĐ QUYẾT] | Phiếu hàng lỗi **chưa có mẫu** |
| Trách nhiệm | T-08 (mới) | Đóng phiếu khắc phục đúng hạn | Số phiếu khắc phục đóng đúng hạn ÷ số phiếu giao cho mình × 100% | Phiếu khắc phục | Đội trưởng | [GĐ QUYẾT] | Phiếu khắc phục **chưa có mẫu** |
| Trách nhiệm | T-05 | Báo lỗi, góp cách sửa | Như mục 4 | Nhóm "HÀNG LỖI"; biên bản họp thứ Hai | Đội trưởng | [GĐ QUYẾT] | Có |
| Quy trình | T-03 | Tự kiểm và ghi phiếu | Như mục 4 | Phiếu công đoạn SX-01 | [CẦN XÁC NHẬN] | [GĐ QUYẾT] | SX-01 **chưa phát hành** |
| Quy trình | T-04 | Kiểm cuối ca | Như mục 4 | NS-12 | [CẦN XÁC NHẬN] | [GĐ QUYẾT] | Có (NS-12 cần ghi người đứng máy theo ca) |

**Ngoài hai khối:** T-02 Tay nghề – đề nghị dùng cho xét nâng bậc (Quy chế lương Điều 17), không tính thưởng [GĐ QUYẾT]. T-01 Kết quả của tổ – tạm thay cho hiệu suất (T-06) cho tới khi có định mức.

**Điểm khác hướng ban đầu:** (1) T-07 tính theo công đoạn, không theo tên người, vì ghi tên người vào phiếu lỗi trái cam kết "báo lỗi không bị trách" (Khung KPI mục 8); (2) tay nghề T-02 để ngoài hai khối; (3) ngày công đặt ở một nơi duy nhất, Giám đốc chọn. Tiêu chí chưa có nguồn thì chưa chấm, tỷ trọng chia lại cho tiêu chí chấm được (Khung KPI mục 5).

## 5. Thử 20–30/11/2026

| Thử gì | Ai, ở đâu | Đo | Đạt khi |
|---|---|---|---|
| Ghi NS-14 bằng bản in mẫu thử (chân trang NS-14.NHAP) | Đội trưởng CN1, 1 tuần (6 ngày làm việc [CẦN XÁC NHẬN ngày làm việc theo nội quy lao động]) | Số ngày có số liệu ÷ số ngày làm việc; thời gian ghi mỗi ngày; cột nào không ghi được | ≥ 5/6 ngày; **có số để Giám đốc thấy mức hiện tại** của X-01, X-02 (nếu đã thí điểm QC), X-03 |

Không chấm điểm trong đợt thử. Kết quả báo cáo Giám đốc để sửa NS-14 và bảng tính.

## Phần làm việc nội bộ (không in vào bản ký)

**Phục vụ ISO điều:** 6.2 (mục tiêu chất lượng chia xuống xưởng), 9.1.1, 9.1.3 (đo, phân tích), 7.2 (đánh giá năng lực, kết quả làm việc), 7.1.4 (môi trường làm việc an toàn).
**Căn cứ pháp luật (tra ngày 14/11/2026):** không bắt buộc. Chưa gắn lương, thưởng; khi gắn phải ghi trong quy chế lương, thưởng (BLLĐ Đ.93, 104) và rà soát pháp lý (Khung KPI mục 7).
**Trạng thái:** v0.2 · 14/11/2026 · đã sửa theo rà soát độc lập R4 (14/11/2026); R4 đã rà cả `.md` và bảng tính `.xlsx` (vòng 2, 15/11/2026); chưa duyệt · Người viết: phiên HR-04 (gói G10).

### Việc cần xác nhận

| # | Nội dung | Ai |
|---|---|---|
| X1 | Tỷ trọng 7 KPI xưởng (25/20/25/10/10/5/5) và 5 KPI thợ (40/20/15/15/10) | Giám đốc |
| X2 | Phương án A cho KPI thợ | Giám đốc |
| X9 | Hai khối thưởng (mục 4A): ngưỡng khối 1, tỷ trọng khối 2, hệ số A–D, ngày công ở đâu, T-07 theo công đoạn hay người, T-02 ngoài thưởng – xem X7–X15 của Khung KPI v0.3 | Giám đốc |
| X3 | Người đo X-01 → X-04 (ST-05 đang [CẦN XÁC NHẬN]) | Giám đốc qua nhóm ISO |
| X4 | Đơn của cả hai xưởng tính cho xưởng nào | Giám đốc, nhóm ISO |
| X5 | Phiếu công đoạn SX-01 có ô "người làm tự kiểm" không (nguồn T-03) | Nhóm ISO (ISO-03), nhóm BM |
| X6 | NS-14 và HS-01 ghi trùng ngày – đã chốt 14/11: thử giữ 3 cột ngày; khi HS-01 chạy bỏ cột, Phó Giám đốc lọc từ HS-01. Đã ghi vào cột "Nguồn dữ liệu" của X-01 (mục 2) | Xong |
| X7 | Giữ hay bỏ M5 (I7 c) – ảnh hưởng X-04 | Giám đốc |
| X8 | T-04: NS-12 ghi người đứng máy theo ca (để chấm "ca máy của mình") | HR-06 (G2) |

### Lịch sử phiên bản

| Phiên bản | Ngày | Nội dung | Người duyệt |
|---|---|---|---|
| v0.1 | 14/11/2026 | Lập mới (gói G10, phiên HR-04) từ ST-05 v0.2. Cùng ngày: dẫn chiếu ST-05 v0.3 (các trường KPI dùng không đổi); X-01: thử ghi ngày ở NS-14, khi HS-01 chạy Phó Giám đốc lọc từ HS-01 (nhóm BM, HTQT-00 14/11) | Chưa duyệt |
| v0.3 | 28/11/2026 | Thêm mục 4A: tách tiêu chí thợ thành khối 1 (D-01 → D-04, điều kiện hưởng) và khối 2 (T-03 → T-08, điểm), ngoài hai khối T-02; ô ngưỡng, tỷ trọng, mức tiền để [GĐ QUYẾT]; chỗ chưa có nguồn ghi rõ. Theo Khung KPI v0.3 mục 5A. Bảng tính `.xlsx` v0.3 thêm sheet HaiKhoi. Bản v0.2 giữ nguyên | Chưa duyệt |
| v0.2 | 14/11/2026 | Sửa theo rà soát R4 (bản v0.1 lưu `99_LUU TRU\HR-04_G7G10_v0.1_truoc-R4_2026-11`): X-05 chỉ tính TNLĐ, sự cố không ai bị thương không trừ điểm, thêm KPI phụ X-P3; chức danh `đề xuất`; X-07 đổi tên; một nguồn in NS-14; bảng tính .xlsx v0.2 | Chưa duyệt |

### Đã sửa theo rà soát R4 (14/11/2026)

| Mã | Đã sửa / chưa | Ghi chú |
|---|---|---|
| R4-21 (Thấp) | Đã sửa | Dòng phiên bản ghi v0.2; trạng thái ghi đã rà soát R4; X6 ghi Xong (đã có ở cột Nguồn dữ liệu X-01) |
| R4-25 (Thấp) | Đã sửa | 15/11/2026: bỏ mã nội bộ (HT-, I7, G2, G3, G4, G7, ISO-03, đường dẫn thư mục) khỏi thân, thay bằng chữ thường |
| R4-22 (TB) | Đã sửa | Bỏ mã rà soát (R4-03, R4-04) khỏi thân; khối Phục vụ ISO, Căn cứ, Trạng thái chuyển xuống phần nội bộ; đầu file ghi "BẢN NHÁP TRÌNH DUYỆT – CHƯA KÝ" |
| R4-03 (TB) | Đã sửa | Dòng Chức danh ở mục 1 |
| R4-04 (TB) | Đã sửa | X-05 mục 2; X-P3 mục 2; bảng tính ChamXuong, ChamTho đọc lại điểm; Khung KPI mục 5 |
| R4-06 (TB) | Đã sửa | Mục 5 ghi nguồn in duy nhất; bản .xltm, PDF gắn lại macro 14/11 |
| R4-07 (Thấp) | Đã sửa | X-07 đổi tên Thợ đạt mức tay nghề yêu cầu |
| Góp ý T-04 | Đã chuyển | X8 nhờ HR-06: NS-12 ghi người đứng máy theo ca |
| KPI-SX.xlsx (R4 vòng 2, 15/11/2026) | Đã rà | R4-18, R4-20 đạt; góp ý T-01 đã sửa ở mục 4 (trung bình 3 tháng trong quý); dòng trạng thái đã cập nhật; R4-25 đã bỏ mã nội bộ khỏi thân |
