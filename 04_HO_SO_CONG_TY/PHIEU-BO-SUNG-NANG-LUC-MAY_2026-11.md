# Phiếu bổ sung năng lực máy VKG (bản chờ Giám đốc xác nhận)

**Trạng thái:** BẢN GỘP, CHƯA XÁC NHẬN. Chưa dùng làm số liệu chính thức, không công bố ra ngoài.
**Lập:** 16/11/2026, nhóm Biểu mẫu (BM-00) theo lệnh của Giám đốc (phiên Đánh giá độc lập chuyển). Phần gom do 2 nhánh đọc nguồn, BM-00 soát lại.
**Mục đích:** thành bảng năng lực máy duy nhất của VKG trong hồ sơ gốc công ty. Sau khi Giám đốc xác nhận, mọi nhóm (Website, Biểu mẫu, ISO, SolidWorks) lấy số từ bảng này.

## Giám đốc cần làm gì

1. Mở bản dễ điền `PHIEU-BO-SUNG-NANG-LUC-MAY_2026-11_ban-dien.xlsx` (cùng thư mục) hoặc đọc bản này. Mỗi máy một dòng.
2. Ô **trắng** (có nguồn): đã có số, chỉ cần xác nhận đúng hay sửa. Ô **cam** ("CẦN GIÁM ĐỐC CHỌN"): các nguồn ghi khác nhau, chọn một giá trị. Ô **vàng** ("CẦN GIÁM ĐỐC ĐIỀN"): chưa có số, điền.
3. Cột cuối "Giám đốc" trong bản dễ điền: ghi Đúng hoặc số sửa. Ô tình trạng: tích một trong ba.
4. Mục cuối phiếu: đánh dấu đồng ý nguyên tắc "một Bảng năng lực máy duy nhất". Có thêm bảng "Máy, thiết bị chưa có trong phiếu" và "Thông tin bổ sung từng máy" (bỏ qua được).
5. Gửi lại phiếu. HTQT-00 nhận câu trả lời, ghi vào hồ sơ gốc mục "Bảng năng lực máy VKG" (số bản, ngày hiệu lực), ghi quyết định liên nhóm (HT-031) và báo các nhóm. BM-00 giữ file phiếu này.

Quy ước: dấu ⚠ là chỗ các nguồn lệch nhau (ghi cả hai giá trị và nguồn). "Nguồn" là mã ngắn trong ngoặc vuông, tra ở mục Nguồn cuối phiếu; "d." là số dòng trong file nguồn. Không suy ra từ thông số chung của hãng; ô nào chưa có số thì để trống chờ Giám đốc điền.

## Tổng kết

- **10 dòng máy** chính (chấn AMADA tách 3 dòng theo lực chấn 100, 80, 20 tấn) và **4 dòng thiết bị khác**.
- **82 mục đã điền sẵn có nguồn**, **6 chỗ lệch giữa các nguồn** (cần Giám đốc chọn), **32 chỗ thiếu** (cần Giám đốc điền, trong đó 3 ô tình trạng máy). *Cập nhật 18/11/2026 (HT-034): máy đột CNC có hãng, model, lực đột, khổ; trước đó 79 / 6 / 45. Dòng đột trong bản dễ điền `.xlsx` chưa sửa vì file đang mở trên Excel; sẽ đồng bộ khi file được đóng.*
- *Cập nhật 23/11/2026 (HT-040): Giám đốc xác nhận tất cả máy trong bảng máy chính đều đang dùng, nên ô tình trạng của các máy này không còn cần điền (câu hướng dẫn số 3, mục 8 và "3 ô tình trạng" ở trên áp dụng cho máy chưa có trong bảng). Diện tích xưởng là số chính thức. Bản `_ban-dien.xlsx` đã được Giám đốc điền tay 23/11 (J6–J14 "Đang dùng", đột "1 máy"); bản md này chưa đồng bộ hết, **bản xlsx là bản đúng**. Còn thiếu trong xlsx: cầu trục, plasma, lốc (J15, J17–J19).*
- Đếm theo từng mục trong ô (một ô có thể có vài mục).

## Bảng năng lực máy

### Máy sản xuất chính

| Máy, loại | Hãng, model | Xưởng đặt máy | Số lượng | Công suất, lực | Vật liệu gia công được | Độ dày tối đa theo vật liệu | Khổ, chiều dài, đường kính | Dung sai, sai số | Tình trạng | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|
| Laser tấm 12 kW <sub>[HSC d.128]</sub> | Nguồn laser Raycus 12000W; bộ điều khiển Shanghai BOCHU (card BMC228B); phần mềm CypCutPro (đọc từ ảnh màn hình 16/10, chưa xác nhận là hãng máy) <sub>[BC d.57; TH d.90-92]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Hãng, model máy <sub>[BKM d.8 "[ ]"; GTC-TD d.34]</sub> | CN2 Phước Tân <sub>[HSC d.128; QĐ-32 (01/11, "xác nhận cuối, không hỏi lại")]</sub> | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Số lượng (website coi "1 máy" là suy diễn từ cách DN mô tả, cần xác nhận) <sub>[WEB d.1013]</sub> | 12 kW <sub>[HSC d.128]</sub> | Thép carbon, inox (201/304/310/316), nhôm <sub>[BC d.57; HSC d.136]</sub> | **⚠ Thép carbon: "tới 30–40 mm" (một khoảng, HSC d.128; BC d.57; CLW d.75) / script SX-01 chỉ báo khi thép trên 40 mm (SXPS d.281) / JD thợ laser ghi "dày tới 40 mm" (HR JD-LASER d.86). CẦN GIÁM ĐỐC CHỌN: một con số (30, 40 hay số khác)**<br>Inox: tới 40 mm <sub>[QĐ-150 (10/11; Giám đốc xác nhận lại 15/11)]</sub><br>Nhôm: dưới 6 mm (laser tấm, không nhận dày hơn vì an toàn máy) <sub>[QĐ-150 (10/11)]</sub> | **⚠ Khổ khoảng 2,5 × 12 m (bảng chốt 30/10, BC d.66 ghi ưu tiên hơn mọi cách ghi khác) / tài liệu cũ ghi 2,6 × 12 m và 3 × 13 m (TH d.263), nội dung website còn ô chờ xác nhận (T26 cat-laser d.32). CẦN GIÁM ĐỐC CHỌN: khổ chính thức, có bỏ chữ "khoảng" không** | ±0,5 mm <sub>[QĐ-134 (09/11, Giám đốc trả lời câu 16)]</sub> | **Đang dùng** (Giám đốc xác nhận 23/11/2026) (tài liệu có ảnh ghi 11/05 chụp máy còn bọc lúc mới lắp, TH d.173; ngày sản xuất trên máy ghi "6/04/2026", TH d.93) | Đặt tại Phước Tân, cắt liền tấm dài không nối <sub>[WEB d.537]</sub> |
| Laser tấm 6 kW <sub>[HSC d.129]</sub> | ADH 3015 (ADH Machine Tool) <sub>[QĐ-96 (06/11, Giám đốc xác nhận); KHO 00-CHO-GIAM-DOC-DUYET d.22]</sub> | CN1 Đông Hòa <sub>[HSC d.129; QĐ-47, QĐ-48 (01/11)]</sub> | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Số lượng (website coi "1 máy" là suy diễn) <sub>[WEB d.1013]</sub> | 6 kW <sub>[HSC d.129]</sub> | Thép carbon, inox, nhôm <sub>[BC d.58]</sub> | Thép: tới 30 mm <sub>[HSC d.129]</sub><br>Inox: tới 25 mm <sub>[HSC d.129]</sub><br>Nhôm: dưới 6 mm <sub>[QĐ-150 (10/11, laser tấm chung)]</sub> | Khổ 1,5 × 3 m, hai bàn chuyển đổi <sub>[HSC d.129; QĐ-48]</sub> | ±0,2 mm <sub>[HSC d.129; BC d.58]</sub> | **Đang dùng** (Giám đốc xác nhận 23/11/2026) | — |
| Laser ống 3 kW <sub>[HSC d.130]</sub> | Model TS-TC65L ("Laser Tube Cutting Machine") <sub>[TH d.132, d.136 (DN xác nhận 31/10); BC d.59]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Hãng <sub>[BKM d.10 "[ ]"]</sub> | CN1 Đông Hòa <sub>[HSC d.130; TH d.136]</sub> | 1 máy ("xưởng chỉ có 1 máy loại này") <sub>[BC d.59; TH d.136 (DN xác nhận 31/10)]</sub> | 3 kW <sub>[HSC d.130; TH d.136]</sub> | Thép carbon, inox; nhôm <sub>[BC d.59 (thép carbon, inox); QĐ-150 (nhôm)]</sub> | Thép carbon: tới 6 mm <sub>[HSC d.130]</sub><br>Inox: tới 4 mm <sub>[HSC d.130]</sub><br>Nhôm: dưới 4 mm (không nhận dày hơn vì an toàn máy) <sub>[QĐ-150 (10/11)]</sub> | Ống, hộp tối đa 120 mm (cạnh hoặc đường kính); cây dài tối đa 6 m <sub>[HSC d.130; BC d.59]</sub><br>**⚠ Hộp, ống tròn hay chỉ ống tròn: hồ sơ chung và bối cảnh chung ghi "120 mm cạnh hoặc đường kính" (HSC d.130; BC d.59); chữ in trong Phiếu cắt của SX-01 chỉ ghi "đường kính (tới 120 mm)" (SXPS d.544). CẦN GIÁM ĐỐC CHỌN: nhận cả hộp và ống tròn tới 120 mm, hay chỉ ống tròn** | ±0,2 mm <sub>[HSC d.130]</sub> | **Đang dùng** (Giám đốc xác nhận 23/11/2026) | — |
| Chấn CNC AMADA, 100 tấn <sub>[HSC d.131]</sub> | Hãng AMADA <sub>[HSC d.131; NK d.170 (01/11)]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Model của máy 100 tấn. Chỉ biết nhãn FMB-208 thuộc 1 trong 3 máy, chưa nguồn nào nói máy nào <sub>[BC d.60, d.124; NK d.170]</sub> | CN1 Đông Hòa <sub>[HSC d.131; QĐ-47 (01/11)]</sub> | 1 máy (trong nhóm 3 máy 100, 80, 20 tấn) <sub>[HSC d.131]</sub> | Lực chấn 100 tấn <sub>[HSC d.131]</sub> | Thép carbon, inox 201/304/310/316, nhôm <sub>[WEB d.1250-1254; T26 chan-cnc d.38-42]</sub> | Nhóm 3 máy: dày tới 5 mm <sub>[HSC d.131; CLW d.75 (DN xác nhận 30/10)]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Độ dày tối đa riêng của máy 100 tấn (thông số chấn là của cả nhóm, không tự gán cho từng máy) <sub>[NK d.170; KHO nang-luc d.13]</sub> | Nhóm 3 máy: dài tối đa 3 m <sub>[HSC d.131; CLW d.75]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Chiều dài chấn tối đa riêng của máy 100 tấn <sub>[BC d.60 "chưa có lực chấn, chiều dài chấn"]</sub> | Nhóm 3 máy: ±0,8 mm (số lượng ít), ±0,2 mm (số lượng nhiều) <sub>[HSC d.131; CLW d.75]</sub> | **Đang dùng** (Giám đốc xác nhận 23/11/2026) | **⚠ AMADA FMB-208 (website, nhãn máy trong ảnh) hoặc AMADA HG-1003 (catalogue cũ, chưa nguồn nào xác nhận là máy VKG). CẦN GIÁM ĐỐC CHỌN: máy nào trong 3 máy là FMB-208, và HG-1003 có phải máy VKG không** <sub>[WEB d.1006; BC d.60; TH d.221, d.268]</sub> |
| Chấn CNC AMADA, 80 tấn <sub>[HSC d.131]</sub> | Hãng AMADA <sub>[HSC d.131; NK d.170 (01/11)]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Model của máy 80 tấn. Chỉ biết nhãn FMB-208 thuộc 1 trong 3 máy, chưa nguồn nào nói máy nào <sub>[BC d.60, d.124; NK d.170]</sub> | CN1 Đông Hòa <sub>[HSC d.131; QĐ-47 (01/11)]</sub> | 1 máy (trong nhóm 3 máy 100, 80, 20 tấn) <sub>[HSC d.131]</sub> | Lực chấn 80 tấn <sub>[HSC d.131]</sub> | Thép carbon, inox 201/304/310/316, nhôm <sub>[WEB d.1250-1254; T26 chan-cnc d.38-42]</sub> | Nhóm 3 máy: dày tới 5 mm <sub>[HSC d.131; CLW d.75 (DN xác nhận 30/10)]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Độ dày tối đa riêng của máy 80 tấn (thông số chấn là của cả nhóm, không tự gán cho từng máy) <sub>[NK d.170; KHO nang-luc d.13]</sub> | Nhóm 3 máy: dài tối đa 3 m <sub>[HSC d.131; CLW d.75]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Chiều dài chấn tối đa riêng của máy 80 tấn <sub>[BC d.60 "chưa có lực chấn, chiều dài chấn"]</sub> | Nhóm 3 máy: ±0,8 mm (số lượng ít), ±0,2 mm (số lượng nhiều) <sub>[HSC d.131; CLW d.75]</sub> | **Đang dùng** (Giám đốc xác nhận 23/11/2026) | — |
| Chấn CNC AMADA, 20 tấn <sub>[HSC d.131]</sub> | Hãng AMADA <sub>[HSC d.131; NK d.170 (01/11)]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Model của máy 20 tấn. Chỉ biết nhãn FMB-208 thuộc 1 trong 3 máy, chưa nguồn nào nói máy nào <sub>[BC d.60, d.124; NK d.170]</sub> | CN1 Đông Hòa <sub>[HSC d.131; QĐ-47 (01/11)]</sub> | 1 máy (trong nhóm 3 máy 100, 80, 20 tấn) <sub>[HSC d.131]</sub> | Lực chấn 20 tấn <sub>[HSC d.131]</sub> | Thép carbon, inox 201/304/310/316, nhôm <sub>[WEB d.1250-1254; T26 chan-cnc d.38-42]</sub> | Nhóm 3 máy: dày tới 5 mm <sub>[HSC d.131; CLW d.75 (DN xác nhận 30/10)]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Độ dày tối đa riêng của máy 20 tấn (thông số chấn là của cả nhóm, không tự gán cho từng máy) <sub>[NK d.170; KHO nang-luc d.13]</sub> | Nhóm 3 máy: dài tối đa 3 m <sub>[HSC d.131; CLW d.75]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Chiều dài chấn tối đa riêng của máy 20 tấn <sub>[BC d.60 "chưa có lực chấn, chiều dài chấn"]</sub> | Nhóm 3 máy: ±0,8 mm (số lượng ít), ±0,2 mm (số lượng nhiều) <sub>[HSC d.131; CLW d.75]</sub> | **Đang dùng** (Giám đốc xác nhận 23/11/2026) | — |
| Đột CNC <sub>[HSC d.132]</sub> | AMADA PEGA 244 (còn gọi PEGA 204040), bộ điều khiển FANUC (ảnh 27/08 ghi "System 6M"), đời khoảng 1987 <sub>[HT-034, lệnh Giám đốc 18/11; hồ sơ máy bảng 1]</sub> | CN1 Đông Hòa <sub>[HSC d.132; QĐ-47]</sub> | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Số lượng (HR ST-04 nháp ghi "xưởng có 1 máy đột", chưa xác nhận) <sub>[HR ST-04 v0.3 d.99]</sub> | Lực đột 20 tấn <sub>[HT-034; hồ sơ máy bảng 2]</sub> | Inox, thép <sub>[WEB d.805 (nội dung website)]</sub> | Dày tối đa 2 mm <sub>[QĐ-134 (09/11, Giám đốc trả lời)]</sub> | Họng đột và hành trình kẹp 40 inch (khoảng 1.000 × 1.000 mm), có dời kẹp; chiều dài tối đa khi dời kẹp chưa đo <sub>[HT-034; hồ sơ máy bảng 2]</sub> | ±0,2 mm <sub>[QĐ-134]</sub> | **Đang dùng** (Giám đốc xác nhận 23/11/2026) | Công dụng: đột lỗ, đột lưới chi tiết tấm <sub>[HSC d.132]</sub> |
| Hàn laser <sub>[HSC d.133]</sub> | COSTAR CS-1500W <sub>[HSC d.133; NK d.170 (01/11)]</sub> | CN1 Đông Hòa <sub>[HSC d.133]</sub> | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Số lượng | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Công suất. BKM nháp ghi "1.500 W" nhưng chỉ suy từ tên model, chưa nguồn xác nhận <sub>[BKM d.13]</sub> | **⚠ "Inox, thép" (WEB d.804) / "hàn inox mỏng" (WEB d.1008, không nhắc thép). CẦN GIÁM ĐỐC CHỌN: hàn được vật liệu nào** | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Độ dày hàn tối đa theo vật liệu | — | — | **Đang dùng** (Giám đốc xác nhận 23/11/2026) | Dùng hàn lan can, ô gió, cửa, khung <sub>[TH d.267; WEB d.1008]</sub> |
| Hàn TIG, hàn MIG, hàn điểm <sub>[HSC d.134]</sub> | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Hãng, model từng loại máy | Cả hai xưởng (CN1, CN2) <sub>[HSC d.134; NK d.170]</sub> | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Số lượng từng loại (TIG, MIG, điểm). Quy trình MW12xx nháp ghi "5 máy hàn TIG", chưa duyệt, định mức là giả định <sub>[KT QUY_TRINH_SX_MW12xx_v1 d.30]</sub> | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Công suất từng loại | TIG: inox 201, 304, 316. MIG/MAG: thép carbon, kết cấu. Hàn điểm <sub>[HR JD-HAN v0.2 d.35]</sub> | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Độ dày hàn tối đa theo vật liệu | — | — | **Đang dùng** (Giám đốc xác nhận 23/11/2026) | Hàn cả tại công trình khách hàng <sub>[HR HD-07 d.12]</sub> |
| Đánh bóng, mài <sub>[HSC d.134]</sub> | Máy mài cầm tay, máy cắt đĩa cầm tay, máy mài cố định, máy đánh bóng <sub>[HR HD-08 d.12]</sub><br>**☐ CẦN GIÁM ĐỐC ĐIỀN:** Hãng, model | Cả hai xưởng (CN1, CN2) <sub>[HSC d.134; HR HD-08 d.12]</sub> | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Số lượng từng loại. Quy trình MW12xx nháp ghi "2 máy đánh line", chưa duyệt <sub>[KT QUY_TRINH_SX_MW12xx_v1 d.30]</sub> | — | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Vật liệu, bề mặt hoàn thiện làm được | — | — | — | **Đang dùng** (Giám đốc xác nhận 23/11/2026) | — |

### Thiết bị khác và hạng mục cần xác nhận

| Máy, loại | Hãng, model | Xưởng đặt máy | Số lượng | Công suất, lực | Vật liệu gia công được | Độ dày tối đa theo vật liệu | Khổ, chiều dài, đường kính | Dung sai, sai số | Tình trạng | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|
| Cầu trục có giác hút chân không (nạp phôi tấm) <sub>[WEB d.1024; TH d.77, d.95 (ảnh 09/10)]</sub> | — | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Xưởng đặt (ảnh chưa xác định xưởng) <sub>[TH d.77]</sub> | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Số lượng, tải trọng | — | — | — | — | — | **☐ CẦN GIÁM ĐỐC ĐIỀN:** ☐ Đang dùng   ☐ Sắp có   ☐ Ngừng | Nạp tấm không trầy bề mặt <sub>[WEB d.1024]</sub> |
| Cắt thép hình thủ công (Plasma) <sub>[SK du-toan wiki d.22, ghi [XN]]</sub> | — | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Xưởng đặt | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Số lượng, giới hạn độ dày | — | — | — | — | — | **☐ CẦN GIÁM ĐỐC ĐIỀN:** ☐ Đang dùng   ☐ Sắp có   ☐ Ngừng | — |
| **⚠ Lốc tròn, lốc xoắn: "Thuê ngoài" (SK du-toan wiki d.24) / có trạm "VK-RM (lốc)" trong quy trình MW12xx nháp (KT d.30, chờ duyệt). CẦN GIÁM ĐỐC CHỌN: tự làm hay thuê ngoài** | — | **☐ CẦN GIÁM ĐỐC ĐIỀN:** Nếu tự làm: xưởng đặt, số lượng, giới hạn | — | — | — | — | — | — | **☐ CẦN GIÁM ĐỐC ĐIỀN:** ☐ Đang dùng   ☐ Sắp có   ☐ Ngừng | — |
| Xi mạ, sơn: không phải năng lực chính. Chỉ hoàn thiện khối lượng nhỏ; dự án lớn thuê đơn vị bên ngoài <sub>[HSC d.138; BC d.64]</sub> | — | — | — | — | — | — | — | — | — | Không ghi vào bảng máy trên website <sub>[BC d.64; BKM d.18]</sub> |

## Các điểm Giám đốc cần chốt (rút từ bảng trên)

1. **Laser 12 kW, độ dày thép carbon.** Hiện ghi "30–40 mm". Cần một con số. Script lệnh sản xuất đang chỉ báo khi thép trên 40 mm.
2. **Laser 12 kW, khổ.** Bảng chốt "khoảng 2,5 × 12 m". Tài liệu cũ 2,6 × 12 và 3 × 13 m. Chọn khổ và có bỏ chữ "khoảng" không.
3. **Chấn AMADA.** Từng máy 100, 80, 20 tấn: model (FMB-208 là máy nào), chiều dài chấn tối đa, độ dày tối đa, dung sai. Hiện chỉ có thông số chung của nhóm 3 máy. HG-1003 trong catalogue cũ có phải máy VKG không.
4. **Hàn laser COSTAR CS-1500W.** Công suất, vật liệu (inox và thép, hay chỉ inox mỏng), độ dày hàn tối đa.
5. **Đột CNC.** ĐÃ CÓ (Giám đốc 18/11/2026): AMADA PEGA 244, lực đột 20 tấn, họng và hành trình kẹp 40 inch (khoảng 1.000 × 1.000 mm), có dời kẹp, bộ điều khiển FANUC 1987. Xem `MAY_MOC\MAY-DOT-CNC_AMADA-PEGA-244\HO-SO-MAY_dot-CNC_AMADA-PEGA-244.md`. Còn trống: số lượng máy, tình trạng (hỏi tổ trưởng CN1).
6. **Số lượng máy.** Laser 12 kW, laser 6 kW, hàn laser, hàn TIG, MIG, điểm, đánh bóng. Laser ống 1 máy và chấn 3 máy đã có nguồn.
7. **Hãng, model.** Laser 12 kW, laser ống, đột, hàn TIG/MIG/điểm, đánh bóng.
8. **Tình trạng từng máy.** Đang dùng, sắp có, ngừng.
9. **Lốc.** Tự làm hay thuê ngoài (nguồn lệch nhau).

## Máy, thiết bị chưa có trong phiếu (Giám đốc thêm)

Chỉ gợi ý để Giám đốc nhớ; ô nào có thì ghi tên, xưởng, số lượng, ghi chú. Không đếm vào số liệu 79 / 6 / 45 ở trên.

| Máy, thiết bị | Tên gọi, hãng, model | Xưởng đặt | Số lượng | Ghi chú | Gợi ý và nguồn |
|---|---|---|---|---|---|
| Máy cưa (cưa kim loại) | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | Chưa có nguồn. HTQT-00 nêu để Giám đốc cho biết có hay không |
| Máy uốn ống | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | Chưa có nguồn. HTQT-00 nêu để Giám đốc cho biết có hay không |
| Xe nâng | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | HD-13 K13: xe nâng chỉ khi có chứng chỉ theo luật [CẦN XÁC NHẬN] (HR HD-13 d.86); HD-02 d.61 hỏi thiết bị nâng đang dùng |
| Máy nén khí, hệ thống khí nén, chai khí, bồn khí | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | G2_DanhMucVanBan d.23 (HD-09 đến HD-12 chưa soạn); HD-02 d.61 hỏi dàn chai hay bồn khí lỏng ở CN2 |
| Thiết bị nâng khác (palăng) | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | HD-02 d.61: "cầu trục, palăng, xe nâng" |
| Máy, dụng cụ đo (thước cặp, thước lá, ê ke, máy đo…) | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | HD-13 K02 d.75 (dụng cụ đo); ISO 7.1.5 cần danh mục và số hiệu |
| Máy, thiết bị khác (Giám đốc thêm) | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | — |

## Thông tin bổ sung từng máy (cho bảng kê máy BM10, bỏ qua được)

Bảng kê máy trong hồ sơ tiêu chuẩn cần thêm ba thông tin này; chưa nguồn nào có (GTC-TD d.34, d.98).

| Máy | Năm đưa vào dùng | Xuất xứ | Sở hữu hay thuê |
|---|---|---|---|
| Laser tấm 12 kW | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** |
| Laser tấm 6 kW | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** |
| Laser ống 3 kW | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** |
| Chấn CNC AMADA, 100 tấn | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** |
| Chấn CNC AMADA, 80 tấn | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** |
| Chấn CNC AMADA, 20 tấn | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** |
| Đột CNC | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** |
| Hàn laser | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** |
| Hàn TIG, hàn MIG, hàn điểm | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** |
| Đánh bóng, mài | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** | **☐ CẦN GIÁM ĐỐC ĐIỀN** |

## Xác nhận nguyên tắc

☐ Giám đốc đồng ý: **mọi con số năng lực máy của VKG** (trong website, biểu mẫu, hồ sơ ISO, bản vẽ, tài liệu khác) **lấy từ một Bảng năng lực máy VKG duy nhất trong hồ sơ gốc công ty**; chỗ nào ghi khác thì báo về phiên điều tiết để sửa, không tự đổi số.

## Nguồn (mã ngắn)

Đường dẫn gốc: `C:\Users\VINH\OneDrive\VKG\` (viết tắt VKG\). Chỉ liệt kê file đã đọc để lập phiếu.

| Mã | File |
|---|---|
| HSC | `VKG\HỆ THỐNG QUẢN TRỊ DOANH NGHIỆP\04_HO_SO_CONG_TY\VKG_ho-so-chung-doanh-nghiep.md`, mục 5.1 (cập nhật 14/11/2026; Giám đốc xác nhận 30/10 và 01/11) |
| BC | `VKG\boi-canh-chung-nang-luc-vkg.md`, mục 4 (cập nhật 14/11/2026; QĐ-32, 01/11) |
| CLW | `VKG\WEBSITE DN\CLAUDE.md`, mục "Năng lực máy (DN xác nhận 2026-10-30)" |
| TH | `VKG\WEBSITE DN\07-TAI-LIEU-DN\tu-ke-hoach-marketing\TONG-HOP.md` |
| NK | `VKG\WEBSITE DN\00-CHIEN-LUOC\NHAT-KY-QUYET-DINH.md` (QĐ-32, 47, 48, 96, 134, 150) |
| BKM | `VKG\WEBSITE DN\03-THIET-KE\THUONG-HIEU\AN-PHAM\02-DANG-HOAN-THIEN\GT-ho-so-tieu-chuan\01-BANG-KE-MAY_nhap.md` (nháp 14/11) |
| GTC-TD | cùng thư mục, `00-TRAO-DOI.md` (câu P7, 14/11) |
| WEB | `VKG\WEBSITE DN\03-THIET-KE\T2.4_prototype\vietkhoagroup-prototype.html` (v43, 16/11); "d." là số dòng HTML |
| T26 | `VKG\WEBSITE DN\02-TU-KHOA-NOI-DUNG\T2.6_noi-dung\` (T2.6_gia-cong*.md) |
| SXPS | `...\AN-PHAM\02-DANG-HOAN-THIEN\SX-lenh-san-xuat\SX-GH_build-lenh-san-xuat-giao-nhan.ps1` (ngưỡng cảnh báo, 15/11) |
| HR | `VKG\HỆ THỐNG QUẢN TRỊ DOANH NGHIỆP\VKG_HR OFFICER\` (HD-01, 02, 04, 06, 07, 08; ST-04 v0.3; JD-LASER, JD-CHAN, JD-HAN v0.2) |
| KT | `D:\VKG_TECHNICAL\VIỆT KHOA\_VKG_SANG_LOC_CLAUDE\04_QUY_TRINH_SX\QUY_TRINH_SX_MW12xx_v1.md` (đề xuất 01/11, chờ duyệt, định mức là giả định) |
| SK | skill `du-toan-gia-cong-viet-khoa`, `references\wiki.md` (Giám đốc xác nhận 06/11) |
| KHO | `VKG\KHO-TRI-THUC-VKG\00-CHO-GIAM-DOC-DUYET.md` |

Chi tiết từng dòng bằng chứng (nguyên văn, kể cả nguồn cũ không dùng trong bảng) nằm ở hai bảng làm việc `bang-chung-A.md`, `bang-chung-B.md` trong `VKG\WEBSITE DN\03-THIET-KE\THUONG-HIEU\AN-PHAM\02-DANG-HOAN-THIEN\DUNG-THU\NANG-LUC-MAY_bang-chung\` (kèm `build_phieu.py` dùng để ghép phiếu).

## Phụ lục: chỗ đang ghi khác (để báo các nhóm sau khi Giám đốc xác nhận)

Chưa gửi các nhóm. Sau khi bảng được xác nhận, HTQT-00 báo từng nhóm sửa trong tài liệu của mình; không nhóm nào tự sửa số trong bảng.

| Nhóm | Nơi đang ghi khác | Đang ghi |
|---|---|---|
| Biểu mẫu | SX-01 (script, chữ hướng dẫn, phiếu cắt, chấn) | Ngưỡng gõ sẵn: laser 6 kW thép 30, inox 25; 12 kW thép trên 40 (inox, nhôm chưa có ngưỡng); chấn 5 mm, 3 m; ống 120 mm, 6 m; đột 2 mm |
| Biểu mẫu | GT-01 bản 1.0 đã phát hành (BM9, trang năng lực) | Sai số laser 12 kW, độ dày và sai số đột "Trao đổi theo bản vẽ" (QĐ-134 đã có số); chờ GT-01 bản 1.1 |
| Biểu mẫu | 01-BANG-KE-MAY_nhap.md (BM10) | Hãng, model, số lượng "[ ]"; inox 12 kW "chưa ghi" (QĐ-150 đã có 40 mm); đột "AMADA PEGA?" (đã trả lời 18/11, HT-034; BM10 đã cập nhật) |
| Biểu mẫu | 01-NOI-DUNG_L3-L2.md (BM9) | Tiêu đề "Cắt tấm dài tới 12 m" so với khổ "khoảng 2,5 × 12 m"; chưa có inox 12 kW |
| Website | T2.6_gia-cong_cat-laser.md d.32; T2.6\00-README.md d.38 | Khổ 12 kW còn ô "[CẦN XÁC NHẬN: 2,5×12, 2,6×12, 3×13 m]"; còn câu hỏi mở độ dày inox, nhôm |
| Website | T5.1_bai-04_gia-cat-laser-inox-304.md d.62 | Laser 12 kW độ dày, sai số inox còn "[CẦN SỐ LIỆU]" |
| Website | Prototype d.992, d.1013 | Ghi chú nội bộ "Còn chờ: laser 6 kW, chấn, đột, hàn laser" (đã xác nhận ở CN1); số lượng máy coi là suy diễn |
| Website | Prototype d.803, 1006, 1250 | "3 máy 100, 80, 20 tấn … dày tới 5 mm, dài tối đa 3 m": thông số nhóm viết như của từng máy |
| ISO | ST-01 v0.8 d.44 | "(CN1)" đặt sau cả danh sách máy, dễ đọc thành cả laser 12 kW |
| Nhân sự | HD-01, 02, 04, 06 (hãng, model); ST-04 v0.3 d.99 | Ô hãng, model chưa điền; "xưởng có 1 máy đột" (chưa xác nhận) |
| SolidWorks | skill `ban-ve-laser-trang-tri-vkg`, `references\thong-tin-khoi-tao.md` d.26, d.31 | "Khổ bàn máy 6 kW, 12 kW [THIẾU]", "Độ dày tối đa [THIẾU]" |
| SolidWorks | skill `du-toan-gia-cong-viet-khoa`, `wiki.md` d.22, d.24 | Cắt thép hình "Plasma thủ công"; lốc "thuê ngoài" |
| Hồ sơ gốc, Kho tri thức | HSC mục 5.1 | Chưa có sai số 12 kW, đột 2 mm (QĐ-134), inox 12 kW 40 mm, nhôm (QĐ-150), model ADH 3015, TS-TC65L, Raycus |
| Hồ sơ gốc, Kho tri thức | BC mục 4 d.60; d.59 | Chấn "chưa có lực chấn, chiều dài chấn" (trong khi thông số nhóm đã có); vật liệu laser ống không có nhôm |
| Kho tri thức | nang-luc-san-xuat.md d.52; vkg-cot-loi.md d.191; WEB.md d.56 | "Sai số máy 12 kW [CẦN XÁC NHẬN]" (cũ hơn QĐ-134); ADH 3015 vừa ghi vừa "CẦN XÁC NHẬN" |
