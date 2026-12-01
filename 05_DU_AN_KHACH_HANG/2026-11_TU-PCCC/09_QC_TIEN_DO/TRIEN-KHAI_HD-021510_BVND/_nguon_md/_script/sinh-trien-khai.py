# Sinh nguồn .md của BỘ TRIỂN KHAI đơn hàng theo hợp đồng 021510/HĐ2026/VK-BVND từ bộ biểu chuẩn PCCC-xx.
# Chạy: python -I sinh-trien-khai.py <thư mục ra (_nguon_md của bộ triển khai)> <thư mục _nguon_md của bộ chuẩn>
# Nguyên tắc: chỉ điền thứ có trong hợp đồng (Phụ lục 01, Điều 3, Điều 7) và trong PCCC-03; số đo thực tế, số lô,
# tên người, số bản vẽ, số lệnh sản xuất để trống. Không lấy giá, tài khoản ngân hàng.
import sys, os, io, re

OUT, STD = sys.argv[1], sys.argv[2]
HD = "021510/HĐ2026/VK-BVND"
KH = "Công ty CP Thương mại BVND"
PRE = "HD021510"

# ---- nạp bộ biểu chuẩn (không ghi file của bộ chuẩn) ----
src = io.open(os.path.join(STD, "_script", "sinh-bieu-mau.py"), encoding="utf-8").read()
src = src[:src.index("os.makedirs(OUT")]
src, n = re.subn(r'(?m)^CLIENT = .*$', 'CLIENT = "Khách hàng / Client: %s · HĐ / Contract: %s"' % (KH, HD), src)
if n != 1: raise SystemExit("CLIENT")
G = {}
exec(src, G)
F = G["F"]

def rep(t, a, b):
    if a not in t: raise SystemExit("KHONG THAY: " + a[:70])
    return t.replace(a, b)

def fill(t, marker, rows):
    L = t.split("\n")
    i = [k for k, x in enumerate(L) if x.startswith("|") and marker in x]
    if len(i) != 1: raise SystemExit("BANG: " + marker)
    i = i[0]; n = L[i].count("|") - 1; j = i + 2
    while j < len(L) and L[j].startswith("|"): j += 1
    new = ["| " + " | ".join(list(r) + [""] * (n - len(r))) + " |" for r in rows]
    return "\n".join(L[:i + 2] + new + L[j:])

T = {
 "CE01": dict(ten="Tủ PCCC đôi, 2 cánh", en="Double-door fire hose cabinet", kt="W1300 × D____ × H(1200+100) mm", sl=6, slug="Tu-doi-W1300"),
 "CE11": dict(ten="Tủ PCCC đơn, 1 cánh", en="Single-door fire hose cabinet", kt="W800 × D350 × H(700+100) mm", sl=5, slug="Tu-don-W800"),
 "CE12": dict(ten="Tủ PCCC đơn đựng bình cứu hỏa", en="Fire extinguisher cabinet", kt="W300 × D330 × H(____+100) mm", sl=19, slug="Tu-don-W300"),
}
# Chi tiết tấm theo danh mục bản vẽ chấn BV_CHAN_<mã>_PCCC (bộ kỹ thuật 19/11/2026): mã, tên, vật liệu, SL mỗi tủ, số đường chấn, dài phôi, rộng phôi
PART = {
 "CE01": [("SM06","Chân tủ U100x50","thép carbon 6",2,2,450.00,177.16),("SM01","Thân tủ","tôn mạ kẽm điện phân 2",1,8,2295.45,1199.82),("SM01A","Kệ giữa","tôn mạ kẽm điện phân 2",1,3,1287.60,451.14),
          ("SM01B","Bass đỡ kệ","tôn mạ kẽm điện phân 2",1,1,406.60,50.18),("SM01C","Bass đỡ kệ (đối xứng)","tôn mạ kẽm điện phân 2",1,1,406.60,50.18),("SM02","Đáy tủ","tôn mạ kẽm điện phân 2",1,3,1296.00,498.74),
          ("SM04","Nóc tủ","tôn mạ kẽm điện phân 2",1,1,1300.00,504.48),("SM05","Cửa tủ","tôn mạ kẽm điện phân 2",2,5,1179.36,702.34),("BK01","Bass khóa V25x25x15","tôn mạ kẽm điện phân 2",2,1,38.58,25.00),("SM03","Đố trên","tôn mạ kẽm điện phân 2",1,3,1296.00,69.74)],
 "CE11": [("SM06","Chân tủ U100x50","thép carbon 6",2,2,325.00,177.16),("SM01","Thân tủ","tôn mạ kẽm điện phân 2",1,8,1545.45,699.75),("SM02","Đáy tủ","tôn mạ kẽm điện phân 2",1,3,796.00,368.74),
          ("SM04","Nóc tủ","tôn mạ kẽm điện phân 2",1,1,800.00,379.48),("SM05","Cửa tủ","tôn mạ kẽm điện phân 2",1,4,832.36,679.36),("BK01","Bass khóa V25x25x15","tôn mạ kẽm điện phân 2",1,1,38.58,25.00),("SM03","Đố cửa trên","tôn mạ kẽm điện phân 2",1,3,796.00,69.74)],
 "CE12": [("SM06","Chân tủ U100x50","thép carbon 6",2,2,300.00,177.16),("SM01","Thân tủ","tôn mạ kẽm điện phân 2",1,8,981.45,734.74),("SM02","Đáy tủ","tôn mạ kẽm điện phân 2",1,3,348.74,296.00),
          ("SM03","Đố trên","tôn mạ kẽm điện phân 2",1,3,296.00,69.74),("SM04","Nóc tủ","tôn mạ kẽm điện phân 2",1,1,359.48,300.00),("SM05","Cửa tủ","tôn mạ kẽm điện phân 2",1,4,714.36,332.36),("BK01","Bass khóa V25x25x15","tôn mạ kẽm điện phân 2",1,1,38.58,25.00)],
}
TO = {"CE01": 11, "CE11": 8, "CE12": 8}
# chi tiết chính kiểm sau chấn và số tờ trong bản vẽ chấn (theo thứ tự danh mục)
SAU = {"CE01": [("SM01","Thân tủ",3),("SM02","Đáy tủ",7),("SM04","Nóc tủ",8),("SM05","Cửa tủ",9)],
       "CE11": [("SM01","Thân tủ",3),("SM02","Đáy tủ",4),("SM04","Nóc tủ",5),("SM05","Cửa tủ",6)],
       "CE12": [("SM01","Thân tủ",3),("SM02","Đáy tủ",4),("SM04","Nóc tủ",6),("SM05","Cửa tủ",7)]}
def tol_m(x):   # ISO 2768-1 cấp m (theo hiểu biết chung, chưa đối chiếu bản gốc)
    for lim, v in [(3,"0,1"),(6,"0,1"),(30,"0,2"),(120,"0,3"),(400,"0,5"),(1000,"0,8"),(2000,"1,2"),(4000,"2")]:
        if x <= lim: return "±" + v
def so(x): return ("%.2f" % x).replace(".", ",")
def ma(k, i): return "021510-%s-%02d" % (k, i)
def dai(k): return "021510-%s-01 đến %02d" % (k, T[k]["sl"])
def dai2(k): return "021510-%s-01 đến / to %02d" % (k, T[k]["sl"])

R = {}  # tên file -> nội dung

# ---- F01 ----
t = F["PCCC-F01_Kiem-vat-tu-dau-vao"]
t = fill(t, "Tên vật tư, quy cách", [
    ["1", "Tôn mạ kẽm điện phân dày 2 mm (thân tủ CE01, CE11, CE12) / Electro-galvanized steel sheet 2 mm"],
    ["2", "Thép carbon dày 6 mm, U100×50 (chân tủ, 2 chân mỗi tủ), mạ kẽm nhúng nóng / Carbon steel 6 mm, U100×50, hot-dip galvanized"],
    ["3", "Bản lề, móc chì inox 304 / Hinges, seal hooks, stainless steel 304"],
    ["4", "Tay nắm inox mạ crom mờ; lưới thép không gỉ lót cửa chớp (CE01, CE11) / Handle, stainless steel, satin chrome; stainless steel mesh behind louvres"],
])
t = fill(t, "Tên sản phẩm, màu", [
    ["1", "Bột sơn tĩnh điện, đỏ RAL 3000 / Powder coating, red RAL 3000"],
    ["2", "Sơn Polyurethane (PU) ghi chữ, màu trắng / PU marking paint, white"],
    ["3", "Hóa chất tẩy dầu mỡ / Degreasing chemical"],
    ["4", "Hóa chất phốt phát hóa / Phosphating chemical"],
])
t = rep(t, "Kết luận / Conclusion:", "Chứng từ phải có theo Điều 7 hợp đồng / Documents required by contract clause 7: CO và CQ (vật liệu nhập khẩu) hoặc giấy chứng nhận xuất xưởng (vật liệu trong nước); chứng chỉ vật liệu MTC; chứng nhận xuất xứ của sơn. / CO and CQ (imported) or factory release certificate (domestic); mill test certificate (MTC); certificate of origin of the paint.\n\nKết luận / Conclusion:")
R["PCCC-F01_Kiem-vat-tu-dau-vao"] = t

# ---- F02 theo mã tủ: tờ kiểm chi tiết cắt, chấn và tờ kiểm tủ trước sơn (bảng gom) ----
M = "ISO 2768-1 m: "
def kt(ten, x): return [ten, str(x), M + tol_m(x)]
CHUNG = [["Chênh hai đường chéo mặt trước / Difference of front diagonals"], ["Khe cửa / Door gaps"], ["Độ phẳng cánh cửa / Door flatness"]]
DIM = {
 "CE01": [kt("Rộng bao W / Overall width", 1300), ["Sâu bao D / Overall depth", "", "ISO 2768-1 m"], kt("Cao thân tủ H / Body height", 1200), kt("Cao chân tủ / Stand height", 100)] + CHUNG +
         [["Lỗ bắt sàn ở chân tủ, 2 lỗ mỗi chân / Floor fixing holes, 2 per stand", "14", M + "±0,2"], ["Lỗ xả đáy tủ, 3 lỗ / Drain holes, 3 off", "Ø12", M + "±0,2"],
          ["Vách ngăn ngang chia 2 ngăn bằng nhau / Horizontal partition, two equal compartments"], ["Cửa chớp thông gió, mái dốc: vị trí, kích thước / Louvres, sloped roof"]],
 "CE11": [kt("Rộng bao W / Overall width", 800), kt("Sâu bao D / Overall depth", 350), kt("Cao thân tủ H / Body height", 700), kt("Cao chân tủ / Stand height", 100)] + CHUNG +
         [["Lỗ bắt sàn ở chân tủ, 2 lỗ mỗi chân / Floor fixing holes, 2 per stand", "12", M + "±0,2"], ["Lỗ xả đáy tủ, 3 lỗ / Drain holes, 3 off", "Ø12", M + "±0,2"],
          ["Cửa chớp thông gió, mái dốc: vị trí, kích thước / Louvres, sloped roof"]],
 "CE12": [kt("Rộng bao W / Overall width", 300), kt("Sâu bao D / Overall depth", 330), ["Cao thân tủ H / Body height", "", "ISO 2768-1 m"], kt("Cao chân tủ / Stand height", 100)] + CHUNG +
         [["Lỗ bắt sàn ở chân tủ, 2 lỗ mỗi chân / Floor fixing holes, 2 per stand", "", "ISO 2768-1 m"], ["Lỗ xả đáy tủ, 4 lỗ / Drain holes, 4 off", "Ø12", M + "±0,2"],
          ["Mái dốc / Sloped roof"]],
}
for k, v in T.items():
    t = F["PCCC-F02_Kiem-kich-thuoc-ngoai-quan-gia-cong"]
    t = rep(t, "Loại tủ / Cabinet type: ________ · Bản vẽ số, bản / Drawing No., rev: ________ · Mã tủ / Cabinet No.: ________",
            "Loại tủ / Cabinet type: %s, %s, %s / %s · Bản vẽ số, bản / Drawing No., rev: ________ · Mã tủ / Cabinet No.: 021510-%s-____" % (k, v["ten"], v["kt"], v["en"], k))
    t0 = t
    # tờ kiểm tủ trước sơn: mục 1 ghi tủ đầu, mục 3 gom các tủ
    t = fill(t, "Vị trí, kích thước kiểm", [[str(i + 1)] + r for i, r in enumerate(DIM[k])])
    t = rep(t, "Kích thước tối thiểu phải đo", "Mục 1 ghi cho tủ đầu, mục 3 ghi các tủ còn lại. Ô danh nghĩa còn trống: ghi theo bản vẽ. / Section 1 is for the first cabinet, section 3 for the others. Blank nominal values: per drawing. Kích thước tối thiểu phải đo")
    t = rep(t, "Kiểm công đoạn cắt, chấn (ITP 3.1, 3.2) / Stage check: Mã chi tiết / Part No.: ________ · Chi tiết / Piece: ☐ Đầu / First ☐ Giữa / Middle ☐ Cuối / Last\n\n", "")
    t = fill(t, "Chênh đường chéo / Diagonal difference", [[str(i), ma(k, i)] for i in range(1, v["sl"] + 1)])
    R["PCCC-F02_%s-%s_Kiem-tu-truoc-son" % (k, v["slug"])] = t
    # tờ kiểm chi tiết sau cắt laser, chấn: phôi trải theo danh mục bản vẽ chấn
    t = fill(t0, "Vị trí, kích thước kiểm", [[str(i + 1), "%s_%s %s · dày / thk %s mm · %d cái / pcs · %d chấn / bends" % (k, p[0], p[1], p[2].split()[-1], p[3], p[4]),
              "%s × %s" % (so(p[5]), so(p[6])), M + "%s × %s" % (tol_m(p[5]), tol_m(p[6]))] for i, p in enumerate(PART[k])]
             + [[str(len(PART[k]) + n + 1), "Sau chấn / After bending: %s_%s %s, tờ / sheet %d/%d" % (k, c, ten, to, TO[k]), "", "ISO 2768-1 m"] for n, (c, ten, to) in enumerate(SAU[k])])
    t = rep(t, "Bản vẽ số, bản / Drawing No., rev: ________ · Mã tủ / Cabinet No.: 021510-%s-____" % k, "Bản vẽ chấn / Bending drawing: BV_CHAN_%s_PCCC (%d tờ / sheets), bản / rev: ________" % (k, TO[k]))
    t = rep(t, "Kích thước tối thiểu phải đo ở bước trước sơn (ITP 3.5): cao, rộng, sâu bao ngoài; hai đường chéo mặt trước; khe cửa; độ phẳng cánh cửa; vị trí lỗ lắp. / Minimum features before coating: overall height, width, depth; front diagonals; door gaps; door flatness; mounting holes.",
            "Dòng phôi: danh nghĩa là dài × rộng của phôi trải. Dòng sau chấn: chép dài, rộng, cao mép, góc từ tờ bản vẽ chấn rồi ghi số đo. Mỗi mã kiểm chi tiết đầu, giữa, cuối. / Blank rows: nominal is the flat length × width. After-bending rows: copy length, width, flange height and angles from the bending drawing sheet, then enter the measured values. Check the first, middle and last piece of each part number.")
    i3 = t.index("## 3. Kiểm trước sơn nhiều tủ"); j3 = t.index("Kết luận / Conclusion:")
    t = t[:i3] + t[j3:]
    R["PCCC-F02_%s-%s_Kiem-chi-tiet-cat-chan" % (k, v["slug"])] = t

# ---- F03, F04, F06, F07, F10, F11, F12: chỉ điền khách hàng, hợp đồng ----
for name in ["PCCC-F03_Nhat-ky-dieu-kien-moi-truong", "PCCC-F04_Bien-ban-kiem-chuan-bi-be-mat", "PCCC-F06_Bien-ban-thu-bam-dinh",
             "PCCC-F07_Nhat-ky-lo-say-va-thu-cha-dung-moi", "PCCC-F10_Phieu-khong-phu-hop-va-khac-phuc",
             "PCCC-F11_Danh-muc-thiet-bi-do-va-hieu-chuan", "PCCC-F12_Ho-so-nang-luc-nhan-su-trien-khai"]:
    R[name] = F[name]
t = R["PCCC-F11_Danh-muc-thiet-bi-do-va-hieu-chuan"]
t = rep(t, "Thiết bị hết hạn hiệu chuẩn không được dùng để nghiệm thu. / Equipment out of calibration is not used for acceptance.\n\n", "")
t = rep(t, "Dùng cho ITP 1.3; gồm thiết bị của VKG và của nhà thầu phụ. / For ITP 1.3; VKG and subcontractor equipment.", "Dùng cho ITP 1.3; gồm thiết bị của VKG và nhà thầu phụ; thiết bị hết hạn hiệu chuẩn không dùng để nghiệm thu. / For ITP 1.3; VKG and subcontractor equipment; equipment out of calibration is not used for acceptance.")
t = rep(t, "Khách hàng / Client: %s · HĐ / Contract: %s" % (KH, HD), "Khách hàng / Client: BVND · HĐ / Contract: %s" % HD)
R["PCCC-F11_Danh-muc-thiet-bi-do-va-hieu-chuan"] = t

# ---- F05 theo loại tủ: mỗi tủ một tờ, mặt đo điền sẵn ----
N = ["", "–", "", "", "–", "–"]          # mặt dưới 1 m²: 1 điểm chính, 2 điểm góc
L2 = ["", "", "", "", "", ""]            # mặt từ 1 m² trở lên: 2 điểm chính, 4 điểm góc
FACE = {
 "CE01": [("Cánh trái, mặt ngoài / Left door, outside", N), ("Cánh trái, mặt trong / Left door, inside", N),
        ("Cánh phải, mặt ngoài / Right door, outside", N), ("Cánh phải, mặt trong / Right door, inside", N),
        ("Hông trái / Left side", N), ("Hông phải / Right side", N), ("Nóc / Top", N), ("Đáy / Bottom", N),
        ("Lưng (từ 1 m² trở lên) / Back (1 m² or more)", L2), ("Vách ngăn / Partition", N), ("Chân đỡ / Stand", N)],
 "CE11": [("Cánh cửa, mặt ngoài / Door, outside", N), ("Cánh cửa, mặt trong / Door, inside", N), ("Hông trái / Left side", N),
        ("Hông phải / Right side", N), ("Nóc / Top", N), ("Đáy / Bottom", N), ("Lưng / Back", N), ("Chân đỡ / Stand", N)],
}
FACE["CE12"] = FACE["CE11"]
DU = {"CE01": [1, 6], "CE11": [1], "CE12": [1, 6, 11, 16]}   # tủ đo đủ các mặt: tủ đầu và cứ 5 tủ lấy 1
for k, v in T.items():
    t = F["PCCC-F05_Phieu-do-chieu-day-mang-son"]
    ds = ", ".join("%02d" % i for i in DU[k])
    t = rep(t, "Mã tủ / Cabinet No.: ________\n\n| Số / No. | Mặt đo / Face", "Mã tủ / Cabinet No.: 021510-%s-____ (%s, %s). Tủ đo đủ các mặt / Cabinets measured on all faces: %s. Mỗi tủ một tờ; ô gạch ngang thì không đo. / One sheet per cabinet; dashed cells are not measured.\n\n| Số / No. | Mặt đo / Face" % (k, v["ten"], v["kt"], ds))
    t = fill(t, "Mặt đo / Face", [[str(i + 1), f[0]] + f[1] for i, f in enumerate(FACE[k])])
    t = fill(t, "Số đọc nhỏ nhất", [[str(n + 1), ma(k, i)] for n, i in enumerate([i for i in range(1, v["sl"] + 1) if i not in DU[k]])])
    R["PCCC-F05_%s-%s_Phieu-do-chieu-day-mang-son" % (k, v["slug"])] = t

# ---- F08 ----
t = F["PCCC-F08_Kiem-ngoai-quan-lop-son-va-ghi-chu"]
t = rep(t, "Colour per PCCC-03: ________", "Colour per PCCC-03: đỏ RAL 3000 / red RAL 3000")
t = fill(t, "Yêu cầu theo PCCC-03", [
    ["1", "Loại sơn / Paint type", "Sơn Polyurethane (PU)"], ["2", "Kiểu chữ / Letter style", "Gothic"], ["3", "Chiều cao chữ / Height", "50 mm"],
    ["4", "Khoảng cách giữa các chữ / Space between letters", "15 mm"],
    ["5", "Nội dung, màu, vị trí / Text, colour, position", "Trắng / White. CE01: “Hose Box”, “Tủ đựng vòi chữa cháy”. CE11: ________. CE12: “FIRE EXTINGUISHER”, “BÌNH CỨU HỎA”. Vị trí theo mẫu chữ khách hàng duyệt / Position per the approved sample"],
])
t = fill(t, "Màu đồng nhất / Uniform colour", [["1"], ["2"], ["3"]])
R["PCCC-F08_Kiem-ngoai-quan-lop-son-va-ghi-chu"] = t

# ---- F09 theo loại tủ ----
for k, v in T.items():
    t = F["PCCC-F09_Bien-ban-kiem-cuoi"]
    t = rep(t, "Loại tủ / Cabinet type: ________ · Bản vẽ số, bản / Drawing No., rev: ________ · Lô / Lot: ________ · Số lượng / Qty: ________ · Mã tủ từ … đến … / Cabinet Nos.: ________",
            "Loại tủ / Cabinet type: %s, %s, %s / %s · Bản vẽ số, bản / Drawing No., rev: ________ · Lô / Lot: ________ · Số lượng kiểm / Qty inspected: ________ (hợp đồng / contract: %d) · Mã tủ / Cabinet Nos.: %s" % (k, v["ten"], v["kt"], v["en"], v["sl"], dai2(k)))
    t = fill(t, "Kích thước bao / Overall size", [[str(i), ma(k, i)] for i in range(1, v["sl"] + 1)])
    R["PCCC-F09_%s-%s_Bien-ban-kiem-cuoi" % (k, v["slug"])] = t

# ---- F13 ----
t = F["PCCC-F13_Nhat-ky-phun-bot"]
t = rep(t, '| Sản phẩm, màu / Product, colour | Theo PCCC-03 / Per PCCC-03 |', '| Sản phẩm, màu / Product, colour | ________, đỏ RAL 3000 / red RAL 3000 |')
R["PCCC-F13_Nhat-ky-phun-bot"] = t

# ---- F14: bố cục riêng của đơn hàng cho vừa một trang; hãng, sản phẩm, số lô bột để trống ----
head, table, KQ = G["head"], G["table"], G["KQ"]
t = head("PCCC-F14", "PHIẾU XUẤT XƯỞNG KIÊM CHỨNG NHẬN CHẤT LƯỢNG / FACTORY RELEASE NOTE AND CERTIFICATE OF QUALITY (CQ)") + (
    "## 1. Hàng xuất xưởng / Goods released\n\n"
    + table(["Số / No.", "Mã tủ, sản phẩm / Code, product", "Kích thước (mm) / Size", "Số nhận dạng / Serial Nos.", "SL / Qty", "Số kiện / Packages"],
            rows=[[str(i + 1), "%s: %s / %s" % (k, v["ten"], v["en"]), v["kt"].replace(" mm", ""), dai2(k)] for i, (k, v) in enumerate(T.items())])
    + "## 2. Vật liệu và lớp phủ / Materials and coating\n\n"
    + table(["Hạng mục / Item", "Quy cách; số lô, số chứng chỉ / Specification; lot, certificate No."], rows=[
        ["Vỏ tủ / Cabinet sheet", "Tôn mạ kẽm điện phân 2 mm / Electro-galvanized steel, 2 mm · Số / No.: ______"],
        ["Chân đỡ / Stand", "Thép carbon 6 mm, mạ kẽm nhúng nóng / Carbon steel 6 mm, hot-dip galvanized (ISO 1461) · Số / No.: ________"],
        ["Sơn tĩnh điện / Powder coat", "Đỏ RAL 3000 / Red RAL 3000 · Hãng, sản phẩm, lô / Manufacturer, product, batch: ________"]])
    + "## 3. Kết quả kiểm tra của lô / Inspection results of the lot\n\n"
    + table(["Số / No.", "Phép kiểm / Test", "Tiêu chuẩn / Standard", "Tiêu chí / Criteria", "Kết quả / Result", KQ], rows=[
        ["1", "Kích thước, lắp ráp / Dimensions, assembly", "ISO 2768-1 m", "Theo bản vẽ; cấp m / Per drawing; class m"],
        ["2", "Chiều dày màng sơn khô / Dry film thickness", "ISO 2808; ISO 19840", "Trung bình mỗi mặt ≥ ______ µm; mọi số đọc ≥ 80 % / Mean per face ≥ nominal; all readings ≥ 80 %"],
        ["3", "Bám dính / Adhesion", "ISO 2409", "Cấp 0 đến 2 / Class 0 to 2"],
        ["4", "Đóng rắn / Cure", "ASTM D5402", "Không mềm, không bong / No softening or removal"],
        ["5", "Ngoại quan, màu, chữ / Appearance, marking", "Mắt thường / Visual", "Đồng nhất, không khuyết tật / Uniform, no defects"]])
    + "VKG xác nhận lô hàng trên được chế tạo, kiểm tra theo kế hoạch kiểm tra của VKG và đạt các tiêu chí trên. / VKG certifies that this lot was made and inspected to its inspection and test plan and meets the above criteria. Biên bản kiểm cuối / Final inspection record No.: ______ · Bản vẽ / Drawing No., rev: ______\n\n"
    + table(["Người kiểm tra (QC) / QC inspector", "Đại diện VKG (ký, đóng dấu) / For VKG (signature, stamp)", "Người nhận hàng / Received by"], [["Họ và tên / Full name:"] * 3, ["Chữ ký, ngày / Signature, date:"] * 3]))
R["PCCC-F14_Phieu-xuat-xuong-kiem-CQ"] = t

# ---- PCCC-03 của đơn hàng ----
t = io.open(os.path.join(STD, "PCCC-03_Quy-cach-son-tinh-dien_v1.0.md"), encoding="utf-8").read()
t = rep(t, "| Chân đỡ | Thép carbon dày 6 mm, mạ kẽm nhúng nóng theo ISO 1461 |",
        "| Chân đỡ | Thép tấm carbon dày 6 mm chấn U100×50, 2 chân mỗi tủ, mạ kẽm nhúng nóng theo ISO 1461, sau đó sơn tĩnh điện |\n| Phụ kiện | Bản lề và móc chì inox 304; tay nắm inox mạ crom mờ; lưới thép không gỉ lót sau cửa chớp thông gió (CE01, CE11) |")
t = rep(t, "| Nội dung, màu chữ, vị trí | Theo bản vẽ của đơn hàng |",
        "| Màu chữ | Trắng |\n| Nội dung | CE01, CE11: “Hose Box” và “Tủ đựng vòi chữa cháy”. CE12: “FIRE EXTINGUISHER” và “BÌNH CỨU HỎA” |\n| Vị trí | Theo mẫu chữ đã được khách hàng duyệt |")
t = rep(t, "Khách hàng, đơn hàng: ________ · Loại tủ, số lượng: ________ · Bản vẽ số: ________\n\nYêu cầu khác với mục 2 đến 4 (nếu có): ________",
        "Khách hàng: %s · Hợp đồng: %s ngày 19/10/2026 · Sản phẩm gia công theo bản vẽ của khách hàng, bản vẽ số: ________ · Bản vẽ chấn của VKG: BV_CHAN_CE01_PCCC, BV_CHAN_CE11_PCCC, BV_CHAN_CE12_PCCC\n\n"
        "| Mã tủ | Loại tủ | Kích thước (mm) | Số lượng | Đặc điểm theo hợp đồng |\n|---|---|---|---|---|\n"
        "| CE01 | Tủ PCCC đôi, 2 cánh | W1300 × D473 × H(1200+100) | 6 | 3 bản lề mỗi cánh; vách ngăn ngang chia 2 ngăn bằng nhau; mái dốc; cửa chớp thông gió lót lưới thép không gỉ; lỗ bắt sàn ở chân 14 mm, 2 lỗ mỗi chân; 3 lỗ xả Ø12 ở đáy |\n"
        "| CE11 | Tủ PCCC đơn, 1 cánh | W800 × D350 × H(700+100) | 5 | 3 bản lề; mái dốc; cửa chớp thông gió lót lưới thép không gỉ; lỗ bắt sàn ở chân 12 mm, 2 lỗ mỗi chân; 3 lỗ xả Ø12 ở đáy |\n"
        "| CE12 | Tủ PCCC đơn đựng bình cứu hỏa | W300 × D330 × H(735+100) | 19 | Mái dốc; không có lỗ thông gió; lỗ bắt sàn ở chân 12 mm, 2 lỗ mỗi chân; 4 lỗ xả Ø12 ở đáy |\n\n"
        "Số nhận dạng từng tủ ghi theo dạng 021510-CE01-01.\n\nYêu cầu khác với mục 2 đến 4 (nếu có): ________" % (KH, HD))
R["PCCC-03_Quy-cach-san-pham-va-son-tinh-dien"] = t

# ---- PCCC-07 của đơn hàng ----
t = io.open(os.path.join(STD, "PCCC-07_Danh-muc-ho-so-lo-hang_v1.0.md"), encoding="utf-8").read()
t = rep(t, "Số lệnh sản xuất: ________ · Lô: ________ · Loại tủ, số lượng: ________ · Mã tủ từ … đến …: ________",
        "Khách hàng: %s · Hợp đồng: %s · Số lệnh sản xuất: ________ · Lô: ________ · Mã tủ, số nhận dạng: CE01 %s (6 tủ); CE11 %s (5 tủ); CE12 %s (19 tủ)" % (KH, HD, dai("CE01"), dai("CE11"), dai("CE12")))
t = rep(t, "Khách hàng nhận PCCC-F14; các hồ sơ còn lại xuất trình khi khách hàng yêu cầu kiểm chứng.",
        "Khách hàng nhận PCCC-F14 và các chứng từ theo Điều 7 hợp đồng (bảng dưới); các hồ sơ còn lại đưa khách hàng xem khi có yêu cầu.")
t = rep(t, "Người soát hồ sơ:",
        "Chứng từ giao khách hàng theo Điều 7 hợp đồng:\n\n"
        "| Số | Chứng từ | Dạng, hạn theo hợp đồng | Có | Ngày giao | Ghi chú |\n|---|---|---|---|---|---|\n"
        "| A1 | CO và CQ (vật liệu nhập khẩu) hoặc giấy chứng nhận xuất xưởng (vật liệu trong nước) của vật liệu sản xuất tủ, bản sao y công ty | File scan PDF, trong 10 ngày kể từ ngày nhận tạm ứng | | | |\n"
        "| A2 | Chứng chỉ chất lượng vật liệu MTC hoặc tương đương (thành phần hóa học, mô tả, tiêu chuẩn vật liệu) | File scan PDF, trong 10 ngày kể từ ngày nhận tạm ứng | | | |\n"
        "| A3 | Chứng nhận xuất xứ của loại sơn dùng để sơn | File scan PDF, trong 10 ngày kể từ ngày nhận tạm ứng | | | |\n"
        "| A4 | File bản vẽ | File, trong 10 ngày kể từ ngày nhận tạm ứng | | | |\n"
        "| B1 | CO và CQ hoặc giấy chứng nhận xuất xưởng của vật liệu, bản sao y công ty | Bản cứng, trước ngày giao hàng 5 ngày | | | |\n"
        "| B2 | Chứng chỉ chất lượng vật liệu MTC hoặc tương đương, bản sao y công ty | Bản cứng, trước ngày giao hàng 5 ngày | | | |\n"
        "| B3 | Chứng nhận xuất xứ của loại sơn dùng để sơn | Bản cứng, trước ngày giao hàng 5 ngày | | | |\n"
        "| B4 | Bản vẽ xác nhận sản phẩm thực tế đã chế tạo phù hợp bản vẽ khách hàng đã duyệt, VKG đóng dấu | Bản cứng, trước ngày giao hàng 5 ngày | | | |\n\n"
        "Ngày nhận tạm ứng: 29/10/2026 · Hạn nhóm A: 08/11/2026 · Hạn giao hàng (50 ngày kể từ sau ngày tạm ứng, tính từ 30/10/2026): 18/12/2026 · Hạn nhóm B: 13/12/2026\n\nNgười soát hồ sơ:")
R["PCCC-07_Danh-muc-ho-so-lo-hang"] = t

os.makedirs(OUT, exist_ok=True)
for name, text in sorted(R.items()):
    with io.open(os.path.join(OUT, "%s_%s_v1.0.md" % (PRE, name)), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(name)
