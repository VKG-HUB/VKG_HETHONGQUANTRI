# [HTQT·NS] R3b – Rà soát độc lập bản nháp đổi cơ cấu ban giám đốc (lệnh Giám đốc 22/11/2026)

Phiên bản v0.1 – 22/11/2026 · Người rà soát: phiên R3, **không tham gia soạn** · Chỉ báo cáo, không sửa file nguồn (HR-00b sửa theo kết quả).
**Đây là rà soát hỗ trợ, không thay ý kiến luật sư.**

**Căn cứ dùng để rà:**
- Lệnh gốc: `00_TONG QUAN\HR-00_LenhGD_DoiCoCauBanGD_22-11.md`, gồm việc 1–9, mục "Không được" và "Tiêu chí đạt".
- Skill: đọc thẳng file `00_TONG QUAN\02_SKILLS\SKILL_vkg-hr-ra-soat-chat-luong.md` **v1.3** và `SKILL_vkg-hr-ra-soat-phap-ly.md` **v1.4**. Bản skill trong tài khoản là v1.1, đã cũ (còn quy tắc "không dùng 144/46"), nên không dùng.
- Quy tắc trình bày: quy ước 3 bản và R4-25 (`RA_SOAT\R4_G7G10_RaSoat.md` dòng 232, 255).
- Đối chiếu: các kết luận R3 trước (`R3_G3G6_RaSoat.md`) và hồ sơ chung mục 8 (thời gian báo giá).

**File đã rà** (tất cả dưới `VKG_HR OFFICER\`, sửa ngày 22/11 từ 04:37 đến 04:42):

| Viết tắt | File |
|---|---|
| ST-04 | `06_NOI QUY CHINH SACH\VKG_HR_ST-04_SoDoToChuc_ChucDanh_TrachNhiem_v0.4_2026-11.md` (422 dòng) và .pdf (16 trang) |
| UQ | `06_NOI QUY CHINH SACH\VKG_HR_G3_MauGiayUyQuyenPGD_v0.2_2026-11.md` và .pdf |
| KD | `01_TUYEN DUNG\02_MO TA CONG VIEC (JD)\VKG_HR_JD-PGD-KD_PhoGiamDocKinhDoanh_v0.1_2026-11.md` và .pdf |
| SX | `01_TUYEN DUNG\02_MO TA CONG VIEC (JD)\VKG_HR_JD-PGD-SX_PhoGiamDocSanXuat_v0.1_2026-11.md` và .pdf |
| GD | `01_TUYEN DUNG\02_MO TA CONG VIEC (JD)\VKG_HR_JD-GD_GiamDoc_v0.3_2026-11.md` và .pdf |

**Cách kiểm:**
- Đọc toàn văn .md.
- Ma trận 5.1, 5.2, 5.4: đếm chữ Q từng dòng bằng máy.
- PDF: đọc chữ bằng pypdf; xem hình ST-04 trang 9, 10 (ma trận 12 cột).
- Không chạy Word/Excel. Không mở thư mục giấy tờ pháp lý.

---

## 1. Kết quả theo 5 trọng tâm HR-00 giao

| # | Trọng tâm | Kết quả | Tóm tắt |
|---|---|---|---|
| 1 | Ma trận 5.1–5.4: mỗi dòng một Q; không ai vừa duyệt mua vừa nhận hàng; QC CN2 không tự kiểm mức A | **Đạt có điều kiện** | Đếm máy: 35 dòng (A1–A8, P1–P9 gồm P3a/b, P7b, P8a/b, khắc phục lỗi lặp lại, C0–C13), mỗi dòng đúng 1 Q. P3a, P3b có Q chuyển từ GĐ sang TKT theo thời điểm – chấp nhận được. P4: PSX duyệt mua, người giữ kho hoặc ĐT nhận; ST-04 dòng 219 ghi "người duyệt mua không nhận hàng". QC CN2 không tự kiểm mức A (dòng 165, 177). **Còn lại:** dòng P7b chỉ có Q cho mức nặng (S-03); không có cột người giữ kho (S-04); **giấy ủy quyền mở lại khả năng một người vừa ký mua vừa ký nhận hàng (U-01, Cao)** |
| 2 | KPI, tỷ trọng JD không có số tự đặt | **Chưa đạt** | Tỷ trọng nhiệm vụ và KPI ở KD, SX đều là số do nhóm tự đề xuất, có ghi [CẦN XÁC NHẬN]. Nhưng KD chỉ có 3 KPI (file 03 yêu cầu 5–7), KPI "báo cáo tuần" nặng 30%, và ghi "chưa có mốc báo giá" trong khi hồ sơ chung có mốc 4 giờ (K-01, K-02, K-03). Xem cách xử lý đề xuất ở K-03 |
| 3 | Giấy ủy quyền: phạm vi, thẩm quyền Luật DN, ký ủy quyền trước quyết định bổ nhiệm | **Đạt có điều kiện** | Thời hạn, không ủy quyền lại, không gồm văn bản nhân sự, cách ký: đạt. Cần sửa: U-01 (nhận hàng nhà cung cấp, mua vào), U-02 (dẫn QĐ-007 còn nội dung cũ), U-03 (ký trước quyết định: R3 nêu ý kiến sơ bộ, chờ LS5) |
| 4 | Chỗ còn "Phó Giám đốc" cũ trong ST-04 | **Đạt phần lớn** | Mục 1 (hiện trạng) giữ "Phó Giám đốc" là đúng, vì đang tả việc hiện có. Còn 3 chỗ chung chung cần ghi rõ PKD hay PSX: dòng 82, 304, 364 (S-07) |
| 5 | Quy tắc 3 bản và R4-25 | **Đạt có điều kiện** | 5/5 PDF có dòng "BẢN NHÁP TRÌNH DUYỆT – CHƯA KÝ" và không in phần nội bộ (kiểm máy). Còn sót trong thân: câu "đánh giá viên đang đối chiếu" (SX dòng 9, GD dòng 9 – có cả trên PDF); "phiếu A1, A2, A3", "ISO-01", "nhóm NS" (ST-04 dòng 17, 22, 28, 184); ô "Kiểm: Đại diện ISO" (R-01) |

## 2. Bảng vấn đề

Mức: **Cao** – sửa trước khi trình · **TB** – sửa trong lượt này · **Thấp** – sửa khi tiện.
Nguồn tra luật: **[gốc]** đã đọc toàn văn điều (R3, 14–15/11/2026) · **[chưa tra]** theo hiểu biết, chưa đọc lại văn bản gốc.

### 2.1 ST-04 v0.4

| STT | File, dòng | Vấn đề | Căn cứ | Mức | Đề xuất sửa |
|---|---|---|---|---|---|
| S-01 | ST-04 dòng 43; PDF trang 2 | Chưa có hình sơ đồ, chỉ có chỗ để trống "[Hình sơ đồ tổ chức – Giám đốc dán tại đây]". Lệnh yêu cầu "hình sơ đồ khớp bảng chữ"; ảnh cũ trên artifact chưa có hai Phó Giám đốc. Bản trình hiện không có hình | Lệnh 22/11, tiêu chí đạt; ISO 9001 điều 5.3 | TB | Vẽ lại sơ đồ theo bảng mục 2 v0.4 (hai Phó Giám đốc, người giữ kho, trụ sở chính) rồi chèn vào Word trước khi trình. Nếu chưa kịp: ghi rõ trong tờ trình là thiếu hình |
| S-02 | ST-04 dòng 13, 55, 116 | Ghi "chuyển về kế toán trưởng của công ty **khi người đó có chứng chỉ**". Chưa đủ: Luật Kế toán Đ.54 k.1 còn đòi trình độ kế toán từ trung cấp (điểm b) và thời gian làm kế toán thực tế ≥ 2 năm nếu đại học, ≥ 3 năm nếu trung cấp, cao đẳng (điểm d). Có chứng chỉ mà thiếu thời gian thì vẫn chưa bổ nhiệm được | Luật Kế toán 2015 Đ.54 k.1 **[gốc]**; NĐ 174/2016 Đ.21 k.1 **[gốc]** | TB | Thay "khi có chứng chỉ" bằng "khi đủ tiêu chuẩn Luật Kế toán Đ.54 k.1 (trình độ, chứng chỉ bồi dưỡng kế toán trưởng, thời gian làm kế toán thực tế)". Người được cử học nên đã đủ thời gian thực tế, nếu không sẽ phải chờ thêm |
| S-03 | ST-04 dòng 213 (P7b), 219, 285 | P7b chỉ có Q cho **mức nặng** (Giám đốc). Hàng lỗi mức nhẹ chưa ai quyết: trưởng kỹ thuật "có thể" quyết khi có QT hàng lỗi, mà trưởng kỹ thuật 01/2027 mới giao | ISO 9001 điều 5.3, 8.7; tiêu chí "mỗi dòng đúng một Q" | TB | Ô GĐ: "Q (mọi mức đến khi có trưởng kỹ thuật và QT hàng lỗi; sau đó: mức nặng)". Ô TKT: "Q mức nhẹ khi đã giao" |
| S-04 | ST-04 dòng 13 (ký hiệu KHO), 188–250 (ma trận), 209 (P4) | Có ký hiệu KHO nhưng ma trận không có cột người giữ kho. Ai nhận hàng chỉ đọc được ở ô ĐT ("nhận hàng khi chưa có người giữ kho") và ghi chú dòng 219, nên không thấy ngay "người duyệt mua ≠ người nhận" | Lệnh việc 3 (mua hàng tách ba người); ISO 9001 điều 8.4 | TB | Thêm cột KHO ở 5.2 (P4: "L (nhận, kiểm hàng)"; P8a: "L (xuất kho)") và 5.4 (C7). Bảng đã 12 cột, nếu chật thì ghép thành "ĐT, KHO" |
| S-05 | ST-04 dòng 279 ("sau QĐ-007"), 261 | Dẫn QĐ-007 cho Phó Giám đốc Kinh doanh, nhưng QĐ-007 v0.2 vẫn là "bổ nhiệm Phó Giám đốc" với nhiệm vụ cũ (mua vật tư, kế hoạch sản xuất, PCCC). Ký QĐ-007 hiện tại thì trái với ST-04 v0.4 | Lệnh việc 11 (danh sách tài liệu bị ảnh hưởng) | TB | HR-00 đưa QĐ-007 vào danh sách phải sửa trước khi trình: tên "bổ nhiệm Phó Giám đốc Kinh doanh"; Điều 2 theo JD-PGD-KD; Điều 3 theo UQ v0.2. Mẫu nghị quyết Điều 3 cũng cần nói rõ là Phó Giám đốc Kinh doanh |
| S-06 | ST-04 dòng 84 (bảng 2c, cột "cốt lõi") | Ghi "Tuyển, bổ nhiệm, lương, kỷ luật" là cốt lõi của Giám đốc, không có chữ "trừ" như mục 7 (dòng 278). Bổ nhiệm, lương của kế toán trưởng và người quản lý do Điều lệ giao thuộc Hội đồng thành viên | Luật DN Đ.55 k.2 đ, e; Đ.63 k.2 đ **[gốc]** | Thấp | Thêm "(trừ chức danh thuộc Hội đồng thành viên)" |
| S-07 | ST-04 dòng 82, 304, 364 | Còn "Phó Giám đốc" chung chung: "hợp đồng lớn (vượt mức ủy quyền của Phó Giám đốc)"; "trưởng kỹ thuật báo cáo GĐ hay Phó Giám đốc"; "X9 Phạm vi điều hành của PGĐ" (dòng 364 ở phần nội bộ) | Trọng tâm 4 | Thấp | Dòng 82: "của Phó Giám đốc Kinh doanh". Dòng 304: "GĐ hay Phó Giám đốc Sản xuất". Dòng 364: gộp vào câu 10, 11 |
| S-08 | ST-04 dòng 50, 52, 98 | "Giám đốc kiêm tạm Phó Giám đốc Sản xuất": về pháp lý Giám đốc không thể là cấp phó của chính mình. Ý đúng là Giám đốc trực tiếp làm phần việc của vị trí này | Luật DN Đ.63 **[gốc]**; tiêu chí C1 | Thấp | Thêm 1 câu ở mục 2c: "'Giám đốc kiêm' nghĩa là Giám đốc trực tiếp làm các việc của vị trí này; không ra quyết định bổ nhiệm Giám đốc làm Phó Giám đốc" |
| S-09 | ST-04 dòng 52 | Ô Phó Giám đốc Sản xuất gắn [CẦN XÁC NHẬN] cho cả dòng, kể cả phần Giám đốc đã quyết ("sản xuất, kế hoạch, điều phối 2 xưởng"). Đúng ra chỉ phần đề xuất (duyệt mua, giao hàng, bảo trì, PCCC) mới cần nhãn | Lệnh: phân biệt QĐ và ĐX | Thấp | Tách: "kế hoạch, lệnh sản xuất, điều phối 2 xưởng (Giám đốc đã quyết 22/11); duyệt mua vật tư, giao hàng, bảo trì, PCCC [đề xuất, CẦN XÁC NHẬN]" |
| S-10 | ST-04 phần nội bộ dòng 356 (câu cho luật sư) | Câu "kế toán trưởng của đơn vị dịch vụ có thay được kế toán trưởng của công ty không" đã có câu trả lời trong NĐ 174/2016 Đ.22: được thuê dịch vụ để làm kế toán trưởng; người được thuê phải đạt tiêu chuẩn Đ.21 (k.3); người đại diện theo pháp luật chịu trách nhiệm về việc thuê (k.5) | NĐ 174/2016 Đ.22 k.1, 3, 5 **[gốc]** | Thấp | Bỏ câu này khỏi gói luật sư; ghi căn cứ Đ.22 vào mục 3 dòng 116. Hợp đồng dịch vụ nên ghi rõ tên người làm kế toán trưởng và chứng chỉ của người đó |
| S-11 | ST-04 PDF trang 9–12 | Ma trận 12 cột, cột "Việc" hẹp, chữ xuống dòng từng từ (P4, P7b mỗi ô 10–20 dòng). Vẫn đọc được nhưng khó | Tiêu chí C5 | Thấp | Đặt trang ma trận nằm ngang, hoặc chuyển ghi chú dài trong ô (P4, P7b) xuống dưới bảng |

### 2.2 Mẫu giấy ủy quyền v0.2

| STT | File, dòng | Vấn đề | Căn cứ | Mức | Đề xuất sửa |
|---|---|---|---|---|---|
| U-01 | UQ dòng 17 (khoản 1), 19 (khoản 3) | Khoản 1 cho Phó Giám đốc Kinh doanh ký "biên bản nghiệm thu, biên bản giao nhận với Quý khách, **nhà cung cấp**". Biên bản với nhà cung cấp chính là ký nhận hàng mua vào. Nếu Giám đốc giữ khoản 3 (Phó Giám đốc Kinh doanh còn ký hợp đồng mua vào) thì một người vừa ký mua vừa ký nhận hàng – trái tiêu chí đạt của lệnh và trái ST-04 dòng 219, 280. Ngay cả khi bỏ khoản 3, nhận hàng nhà cung cấp cũng không còn là việc của vị trí kinh doanh | Lệnh việc 3, tiêu chí đạt; ST-04 mục 5.2 P4 | **Cao** | Khoản 1 chỉ giữ "với Quý khách". Thêm 1 câu ở Điều 2: "không ký biên bản giao nhận, nghiệm thu hàng mua vào". Nếu giữ khoản 3: chỉ ký hợp đồng mua **đã được Phó Giám đốc Sản xuất (hiện Giám đốc) duyệt**, và không nhận hàng |
| U-02 | UQ dòng 10 | Dẫn "Phó Giám đốc Kinh doanh (theo Quyết định số VKG/HR/QĐ-007/2026)", nhưng QĐ-007 v0.2 vẫn là bổ nhiệm "Phó Giám đốc" với nhiệm vụ cũ (xem S-05) | Tiêu chí C4 | TB | Sửa cùng QĐ-007. Nếu ký giấy ủy quyền trước quyết định (U-03): ghi họ tên, "người lao động của Công ty", bỏ chức danh và số QĐ |
| U-03 | UQ dòng 63 (phần nội bộ); gói luật sư LS5 việc 11 | Ký giấy ủy quyền trước quyết định bổ nhiệm. **Ý kiến sơ bộ của R3:** được. Ủy quyền là việc công ty (qua người đại diện theo pháp luật) giao cho một cá nhân xác lập giao dịch; luật không đòi người được ủy quyền phải có chức vụ. Rủi ro chỉ ở cách ghi: trước khi có quyết định, không được ghi "Phó Giám đốc Kinh doanh" trên giấy và trên hợp đồng, vì đối tác có thể hiểu sai thẩm quyền. Hạn mức, thời hạn vẫn theo giấy | BLDS 2015 Đ.138 (đại diện theo ủy quyền; pháp nhân ủy quyền cho cá nhân) **[chưa tra lần này]**; Đ.140 **[gốc]**; Luật DN Đ.63 k.2 e **[gốc]** | TB | Giữ câu ở LS5 để luật sư xác nhận. Soạn sẵn 2 câu cho dòng 10 và Điều 5: (a) trước quyết định: "Ông/Bà …, người lao động của Công ty"; (b) sau quyết định: "Phó Giám đốc Kinh doanh (theo Quyết định số …)" |
| U-04 | UQ dòng 35 (Điều 6) | Điều công nhận giao dịch cũ ghi "hợp đồng mua bán không quá 100 triệu" – đúng, vì trước đây người này ký cả mua và bán. Nên nói rõ để khỏi hiểu là cấp lại quyền mua | Tiêu chí C4 | Thấp | Thêm "(ký trước ngày giấy này có hiệu lực, theo phạm vi cũ)" |
| U-05 | UQ Điều 1, 2 | Chưa loại trừ hợp đồng với người có liên quan (thành viên Hội đồng thành viên, người quản lý, người thân của họ). Các hợp đồng này có thể cần Hội đồng thành viên chấp thuận dù dưới 100 triệu | Luật DN Đ.67 **[chưa tra]** | Thấp | Thêm vào Điều 2: "hợp đồng với người có liên quan thuộc trường hợp phải được Hội đồng thành viên chấp thuận theo Luật Doanh nghiệp" |

### 2.3 JD-PGD-KD v0.1, JD-PGD-SX v0.1, JD-GD v0.3

| STT | File, dòng | Vấn đề | Căn cứ | Mức | Đề xuất sửa |
|---|---|---|---|---|---|
| K-01 | KD dòng 66, 71; KTTK nhiệm vụ 1 | Ghi "hồ sơ hiện chưa có mốc" cho KPI báo giá đúng hạn. **Sai:** hồ sơ chung mục 8 có mốc Giám đốc đã xác nhận – đơn cắt, chấn báo giá trong **4 giờ làm việc**; đơn sản xuất, dự án liên hệ lại trong 04 giờ làm việc (liên hệ lại không phải đã gửi báo giá). JD-KTTK đang dùng mốc 4 giờ | Hồ sơ chung mục 8; tiêu chí C2, C4 | TB | KPI 2: "đơn cắt, chấn: báo giá trong 4 giờ làm việc; đơn sản xuất: liên hệ lại trong 4 giờ làm việc (theo chính sách đã xác nhận)". Bỏ câu "chưa có mốc". Ghi rõ ai chịu KPI này khi kỹ thuật soạn báo giá còn Phó Giám đốc Kinh doanh gửi (tránh tính trùng với JD-KTTK) |
| K-02 | KD dòng 64–72 | Chỉ 3 KPI; file 03 mục 2 yêu cầu 5–7 KPI chính. Lệnh cũng không cho tự đặt số mới. Hai yêu cầu này cần được hòa giải | File 03 mục 2; lệnh việc 8 | TB | Không thêm chỉ tiêu mới; thêm KPI lấy từ chỉ số đã có trong hồ sơ: (4) M1 giao đúng hẹn – phần "hẹn đúng với xác nhận của xưởng"; (5) tỷ lệ đơn có xác nhận DH-01 trước khi sản xuất. Chỉ tiêu để [CẦN XÁC NHẬN – chốt cuối 03/2027 theo ST-05]. Nếu không thêm được, ghi rõ "ngoại lệ file 03: chưa đủ 5 KPI vì chưa có số liệu" |
| K-03 | KD dòng 33, 37–41, 70–72; SX dòng 35, 39–45, 76–80 | Tỷ trọng nhiệm vụ (KD 25/30/15/20/10; SX 30/20/15/15/5/10/5) và tỷ trọng KPI (KD 40/30/30; SX 30/25/20/10/15) là số tự đề xuất, có nhãn [CẦN XÁC NHẬN] nhưng không có nguồn. Riêng KD: KPI "báo Giám đốc danh sách hợp đồng hằng tuần" nặng **30%** và nhiệm vụ này chiếm 10% thời gian – quá lớn cho một việc nộp danh sách. Việc này lại vẫn là đề xuất của đánh giá viên, Giám đốc chưa quyết | Lệnh việc 8 ("không tự đặt con số chưa có trong hồ sơ"); file 03 mục 2 | TB | (a) Giữ cột tỷ trọng nhưng ghi chú cùng một kiểu ở cả hai JD: "chia lại từ JD-PGD v0.2 đã rà soát, chờ Giám đốc chốt" (SX đã có nguồn này; KD chưa). (b) KD: KPI báo cáo tuần chuyển thành điều kiện, không tính điểm, hoặc ≤ 10%; nhiệm vụ 5 gộp vào nhiệm vụ 2. (c) Không đưa số mới chưa có ở JD-PGD v0.2 hay ST-05 |
| K-04 | SX dòng 27 (dòng "Ủy quyền ký"), dòng 41 | "Duyệt mua" là quyết định nội bộ, không phải ủy quyền ký với bên ngoài. Chưa rõ ai **ký đơn đặt hàng, hợp đồng mua** với nhà cung cấp: Giám đốc, Phó Giám đốc Sản xuất (khi có giấy ủy quyền riêng) hay Phó Giám đốc Kinh doanh (khoản 3 UQ) | Luật DN Đ.63 k.2 e **[gốc]**; ST-04 mục 7 dòng 280 | TB | Tách 2 dòng: "Duyệt mua (nội bộ): trong hạn mức [CẦN XÁC NHẬN]" và "Ký hợp đồng mua với nhà cung cấp: Giám đốc; khi có Phó Giám đốc Sản xuất: theo giấy ủy quyền riêng [CẦN XÁC NHẬN]". Khớp với U-01 |
| K-05 | SX dòng 9; GD dòng 9 (cả trên PDF) | Thân văn bản có câu "đánh giá viên đang đối chiếu. Chưa ký khi chưa hoàn tất" – nói về quy trình làm việc nội bộ, người đọc bản trình không hiểu | R4-25; quy ước 3 bản | Thấp | Thay bằng "Một số căn cứ pháp lý chưa đối chiếu nguyên văn; không ký trước khi đối chiếu xong", hoặc chuyển xuống phần nội bộ |
| K-06 | GD dòng 12 | Còn "[CẦN ĐỐI CHIẾU bản sửa đổi 2025]" cho Luật DN Đ.63. R3 (14/11) đã ghi: Luật 76/2025/QH15 không sửa Đ.55, Đ.63 – nguồn là bài viết LuatVietnam, chưa đọc toàn văn | `R3_G3G6_RaSoat.md` mục 2; ST-04 dòng 10 đã ghi bản sửa đổi | Thấp | Ghi như ST-04: "Luật DN 59/2020/QH14 (sửa đổi bởi Luật 03/2022/QH15, 76/2025/QH15) Đ.63 k.2"; bỏ nhãn |
| K-07 | GD dòng 34–44 | Tỷ trọng nhiệm vụ của Giám đốc chỉ đúng "khi chưa kiêm việc nào", trong khi hiện tại Giám đốc đang kiêm cả vị trí Phó Giám đốc Sản xuất (một vị trí làm cả ngày) và trưởng kỹ thuật. Giám đốc yêu cầu "để tôi biết mình nên đóng vai trò gì cốt lõi", nhưng JD không cho thấy phần kiêm tạm chiếm bao nhiêu thời gian | Lệnh việc 4, nguyên văn Giám đốc | TB | Không đặt số mới. Thêm câu: "Hiện Giám đốc kiêm toàn bộ việc của Phó Giám đốc Sản xuất (JD-PGD-SX) – phần kiêm tạm chiếm phần lớn thời gian; tỷ trọng chốt sau 1 tháng Giám đốc ghi nhận thời gian thực tế [CẦN XÁC NHẬN]". Ở mục 3b, xếp việc kiêm theo thứ tự nên giao đi trước |
| K-08 | KD dòng 25; UQ dòng 17 | Phạm vi ký trong JD-PGD-KD không có "biên bản giao nhận", trong khi giấy ủy quyền có (chờ xác nhận). Hai file lệch nhau | Tiêu chí C4 | Thấp | Sửa cùng U-01 |
| K-09 | GD dòng 97; SX dòng 96 | "Kỹ thuật, kế toán báo cáo Giám đốc hay **PGĐ**" chưa nói rõ Phó Giám đốc nào. SX câu 3 hỏi lại một việc ST-04 đã ghi (ST-04 dòng 74) | Trọng tâm 4 | Thấp | Ghi rõ PKD hay PSX; gộp câu hỏi với ST-04 câu 4 |
| K-10 | KD dòng 70 (KPI 1: M4 nặng 40%) | M4 đếm mọi phản ánh, gồm cả giao trễ và hàng lỗi do xưởng gây ra. Gắn 40% cho vị trí kinh doanh nghĩa là chấm người kinh doanh theo lỗi của xưởng | ST-05 v0.4 M4; KPI-SX nguyên tắc không chấm lỗi người khác | Thấp | KPI 1 đổi thành "phản ánh được ghi sổ và trả lời Quý khách đúng hạn" (việc của vị trí này); M4 toàn công ty để theo dõi |

### 2.4 Chung

| STT | File, dòng | Vấn đề | Căn cứ | Mức | Đề xuất sửa |
|---|---|---|---|---|---|
| R-01 | ST-04 dòng 5; KD, SX, GD dòng 5 | Ô "Kiểm: Đại diện ISO" là chỗ in. Đại diện ISO chưa được cử và chưa kiểm các bản này | R4-22 (a) | Thấp | Ghi "Kiểm: —" ở bản trình; điền chức danh người kiểm khi ký |
| R-02 | ST-04 dòng 17, 22, 28, 184 | Thân còn mã nội bộ: "phiếu A1, A2, A3", "ISO-01", "nhóm NS" | R4-25 | Thấp | "phiếu Giám đốc trả lời ngày 02/11/2026", "bảng khoảng cách ISO (12/11/2026)", "bộ phận nhân sự" |
| R-03 | Mọi file, dòng "Nơi làm việc" | Đúng theo HT-020, HT-021: CN1 là Chi nhánh -002 ở 144/46 (nay là 42A); CN2 là Địa điểm kinh doanh 001 mã 00001; không quốc hiệu; không tên người trong ST-04 và JD (UQ để trống tên) | HT-016, HT-020, HT-021; lệnh mục "Không được" | — | **Đạt**, không phải sửa |

## 3. Bảng chấm C1–C7

| Tiêu chí | ST-04 v0.4 | Giấy ủy quyền v0.2 | JD-PGD-KD | JD-PGD-SX | JD-GD v0.3 |
|---|---|---|---|---|---|
| C1 Đúng pháp luật | Đạt có điều kiện (S-02, S-06) | Đạt có điều kiện (U-01, U-03, U-05) | Đạt | Đạt có điều kiện (K-04) | Đạt |
| C2 Đúng thực tế VKG | Đạt | Đạt | Chưa đạt (K-01) | Đạt | Chưa đạt (K-07) |
| C3 Áp dụng được ngay | Chưa đạt (S-01, S-03, S-05) | Chưa đạt (U-01, U-02) | Đạt | Đạt có điều kiện (K-04) | Đạt |
| C4 Nhất quán | Đạt có điều kiện (S-04, S-07) | Chưa đạt (U-02, K-08) | Chưa đạt (K-08) | Đạt | Đạt có điều kiện (K-09) |
| C5 Đúng thể thức | Đạt có điều kiện (R-01, R-02, S-11) | Đạt | Đạt có điều kiện (R-01) | Đạt có điều kiện (K-05) | Đạt có điều kiện (K-05) |
| C6 Bảo mật | Đạt | Đạt (giấy tờ tùy thân điền tay) | Đạt | Đạt | Đạt |
| C7 Minh bạch giả định | Đạt | Đạt | Chưa đạt (K-03: tỷ trọng không có nguồn) | Đạt | Đạt |
| Cấu trúc JD (file 03) | — | — | Chưa đạt (K-02: 3 KPI) | Đạt | Đạt (KPI do Hội đồng thành viên quyết) |

## 4. Kết luận

| Tài liệu | Chất lượng | Pháp lý | Phải sửa trước khi trình |
|---|---|---|---|
| ST-04 v0.4 | **Cần sửa rồi trình** | **Đạt có điều kiện** | S-01 (hình sơ đồ), S-02, S-03, S-04, S-05 |
| Mẫu giấy ủy quyền v0.2 | **Cần sửa rồi trình** | **Đạt có điều kiện** | U-01 (Cao), U-02, U-03 |
| JD-PGD-KD v0.1 | **Cần sửa rồi trình** | **Đạt** | K-01, K-02, K-03 |
| JD-PGD-SX v0.1 | **Cần sửa rồi trình** (nhẹ) | **Đạt có điều kiện** | K-04 |
| JD-GD v0.3 | **Cần sửa rồi trình** (nhẹ) | **Đạt** | K-07 |

**Đếm:** 1 Cao (U-01), 12 TB (S-01 → S-05, U-02, U-03, K-01 → K-04, K-07), 15 Thấp.

**Điểm còn chặn:**
1. U-01: giấy ủy quyền cho người làm kinh doanh ký nhận hàng của nhà cung cấp.
2. S-01: chưa có hình sơ đồ.
3. S-05, U-02: QĐ-007 còn nội dung Phó Giám đốc cũ.

Chặn **ký**, không chặn trình: Điều lệ và nghị quyết Hội đồng thành viên (cho cả hai Phó Giám đốc); câu LS5 (ký ủy quyền trước quyết định).

**Ngoài phạm vi lần này** (chưa rà): kế hoạch tuyển dụng, định biên 26/27 (việc 10 của HR-00); danh sách tài liệu dẫn "Phó Giám đốc" (việc 11). Nhắc lại các file R3 thấy phải sửa theo: QĐ-007, mẫu nghị quyết Điều 3, lộ trình bổ nhiệm, JD-DTSX (báo cáo cho ai), JD-KN, mẫu giao nhiệm vụ.

## Lịch sử

| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 22/11/2026 | Rà soát độc lập bản nháp đổi cơ cấu ban giám đốc (ST-04 v0.4, giấy ủy quyền v0.2, JD-PGD-KD, JD-PGD-SX, JD-GD v0.3) |
