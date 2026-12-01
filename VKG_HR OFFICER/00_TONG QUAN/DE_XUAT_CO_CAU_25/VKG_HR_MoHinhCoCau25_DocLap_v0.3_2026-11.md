# Mô hình cơ cấu độc lập v0.3: định mức, lãi gộp, phân bổ doanh thu theo vị trí, mục tiêu, diện tích

- Phân hệ: 00 Tổng quan · Lưu: `00_TONG QUAN\DE_XUAT_CO_CAU_25` · Ngày: 23/11/2026 · Bản nháp, thay v0.2.
- Đi kèm: `VKG_HR_MoHinhCoCau25_DocLap_v0.3_2026-11.xlsx` (18 sheet, công thức sống), `SO-DO-CO-CAU-DOCLAP_v0.3.html/.pdf/.png`.
- Đơn vị: triệu đồng (tr) hoặc tỷ đồng, ghi rõ ở từng bảng.
- Loại số: **[GĐ]** Giám đốc cung cấp · **[TRA]** tra nguồn, có ngày · **[GĐ-ĐỊNH]** giả định của người lập, cần đối chiếu số thực tế.

## 0. Giám đốc yêu cầu gì, bản này đáp ứng ở đâu

| Yêu cầu (23/11/2026) | Ở đâu trong bảng tính | Mục |
|---|---|---|
| Nêu định mức đã tính và nguồn, để đối chiếu với quỹ lương hiện tại | `DinhMuc` (35 định mức, có cột "Số thực tế VKG" và cột chênh lệch tự tính), `DoiChieuQL` | 2, 8 |
| Điều chỉnh % lãi gộp cho phù hợp với doanh thu hiện tại | `CoCauChiPhi`, `HieuChinh15` | 3 |
| Phần doanh thu còn lại lập thành mục tiêu, chia cho từng vị trí | `MucTieu` | 5 |
| Tỷ trọng doanh thu từng vị trí tạo ra (laser vừa cắt cho sản xuất, vừa cắt gia công thuê) | `PhanBoDT`, `GioMay` mục A | 4 |
| Số người phù hợp với diện tích xưởng | `DienTich` | 6 |

## 1. Tóm tắt

1. **Cơ cấu ở doanh thu 32 tỷ: 27 người** (24,4 FTE), giảm 1 người so với v0.2. Lý do: giờ chấn giờ tính từ nhu cầu cắt thực tế suy ra từ doanh thu, không còn theo tỷ lệ chạy máy giả định, nên nhóm chấn – đột – laser ống còn 2 người. **Phương án B có 25 người**: Giám đốc giữ 50% doanh thu nên chỉ cần 2 nhân viên kinh doanh, và thuê ngoài vận chuyển.
2. **Biên đóng góp tính theo định mức chi phí từng mảng là 39,6%**, còn 39,0% sau hoa hồng. Bản v0.2 dùng 34% giả định chung. Tỷ lệ vật tư bình quân chiếm 51,7% doanh thu, do mảng thương mại (85%) và bếp (52%) kéo lên.
3. **Lãi gộp kế toán** (đã trừ lương trực tiếp và chi phí sản xuất chung): ở 15 tỷ là 9,4%, ở 32 tỷ là 19,8%. Doanh thu tăng thì lãi gộp tăng vì chi phí sản xuất chung và giờ máy được chia cho nhiều doanh thu hơn. Chuẩn FMA (Mỹ) là 29,3%; AMS (Việt Nam) 5–11%.
4. **Hòa vốn của cơ cấu 27 người:** 17,6 tỷ nếu chỉ tính quỹ lương; 25,9 tỷ khi cộng chi phí cố định khác theo số ví dụ. **Mục tiêu lãi 5% là 29,7 tỷ.** Ở 32 tỷ lãi khoảng 2,4 tỷ (7,5%).
5. **Phần doanh thu còn phải theo đuổi: 17 tỷ** (từ 15 tỷ lên 32 tỷ). Chia ra:
   - Giám đốc thêm 6,8 tỷ/năm.
   - Mỗi nhân viên kinh doanh thêm 3,4 tỷ/năm, tức chỉ tiêu 533 tr/tháng.
   - Nhóm laser thêm 1,76 tỷ giá trị cắt.
   - Chi tiết ở mục 5.
6. **Laser đang thừa công suất.** Nhu cầu cắt suy từ 32 tỷ doanh thu chỉ khoảng 1.470 giờ, bằng 49% năng lực bố trí người. Ở 15 tỷ hiện nay chỉ khoảng 23%. Phần **giờ dư khoảng 1.540 giờ/năm có thể bán thành dịch vụ cắt thuê, trị giá khoảng 3,5 tỷ** tiền cắt (khoảng 8,7 tỷ doanh thu nếu bán kèm vật tư). Đây là nguồn doanh thu tăng thêm rẻ nhất vì máy và người đã có.
7. Doanh thu khâu tạo ra trên mỗi người mỗi tháng (ở 32 tỷ):
   - Chấn 81 tr, laser 69 tr, kỹ thuật 60 tr, hàn 50 tr, hoàn thiện 37 tr.
   - Doanh thu khâu tạo ra so với chi phí lương: từ 2,1 lần (hoàn thiện) đến 3,7 lần (laser).
   - Bình quân toàn công ty: giá trị gia tăng 2,25 đồng trên 1 đồng lương (FMA: 2,09).
8. **Diện tích không phải ràng buộc.** CN1 còn khoảng 280 m² cho chỗ hàn, hoàn thiện, chứa được khoảng 18 chỗ, trong khi cơ cấu cần 6. CN2 chứa được 25 chỗ, cần 3. Số liệu mặt bằng là ước tính, cần đo lại.
9. **Một kế toán nội bộ** chịu 98% tải ở 32 tỷ. Một người đủ đến khoảng 75 đơn/tháng, tương đương khoảng 33,6 tỷ/năm.
10. **Ba số Giám đốc cần điền để mô hình thành số thật:**
    - Quỹ lương thực tế và lợi nhuận năm gần nhất (sheet `HieuChinh15`).
    - Tỷ lệ vật tư thực tế của 5–10 đơn điển hình (sheet `DinhMucMang`).
    - Chi phí cố định thật (sheet `HoaVon`).

## 2. Định mức đã tính và nguồn tham khảo

Toàn bộ định mức nằm ở sheet `DinhMuc`. Sửa giá trị ở sheet gốc, không sửa trong `DinhMuc`.

### 2.1 Thời gian, máy, giá trị giờ máy

| Định mức | Giá trị | Nguồn / căn cứ | Tin cậy |
|---|---:|---|---|
| Giờ hữu dụng/người/năm | 1.965 giờ | 48 giờ/tuần, 11 ngày lễ (Điều 112 BLLĐ 2019), 12 ngày phép (Điều 113), hệ số 85% | Cao |
| Tăng ca kế hoạch | 150 giờ/người trực tiếp/năm | Dưới trần 200 giờ/năm và 40 giờ/tháng (Điều 107 BLLĐ 2019) | Cao |
| Tỷ lệ chạy kế hoạch laser 6 kW / 12 kW (dùng để bố trí người) | 65% / 60% | Thông lệ xưởng theo đơn 1 ca 55–70% [GĐ-ĐỊNH] | Thấp |
| Đơn giá cắt laser bình quân (inox, thép 1–3 mm) | 4.500 đ/mét | [TRA] Golden Micron 2026: 2.900–6.900 đ/m (0,5–2 mm, giá sỉ); Phan Long: đến 8.700 đ/m (3 mm); giá lẻ TP.HCM 15–45 nghìn đ/m (Hy Huy 2026) | Trung bình |
| Mét cắt thực tế/giờ chạy | 500 m | [GĐ-ĐỊNH]. Không tìm được nguồn; lấy từ phần mềm máy | Thấp |
| **Giá trị 1 giờ chạy laser (chỉ tiền cắt)** | **2,25 tr/giờ** | = đơn giá × mét/giờ | Thấp |
| Chi phí vận hành laser (tham chiếu) | ~0,5 tr/giờ | [TRA] Automech 2026, laser ống | Trung bình |
| Giờ chấn / 1 giờ cắt (chi tiết có chấn) | 1,5 (6 kW); 1,0 (12 kW) | [GĐ-ĐỊNH], cần đo 2 tuần | Thấp |

### 2.2 Cơ cấu chi phí và biên đóng góp theo mảng (% doanh thu mảng)

| Khoản | Cắt laser thuê | Kim loại tấm theo bản vẽ | Thiết bị inox | Bếp | Thương mại | Bình quân |
|---|---:|---:|---:|---:|---:|---:|
| Tỷ trọng doanh thu [GĐ-ĐỊNH] | 8% | 42% | 25% | 15% | 10% | 100% |
| Vật tư chính, hàng mua | 40% | 50% | 45% | 52% | 85% | 51,7% |
| Vật tư tiêu hao (khí, dây hàn, đá mài, béc) | 6% | 4% | 5% | 4% | 0% | 4,0% |
| Điện theo sản lượng | 4% | 2,5% | 1,5% | 1,5% | 0% | 2,0% |
| Gia công ngoài, vận chuyển, lắp đặt thuê | 1% | 3% | 2% | 4% | 2% | 2,6% |
| **Biên đóng góp** | **49%** | **40,5%** | **46,5%** | **38,5%** | **13%** | **39,6%** |

Căn cứ tỷ lệ vật tư [TRA]:
- Inox 304 tấm 58–81 nghìn đ/kg tùy độ dày và khổ (Inox Kim Vĩnh Phú, Thép Đại Bàng 2026). Ngày 14/11/2026, inox 304 dày 1 mm giá 60–66 nghìn đ/kg (Daily Inox).
- Thép cán nóng SS400 15.360 đ/kg chưa VAT (Hòa Phát Dung Quất, tháng 7/2026).
- Xưởng gia công ở Mỹ có vật tư 35–43% doanh thu (FMA). Ở Việt Nam nhân công rẻ hơn nên tỷ trọng vật tư cao hơn.

Mức độ tin cậy: tỷ lệ vật tư theo mảng ở mức trung bình; tiêu hao, điện, gia công ngoài ở mức thấp, chờ số kế toán.

### 2.3 Lương, bảo hiểm

- Lương thị trường từng vị trí (thấp, trung bình, cao) giữ như v0.2, có nguồn từng tin tuyển dụng ở sheet `LuongTT`.
- Cộng 15% theo chỉ đạo Giám đốc.
- Phần công ty đóng: bảo hiểm 21,5% và kinh phí công đoàn 2% (Luật BHXH 2024; NĐ 105/2026).
- Trả 13 tháng lương; tăng ca tính 150%.

Chi phí từng vị trí trong cơ cấu 27 người (mức lương trung bình), dùng để đối chiếu với quỹ lương hiện tại:

| Vị trí | Người | Quỹ tháng (đã +15%) | Chi phí năm phía công ty |
|---|---:|---:|---:|
| Giám đốc (giả định 40 tr, không +15%) | 1 | 40,0 | 633 |
| Quản đốc sản xuất | 1 | 28,8 | 455 |
| Kỹ thuật – thiết kế – lập trình | 2 | 36,8 | 582 |
| QC | 1 | 13,8 | 218 |
| Kế hoạch – mua hàng – vật tư | 1 | 13,8 | 218 |
| Kế toán nội bộ | 1 | 16,1 | 255 |
| Hành chính – nhân sự – hỗ trợ kinh doanh – thủ quỹ | 1 | 13,8 | 218 |
| Lái xe – giao nhận | 1 | 13,8 | 218 |
| Nhân viên kinh doanh (lương cứng; hoa hồng 1% tính riêng) | 3 | 29,3 | 464 |
| Vận hành laser 6 kW / 12 kW | 1 + 1 | 14,9 + 14,9 | 253 + 253 |
| Thợ chấn – đột – laser ống | 2 | 32,2 | 544 |
| Phụ máy CN1 / CN2 | 1 + 1 | 11,5 + 11,5 | 194 + 194 |
| Thợ hàn | 4 | 64,4 | 1.088 |
| Thợ hoàn thiện – lắp ráp – mài | 5 | 63,2 | 1.069 |
| **Tổng** | **27** | **≈ 438** | **6.858** |

Chi phí bình quân phía công ty: 21,2 tr/người/tháng. Quỹ lương năm theo ba mức lương thấp / trung bình / cao: **5,62 / 6,86 / 8,38 tỷ**.

### 2.4 Chuẩn tham chiếu để so (FMA – khảo sát tài chính xưởng gia công kim loại ở Mỹ)

| Chỉ số | FMA | Mô hình VKG ở 32 tỷ |
|---|---:|---:|
| Lãi gộp kế toán | 29,3% | 19,8% |
| Lương trực tiếp / doanh thu | 13,9% | 11,2% |
| Lương gián tiếp / doanh thu | 8,65% | 10,2% (gồm quản lý, kinh doanh, Giám đốc) |
| EBITDA / lợi nhuận hoạt động | 8,6% / 6,2% | 7,5% (lợi nhuận trước lãi vay, thuế) |
| Giá trị gia tăng / 1 đồng lương | 2,09 | 2,25 |
| Doanh thu / người / năm | 160–273 nghìn USD | 1,19 tỷ đ |

Nguồn: The Fabricator, các bài về khảo sát FMA (2013–2023).

### 2.5 Việc gián tiếp, chi phí cố định, diện tích

- **Kế toán:** định mức phút cho từng chứng từ (hóa đơn bán 12 phút, hóa đơn mua 10, bút toán ngân hàng 3, phiếu kho 3, giá thành 15 phút/đơn). Một người đủ đến 75 đơn/tháng.
- **Dịch vụ kế toán ngoài:** từ 5 tr/tháng cho doanh nghiệp sản xuất trên 100 hóa đơn/tháng (bảng giá MAN 2026). Mô hình dùng 6 tr/tháng.
- **Chi phí cố định khác:** 270 tr/tháng (3,24 tỷ/năm) là **số ví dụ**, chưa có căn cứ.
- **Diện tích chỗ hàn, lắp ráp thiết bị inox:** 20 m²/chỗ [GĐ-ĐỊNH]. Tham chiếu: hướng dẫn AWS cho phòng thực hành hàn khoảng 9,3 m²/người, chưa tính chỗ để bán thành phẩm.
- **Mức không gian tối thiểu:** 11 m³/người (HSE Anh), tương đương 3,7 m² sàn khi trần cao từ 3 m. Chưa thấy quy định Việt Nam về m²/người cho xưởng cơ khí.
- **Văn phòng:** 10 m²/chỗ chuyên viên (NĐ 152/2017, nay thay bằng NĐ 155/2025; đây là mức tối đa cho khu vực nhà nước, chỉ dùng tham chiếu).

## 3. Lãi gộp: điều chỉnh theo doanh thu hiện tại

### 3.1 Kết quả kinh doanh theo định mức (sheet `CoCauChiPhi`)

| Chỉ tiêu (tr/năm) | 15 tỷ hiện tại* | % | 32 tỷ, 27 người | % |
|---|---:|---:|---:|---:|
| Doanh thu | 15.000 | 100% | 32.000 | 100% |
| Vật tư, hàng mua | (7.763) | 51,7% | (16.560) | 51,7% |
| Tiêu hao, điện, gia công ngoài | (1.293) | 8,6% | (2.758) | 8,6% |
| Hoa hồng | (90) | 0,6% | (192) | 0,6% |
| **Biên đóng góp** | **5.855** | **39,0%** | **12.490** | **39,0%** |
| Lương trực tiếp | (1.900)* | 12,7% | (3.596) | 11,2% |
| Chi phí sản xuất chung | (2.550) | 17,0% | (2.550) | 8,0% |
| **Lãi gộp kế toán** | **1.405** | **9,4%** | **6.344** | **19,8%** |
| Lương gián tiếp, quản lý, kinh doanh | (1.400)* | 9,3% | (3.262) | 10,2% |
| Chi phí quản lý, bán hàng khác | (690) | 4,6% | (690) | 2,2% |
| **Lợi nhuận trước lãi vay, thuế** | **(686)** | **−4,6%** | **2.392** | **7,5%** |

\* Cột 15 tỷ dùng quỹ lương hiện tại **ví dụ** 3,3 tỷ/năm (trực tiếp 1,9 tỷ) và chi phí cố định ví dụ. Giám đốc thay số thật ở `HieuChinh15`.

### 3.2 Hiệu chỉnh biên theo 15 tỷ (sheet `HieuChinh15`)

- **Biên ngầm định** = (quỹ lương hiện tại + chi phí cố định + lợi nhuận hiện tại) ÷ 15 tỷ. Với số ví dụ, biên ngầm định là **43,6%**, cao hơn định mức 4,6 điểm. Bảng tính tự diễn giải chênh lệch này. Có ba khả năng:
  - Quỹ lương hoặc chi phí cố định ví dụ cao hơn số thật.
  - Giá bán thực tế tốt hơn định mức.
  - Công ty đang lỗ khoảng 0,7 tỷ/năm.
- Nếu Giám đốc có tỷ lệ chi phí biến đổi thực tế từ sổ sách, bảng tính ưu tiên số đó.
- **Chọn biên dùng cho hòa vốn:** `GiaDinh` dòng `nguon_bien` (1 = định mức, 2 = hiệu chỉnh, 3 = nhập tay). Bản này để 1. Khi đã có số thật, chuyển sang 2.

### 3.3 Hòa vốn và mục tiêu (cơ cấu 27 người, tỷ đồng)

| | Biên 34% | **Biên 39%** | Biên 44% |
|---|---:|---:|---:|
| Hòa vốn chỉ quỹ lương (lương thấp / TB / cao) | 16,5 / 20,2 / 24,6 | 14,4 / **17,6** / 21,5 | 12,8 / 15,6 / 19,0 |
| Hòa vốn có chi phí cố định ví dụ | 26,0 / 29,7 / 34,2 | 22,7 / **25,9** / 29,8 | 20,1 / 22,9 / 26,4 |

Mục tiêu có lãi 5% (lương trung bình, biên 39%) là **29,7 tỷ**. Doanh thu thiết kế 32 tỷ đã vượt mức này.

**Số người và lãi theo doanh thu thiết kế** (chạy lại bảng tính):

| Doanh thu | 15 | 20 | 25 | 32 | 35 | 40 |
|---|---:|---:|---:|---:|---:|---:|
| Số người (phương án A) | 21 | 22 | 24 | 27 | 30 | 31 |
| Quỹ lương TB | 5,4 | 5,7 | 6,2 | 6,9 | 7,6 | 7,8 |
| Lãi (lỗ) | (2,8) | (1,1) | 0,3 | 2,4 | 2,9 | 4,6 |
| Tải 1 kế toán | 70% | 78% | 87% | 98% | 103% | 112% |
| Laser dùng / năng lực bố trí người | 23% | 31% | 38% | 49% | 53% | 61% |

Mức 25 người ứng với khoảng 25–27 tỷ doanh thu theo phương án A, hoặc 32 tỷ theo phương án B. Cả hai đều có lãi với số ví dụ.

## 4. Doanh thu mỗi khâu, mỗi vị trí tạo ra (sheet `PhanBoDT`)

**Cách tính:** doanh thu mảng × tỷ trọng giá trị khâu (`DinhMucMang`, sửa được). Vật tư là phần chuyển qua, không gán cho vị trí nào. Phần còn lại sau sản xuất là kinh doanh, quản lý và lợi nhuận.

Tỷ trọng giá trị khâu trong doanh thu từng mảng [GĐ-ĐỊNH]:

| Khâu | Cắt thuê | Kim loại tấm | Thiết bị inox | Bếp | Thương mại |
|---|---:|---:|---:|---:|---:|
| Vật tư + gia công ngoài (chuyển qua) | 41% | 53% | 47% | 56% | 87% |
| Cắt laser | 40% | 12% | 6% | 4% | 0% |
| Chấn – đột – laser ống | 0% | 10% | 5% | 4% | 0% |
| Hàn | 0% | 6% | 14% | 10% | 0% |
| Hoàn thiện – lắp ráp – lắp đặt | 2% | 4% | 12% | 13% | 1% |
| Kỹ thuật – thiết kế | 4% | 5% | 5% | 5% | 1% |
| Kinh doanh – quản lý – lợi nhuận (phần còn lại) | 13% | 10% | 11% | 8% | 11% |

Kết quả ở 32 tỷ:

| Nhóm vị trí | Người | Doanh thu khâu tạo ra/năm | Mỗi người/tháng | Ở 15 tỷ/người/tháng | Doanh thu khâu ÷ lương |
|---|---:|---:|---:|---:|---:|
| Cắt laser (2 vận hành + 2 phụ máy) | 4 | 3.309 | 68,9 | 32,3 | 3,7 lần |
| Chấn – đột – laser ống | 2 | 1.936 | 80,7 | 37,8 | 3,6 lần |
| Hàn | 4 | 2.406 | 50,1 | 23,5 | 2,2 lần |
| Hoàn thiện – lắp ráp – mài | 5 | 2.205 | 36,7 | 17,2 | 2,1 lần |
| Kỹ thuật – thiết kế | 2 | 1.446 | 60,3 | 28,3 | 2,5 lần |
| Kinh doanh + Giám đốc (gồm lợi nhuận) | 4 | 3.293 | 68,6 | 32,2 | 3,0 lần |
| Hỗ trợ (quản đốc, QC, kế hoạch, kế toán, HCNS, lái xe) | 6 | — | — | — | chi phí lương = 4,9% doanh thu |

**Laser: cắt cho sản xuất nội bộ và cắt gia công thuê**
- Giá trị cắt laser ở 32 tỷ là 3.309 tr. Trong đó **69% là cắt cho sản xuất nội bộ** (2.285 tr) và **31% là cắt gia công thuê** (1.024 tr).
- Nhu cầu cắt suy từ doanh thu: 1.015 giờ cho sản xuất nội bộ, 455 giờ cho cắt thuê, tổng 1.470 giờ. Năng lực khi bố trí đủ người là 3.010 giờ.
- **Giờ dư 1.540 giờ/năm.** Bán hết số giờ này thành dịch vụ cắt thì được khoảng **3,46 tỷ tiền cắt**, tương đương khoảng 8,7 tỷ doanh thu mảng cắt thuê nếu bán kèm vật tư.

## 5. Mục tiêu từng vị trí: phần doanh thu tăng thêm từ 15 lên 32 tỷ (sheet `MucTieu`)

| Vị trí | Người | Chỉ tiêu năm | Chỉ tiêu tháng/người | Phần tăng thêm/năm | Chỉ tiêu vận hành | Cách đo |
|---|---:|---:|---:|---:|---|---|
| Giám đốc – khách lớn | 1 | 12.800 | 1.067 | 6.800 | — | Doanh thu khách Giám đốc giữ |
| Nhân viên kinh doanh (mỗi người) | 3 | 6.400 | 533 | 3.400 | ~256 đơn quy đổi/năm | Doanh thu đã thu tiền; hoa hồng 1% |
| Cắt laser (nhóm 4 người) | 4 | 3.309 (giá trị cắt) | 69 | 1.758 | 1.470 giờ chạy/năm | Bộ đếm giờ phát tia |
| Cắt laser – bán thêm giờ dư | — | 3.464 | 289 (cả nhóm) | 3.464 | 1.540 giờ | Hóa đơn dịch vụ cắt (nhân viên kinh doanh và vận hành laser cùng chịu) |
| Chấn – đột – laser ống | 2 | 1.936 | 81 | 1.029 | 1.165 giờ chấn/năm | Phiếu công đoạn |
| Hàn | 4 | 2.406 | 50 | 1.278 | ~2.018 giờ hàn/người/năm | Phiếu công đoạn theo đơn |
| Hoàn thiện – lắp ráp – mài | 5 | 2.205 | 37 | 1.171 | ~1.973 giờ/người/năm | Phiếu công đoạn theo đơn |
| Kỹ thuật – thiết kế | 2 | 1.446 | 60 | 768 | ~1.150 báo giá/người/năm | Báo giá, bản vẽ đúng hạn |
| Hỗ trợ | 6 | — | — | — | Lương hỗ trợ ≤ 4,9% doanh thu | Chi phí trên doanh thu |

Gợi ý giao chỉ tiêu theo hai lớp:
- **Doanh thu:** Giám đốc và nhân viên kinh doanh nhận chỉ tiêu doanh thu.
- **Giờ công đoạn và giá trị khâu:** thợ và vận hành máy nhận chỉ tiêu theo phiếu công đoạn. Muốn đo được thì mỗi đơn cần phiếu công đoạn ghi giờ từng khâu. Đây cũng là dữ liệu để thay định mức giả định bằng số thật.

## 6. Diện tích (sheet `DienTich`, số đo máy là ước tính)

| | CN1 | CN2 |
|---|---:|---:|
| Diện tích xưởng | 1.000 m² | 1.000 m² (cộng 500 m² kho bãi ngoài trời) |
| Văn phòng; vùng máy; kho; bán thành phẩm (m²) | 150; 230; 60; 80 | 20; 180; 120; 80 |
| Lối đi, PCCC 20% (m²) | 200 | 200 |
| **Còn lại cho chỗ hàn, hoàn thiện** | **280 m² → ~18 chỗ** | **400 m² → ~25 chỗ** |
| Cơ cấu cần (65% làm tại CN1, 35% tại CN2) | 6 chỗ | 3 chỗ |
| Người làm thường xuyên; m² xưởng/người | 22; ~45 m² | 5; ~200 m² |

Kết luận:
- **Diện tích không giới hạn số người.** Mật độ ở cả hai xưởng còn xa mức tối thiểu 3,7 m²/người.
- Ràng buộc thật nằm ở ba chỗ: số bàn hàn và máy hàn, chỗ để bán thành phẩm, và đường đi của tấm lớn.
- CN2 đang rộng nhưng ít người. Nên chuyển việc hàn kết cấu lớn, bồn, khung sang CN2 để giảm vận chuyển hai chiều, rồi điều chỉnh tỷ lệ 35% trong `GiaDinh`.
- Mặt bằng hiện chịu được khoảng **2–3 lần doanh thu** trước khi phải đầu tư thêm chỗ: khoảng 43 chỗ hàn, hoàn thiện có thể bố trí so với 9 chỗ cần.

## 7. Cơ cấu v0.3

| Khối | Phương án A – 27 người | Phương án B – 25 người |
|---|---|---|
| Quản lý | Giám đốc, quản đốc | như A |
| Gián tiếp | Kỹ thuật 2, QC 1, kế hoạch – vật tư 1, kế toán 1, HCNS – thủ quỹ 1, lái xe 1 | Không có lái xe (thuê ngoài vận chuyển) |
| Kinh doanh | 3 | 2 (Giám đốc giữ 50% doanh thu) |
| Trực tiếp | Laser 2, phụ máy 2, chấn – đột – ống 2, hàn 4, hoàn thiện 5 = 15 | như A |
| Quỹ lương TB / hòa vốn có chi phí cố định ví dụ / lãi ở 32 tỷ | 6,86 tỷ / 25,9 tỷ / 2,4 tỷ | 6,49 tỷ / 25,7 tỷ / 2,5 tỷ (đã cộng 25 tr/tháng thuê vận chuyển) |

## 8. Cách đối chiếu với quỹ lương hiện tại (sheet `DoiChieuQL`)

1. Sao file sang thư mục `03` trước khi nhập số thật, vì đây là dữ liệu lương.
2. Với mỗi vị trí mô hình, nhập số người hiện có và **tổng lương tháng của cả nhóm**. Bảng tự tính chênh lệch số người, lương bình quân hiện tại so với mô hình, và % chênh.
3. Người hiện tại đang kiêm nhiều việc thì ghi vào cột ghi chú. Vị trí hiện có mà mô hình không có thì ghi vào 3 dòng cuối.
4. Nhập tổng quỹ lương năm và lợi nhuận năm gần nhất vào `HieuChinh15`, rồi chuyển `nguon_bien` sang 2 để hòa vốn và mục tiêu tính theo biên thật.

## 9. Điểm yếu còn lại

1. Tỷ trọng giá trị từng khâu là ước tính của người lập. Nó quyết định phần doanh thu tạo ra của từng vị trí. Cần 5–10 đơn điển hình có phiếu công đoạn để hiệu chỉnh.
2. Giá trị giờ laser (2,25 tr/giờ) dựa trên giá cắt thị trường cộng với tốc độ cắt giả định. Nếu tốc độ thực là 300 m/giờ thay vì 500, nhu cầu giờ laser tăng khoảng 67%.
3. Chi phí cố định, quỹ lương hiện tại, lợi nhuận hiện tại đều đang là số ví dụ, nên phần hiệu chỉnh 15 tỷ chỉ minh họa cách tính.
4. Bố trí người vận hành laser vẫn theo máy (1 người/máy). Ở 15 tỷ, laser chỉ chạy khoảng 23% năng lực, nên phần lớn thời gian người vận hành là thời gian chờ nếu không bán thêm dịch vụ cắt.
5. Chuẩn FMA là số của Mỹ, chỉ dùng để so hướng, không dùng làm mục tiêu tuyệt đối.
6. Doanh thu tăng hơn 2 lần đòi hỏi năng lực bán hàng. Mô hình không kiểm được thị trường.

## Việc cần xác nhận

- Giám đốc điền 10 mục ở sheet `CanCungCap`, ưu tiên: quỹ lương và lợi nhuận hiện tại; tỷ lệ vật tư 5–10 đơn điển hình; chi phí cố định; bộ đếm giờ phát tia của 2 máy laser.
- Chọn phương án A hay B. Quyết định có lập mảng "dịch vụ cắt laser thuê" thành chỉ tiêu riêng để khai thác 1.540 giờ dư hay không.
- Rà soát độc lập trước khi dùng cho kế hoạch tuyển dụng hoặc quy chế lương. Khi đã chốt, ghi vào Nhật ký quyết định.

Nguồn: xem sheet `Nguon` và `LuongTT` trong bảng tính.
