# VKG_HR – HIỆN TRẠNG BHXH VÀ MỤC LỤC HỒ SƠ BHXH (cập nhật 2026-11-02)

> Phân hệ HR-02 · Nguồn: hồ sơ kế toán cung cấp ngày 2026-11-02 · Không chứa dữ liệu cá nhân (tên, CCCD, lương từng người lưu ở OneDrive).
> Từ khóa tra cứu: BHXH, bảo hiểm xã hội, TW4664L, C12-TS, kết quả đóng, nợ BHXH, danh sách tham gia, T2, giao việc kế toán.

## 1. Thông tin đơn vị tham gia BHXH
| Mục | Nội dung |
|---|---|
| Mã đơn vị BHXH | **TW4664L** |
| Cơ quan quản lý | BHXH cơ sở Bình Thạnh (30 Nguyễn Thiện Thuật, P. Bình Thạnh, TP.HCM; ĐT 028.35510125) |
| Địa chỉ đơn vị trên hồ sơ BHXH | Thông báo kết quả (mẫu C12-TS) còn ghi **144/46 Thống Nhất** (địa chỉ cũ); thông báo ngày 25 ghi 46 Huỳnh Đình Hai → cần điều chỉnh thông tin đơn vị |
| Lao động CN2 | Đóng chung mã đơn vị TW4664L (CN2 là địa điểm kinh doanh) |
| Số người đang tham gia | **13/17** (tháng 9/2026) → còn **4 người** chưa tham gia |
| Quỹ 4 loại bảo hiểm | BHXH (ÔĐ-TS, HT-TT), BHYT, BHTN, BHTNLĐ-BNN; tỷ lệ 32% đúng quy định |

## 2. Diễn biến 2026 (số tổng hợp cấp công ty)
| Tháng | Số LĐ | Quỹ lương đóng (đ) | Phải đóng (đ) | Ghi chú |
|---|---|---|---|---|
| 01 | 12 | 77.500.000 | 24.800.000 | Lãi chậm đóng 115.115 đ |
| 02 | 12 | 77.500.000 | 24.800.000 | |
| 03 | 14 | 89.500.000 | 28.640.000 | Tăng 2 |
| 04–06 | 15 | 95.500.000 | 30.560.000/tháng | Tăng 1 (tháng 4) |
| 07 | 16 | 101.500.000 | 32.480.000 | Tăng 1 |
| 08 | 15 | 95.500.000 | 30.560.000 | Giảm 1; điều chỉnh BHYT +270.000 đ |
| 09 | 13 | 83.500.000 | 26.720.000 | Giảm thêm 2 sau 25/08; lãi 12.365 đ; **nợ 23.432.365 đ hạn trước 01/11/2026** |
| 10 | — | — | — | Chưa có chứng từ |

Tổng phải đóng 01–09/2026: 259.680.000 đ. Lương đóng bình quân tháng 9: ~6,42 triệu đ/người (1,21 lần lương tối thiểu vùng I 5.310.000 đ).

## 3. Rủi ro chính (đánh giá lại 2026-11-02)
| # | Rủi ro | Mức |
|---|---|---|
| R1 | Nợ tháng 9 quá hạn 01/11/2026 nếu chưa nộp | Cao – gấp |
| R2 | Lương đóng có thể thấp hơn lương thực trả (13 người) – chờ đối chiếu H3 | Cao nếu xác nhận |
| R3 | 4 người chưa tham gia BHXH | Trung bình |
| R4 | HĐLĐ của 13 người chưa kiểm kê | Trung bình |
| R5 | 3 người nghỉ tháng 8–9 chưa có chứng từ | Thấp–trung bình |
| R6–R8 | Lãi chậm đóng lặp lại; địa chỉ đơn vị cũ; sai dữ liệu danh sách | Thấp |

Chi tiết và lộ trình: Docs "[HR-02] Hợp thức hóa HĐLĐ & BHXH – Đánh giá rủi ro và lộ trình (v0.2)".

## 4. Cơ chế giao việc kế toán (từ 2026-11-02)
- Kế toán **không dùng Claude**. Kênh làm việc duy nhất: sheet **GiaoViec_KeToan** trong Sổ theo dõi BHXH trên OneDrive.
- Kế toán cập nhật cột Trạng thái (Chưa làm / Đang làm / Xong / Vướng), Ngày xong, Kết quả, File chứng từ **trước 17h thứ Sáu hằng tuần**.
- 17 việc: 13 việc một lần (hạn 03/11 → 20/12/2026) và 4 việc định kỳ (lưu C12 ngày 05 hằng tháng; nộp tiền đúng hạn; báo tăng/giảm khi phát sinh; cập nhật sheet BatThuong).
- Giám đốc nhắc việc bằng email (bản nháp Gmail "[VKG-HR] Nhắc việc BHXH – HĐLĐ…", tạo 2026-11-02), gửi lại mỗi tuần.
- Khi kế toán đã cập nhật: Giám đốc báo Claude "kế toán đã cập nhật" → Claude đọc sổ, đánh giá lại rủi ro, cập nhật tài liệu và file này.

## 5. Mục lục hồ sơ BHXH (lưu OneDrive, không lưu trong Project)
Thư mục: `02_HO SO NHAN SU/04_BHXH/`
| File | Nội dung | Ghi chú |
|---|---|---|
| `VKG_HR_SoTheoDoiBHXH_v0.2_2026-11.xlsx` | Sổ theo dõi: **GiaoViec_KeToan**, số liệu theo tháng, danh sách 17 lao động (không CCCD), bảng bất thường | Có tên người lao động – bảo mật. Bản v0.1 chuyển `99_LUU TRU` |
| `02_DANH SACH THAM GIA/VKG_DanhSachThamGiaBHXH_KeToan_2026-11-02.xlsx` | Danh sách gốc của kế toán (13 người) | **Có CCCD** – chỉ Giám đốc, kế toán |
| `01_THONG BAO C12/2026/BHXH_TW4664L_C12-KetQua_2026-01.pdf` | Kết quả đóng tháng 01 | Mẫu C12-TS |
| `…/BHXH_TW4664L_C12-ThongBao_2026-02.pdf` | Thông báo tháng 02 (ngày 25/02) | |
| `…/BHXH_TW4664L_C12-KetQua_2026-03.pdf` → `…_2026-07.pdf` | Kết quả đóng tháng 03–07 | 5 file |
| `…/BHXH_TW4664L_C12-ThongBao_2026-08.pdf` | Thông báo tháng 08 (ngày 25/08) | Thiếu kết quả chính thức tháng 8 |
| `…/BHXH_TW4664L_C12-KetQua_2026-09.pdf` | Kết quả đóng tháng 09 | Nợ 23.432.365 đ |

Quy tắc đặt tên chứng từ BHXH: `BHXH_TW4664L_C12-<KetQua|ThongBao>_<YYYY-MM>.pdf`, lưu theo năm. Mỗi tháng thêm một dòng vào sheet BHXH_TheoThang của sổ theo dõi.

## 6. Đề xuất cập nhật bộ nền tảng (chờ Giám đốc duyệt theo file 04 mục 4.1)
- File 01 mục 5, dòng "Đóng BHXH": đổi "Chưa có" thành "Đã có đơn vị TW4664L; 13/17 người (09/2026)".
- File 01 mục 9 và mục 4.1: bỏ câu hỏi "số người đã đóng BHXH"; thêm "4 người chưa tham gia".
- Hai skill rà soát (`vkg-hr-ra-soat-chat-luong`, `vkg-hr-ra-soat-phap-ly`): cập nhật hiện trạng BHXH theo file 04 mục 8 "Đồng bộ skill".
