# -*- coding: utf-8 -*-
"""Dựng sơ đồ cơ cấu ĐỘC LẬP (1 trang A3 ngang) từ bảng tính VKG_HR_MoHinhCoCau25_DocLap.
Đọc số người đã tính trong sheet CoCau (cột J) – bảng tính phải được tính lại (mở bằng Excel/LibreOffice rồi lưu).
Chạy: python dung_so_do_doclap.py [đường_dẫn_xlsx]  -> ghi SO-DO-CO-CAU-DOCLAP_v0.2.html (+ .png nếu có Chrome)
Dùng lại bảng màu của dung_so_do.py (q = quản lý, h = gián tiếp, c = QC, s = trực tiếp, o = thuê ngoài).
"""
import os, sys, html, subprocess, shutil
from openpyxl import load_workbook

THU_MUC = os.path.dirname(os.path.abspath(__file__))
XLSX = sys.argv[1] if len(sys.argv) > 1 else os.path.join(THU_MUC, "VKG_HR_MoHinhCoCau25_DocLap_v0.3_2026-11.xlsx")
TEN = "SO-DO-CO-CAU-DOCLAP_v0.3"
e = html.escape

wb = load_workbook(XLSX, data_only=True)
C = wb["CoCau"]; Hv = wb["HoaVon"]; G = wb["GiaDinh"]
pos = {}
for r in range(2, 60):
    b = C[f"B{r}"].value
    if not b or str(b).startswith("TỔNG"):
        break
    pos[r] = dict(ten=b, khoi=C[f"C{r}"].value, noi=C[f"D{r}"].value, fte=C[f"H{r}"].value or 0, n=C[f"K{r}"].value or 0)
def tim(chuoi):
    for r, p in pos.items():
        if p["ten"].startswith(chuoi):
            return p
    raise KeyError(chuoi)
tong = sum(p["n"] for p in pos.values())
tt = sum(p["n"] for p in pos.values() if p["khoi"] == "Trực tiếp")
dt = None
gn = None
sum_don = wb["KhoiLuong"]["B19"].value or 0
for r in range(2, 120):
    if G[f"A{r}"].value == "dt_thietke":
        dt = G[f"C{r}"].value
    if G[f"A{r}"].value == "gio_nguoi":
        gn = G[f"C{r}"].value
hv1 = hv2 = mt = None
for r in range(1, 80):
    a = Hv[f"A{r}"].value or ""
    if a.startswith("Hòa vốn – chỉ quỹ lương"): hv1 = Hv[f"D{r}"].value
    if a.startswith("Hòa vốn – có chi phí"): hv2 = Hv[f"D{r}"].value
    if a.startswith("MỤC TIÊU"): mt = Hv[f"D{r}"].value
ty = lambda v: f"{v/1000:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".") + " tỷ" if v else "—"


kto_tai = kto_max = kto_dt = None
sum_don = wb["KhoiLuong"]["B19"].value or 0
K = wb["KhoiLuong"]
for r in range(1, 80):
    a = K[f"A{r}"].value or ""
    if a.startswith("TẢI 1 KẾ TOÁN"): kto_tai = K[f"D{r}"].value
    if a.startswith("Số đơn/tháng tối đa"): kto_max = K[f"D{r}"].value
    if a.startswith("Doanh thu/năm tương ứng"): kto_dt = K[f"D{r}"].value

def hop(p, lop, ten=None, ghi=""):
    t = ten or p["ten"]
    fte = f"{p['fte']:.2f}".replace(".", ",")
    return (f'<div class="box {lop}"><div class="t">{e(t)}</div>'
            f'<div class="m">{p["n"]} người · FTE {fte} · {e(p["noi"])}</div>'
            + (f'<div class="n">{e(ghi)}</div>' if ghi else "") + "</div>")

gd = tim("Giám đốc"); qd = tim("Quản đốc"); kt = tim("Kỹ thuật"); qc = tim("QC"); kh = tim("Kế hoạch")
kto = tim("Kế toán"); hc = tim("Hành chính"); tx = tim("Lái xe"); kd = tim("Nhân viên kinh doanh")
l6 = tim("Vận hành laser tấm 6"); l12 = tim("Vận hành laser tấm 12"); ch = tim("Thợ chấn"); p1 = tim("Phụ máy – kho CN1")
p2 = tim("Phụ máy – cầu trục"); ha = tim("Thợ hàn"); ht = tim("Thợ hoàn thiện")

body = f"""
<div class="page">
 <div class="dau"><div class="cty">CÔNG TY TNHH TM KT DV VIỆT KHOA · VK GROUP</div>
  <div class="tieude">Sơ đồ cơ cấu dựng từ dưới lên – {tong} người (phương án A)</div>
  <div class="sub">Bản nháp v0.3 · 23/11/2026 · Tính cho doanh thu thiết kế {ty(dt)}/năm, 1 ca, 48 giờ/tuần · Số người = giờ việc ÷ {format(round(gn),',').replace(',','.')} giờ hữu dụng/người/năm, làm tròn theo quy tắc trong bảng tính</div></div>
 <div class="tom">
  <div><span class="lon">{tong}</span> người<br><span class="nho">trực tiếp {tt} · khác {tong-tt}</span></div>
  <div class="dong"><span>Hòa vốn chỉ quỹ lương</span><b>{ty(hv1)}</b></div>
  <div class="dong"><span>Hòa vốn có CP cố định ví dụ</span><b>{ty(hv2)}</b></div>
  <div class="dong"><span>Mục tiêu (lãi 5%)</span><b>{ty(mt)}</b></div>
  <div class="dong"><span>Doanh thu hiện tại</span><b>15,0 tỷ</b></div>
 </div>
 <div class="cay">
  <div class="tang1">{hop(gd, 'q', 'Giám đốc', 'Hướng đi, khách lớn, duyệt chi, nhân sự; kiêm phần chưa giao')}
   <div class="box o ngoai"><div class="t">Dịch vụ kế toán ngoài</div><div class="m">Kế toán trưởng, thuế, BCTC</div><div class="n">Không tính trong số người</div></div></div>
  <div class="tang2">
   <div class="cot"><div class="nhom-t">SẢN XUẤT</div>{hop(qd, 'q', 'Quản đốc sản xuất', 'Điều độ 2 xưởng, ATVSLĐ, kỷ luật xưởng')}
     <div class="con2">{hop(kt, 'h', 'Kỹ thuật – thiết kế – lập trình', 'Báo giá kỹ thuật, trải phẳng, nesting, chương trình chấn')}
     {hop(kh, 'h', 'Kế hoạch – mua hàng – vật tư', 'PO, lịch máy, theo dõi nhà cung cấp')}
     {hop(tx, 'h', 'Lái xe – giao nhận', 'Giao hàng, trung chuyển CN1↔CN2; báo cáo kế hoạch–vật tư')}</div></div>
   <div class="cot hep"><div class="nhom-t">CHẤT LƯỢNG</div>{hop(qc, 'c', 'QC – kiểm soát tài liệu', 'Báo cáo thẳng Giám đốc để độc lập với sản xuất')}</div>
   <div class="cot hep"><div class="nhom-t">TÀI CHÍNH – HÀNH CHÍNH</div>{hop(kto, 'h', 'Kế toán nội bộ', 'Kiêm hồ sơ nhân sự; không giữ tiền mặt')}
     {hop(hc, 'h', 'Hành chính – nhân sự – hỗ trợ KD – thủ quỹ', 'Tuyển dụng, chấm công, BHXH, hợp đồng bán, quỹ tiền mặt nhỏ')}</div>
   <div class="cot hep"><div class="nhom-t">KINH DOANH</div>{hop(kd, 's ks', 'Nhân viên kinh doanh', 'Lương cứng thấp + 1% doanh thu đã thu; Giám đốc giữ khách lớn')}</div>
  </div>
  <div class="nhan-xuong">Toàn bộ thợ và phụ máy báo cáo Quản đốc sản xuất</div>
  <div class="xuong-hang">
   <div class="band"><div class="band-nhan">XƯỞNG CN1 – ĐÔNG HÒA (TP.HCM)</div>
     {hop(l6, 's', 'Vận hành laser tấm 6 kW')}{hop(ch, 's', 'Thợ chấn – đột – laser ống', '3 máy chấn AMADA, đột PEGA 244, laser ống 3 kW')}{hop(p1, 's', 'Phụ máy – kho CN1', 'Nạp tấm, tách chi tiết, nhận và cấp vật tư')}</div>
   <div class="band"><div class="band-nhan">XƯỞNG CN2 – PHƯỚC TÂN (ĐỒNG NAI)</div>
     {hop(l12, 's', 'Vận hành laser tấm 12 kW', 'Kiêm tổ trưởng CN2 nếu đủ năng lực')}{hop(p2, 's', 'Phụ máy – cầu trục – kho bãi CN2')}</div>
   <div class="band dd"><div class="band-nhan">ĐIỀU ĐỘNG THEO ĐƠN – HAI XƯỞNG</div>
     {hop(ha, 's', 'Thợ hàn TIG/MIG/laser')}{hop(ht, 's', 'Thợ hoàn thiện – lắp ráp – mài – đánh bóng')}</div>
  </div>
 </div>

 <div class="the-hang">
  <div class="the"><div class="ct">SỐ NGƯỜI THEO DOANH THU THIẾT KẾ (chạy lại bảng tính 23/11/2026)</div>
   <table class="kq"><tr><th>Doanh thu</th><th>20 tỷ</th><th>25 tỷ</th><th>32 tỷ</th><th>35 tỷ</th><th>40 tỷ</th></tr>
   <tr><td>Số người (PA A)</td><td>22</td><td>24</td><td>27</td><td>30</td><td>31</td></tr>
   <tr><td>Hòa vốn có CP cố định ví dụ</td><td>22,9</td><td>24,2</td><td>25,9</td><td>27,7</td><td>28,3</td></tr>
   <tr><td>Lãi (lỗ) tại doanh thu đó</td><td>(1,1)</td><td>0,3</td><td>2,4</td><td>2,9</td><td>4,6</td></tr></table>
   <div class="ghi">Đơn vị tỷ đồng; lương trung bình, biên đóng góp định mức 39% (sau hoa hồng). Cột 25 tỷ ứng với 24 người: vừa qua hòa vốn.</div></div>
  <div class="the"><div class="ct">MỘT KẾ TOÁN NỘI BỘ CÓ ĐỦ KHÔNG?</div>
   <div class="so-lon">{round(kto_tai*100)}%</div><div class="ghi">tải ở doanh thu thiết kế (≈ {round(sum_don)} đơn, {round(sum_don*2.7+30)} hóa đơn mua, bán/tháng). Đủ tới khoảng {round(kto_max)} đơn/tháng ≈ {ty(kto_dt)}/năm, với điều kiện: dịch vụ ngoài làm thuế, BCTC; kho tự lập phiếu; chấm công máy; chi trả chuyển khoản.</div></div>
  <div class="the"><div class="ct">ĐIỀU KIỆN ĐỂ CƠ CẤU CHẠY</div>
   <ul class="cau"><li>Nhu cầu cắt từ doanh thu ≈ 1.470 giờ/năm = 49% năng lực bố trí người; ~1.540 giờ dư bán thành dịch vụ cắt (~3,5 tỷ giá trị cắt).</li><li>Tăng ca kế hoạch 150 giờ/người/năm, dưới trần 200 giờ.</li><li>Thợ chấn được đào tạo chéo chạy laser 6 kW khi người vận hành nghỉ.</li><li>Giám đốc giữ ~40% doanh thu (khách lớn); NVKD hưởng 1% doanh thu đã thu.</li></ul></div>
 </div>
 <div class="chan">
  <div><b>Phương án B – 25 người:</b> Giám đốc giữ 50% doanh thu nên 2 NVKD (−1), thuê ngoài vận chuyển (−1, cộng ~25 triệu/tháng chi phí cố định). Quỹ lương TB 6,5 tỷ; hòa vốn ≈ 25,7 tỷ với chi phí cố định ví dụ.</div>
  <div><b>Chú giải:</b> <span class="chip q"></span>quản lý <span class="chip h"></span>gián tiếp <span class="chip c"></span>QC <span class="chip s"></span>trực tiếp / kinh doanh <span class="chip o"></span>thuê ngoài · FTE = khối lượng việc quy ra người toàn thời gian. Mọi số giả định ghi ở sheet GiaDinh; chi phí cố định khác đang là số ví dụ – Giám đốc điền ở HoaVon.</div>
 </div>
</div>"""

CSS = r"""
:root{--q:#1F3A5F;--h:#3A6EA5;--hbg:#E6EEF7;--c:#1E7A46;--cbg:#E3F3EA;--s:#C8741A;--sbg:#FFF1DF;--ink:#1c2430;--mut:#55606e}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff;color:var(--ink);font-family:"Segoe UI",Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:420mm 297mm;margin:0}
.page{position:relative;width:420mm;height:297mm;overflow:hidden;padding:9mm 10mm}
.cty{font-size:9.5pt;font-weight:700;letter-spacing:.04em;color:var(--q)}
.tieude{font-size:20pt;font-weight:800;margin-top:1mm}
.sub{font-size:9.5pt;color:var(--mut);margin-top:1mm;width:300mm}
.tom{position:absolute;right:10mm;top:9mm;width:92mm;border:.4mm solid #9aa5b3;border-radius:1.5mm;padding:2mm 3mm;font-size:9.5pt}
.tom .lon{font-size:30pt;font-weight:800;color:var(--q);line-height:1}.tom .nho{color:var(--mut);font-size:9pt}
.dong{display:flex;justify-content:space-between;padding:.8mm 0;border-bottom:.2mm solid #dde2e8}
.cay{margin-top:14mm}
.box{border:.5mm solid #444;padding:1.4mm 2mm;line-height:1.18;background:#fff;margin:1.2mm}
.box .t{font-size:10pt;font-weight:700}.box .m{font-size:9pt;font-weight:600;margin-top:.5mm}.box .n{font-size:8.5pt;margin-top:.6mm;color:#2f3a49}
.box.q{background:var(--q);border-color:var(--q);color:#fff}.box.q .n{color:#dbe6f4}
.box.h{background:var(--hbg);border-color:var(--h)}
.box.c{background:var(--cbg);border:1.2mm double var(--c)}
.box.s{background:var(--sbg);border-color:var(--s);border-left-width:1.6mm}
.box.o{background:#fff;border:.5mm dashed #666;color:#333}
.tang1{display:flex;justify-content:center;gap:10mm;align-items:center}.tang1 .box{width:90mm}
.tang2{display:flex;gap:4mm;margin-top:5mm;border-top:.5mm solid #3d4a5c;padding-top:3mm}
.cot{flex:1.6}.cot.hep{flex:1}
.nhom-t{font-size:8.5pt;font-weight:800;color:var(--mut);letter-spacing:.05em;margin:0 1.2mm}
.con2{display:flex;margin-left:6mm;border-left:.5mm solid #3d4a5c}.con2 .box{flex:1}
.xuong-hang{display:flex;gap:4mm;margin-top:5mm}
.band{flex:1;background:#FFF8EE;border:.4mm solid #F0C998;border-radius:2mm;padding:2mm;display:flex;flex-wrap:wrap;align-content:flex-start}
.band .box{flex:1 1 40%}
.band-nhan{flex:0 0 100%;font-size:9pt;font-weight:700;color:var(--s);text-align:center}
.chan{position:absolute;left:10mm;bottom:8mm;width:400mm;font-size:9pt;line-height:1.35;color:var(--mut);border-top:.3mm solid #9aa5b3;padding-top:1.5mm}
.chan div+div{margin-top:1mm}
.nhan-xuong{font-size:8.5pt;font-style:italic;color:#555;margin:4mm 0 -3mm 1mm}
.the-hang{display:flex;gap:4mm;margin-top:6mm}.the{flex:1;border:.4mm solid #9aa5b3;border-radius:1.5mm;padding:2.2mm 3mm}
.ct{font-size:9pt;font-weight:800;letter-spacing:.04em;color:var(--q);margin-bottom:1.6mm}
table.kq{border-collapse:collapse;width:100%;font-size:9.5pt}.kq th,.kq td{padding:1mm 1.5mm;border-bottom:.2mm solid #dde2e8;text-align:right}.kq th:first-child,.kq td:first-child{text-align:left}
.ghi{font-size:8.8pt;color:var(--mut);margin-top:1.6mm;line-height:1.3}.so-lon{font-size:28pt;font-weight:800;color:var(--c);line-height:1}
.cau{font-size:9pt;padding-left:4.5mm;line-height:1.3}.cau li{margin-bottom:.8mm}
.chip{display:inline-block;width:3.2mm;height:3.2mm;margin:0 1mm 0 2mm;vertical-align:-.3mm;border:.3mm solid #444}
.chip.q{background:var(--q)}.chip.h{background:var(--hbg);border-color:var(--h)}.chip.c{background:var(--cbg);border-color:var(--c)}.chip.s{background:var(--sbg);border-color:var(--s)}.chip.o{border-style:dashed}
"""
out = os.path.join(THU_MUC, TEN + ".html")
with open(out, "w", encoding="utf-8") as f:
    f.write(f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>{TEN}</title><style>{CSS}</style></head><body>{body}</body></html>')
print("Đã ghi", out)
chrome = shutil.which("google-chrome") or shutil.which("chromium") or r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if chrome and os.path.exists(chrome):
    png = os.path.join(THU_MUC, TEN + ".png")
    subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--window-size=1588,1123",
                    f"--screenshot={png}", "file://" + out.replace("\\", "/")], capture_output=True)
    pdf = os.path.join(THU_MUC, TEN + ".pdf")
    subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", "file://" + out.replace("\\", "/")], capture_output=True)
    print("Đã xuất", png, pdf)
