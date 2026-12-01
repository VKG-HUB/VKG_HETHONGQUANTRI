# Sinh file .md nguồn cho 14 biểu PCCC-F01..F14 (bản 1.0, tiêu chuẩn riêng của VKG, PCCC-QĐ-08).
# Chạy: python -I sinh-bieu-mau.py <thư mục ra>
# Hàng trống của bảng luôn có số thứ tự ở cột đầu (script dung-docx-iso.ps1 bỏ qua hàng chỉ có dấu | và khoảng trắng).
# Hai bảng không đặt liền nhau: luôn có một dòng chữ hoặc tiêu đề ở giữa.
import sys, os, io

OUT = sys.argv[1]
CLIENT = "Khách hàng / Client: ________ · Đơn hàng / Order: ________"

def head(code, title):
    return (f"# {title}\n\n"
            f"| Mã biểu / Form No: **{code}** | Phiên bản / Rev: **1.0** · Số phiếu / Record No: ________ |\n"
            f"|---|---|\n"
            f"| {CLIENT} | Lệnh sản xuất / Production order: ________ · Ngày / Date: ________ |\n\n")

def table(cols, rows=None, blank=0, start=1):
    s = "| " + " | ".join(cols) + " |\n|" + "---|" * len(cols) + "\n"
    for r in rows or []:
        r = list(r) + [""] * (len(cols) - len(r))
        s += "| " + " | ".join(r) + " |\n"
    for i in range(blank):
        s += "| " + " | ".join([str(start + i)] + [""] * (len(cols) - 1)) + " |\n"
    return s + "\n"

def sign(roles):
    return "## Ký xác nhận / Sign-off\n\n" + table(["Ký xác nhận / Sign-off"] + roles, [["Họ và tên (ghi đủ) / Full name"], ["Chữ ký / Signature"], ["Ngày / Date"]])

KQ = "Đạt / Không đạt (Pass / Fail)"
SON = ["Đơn vị sơn / Applicator", "VKG (QC)"]
F = {}

F["PCCC-F01_Kiem-vat-tu-dau-vao"] = head("PCCC-F01", "PHIẾU KIỂM VẬT TƯ ĐẦU VÀO / INCOMING MATERIAL INSPECTION RECORD") + (
    "Dùng cho ITP 2.1 đến 2.4. Mỗi lần nhận hàng lập một phiếu. / For ITP 2.1 to 2.4. One record per receipt.\n\n"
    "Nhà cung cấp / Supplier: ________ · Số phiếu giao, hóa đơn / Delivery note, invoice: ________ · Ngày nhận / Received: ________\n\n"
    "## 1. Thép tấm, thép chân đỡ, phụ kiện / Sheet, stand steel, accessories\n\n"
    + table(["Số / No.", "Tên vật tư, quy cách / Material, size", "Số lô, số cuộn / Lot, coil No.", "Số chứng chỉ (CO, CQ) / Certificate No.", "Số lượng / Qty", "Chiều dày đo (mm), 3 tấm mỗi lô / Measured thickness, 3 sheets per lot", "Bề mặt / Surface", KQ], blank=4)
    + "Chân đỡ sau mạ kẽm nhúng nóng, chiều dày lớp kẽm đo được (µm) / Stand after hot-dip galvanizing, measured zinc thickness (µm): ________ / ________ / ________ · Máy đo, mã / Gauge, ID: ________\n\n"
    + "Tiêu chí / Criteria: đúng loại và chiều dày theo PCCC-03 và bản vẽ, có chứng chỉ nhà máy theo lô; thép chân đỡ sau mạ kẽm nhúng nóng có chứng chỉ mạ theo ISO 1461; bề mặt không gỉ trắng, không trầy sâu, không sót mạ; phụ kiện đúng chủng loại, số lượng theo bản vẽ. / Type and thickness per PCCC-03 and drawing with mill certificate per lot; hot-dip galvanized stand with galvanizing certificate to ISO 1461; no white rust, deep scratches or bare spots; accessories per drawing.\n\n"
    "## 2. Bột sơn, sơn ghi chữ, hóa chất tiền xử lý / Powder, marking paint, pre-treatment chemicals\n\n"
    + table(["Số / No.", "Tên sản phẩm, màu / Product, colour", "Hãng / Manufacturer", "Số lô / Batch No.", "Ngày sản xuất / Mfg date", "Hạn dùng / Expiry", "Niêm phong, nhãn / Seal, label", "TDS, chứng chỉ lô / TDS, batch cert.", KQ], blank=4)
    + "Tiêu chí / Criteria: đúng hãng, sản phẩm, màu theo PCCC-03; bao gốc còn kín, nhãn đủ tên hãng, tên sản phẩm, số lô, ngày sản xuất; còn hạn dùng; có bảng dữ liệu kỹ thuật (TDS) và chứng chỉ lô; bảo quản khô, mát theo TDS. / Manufacturer, product and colour per PCCC-03; original closed packing with full label; within shelf life; TDS and batch certificate available; stored dry and cool per TDS.\n\n"
    "Kết luận / Conclusion: ☐ Nhận / Accepted ☐ Nhận có điều kiện / Conditional ☐ Trả lại / Rejected · Số phiếu PCCC-F10 (nếu có) / NCR No.: ________\n\n"
    + sign(["Người kiểm / Inspected by", "Thủ kho / Storekeeper", "Người duyệt / Approved by"]))

F["PCCC-F02_Kiem-kich-thuoc-ngoai-quan-gia-cong"] = head("PCCC-F02", "BIÊN BẢN KIỂM KÍCH THƯỚC, NGOẠI QUAN GIA CÔNG / FABRICATION DIMENSIONAL AND VISUAL INSPECTION RECORD") + (
    "Dùng cho ITP 3.1 đến 3.5. Kích thước danh nghĩa và dung sai ghi theo bản vẽ chế tạo; kích thước không ghi dung sai áp dụng ISO 2768-1 cấp m. / For ITP 3.1 to 3.5. Nominal dimensions and tolerances per the fabrication drawing; untoleranced dimensions to ISO 2768-1 class m.\n\n"
    "Loại tủ / Cabinet type: ________ · Bản vẽ số, bản / Drawing No., rev: ________ · Mã tủ / Cabinet No.: ________ · Công đoạn / Stage: ☐ Cắt, đột / Cutting ☐ Chấn / Bending ☐ Hàn / Welding ☐ Trước sơn / Before coating\n\n"
    "Kiểm công đoạn cắt, chấn (ITP 3.1, 3.2) / Stage check: Mã chi tiết / Part No.: ________ · Chi tiết / Piece: ☐ Đầu / First ☐ Giữa / Middle ☐ Cuối / Last\n\n"
    "## 1. Kích thước / Dimensions\n\n"
    + table(["Số / No.", "Vị trí, kích thước kiểm / Feature", "Danh nghĩa (mm) / Nominal", "Dung sai (mm) / Tolerance", "Đo được (mm) / Measured", "Dụng cụ đo, mã / Instrument, ID", KQ], blank=10)
    + "Kích thước tối thiểu phải đo ở bước trước sơn (ITP 3.5): cao, rộng, sâu bao ngoài; hai đường chéo mặt trước; khe cửa; độ phẳng cánh cửa; vị trí lỗ lắp. / Minimum features before coating: overall height, width, depth; front diagonals; door gaps; door flatness; mounting holes.\n\n"
    "## 2. Ngoại quan / Visual\n\n"
    + table(["Số / No.", "Hạng mục / Item", "Tiêu chí / Criteria", KQ, "Ghi chú / Remarks"], rows=[
        ["1", "Mép cắt / Cut edges", "Không ba via / No burrs"],
        ["2", "Mép chấn / Bends", "Không nứt, không bong lớp mạ / No cracks, no zinc flaking"],
        ["3", "Mối hàn / Welds", "Liền, không nứt, không rỗ hở, không thủng; mức chấp nhận ISO 5817 mức D trừ khi bản vẽ ghi khác / Continuous, no cracks, open porosity or burn-through; ISO 5817 level D unless stated on drawing"],
        ["4", "Bắn tóe, xỉ, thuốc hàn / Spatter, slag, flux", "Đã loại hết / Removed"],
        ["5", "Cạnh sắc / Sharp edges", "Đã bo hoặc vát, ISO 8501-3 cấp P2 / Rounded or chamfered, ISO 8501-3 grade P2"],
        ["6", "Chỗ mài mất lớp mạ / Ground areas without zinc", "Mài nhẵn, sạch, không gỉ trước khi chuyển sơn / Ground smooth, clean and rust-free before coating"],
        ["7", "Mã tủ / Identification", "Có mã tủ theo PCCC-01 mục 6 / Marked per PCCC-01 section 6"],
        ["8", "Lắp thử cửa / Trial fit of door", "Đóng mở được / Operates"],
        ["9", "Bề mặt khuất phải sơn trước khi lắp / Hidden surfaces to coat before assembly", "Đã xác định và ghi / Identified"],
        ["10", "Chiều chấn, chiều cửa chớp ở chi tiết đầu / Bend and louvre direction on the first piece", "Đúng bản vẽ chấn, không bị đảo mặt (soi gương) / Per the bending drawing, not mirrored"],
    ])
    + "## 3. Kiểm trước sơn nhiều tủ cùng loại (ITP 3.5) / Pre-coating check of several cabinets of one type\n\n"
    "Ghi số đo (mm); ngoại quan ghi Đ (đạt) hoặc K (không đạt). / Enter measured values (mm); visual: Đ (pass) or K (fail).\n\n"
    + table(["Số / No.", "Mã tủ / Cabinet No.", "Rộng W / Width", "Sâu D / Depth", "Cao H / Height", "Chênh đường chéo / Diagonal difference", "Khe cửa / Door gap", "Ngoại quan, lắp thử cửa / Visual, door trial fit", KQ], blank=8)
    + "Kết luận / Conclusion: ☐ Cho chuyển sơn / Released to coating ☐ Sửa rồi kiểm lại / Rework and re-inspect · Số phiếu PCCC-F10 / NCR No.: ________\n\n"
    + sign(["Tổ trưởng / Foreman", "VKG (QC) – điểm dừng 3.5 / hold point"]))

F["PCCC-F03_Nhat-ky-dieu-kien-moi-truong"] = head("PCCC-F03", "NHẬT KÝ ĐIỀU KIỆN MÔI TRƯỜNG VÀ KHÍ NÉN / ENVIRONMENTAL CONDITIONS AND COMPRESSED AIR LOG") + (
    "Dùng cho ITP 4.1, 4.5. Đo trước mỗi ca và mỗi 4 giờ trong lúc sơn, đóng rắn. / For ITP 4.1, 4.5. Measured before each shift and every 4 hours during coating and curing.\n\n"
    "Nơi sơn / Location: ________ · Mẻ sơn / Coating batch: ________ · Thiết bị đo, mã / Instrument, ID: ________\n\n"
    "## 1. Điều kiện môi trường / Environmental conditions (ISO 8502-4)\n\n"
    + table(["Số / No.", "Giờ / Time", "Nhiệt độ không khí (°C) / Air temp.", "Độ ẩm (%) / RH", "Điểm sương (°C) / Dew point", "Nhiệt độ bề mặt (°C) / Surface temp.", "Chênh bề mặt – điểm sương (°C) / Difference", KQ, "Người đo (ký tắt) / By (initials)"], blank=8)
    + "Tiêu chí / Criteria: nhiệt độ bề mặt cao hơn điểm sương ít nhất 3 °C; bề mặt khô; nhiệt độ, độ ẩm trong giới hạn của TDS bột sơn: ________. Không đạt: không sơn. / Surface at least 3 °C above dew point; surface dry; temperature and humidity within the powder TDS limits. If not met: no coating.\n\n"
    "## 2. Khí nén / Compressed air (ASTM D4285)\n\n"
    + table(["Số / No.", "Giờ / Time", "Điểm thử / Test point", "Thời gian thổi lên giấy thấm / Blotter exposure time", "Dầu / Oil (Có, Không / Yes, No)", "Nước / Water (Có, Không / Yes, No)", "Đã xả bẫy, lọc / Traps drained", KQ, "Người thử (ký tắt) / By (initials)"], blank=3)
    + "Tiêu chí / Criteria: thử đầu mỗi ca; không thấy dầu, nước trên giấy thấm. / Tested at the start of each shift; no oil or water on the blotter.\n\n"
    + sign(SON))

F["PCCC-F04_Bien-ban-kiem-chuan-bi-be-mat"] = head("PCCC-F04", "BIÊN BẢN KIỂM CHUẨN BỊ BỀ MẶT / SURFACE PREPARATION INSPECTION RECORD") + (
    "Dùng cho ITP 4.2 đến 4.4. Mỗi mẻ sơn lập một biên bản. / For ITP 4.2 to 4.4. One record per coating batch.\n\n"
    "Mẻ sơn / Coating batch: ________ · Mã tủ, chi tiết / Cabinet, part Nos.: ________ · Số lượng / Qty: ________\n\n"
    "## 1. Kiểm trước khi xử lý / Before pre-treatment (ITP 4.2)\n\n"
    + table(["Số / No.", "Hạng mục / Item", "Phương pháp, tiêu chí / Method, criteria", KQ, "Ghi chú / Remarks"], rows=[
        ["1", "Dầu, mỡ / Oil, grease", "Mắt thường 100 %; không dầu mỡ, bụi bẩn / 100 % visual; no oil, grease or dirt"],
        ["2", "Cạnh, mối hàn, khuyết tật / Edges, welds, imperfections", "ISO 8501-3 cấp P2; đã xử lý / grade P2; prepared"],
        ["3", "Che chắn bề mặt không sơn / Masking", "Ren, bảng tên, chi tiết inox, đồng đã che / Threads, name plates, stainless and brass parts masked"],
    ])
    + "## 2. Tiền xử lý hóa chất / Chemical pre-treatment (ITP 4.3)\n\n"
    + table(["Bước / Step", "Công đoạn / Operation", "Hóa chất, nồng độ / Chemical, concentration", "Nhiệt độ (°C) / Temp.", "Thời gian (phút) / Time (min)", "Giờ thực hiện / Clock time", KQ], rows=[
        ["1", "Tẩy dầu mỡ / Degreasing bath"], ["2", "Rửa nước sạch / Clean water rinse"], ["3", "Phốt phát hóa tạo màng chuyển hóa / Phosphating, conversion coating"], ["4", "Rửa nước sạch / Fresh water rinse"], ["5", "Sấy khô / Drying oven"]])
    + "Thông số bể theo bảng hướng dẫn của nhà cung cấp hóa chất đang dùng; đủ 5 bước theo PCCC-03. Tôn mạ kẽm không phun hạt. / Bath parameters per the instruction sheet of the chemical supplier in use; all five steps of PCCC-03. Galvanized sheet is not abrasive blasted.\n\n"
    "## 3. Kiểm sau làm sạch / After cleaning (ITP 4.4)\n\n"
    + table(["Số / No.", "Hạng mục / Item", "Tiêu chí / Criteria", "Kết quả / Result", KQ], rows=[
        ["1", "Ngoại quan bề mặt / Surface appearance", "Mắt thường 100 %; không dầu, gỉ trắng, cặn hàn, vết nước, bụi / 100 % visual; free of oil, white rust, weld residue, water marks, dust"],
        ["2", "Màng chuyển hóa / Conversion coating", "Phủ đều, không loang, không bột trắng / Uniform, no patches, no loose powder"],
        ["3", "Độ khô / Dryness", "Khô hoàn toàn trước khi phun bột / Completely dry before powder application"],
        ["4", "Thời gian chờ trước khi phun / Waiting time before coating", "Phun bột trong ca, bề mặt không bị bẩn lại / Coated within the shift, surface not re-contaminated"],
    ])
    + "Không đạt: làm sạch lại, kiểm lại tới khi đạt. / If not met: re-clean and re-inspect until acceptable.\n\n"
    "Kết luận / Conclusion: ☐ Cho sơn / Released for coating ☐ Làm lại / Rework · Số phiếu PCCC-F10 / NCR No.: ________\n\n"
    + sign(["Đơn vị sơn / Applicator", "VKG (QC) – chứng kiến mẻ đầu, xem xét hồ sơ / first batch witness, record review"]))

F["PCCC-F05_Phieu-do-chieu-day-mang-son"] = head("PCCC-F05", "PHIẾU ĐO CHIỀU DÀY MÀNG SƠN KHÔ (DFT) / DRY FILM THICKNESS RECORD (DFT)") + (
    "Dùng cho ITP 4.8, 5.3. / For ITP 4.8, 5.3.\n\n"
    "Chiều dày danh nghĩa theo PCCC-03 / Nominal DFT per PCCC-03: ________ µm · Tối đa theo TDS / TDS maximum: ________ µm · Mẻ sơn / Coating batch: ________\n\n"
    "Máy đo, mã, số chứng chỉ hiệu chuẩn / Gauge, ID, calibration certificate: ________\n\n"
    "## 1. Kiểm máy trên lá chuẩn (ít nhất 2 lần mỗi ngày) / Gauge verification on shims (at least twice daily)\n\n"
    + table(["Lần / No.", "Giờ / Time", "Lá chuẩn (µm) / Shim value", "Số đọc (µm) / Reading", "Sai lệch (µm) / Deviation", "Nền chỉnh không / Zero substrate", "Người kiểm (ký tắt) / By (initials)"], blank=3)
    + "Chỉnh không trên chính nền đã mạ kẽm chưa sơn của cùng lô vật liệu, để số đọc không gồm lớp kẽm; chân đỡ mạ nhúng nóng chỉnh không riêng trên chân đỡ đã mạ chưa sơn. / The gauge is zeroed on the unpainted galvanized substrate of the same material lot so that readings exclude the zinc layer; for the hot-dip galvanized stand it is zeroed separately on a galvanized unpainted stand.\n\n"
    "## 2. Đo đủ các mặt: tủ đầu của mỗi loại và cứ 5 tủ lấy 1 tủ / All faces: first cabinet of each type and 1 in every 5 (ISO 2808, ISO 19840)\n\n"
    "Mã tủ / Cabinet No.: ________\n\n"
    + table(["Số / No.", "Mặt đo / Face", "Chính 1 / Main 1", "Chính 2 / Main 2", "Góc 1 / Corner 1", "Góc 2 / Corner 2", "Góc 3 / Corner 3", "Góc 4 / Corner 4", "Trung bình (µm) / Mean", KQ], rows=[
        ["1", "Cánh cửa, mặt ngoài / Door, outside"], ["2", "Cánh cửa, mặt trong / Door, inside"], ["3", "Hông trái / Left side"], ["4", "Hông phải / Right side"],
        ["5", "Nóc / Top"], ["6", "Đáy / Bottom"], ["7", "Lưng / Back"], ["8", "Chân đỡ / Stand"]])
    + "Mặt dưới 1 m²: 1 điểm chính ở giữa mặt và 2 điểm góc; mặt từ 1 m² trở lên: 2 điểm chính và 4 điểm góc. / Face under 1 m²: 1 main reading at the centre and 2 corner readings; face of 1 m² or more: 2 main and 4 corner readings.\n\n"
    "## 3. Đo 3 mặt chính: các tủ còn lại / Three main faces: remaining cabinets\n\n"
    "Mỗi ô ghi các số đọc của mặt đó (µm), số điểm như mục 2. / Each cell holds the readings of that face (µm), number of readings as in section 2.\n\n"
    + table(["Số / No.", "Mã tủ / Cabinet No.", "Mặt trước (cửa, mặt ngoài) / Front (door, outside)", "Hông trái / Left side", "Hông phải / Right side", "Số đọc nhỏ nhất (µm) / Lowest reading", KQ], blank=8)
    + "Tiêu chí / Criteria: trung bình mỗi mặt không thấp hơn chiều dày danh nghĩa; không số đọc nào thấp hơn 80 % danh nghĩa; không vượt tối đa theo TDS. Không đạt: sửa hoặc sơn lại theo hướng dẫn của hãng sơn. / Mean per face not less than nominal; no single reading below 80 % of nominal; not above the TDS maximum. If not met: repair or re-coat per the manufacturer's instructions.\n\n"
    + sign(["Đơn vị sơn / Applicator", "VKG (QC) – điểm dừng 4.8 / hold point"]))

F["PCCC-F06_Bien-ban-thu-bam-dinh"] = head("PCCC-F06", "BIÊN BẢN THỬ BÁM DÍNH / ADHESION TEST RECORD") + (
    "Dùng cho ITP 4.11. Thử cắt ô theo ISO 2409 trên tấm mẫu sơn cùng mẻ lò với sản phẩm, mỗi mẻ lò 1 tấm mẫu. / For ITP 4.11. Cross-cut test to ISO 2409 on a test panel coated in the same oven batch as the items, 1 panel per oven batch.\n\n"
    "Mẻ sơn / Coating batch: ________ · Ngày sơn / Coating date: ________ · Ngày thử / Test date: ________\n\n"
    "Dụng cụ cắt, mã / Cutting tool, ID: ________ · Bước cắt (mm) / Cut spacing: ________ (chọn theo chiều dày màng theo ISO 2409 / selected by film thickness per ISO 2409) · Loại băng dính / Tape: ________\n\n"
    + table(["Số / No.", "Mẫu thử: tấm mẫu số hoặc mã tủ, vị trí / Specimen: panel No. or cabinet No., location", "DFT tại chỗ thử (µm) / DFT at test spot", "Cấp ISO 2409 (0–5) / Classification", "Ảnh số / Photo No.", KQ], blank=6)
    + "Tiêu chí / Criteria: cấp 0, 1 hoặc 2 là đạt. Không đạt: thử lại trên sản phẩm của mẻ đó ở vị trí khuất; vẫn không đạt thì loại lớp sơn của mẻ, lập PCCC-F10. Điểm thử trên sản phẩm được sửa sơn theo hướng dẫn của hãng sơn. / Classification 0, 1 or 2 passes. If not met: re-test on an item of the batch at a hidden location; if still failing the coating of the batch is rejected and PCCC-F10 raised. Test spots on items are repaired per the manufacturer's instructions.\n\n"
    + sign(["Người thử / Tested by", "VKG (QC) – điểm dừng 4.11 / hold point"]))

F["PCCC-F07_Nhat-ky-lo-say-va-thu-cha-dung-moi"] = head("PCCC-F07", "NHẬT KÝ LÒ SẤY VÀ THỬ CHÀ DUNG MÔI / OVEN CURE LOG AND SOLVENT RUB TEST RECORD") + (
    "Dùng cho ITP 4.7, 4.9. / For ITP 4.7, 4.9.\n\n"
    "## 1. Nhật ký lò sấy / Oven cure log\n\n"
    "Lò số / Oven: ________ · Thiết bị ghi nhiệt, mã / Recorder or data logger, ID: ________ · Chế độ đóng rắn theo TDS bột sơn: nhiệt độ kim loại ________ °C trong ________ phút / Cure schedule per powder TDS: metal temperature and time\n\n"
    + table(["Mẻ lò / Oven batch", "Mã tủ, chi tiết, tấm mẫu / Items, panels", "Giờ vào / Time in", "Giờ ra / Time out", "Nhiệt độ lò đặt (°C) / Set temp.", "Nhiệt độ kim loại đo (°C) / Metal temp.", "Thời gian ở nhiệt độ (phút) / Time at temp.", "Biểu đồ nhiệt số / Chart No.", KQ], blank=5)
    + "Nhiệt độ lò được ghi liên tục; nhiệt độ kim loại được kiểm bằng bộ ghi dữ liệu khi bắt đầu mỗi đơn hàng và khi đổi loại chi tiết. / Oven temperature is recorded continuously; metal temperature is verified with a data logger at the start of each order and at each change of part type.\n\n"
    "## 2. Thử chà dung môi / Solvent rub test (ASTM D5402)\n\n"
    "Dung môi / Solvent: ________ · Số lần chà kép / Number of double rubs: ________ (theo hướng dẫn của hãng bột sơn / per powder manufacturer) · Vải thử / Cloth: ________\n\n"
    + table(["Số / No.", "Mẻ lò / Oven batch", "Mẫu thử: tấm mẫu hoặc mã tủ, vị trí / Specimen, location", "Giờ thử / Time", "Sơn mềm, bong / Softening, removal (Có, Không / Yes, No)", "Cặn sơn trên khăn / Residue on cloth (Có, Không / Yes, No)", KQ], blank=6)
    + "Tiêu chí / Criteria: mỗi mẻ lò thử 1 lần; sơn không mềm, không bong, không để cặn nhìn thấy trên khăn. Không đạt: kéo dài thời gian hoặc chỉnh chế độ đóng rắn theo hãng bột sơn, thử lại. / One test per oven batch; no softening, removal or visible residue on the cloth. If not met: extend or adjust cure per the powder manufacturer and re-test.\n\n"
    + sign(SON))

F["PCCC-F08_Kiem-ngoai-quan-lop-son-va-ghi-chu"] = head("PCCC-F08", "BIÊN BẢN KIỂM NGOẠI QUAN LỚP SƠN VÀ GHI CHỮ / COATING VISUAL AND MARKING INSPECTION RECORD") + (
    "Dùng cho ITP 4.10, 4.12, 5.3. Kiểm 100 % bề mặt. / For ITP 4.10, 4.12, 5.3. 100 % of surfaces.\n\n"
    "Mẻ sơn / Coating batch: ________ · Màu theo PCCC-03 / Colour per PCCC-03: ________ · Tấm mẫu màu đối chiếu số / Colour reference panel No.: ________\n\n"
    "## 1. Ngoại quan lớp sơn / Coating appearance\n\n"
    "Ghi Đ (đạt) hoặc K (không đạt) cho từng tủ; khuyết tật ghi mã ở cột cuối. / Enter Đ (pass) or K (fail) per cabinet; defect codes in the last column.\n\n"
    + table(["Số / No.", "Mã tủ / Cabinet No.", "Màu đồng nhất / Uniform colour", "Mặt ngoài / External faces", "Mặt trong / Internal faces", "Cạnh, góc, mối hàn / Edges, corners, welds", "Chân đỡ / Stand", "Khuyết tật, vị trí / Defects, location", KQ], blank=4)
    + "Mã khuyết tật / Defect codes: 1 thiếu sơn / holiday · 2 lỗ kim / pinhole · 3 chảy / run · 4 võng / sag · 5 bong / flaking · 6 da cam / orange peel · 7 bụi sơn / overspray · 8 phun khô / dry spray · 9 nhăn / wrinkling · 10 nứt / cracking · 11 trầy, móp / scratch, dent.\n\n"
    "Tiêu chí / Criteria: quan sát bằng mắt thường ở khoảng cách khoảng 1 m, đủ sáng; màu đồng nhất, khớp tấm mẫu màu; mặt ngoài không có khuyết tật mã 1 đến 11; mặt trong không có khuyết tật mã 1 đến 5. Không đạt: sửa khuyết tật, kiểm lại. / Viewed with the naked eye at about 1 m in good light; uniform colour matching the reference panel; external faces free of defects 1 to 11; internal faces free of defects 1 to 5. If not met: repair and re-inspect.\n\n"
    "## 2. Ghi chữ, đánh dấu / Marking and lettering\n\n"
    + table(["Số / No.", "Hạng mục / Item", "Yêu cầu theo PCCC-03 / Requirement per PCCC-03", "Thực tế / Actual", KQ], rows=[
        ["1", "Loại sơn / Paint type"], ["2", "Kiểu chữ / Letter style"], ["3", "Chiều cao chữ / Height"],
        ["4", "Khoảng cách giữa các chữ / Space between letters"], ["5", "Nội dung, màu, vị trí / Text, colour, position"],
    ])
    + sign(["Đơn vị sơn / Applicator", "VKG (QC) – điểm dừng 4.10 / hold point"]))

F["PCCC-F09_Bien-ban-kiem-cuoi"] = head("PCCC-F09", "BIÊN BẢN KIỂM CUỐI / FINAL INSPECTION RECORD") + (
    "Dùng cho ITP 5.1 đến 5.4. Kiểm 100 % tủ. Đạt biên bản này mới lập Phiếu xuất xưởng kiêm chứng nhận chất lượng PCCC-F14. / For ITP 5.1 to 5.4. 100 % of cabinets. The release note and certificate of quality PCCC-F14 is issued only after this record is passed.\n\n"
    "Loại tủ / Cabinet type: ________ · Bản vẽ số, bản / Drawing No., rev: ________ · Lô / Lot: ________ · Số lượng / Qty: ________ · Mã tủ từ … đến … / Cabinet Nos.: ________\n\n"
    "## 1. Kiểm từng tủ / Per cabinet\n\n"
    "Ghi Đ (đạt) hoặc K (không đạt). / Enter Đ (pass) or K (fail).\n\n"
    + table(["Số / No.", "Mã tủ / Cabinet No.", "Kích thước bao / Overall size", "Ngoại quan sơn / Coating", "DFT điểm (µm) / Spot DFT", "Cửa, bản lề, khóa / Door, hinge, lock", "Kính, gioăng, lưới / Glass, gasket, mesh", "Ghi chữ / Marking", "Đủ phụ kiện / Accessories", KQ], blank=10)
    + "Tiêu chí / Criteria: kích thước và phụ kiện theo bản vẽ; lớp sơn theo PCCC-03; cửa đóng mở nhẹ, khóa hoạt động; phụ kiện lắp sau sơn không làm hỏng màng sơn. / Dimensions and accessories per drawing; coating per PCCC-03; doors and locks operate; accessories fitted after coating without damaging the film.\n\n"
    "## 2. Soát hồ sơ các bước trước / Review of previous records\n\n"
    + table(["Số / No.", "Hồ sơ / Record", "Đủ và đạt / Complete and acceptable (Có, Không / Yes, No)", "Ghi chú / Remarks"], rows=[
        ["1", "PCCC-F01 Vật tư đầu vào / Incoming materials"], ["2", "PCCC-F02 Gia công / Fabrication"], ["3", "PCCC-F03 Môi trường, khí nén / Environment, air"],
        ["4", "PCCC-F04 Chuẩn bị bề mặt / Surface preparation"], ["5", "PCCC-F13 Phun bột / Powder application"], ["6", "PCCC-F07 Lò sấy, chà dung môi / Cure, solvent rub"],
        ["7", "PCCC-F05 Chiều dày màng sơn / Film thickness"], ["8", "PCCC-F06 Bám dính / Adhesion"], ["9", "PCCC-F08 Ngoại quan, ghi chữ / Visual, marking"],
        ["10", "PCCC-F10 Mọi phiếu không phù hợp đã đóng / All NCRs closed"]])
    + "## 3. Đóng gói / Packing\n\n"
    + table(["Số / No.", "Hạng mục / Item", "Yêu cầu / Requirement", KQ], rows=[
        ["1", "Bọc bảo vệ bề mặt sơn / Coating protection", "Có lớp bọc chống trầy / Protected against scratches"],
        ["2", "Nhãn kiện / Package label", "Có mã tủ, số lệnh sản xuất / Cabinet No., production order"],
        ["3", "Số lượng kiện / Number of packages", "Khớp phiếu xuất xưởng / Matches the release note"]])
    + "Kết luận / Conclusion: ☐ Đạt, lập PCCC-F14 / Passed, PCCC-F14 to be issued ☐ Giữ lại / On hold · Số phiếu PCCC-F10 / NCR No.: ________\n\n"
    + sign(["VKG (QC) – điểm dừng 5.2 / hold point", "Người cho phép xuất xưởng / Release authorised by"]))

F["PCCC-F10_Phieu-khong-phu-hop-va-khac-phuc"] = head("PCCC-F10", "PHIẾU KHÔNG PHÙ HỢP VÀ HÀNH ĐỘNG KHẮC PHỤC / NONCONFORMITY REPORT AND CORRECTIVE ACTION") + (
    "Dùng cho mọi điểm không đạt tiêu chí của ITP. Mỗi sự việc một phiếu; hàng không đạt gắn nhãn và để riêng. / For every failure against ITP criteria. One report per event; nonconforming items tagged and segregated.\n\n"
    "## 1. Mô tả / Description\n\n"
    + table(["Mục / Field", "Nội dung / Content"], rows=[
        ["Phát hiện tại công đoạn, mục ITP / Stage, ITP item"], ["Mã tủ, chi tiết, mẻ sơn, số lượng / Cabinet, part, batch, quantity"],
        ["Yêu cầu (tài liệu, điều khoản, giá trị) / Requirement (document, clause, value)"], ["Thực tế (giá trị đo, ảnh số) / Actual (measured value, photo No.)"],
        ["Người phát hiện, ngày / Raised by, date"]])
    + "## 2. Xử lý / Disposition\n\n"
    "☐ Sửa / Repair ☐ Làm lại, sơn lại / Rework, re-coat ☐ Loại bỏ / Reject ☐ Nhân nhượng có văn bản của khách hàng / Concession with written client acceptance ☐ Trả nhà cung cấp, nhà thầu phụ / Return to supplier, subcontractor\n\n"
    + table(["Mục / Field", "Nội dung / Content"], rows=[
        ["Cách xử lý cụ thể / Details"], ["Người quyết định, ngày / Decided by, date"],
        ["Kết quả kiểm lại sau xử lý, số biểu ghi nhận / Re-inspection result, record No."]])
    + "## 3. Nguyên nhân và hành động khắc phục / Cause and corrective action\n\n"
    + table(["Mục / Field", "Nội dung / Content"], rows=[
        ["Nguyên nhân gốc / Root cause"], ["Hành động khắc phục để không lặp lại / Corrective action"],
        ["Người thực hiện, hạn / Responsible, due date"], ["Kiểm tra hiệu lực (ai, ngày, kết quả) / Effectiveness check (who, date, result)"]])
    + "Đóng phiếu / Closed: ☐ Có / Yes ☐ Chưa / No · Ngày / Date: ________\n\n"
    + sign(["Người lập / Raised by", "VKG (QC)", "Người duyệt / Approved by"]))

F["PCCC-F11_Danh-muc-thiet-bi-do-va-hieu-chuan"] = head("PCCC-F11", "DANH MỤC THIẾT BỊ ĐO VÀ HIỆU CHUẨN / MEASURING EQUIPMENT AND CALIBRATION REGISTER") + (
    "Dùng cho ITP 1.3; gồm thiết bị của VKG và của nhà thầu phụ. / For ITP 1.3; VKG and subcontractor equipment.\n\n"
    + table(["Số / No.", "Thiết bị / Equipment", "Dùng cho phép thử, mục ITP / Used for, ITP item", "Hãng, kiểu, số máy / Make, model, serial", "Chủ sở hữu / Owner", "Số chứng chỉ hiệu chuẩn / Certificate No.", "Ngày hiệu chuẩn / Calibrated", "Hạn / Due"], rows=[
        ["1", "Thước cặp, panme / Caliper, micrometer", "Kích thước, chiều dày tôn; 2.1, 3.1–3.5"],
        ["2", "Thước cuộn, thước lá, thước đo góc / Tape, rule, protractor", "Kích thước; 3.1–3.5, 5.2"],
        ["3", "Nhiệt ẩm kế, máy đo điểm sương / Hygrometer, dew point meter", "ISO 8502-4; 4.1"],
        ["4", "Nhiệt kế bề mặt / Surface thermometer", "4.1"],
        ["5", "Giấy thấm thử khí nén / Blotter test kit", "ASTM D4285; 4.5"],
        ["6", "Bộ ghi dữ liệu nhiệt lò hoặc máy ghi nhiệt / Oven data logger or recorder", "4.7"],
        ["7", "Máy đo DFT từ tính và bộ lá chuẩn / Magnetic DFT gauge and shims", "ISO 2808, ISO 19840; 2.2, 4.8, 5.2"],
        ["8", "Dung môi và vải thử chà / Solvent and cloth", "ASTM D5402; 4.9"],
        ["9", "Bảng màu RAL hoặc tấm mẫu màu / RAL chart or colour reference panel", "4.10"],
        ["10", "Bộ dao cắt ô, băng dính, kính lúp / Cross-cut tool, tape, magnifier", "ISO 2409; 4.11"],
    ])
    + "Thiết bị hết hạn hiệu chuẩn không được dùng để nghiệm thu. / Equipment out of calibration is not used for acceptance.\n\n"
    + table(["Người lập / Prepared by", "VKG (QC)", "Người duyệt / Approved by"], [["Họ và tên / Full name: ____________________"] * 3, ["Chữ ký, ngày / Signature, date:"] * 3]))

COLS12 = ["Số / No.", "Khâu, vị trí / Stage", "Họ và tên người thực hiện (ghi đủ) / Full name of the person (in full)", "Chứng chỉ nội bộ VKG, hồ sơ đào tạo: số, hạn / VKG certificate, training record: No., expiry", "Chứng chỉ khác (tham khảo) / Other certificates"]
F["PCCC-F12_Ho-so-nang-luc-nhan-su-trien-khai"] = head("PCCC-F12", "HỒ SƠ NĂNG LỰC NHÂN SỰ TRIỂN KHAI / PERSONNEL COMPETENCE RECORD") + (
    "Dùng cho ITP 1.3. Mỗi đơn hàng một tờ. Điều kiện giao việc: chứng chỉ kỹ năng nội bộ do VKG cấp sau đào tạo; chứng chỉ bên ngoài chỉ ghi để tham khảo. Không ghi số giấy tờ tùy thân. / For ITP 1.3. One record per order. Assignment requires the VKG internal skill certificate issued after training; external certificates are for reference only. No personal identity numbers.\n\n"
    "## Nhân sự thực hiện từng khâu, sau đó là người kiểm tra / Personnel for each stage, then inspectors\n\n"
    + table(COLS12, rows=[
        ["1", "Phụ trách kỹ thuật / Technical lead"],
        ["2", "Cắt laser, đột / Laser, punching"],
        ["3", "Chấn / Bending"],
        ["4", "Hàn / Welding"],
        ["5", "Mài hoàn thiện / Dressing"],
        ["6", "Lắp phụ kiện / Assembly"],
        ["7", "Đóng gói, giao / Packing, delivery"],
        ["8", "Kiểm gia công / Fabrication QC"],
        ["9", "Kiểm lớp sơn / Coating QC"],
        ["10", "Kiểm cuối, lập phiếu CQ / Final QC"],
        ["11", "Cho phép xuất xưởng / Release"],
    ])
    + "Nhà thầu phụ sơn tĩnh điện, mạ kẽm: năng lực đánh giá theo PCCC-06. / Powder coating and galvanizing subcontractors are assessed per PCCC-06.\n\n"
    + "Tiêu chí / Criteria: chứng chỉ nội bộ VKG còn hiệu lực, đúng khâu được giao; người kiểm tra không kiểm việc do chính mình làm; người kiểm lớp sơn đã kiểm thị lực, phân biệt màu ngày ________. / Valid VKG internal certificate for the assigned stage; inspectors do not inspect their own work; coating inspectors eyesight and colour vision checked on ________.\n\n"
    + table(["Người lập / Prepared by", "Người duyệt / Approved by"], [["Họ và tên / Full name: ____________________"] * 2, ["Chữ ký, ngày / Signature, date:"] * 2]))

F["PCCC-F13_Nhat-ky-phun-bot"] = head("PCCC-F13", "NHẬT KÝ PHUN BỘT / POWDER APPLICATION LOG") + (
    "Dùng cho ITP 4.6. Mỗi mẻ sơn một tờ. / For ITP 4.6. One sheet per coating batch.\n\n"
    "Đơn vị sơn / Applicator: ________ · Mẻ sơn / Coating batch: ________ · Mã tủ, chi tiết, tấm mẫu / Items and panels: ________ · Số biên bản PCCC-F04 / Surface preparation record No.: ________\n\n"
    "## 1. Phun bột / Powder application\n\n"
    + table(["Mục / Field", "Yêu cầu / Requirement", "Thực tế / Actual"], rows=[
        ["Sản phẩm, màu / Product, colour", "Theo PCCC-03 / Per PCCC-03"], ["Số lô bột / Powder batch No.", "Ghi theo bao / As on bag"],
        ["Gá treo nối đất / Earthed jigs", "Có / Yes"], ["Điện áp súng (kV) / Gun voltage", "Theo hướng dẫn hãng bột và thiết bị / Per powder and equipment instructions"],
        ["Dòng (µA) / Current", "Theo hướng dẫn hãng bột và thiết bị / Per powder and equipment instructions"], ["Lưu lượng bột / Powder output", "Theo hướng dẫn hãng bột và thiết bị / Per powder and equipment instructions"],
        ["Phun hốc, góc trong, cạnh trước / Recesses, corners, edges first", "Có / Yes"], ["Giờ bắt đầu, kết thúc phun / Start, finish"],
        ["Số mẻ lò (ghi ở PCCC-F07) / Oven batch (see PCCC-F07)"], ["Tấm mẫu sơn cùng mẻ / Test panel coated with the batch", "1 tấm mỗi mẻ lò / 1 per oven batch"]])
    + "## 2. Ghi chú, sự cố / Remarks, incidents\n\n"
    + table(["Số / No.", "Giờ / Time", "Nội dung / Description", "Xử lý / Action"], blank=3)
    + sign(SON))

F["PCCC-F14_Phieu-xuat-xuong-kiem-CQ"] = head("PCCC-F14", "PHIẾU XUẤT XƯỞNG KIÊM CHỨNG NHẬN CHẤT LƯỢNG / FACTORY RELEASE NOTE AND CERTIFICATE OF QUALITY (CQ)") + (
    "Hợp đồng, đơn đặt hàng số / Contract, PO No.: ________ · Địa chỉ giao hàng / Delivery address: ________\n\n"
    "## 1. Hàng xuất xưởng / Goods released\n\n"
    + table(["Số / No.", "Tên sản phẩm, quy cách / Product, specification", "Bản vẽ số, bản / Drawing No., rev", "Mã tủ từ … đến … / Serial Nos.", "Số lượng / Qty", "Số kiện / Packages", "Ghi chú / Remarks"], blank=2)
    + "## 2. Vật liệu và lớp phủ / Materials and coating\n\n"
    + table(["Hạng mục / Item", "Quy cách / Specification", "Số lô, số chứng chỉ / Lot, certificate No."], rows=[
        ["Thép tấm vỏ tủ / Cabinet sheet"], ["Thép chân đỡ, lớp mạ kẽm / Stand steel, galvanizing"],
        ["Bột sơn, màu / Powder, colour"]])
    + "## 3. Kết quả kiểm tra của lô / Inspection results of the lot\n\n"
    + table(["Số / No.", "Phép kiểm / Test", "Tiêu chuẩn / Standard", "Tiêu chí / Criteria", "Kết quả / Result", KQ], rows=[
        ["1", "Kích thước, lắp ráp, cửa khóa / Dimensions, assembly, door and lock", "Bản vẽ / Drawing; ISO 2768-1", "Theo bản vẽ / Per drawing"],
        ["2", "Chiều dày màng sơn khô / Dry film thickness", "ISO 2808; ISO 19840", "Trung bình ≥ ________ µm / Mean ≥ nominal"],
        ["3", "Bám dính / Adhesion", "ISO 2409", "Cấp 0 đến 2 / Classification 0 to 2"],
        ["4", "Đóng rắn / Cure", "ASTM D5402", "Không mềm, không bong / No softening or removal"],
        ["5", "Ngoại quan, màu, ghi chữ / Appearance, colour, marking", "Mắt thường / Visual; PCCC-03", "Màu đồng nhất, không khuyết tật; chữ đúng quy cách / Uniform colour, no defects; marking correct"]])
    + "VKG xác nhận lô hàng trên được chế tạo, kiểm tra theo kế hoạch kiểm tra và thử nghiệm của VKG và đạt các tiêu chí trên; hồ sơ kiểm tra từng công đoạn lưu tại VKG, xuất trình khi khách hàng yêu cầu. / VKG certifies that this lot was manufactured and inspected to VKG's inspection and test plan and meets the above criteria; stage inspection records are kept by VKG and available on request. Biên bản kiểm cuối số / Final inspection record No.: ________\n\n"
    + table(["Người kiểm tra (QC) / QC inspector", "Đại diện VKG (ký, đóng dấu) / For VKG (signature, stamp)", "Người nhận hàng / Received by"], [["Họ và tên / Full name: ____________________"] * 3, ["Chữ ký, ngày / Signature, date:"] * 3]))

os.makedirs(OUT, exist_ok=True)
for name, text in F.items():
    with io.open(os.path.join(OUT, name + "_v1.0.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(name)
