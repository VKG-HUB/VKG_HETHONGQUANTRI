# Kế hoạch bổ sung nhân sự theo mốc doanh thu (v0.4 – bản nháp, 23/11/2026)

- Phân hệ: 00 Tổng quan · Lưu: `00_TONG QUAN\DE_XUAT_CO_CAU_25`
- Bảng tính: `VKG_HR_MoHinhCoCau25_DocLap_v0.4_2026-11.xlsx`. Bản này giữ nguyên mọi số Giám đốc sửa trong v0.3 và thêm sheet **`KeHoachBoSung`**. File v0.3 của Giám đốc không bị ghi đè.
- Đơn vị: triệu đồng/năm, trừ khi ghi khác.

## 1. Tỷ trọng Giám đốc cập nhật và tác động

| Thay đổi | v0.3 (người lập) | Giám đốc sửa |
|---|---|---|
| Cơ cấu doanh thu: cắt thuê / kim loại tấm / thiết bị inox / bếp / thương mại | 8 / 42 / 25 / 15 / 10% | **8 / 12 / 70 / 5 / 5%** |
| Giá vốn hàng thương mại | 85% | 90% |
| Điện theo sản lượng: cắt thuê / kim loại tấm / inox / bếp | 4 / 2,5 / 1,5 / 1,5% | 2 / 1 / 1 / 1% |
| Thuê mặt bằng; phí kế toán ngoài (tr/tháng) | 80; 6 | 50; 10 |
| Diện tích xưởng CN1; văn phòng CN1 (m²) | 1.000; 150 | 890; 60 |

Kết quả ở doanh thu 32 tỷ:

| Chỉ tiêu | Kết quả | Ghi chú |
|---|---|---|
| Biên đóng góp | **44,4%** trước hoa hồng, 43,8% sau hoa hồng | v0.3: 39% |
| Lãi gộp kế toán | **22,5%** | v0.3: 19,8% |
| Số người | **31** (19 trực tiếp) | Thiết bị inox chiếm 70% doanh thu nên cần nhiều giờ hàn, hoàn thiện: 6 thợ hàn, 7 thợ hoàn thiện |
| Hòa vốn | 17,9 tỷ nếu chỉ tính quỹ lương; **24,6 tỷ** khi cộng chi phí cố định | |
| Mục tiêu lãi 5% | 27,7 tỷ | |
| Lãi ở 32 tỷ | 3,2 tỷ (10,2%) | |

## 2. Cách dùng sheet `KeHoachBoSung`

1. **Hàng 5–6:** điền thời điểm (năm hoặc quý) và doanh thu mục tiêu cho tối đa 5 mốc. Đang để sẵn 20 / 25 / 32 / 40 / 50 tỷ.
2. **Cột "Hiện tại":** lấy số người hiện có ở `DoiChieuQL` cột D. Ô nào trống thì dùng số mô hình cần ở 15 tỷ. **Giám đốc cần nhập số người hiện có**, vì kế hoạch bổ sung tính theo chênh lệch so với cột này.
3. Bảng tự tính:
   - Số người cần ở từng mốc và số cần bổ sung giữa hai mốc.
   - Quỹ lương, lợi nhuận, quỹ lương trên doanh thu, doanh thu trên mỗi người.
   - Doanh thu kích hoạt tuyển người thứ +1, +2, +3 của từng vị trí.
   - Thứ tự tuyển 20 lượt đầu.
4. **Hiệu chỉnh năng suất trước khi dùng:**
   - Ở 15 tỷ, mô hình cần 6,1 FTE thợ hàn và hoàn thiện; tổng cả công ty là 23 người, trong khi thực tế đang chạy với 15 người.
   - Sau khi nhập số thợ hiện có, bảng gợi ý **hệ số he_ns**.
   - Nhập hệ số đó vào `GiaDinh` nếu thợ hiện tại không tăng ca nhiều. Nếu không hiệu chỉnh, kế hoạch sẽ đề xuất tuyển thợ sớm hơn thực tế cần.

## 3. Kết quả với số đang có (hiện tại = số mô hình ở 15 tỷ)

| | Hiện tại 15 tỷ | Mốc 1: 20 tỷ | Mốc 2: 25 tỷ | Mốc 3: 32 tỷ | Mốc 4: 40 tỷ | Mốc 5: 50 tỷ |
|---|---:|---:|---:|---:|---:|---:|
| Số người | 23 | 26 | 28 | 31 | 35 | 41 |
| Bổ sung so với mốc trước | — | +3 | +2 | +3 | +4 | +6 |
| Quỹ lương | 5.926 | 6.703 | 7.189 | 7.829 | 8.820 | 10.238 |
| Lợi nhuận trước lãi vay, thuế | (2.288) | (877) | 826 | 3.249 | 5.760 | 8.719 |
| Quỹ lương / doanh thu | 40% | 34% | 29% | 24% | 22% | 20% |
| Laser dùng / năng lực | 20% | 27% | 33% | 43% | 53% | 67% |
| Tải 1 kế toán | 59% | 65% | 70% | 78% | 86% | 97% |

Số người cần bổ sung theo vị trí, tính từ 15 tỷ lên 50 tỷ:
- Thợ hàn: +6
- Thợ hoàn thiện: +7
- Kỹ thuật: +3
- Nhân viên kinh doanh: +2

Các vị trí khác giữ nguyên: một người làm đủ đến khoảng 50–60 tỷ.

**Thứ tự tuyển theo doanh thu năm kích hoạt:**

| Lượt | Vị trí | Doanh thu kích hoạt | Chi phí/năm | Quỹ lương cộng dồn tăng |
|---:|---|---:|---:|---:|
| 1 | Kỹ thuật – thiết kế (+1) | 16,5 tỷ | 291 | 291 |
| 2 | Thợ hàn (+1) | 17,6 tỷ | 272 | 563 |
| 3 | Thợ hoàn thiện (+1) | 19,3 tỷ | 214 | 777 |
| 4 | Thợ hàn (+2) | 23,5 tỷ | 272 | 1.049 |
| 5 | Thợ hoàn thiện (+2) | 24,1 tỷ | 214 | 1.263 |
| 6 | Nhân viên kinh doanh (+1) | 28,7 tỷ | 155 + 1% hoa hồng | 1.418 |
| 7 | Thợ hoàn thiện (+3) | 28,9 tỷ | 214 | 1.631 |
| 8 | Thợ hàn (+3) | 29,4 tỷ | 272 | 1.904 |
| 9 | Kỹ thuật (+2) | 33,1 tỷ | 291 | 2.195 |
| 10 | Nhân viên kinh doanh (+2) | 43,1 tỷ | 155 | 2.349 |
| 11 | Lái xe (+1) | 53,6 tỷ | 218 | 2.859 |
| 12 | QC (+1) | 58,2 tỷ | 218 | 3.232 |
| 13 | Kế toán nội bộ (+1) | 60,1 tỷ | 255 | 3.486 |

**Quy tắc vận hành đề xuất:**
- Tuyển khi doanh thu 3 tháng gần nhất, quy ra năm, chạm mốc kích hoạt. Không tuyển theo đơn lẻ.
- Riêng **nhân viên kinh doanh nên tuyển trước mốc 1–2 quý**, vì họ là người tạo ra doanh thu chứ không chạy theo doanh thu.
- Mỗi lượt tuyển thợ, kiểm tra trước ba điều: tăng ca bình quân đã chạm 150 giờ/người/năm, còn chỗ hàn trong xưởng, và có đủ máy hàn.

## 4. Việc cần Giám đốc làm

1. Nhập số người hiện có từng vị trí vào `DoiChieuQL` cột D. Sau đó nhập hệ số **he_ns** bảng gợi ý vào `GiaDinh`.
2. Điền thời điểm và doanh thu mục tiêu cho các mốc ở `KeHoachBoSung` hàng 5–6.
3. Chọn mốc tuyển nhân viên kinh doanh (đề xuất: sớm hơn mốc kích hoạt 1–2 quý).
4. Khi chốt kế hoạch, ghi vào Nhật ký quyết định. Rà soát độc lập trước khi đưa vào kế hoạch tuyển dụng chính thức.
