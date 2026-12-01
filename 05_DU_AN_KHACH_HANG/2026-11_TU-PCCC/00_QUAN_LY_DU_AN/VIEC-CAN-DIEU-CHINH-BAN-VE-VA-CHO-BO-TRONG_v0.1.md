# Việc cần điều chỉnh ở bản vẽ và các chỗ đang bỏ trống – hợp đồng 021510, tủ PCCC

Ghi ngày 26/11/2026. Giám đốc tự dựng lại bản vẽ tổng thể 3 tủ; file này giữ danh sách chỗ cần chỉnh và các ô đang bỏ trống trong bộ biểu để điền lại khi đã khớp.

Nguồn đối chiếu: hợp đồng 021510/HĐ2026/VK-BVND (Phụ lục 01); bản vẽ tổng thể PDF ngày 23–24/09/2026; bộ bản vẽ chấn BV_CHAN_CE01/CE11/CE12_PCCC (19/11/2026). Em chỉ đọc PDF, chưa mở model.

## 1. Bản vẽ tổng thể (dựng lại)

Chung cho cả ba tủ:

| Số | Bản vẽ 24/09 đang ghi | Cần chỉnh |
|---|---|---|
| 1 | Khung tên và logo cũ, không có số bản vẽ | Dùng khung bản vẽ VKG hiện hành, có số bản vẽ, số bản sửa, ngày, người vẽ, kiểm, duyệt |
| 2 | Ô dung sai ghi ±5 mm | Bộ biểu kiểm đang dùng ISO 2768-1 cấp m; ghi cho khớp |
| 3 | Bảng kê không có móc chì, lưới thép không gỉ lót cửa chớp | Hợp đồng có móc chì inox 304 (cả ba mã) và lưới thép không gỉ sau cửa chớp (CE01, CE11) |
| 4 | Vật liệu | Hợp đồng: thân tôn mạ kẽm điện phân 2 mm; chân thép U100x50x6 mạ kẽm nhúng nóng rồi sơn; bản lề, móc chì inox 304; tay nắm inox mạ crom mờ; sơn tĩnh điện RAL 3000 |

Theo từng tủ:

| Tủ | Bản vẽ 24/09 đang ghi | Hợp đồng ghi |
|---|---|---|
| CE01 | Chiều sâu 477 (tên thư mục model ghi 450) | D473 |
| CE01 | Bảng kê thiếu cửa tủ và kệ giữa | 2 cánh; 1 vách ngang chia 2 ngăn bằng nhau |
| CE01 | Không thể hiện chữ trên cửa | “Hose Box” và “Tủ đựng vòi chữa cháy”, mỗi cánh một dòng; chữ trắng cao 50 mm |
| CE01 | Số bản lề: chưa đối chiếu được trên PDF | 3 bản lề mỗi cánh |
| CE11 | 2 bản lề | 3 bản lề |
| CE11 | Chữ “HOSE BOX FOR DRY RISER / TỦ ĐỰNG VÒI CHỮA CHÁY CHO HỌNG KHÔ” | “Hose Box” và “Tủ đựng vòi chữa cháy” (hợp đồng ghi “mỗi cánh một dòng” dù tủ một cánh) |
| CE12 | 2 bản lề | Hợp đồng không ghi số bản lề |
| CE12 | Lỗ ở chân tủ Ø14 | 12 mm, mỗi chân 2 lỗ |
| CE12 | Chiều cao thân 735 | Hợp đồng ghi 7350 (có thể lỗi đánh máy), cần khách xác nhận |

Chưa đối chiếu được trên PDF, cần xem khi dựng lại: lỗ bắt sàn CE01 (hợp đồng 14 mm) và CE11 (12 mm); số lỗ xả đáy (CE01, CE11: 3 lỗ Ø12; CE12: 4 lỗ Ø12); mái dốc; cửa chớp.

## 2. Bản vẽ chấn (đã đủ 27 tờ, cân nhắc chỉnh trước khi đưa khách)

| Số | Đang ghi | Cần xem |
|---|---|---|
| 1 | Ô ngày vẽ, người kiểm, người duyệt trống | Điền và ký |
| 2 | Vật liệu “GI 2 mm” | Hợp đồng và phiếu CQ ghi tôn mạ kẽm điện phân 2 mm |
| 3 | Bìa ghi “MÁY TỦ PCCC”, ô số lượng “pcs/máy” | Đổi thành tủ |
| 4 | Kích thước phôi trải, tên file DXF, ghi chú cối chấn, ô ký của xưởng | Thông tin nội bộ; quyết định có để lại trong bản gửi khách hay không |
| 5 | Chân tủ SM06 chấn từ thép tấm 6 mm | Hợp đồng ghi thép U100x50x6; báo khách, chứng chỉ vật liệu là của thép tấm |

## 3. Các ô đang bỏ trống trong bộ biểu, điền lại khi đã khớp

Sửa ở `09_QC_TIEN_DO\TRIEN-KHAI_HD-021510_BVND\_nguon_md\_script\sinh-trien-khai.py` (riêng file 01 sửa thẳng file `.md`), rồi dựng lại.

| Nội dung bỏ trống | Biểu | Lý do | Điền khi |
|---|---|---|---|
| Chiều sâu tủ CE01 (D____) | 01, F02, F05, F09 của CE01, F14 | Hợp đồng 473, bản vẽ 477, tên model 450 | Bản vẽ dựng lại được khách duyệt |
| Chiều cao thân tủ CE12 (H____) | 01, F02, F05, F09 của CE12, F14 | Hợp đồng 7350, bản vẽ 735 | Khách xác nhận |
| Lỗ bắt sàn chân tủ CE12 | F02 kiểm tủ trước sơn CE12 | Hợp đồng 12, bản vẽ Ø14 | Bản vẽ dựng lại |
| Chữ trên tủ CE11 | F08 | Bản vẽ khác hợp đồng | Khách duyệt mẫu chữ |
| Tên, hãng bột sơn | F01, F13 | Hợp đồng chỉ ghi sơn tĩnh điện RAL 3000; tên Jotun Facade 1407 lấy từ tài liệu kỹ thuật trước đó | Chốt nhà thầu sơn và bột sơn |
| Chiều dày màng sơn danh nghĩa | F05 (F14 vốn đã trống) | Hợp đồng không ghi số | Chốt cùng bột sơn |
| Tên vật liệu ở từng dòng chi tiết (chỉ còn chiều dày) | F02 kiểm chi tiết cắt, chấn | Bản vẽ chấn ghi “GI”, hợp đồng ghi mạ kẽm điện phân | Sửa bản vẽ chấn hoặc có chứng chỉ tôn |
| Chân tủ: ghi “thép carbon 6 mm, U100×50”, không ghi cách chế tạo | F01 | Hợp đồng ghi thép U, VKG chấn từ thép tấm | Khách đồng ý |

Chưa sửa, vẫn ghi số cũ (tài liệu dùng trong VKG, không gửi khách): `HD021510_00` (ghi theo hợp đồng và liệt kê chỗ lệch ở mục 5) và `HD021510_PCCC-03` (còn ghi D473, H735, Jotun Facade 1407, 100 µm, 3 bản lề CE11).
