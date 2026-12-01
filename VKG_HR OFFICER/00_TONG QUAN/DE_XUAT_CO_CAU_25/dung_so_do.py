# -*- coding: utf-8 -*-
"""Dựng sơ đồ tổ chức 25 người (3 trang A3 ngang) từ du_lieu_dinh_bien.json.
Chạy: python dung_so_do.py            -> ghi HTML và bảng .md
      python dung_so_do.py --xuat     -> thêm PDF, 3 PNG, báo cáo bố cục (cần Microsoft Edge)
"""
import json, os, re, subprocess, sys, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kiem_tu_dong as K

THU_MUC = os.path.dirname(os.path.abspath(__file__))
TEN = "SO-DO-TO-CHUC-25_v0.1"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

d = K.nap()
P = {p["id"]: p for p in d["positions"]}
KQ, SO = K.chay_kiem(d)
BO_CUC = None
e = H.escape


def nguoi(n):
    return f"{n} người"


def noi_chu(p):
    return p["noi"] + (f" ({p['noi_ghi']})" if p["noi_ghi"] else "")


# ---------------------------------------------------------------- trang 1
VAI_NGAN = {"laser_ong": "Laser ống; đột theo đợt", "tho_chan": "Ba máy chấn; một người bậc cao",
            "tho_han": "Một người chuyên hàn laser",
            "laser12": "Phụ máy, dự phòng; cầu trục khi được giao", "lap_mai": "Đào tạo chấn cho máy chấn nhỏ",
            "ldpt_cn2": "Nhận hàng, ghi kho, bãi"}
HINH = {"hop": [], "doan": []}


def hop(x, y, w, h, lop, tieu_de, meta="", ghi_chu="", extra="", ma=None, sl=0):
    if ma:
        HINH["hop"].append({"id": ma, "x": x, "y": y, "w": w, "h": h, "sl": sl})
    s = f'<div class="box {lop}" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm"' + (f' data-id="{ma}"' if ma else "") + '>'
    s += f'<div class="t">{e(tieu_de)}</div>'
    if meta:
        s += f'<div class="m">{e(meta)}</div>'
    if ghi_chu:
        s += f'<div class="n">{e(ghi_chu)}</div>'
    return s + extra + "</div>"


def duong(x1, y1, x2, y2, lop=""):
    HINH["doan"].append([x1, y1, x2, y2, lop])
    return f'<line class="ln {lop}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'


def trang1():
    HINH["hop"].clear(); HINH["doan"].clear()
    W, G = 50, 4
    L2Y, L2H = 78, 32
    BUS1, BUS2 = 73, 115
    L3Y, L3H = 122, 28
    cx = lambda x: x + W / 2
    b, ln = [], []

    # tiêu đề
    b.append(f'<div class="dau"><div class="cty">{e(d["ten_cong_ty"])}</div>'
             f'<div class="tieude">SƠ ĐỒ TỔ CHỨC ĐỀ XUẤT · QUY MÔ 25 NGƯỜI</div></div>')
    b.append(f'<div class="dau-phai"><b>Bản đề xuất để Giám đốc so sánh, chưa phải quyết định</b><br>'
             f'Ngày {d["ngay"]} · bản {d["phien_ban"]} · Trang 1/3: sơ đồ tổ chức</div>')

    gd, pgd, qd = P["gd"], P["pgd_kd"], P["qd"]
    # cấp cao
    b.append(hop(118, 30, 50, 10, "hdtv", "Hội đồng thành viên", "", "", ma="hdtv"))
    b.append(hop(118, 44, 50, 24, "q", gd["ten"], f"{nguoi(gd['sl'])} · {gd['noi']}", gd["vai"], ma="gd", sl=gd["sl"]))
    ln.append(duong(143, 40, 143, 44))
    b.append(hop(202, 46, 58, 20, "o", "Kế toán trưởng", "Thuê dịch vụ ngoài", "Ngoài 25 người, không tính vào định biên", ma="kt_truong"))
    ln.append(duong(168, 56, 202, 56, "dut"))
    b.append('<div class="nhan-duong" style="left:169mm;top:51mm;width:32mm">hợp đồng dịch vụ</div>')
    ln.append(duong(143, 68, 143, BUS1))

    # hàng 2
    cot = {"tkt": 10, "pgd_kd": 64, "ke_toan": 118, "qc": 172, "qd": 226}
    lop = {"tkt": "h", "pgd_kd": "q", "ke_toan": "h", "qc": "c", "qd": "q"}
    for i, x in cot.items():
        p = P[i]
        meta = f"{nguoi(p['sl'])} · {noi_chu(p)}"
        vai = p["vai"]
        if i == "qc":
            vai = vai + ". Báo cáo thẳng Giám đốc."
        b.append(hop(x, L2Y, W, L2H, lop[i], p["ten"], meta, vai, ma=i, sl=p["sl"]))
        ln.append(duong(cx(x), BUS1, cx(x), L2Y, "qc" if i == "qc" else ""))
    ln.append(duong(cx(10), BUS1, cx(226), BUS1))

    # nhánh Quản đốc
    kids = [("pt_gct", 118, "s"), ("pt_han", 172, "s"), ("pt_cn2", 226, "s"), ("thu_mua", 280, "h")]
    ln.append(duong(cx(226), L2Y + L2H, cx(226), BUS2))
    ln.append(duong(cx(118), BUS2, cx(280), BUS2))
    # band sản xuất
    b.insert(0, '<div class="band" style="left:114mm;top:118.5mm;width:166mm;height:141.5mm"></div>')
    b.append('<div class="band-nhan" style="left:114mm;top:252mm;width:166mm">SẢN XUẤT TRỰC TIẾP · 17 người trong 3 tổ (kể cả ba người phụ trách tổ)</div>')
    for i, x, l in kids:
        p = P[i]
        ln.append(duong(cx(x), BUS2, cx(x), L3Y))
        if i == "thu_mua":
            b.append(hop(x, L3Y, W, L3H + 6, "h", p["ten"], f"{nguoi(p['sl'])} · {p['noi']}", p["vai"], ma=i, sl=p["sl"]))
            continue
        to_ten = d["to"][p["to"]]
        n_to = SO["to"][p["to"]]
        tieu = f"{to_ten} · {n_to} người"
        vai_to = {"GCT": "Thợ laser chính, làm chương trình cắt", "HAN": "Thợ hàn bậc cao; hàn TIG, MIG, inox", "CN2": "Thợ laser 12 kW chính"}[p["to"]]
        b.append(hop(x, L3Y, W, L3H, "s to", tieu, f"Người phụ trách tổ: {nguoi(p['sl'])} · {p['noi']}", vai_to, ma=i, sl=p["sl"]))
        # thành viên
        mem = [m for m in d["positions"] if m["bao_cao"] == i]
        yy = L3Y + L3H + 5
        sp_x = x + 2.5
        ycuoi = yy
        for m in mem:
            ten = m.get("ngan", m["ten"])
            meta = f"{nguoi(m['sl'])} · {m['noi']}"
            hh = 21
            b.append(hop(x + 6, yy, W - 6, hh, "s", ten, meta, VAI_NGAN.get(m["id"], ""), ma=m["id"], sl=m["sl"]))
            ln.append(duong(sp_x, yy + hh / 2, x + 6, yy + hh / 2))
            ycuoi = yy + hh / 2
            yy += hh + 3
        ln.append(duong(sp_x, L3Y + L3H, sp_x, ycuoi))
    # kỹ thuật triển khai
    kt = P["kt_tk"]
    b.append(hop(10, L3Y, W, L3H, "h", kt["ten"], f"{nguoi(kt['sl'])} · {kt['noi']}", kt["vai"], ma="kt_tk", sl=kt["sl"]))
    ln.append(duong(cx(10), L2Y + L2H, cx(10), L3Y))

    # đối trọng mua - nhận hàng (lấy từ cờ trong dữ liệu)
    ai = lambda co: ", ".join(P[i].get("ngan", P[i]["ten"]).split(" (")[0] for i in P if co in P[i]["co"])
    b.append('<div class="card dt" style="left:283mm;top:162mm;width:47mm;height:88mm"><div class="ct">MUA VÀ NHẬN HÀNG</div>'
             f'<p><b>Duyệt mua:</b> Giám đốc; Quản đốc trong kế hoạch tháng</p>'
             f'<p><b>Đặt hàng:</b> {e(ai("dat_hang"))}</p>'
             f'<p><b>Nhận hàng, giữ kho:</b> {e(ai("nhan_hang"))}</p>'
             '<p><b>Kiểm vật tư quan trọng đầu vào:</b> QC</p>'
             '<p class="ket">Không ai vừa duyệt mua vừa nhận hàng; người đặt hàng không giữ kho.</p></div>')

    # chú giải
    leg = ['<div class="card" style="left:10mm;top:156mm;width:100mm;height:96mm"><div class="ct">CHÚ GIẢI</div>']
    for lp, ten, mo in [("q", "Quản lý (3)", "Giám đốc, Phó Giám đốc Kinh doanh, Quản đốc Sản xuất"),
                        ("h", "Chuyên môn hỗ trợ (5)", "Kỹ thuật, kế toán–hành chính–nhân sự, thu mua–giao hàng"),
                        ("c", "QC: nét kép, đường xanh", "Báo cáo thẳng Giám đốc; tính trong nhóm hỗ trợ (5)"),
                        ("s", "Sản xuất trực tiếp (17)", "Ba tổ; người phụ trách tổ vẫn đứng máy"),
                        ("o", "Nét đứt: ngoài 25 người", "Kế toán trưởng: hợp đồng dịch vụ")]:
        leg.append(f'<div class="lg"><span class="sw box {lp}"></span><span><b>{e(ten)}</b><br>{e(mo)}</span></div>')
    leg.append('<div class="lg-ghi">Mỗi ô ghi: chức danh · số người · nơi làm việc. '
               'Đường nối là quan hệ báo cáo: mỗi người báo cáo đúng một người.</div></div>')
    b.append("".join(leg))

    # khung số liệu (bên phải)
    q, hh_, s_ = SO["nhom"]["QL"], SO["nhom"]["HT"], SO["nhom"]["SX"]
    stat = f'''<div class="card so" style="left:338mm;top:30mm;width:72mm;height:100mm">
<div class="ct">KHUNG SỐ LIỆU</div>
<div class="lon">{SO["tong"]}<span> người</span></div>
<div class="dong"><span>Xưởng CN1</span><b>{SO["noi"]["CN1"]}</b></div>
<div class="dong"><span>Xưởng CN2</span><b>{SO["noi"]["CN2"]}</b></div>
<div class="thanh"><i class="q" style="width:{q/25*100}%"></i><i class="h" style="width:{hh_/25*100}%"></i><i class="s" style="width:{s_/25*100}%"></i></div>
<div class="dong"><span><em class="chip q"></em>Quản lý</span><b>{q} · {SO["pct"]["QL"]}%</b></div>
<div class="dong"><span><em class="chip h"></em>Chuyên môn hỗ trợ</span><b>{hh_} · {SO["pct"]["HT"]}%</b></div>
<div class="dong"><span><em class="chip s"></em>Sản xuất trực tiếp</span><b>{s_} · {SO["pct"]["SX"]}%</b></div>
<div class="dong dam"><span>Gián tiếp (quản lý + hỗ trợ)</span><b>{SO["gian_tiep"]} · {round(SO["gian_tiep"]*100/25)}%</b></div>
<div class="phu">Ngoài 25: kế toán trưởng thuê dịch vụ ngoài.</div>
</div>
<div class="card so" style="left:338mm;top:136mm;width:72mm;height:38mm">
<div class="ct">SỐ NGƯỜI BÁO CÁO TRỰC TIẾP</div>
<div class="dong"><span>Giám đốc</span><b>{SO["so_bao_cao"]["Giám đốc"]}</b></div>
<div class="dong"><span>Quản đốc Sản xuất</span><b>{SO["so_bao_cao"]["Quản đốc Sản xuất"]}</b></div>
<div class="dong"><span>Ba người phụ trách tổ</span><b>4 · 5 · 5</b></div>
</div>
<div class="card" style="left:338mm;top:180mm;width:72mm;height:60mm"><div class="ct">GIÁM ĐỐC CẦN CHỌN</div>
<ol class="cau"><li>Tên chức danh người điều hành sản xuất: Quản đốc Sản xuất (đề xuất) hay Phó Giám đốc Sản xuất.</li>
<li>Đại diện ISO: Trưởng kỹ thuật (đề xuất) hay QC.</li>
<li>Định biên 25 hay 26.</li>
<li>CN1 có 19 người, sát mốc 20 người mà đề xuất nêu cho đội PCCC cơ sở.</li></ol></div>'''
    b.append(stat)

    # chân trang
    b.append('<div class="chan" style="left:10mm;top:266mm;width:400mm">'
             '<div><b>CN1</b> = xưởng Đông Hòa, Chi nhánh Công ty TNHH Thương mại Kỹ thuật Dịch vụ Việt Khoa, mã số 0311563372-002, '
             '144/46 đường Thống Nhất, KP Tân Hòa, P. Đông Hòa, TP.HCM (nay là số 42A Thống Nhất). '
             '<b>CN2</b> = xưởng Phước Tân, Địa điểm kinh doanh 001 (mã 00001) của công ty, Tổ 13, KP Tân Lập, P. Phước Tân, Đồng Nai.</div>'
             '<div>Ghép máy với người và diện tích xưởng: xem trang 2; số máy hàn, cách chia máy mài theo xưởng, cầu trục, xe nâng còn chờ xác nhận. '
             'Đề xuất dựa vào đặc thù công việc gia công kim loại tấm và danh mục máy đã ghi nhận, không dựa vào số người hiện có. '
             'Chưa kiểm được bằng tiền: 68% trực tiếp là tỷ lệ cấu trúc.</div></div>')
    return "".join(b), "".join(ln)


# ---------------------------------------------------------------- trang 2
def chip(pos_id, n, ghi=""):
    p = P[pos_id]
    ten = p.get("ngan", p["ten"])
    if n == 0:
        return f'<div class="chip-t">{e(ghi)}</div>'
    s = f'<div class="chip2 {"s" if p["nhom"]=="SX" else "h"}"><b>{e(ten)}</b>'
    if n > 1:
        s += f" × {n}"
    if ghi:
        s += f'<span> · {e(ghi)}</span>'
    return s + "</div>"


def trang2():
    out = [f'<div class="dau"><div class="cty">{e(d["ten_cong_ty"])}</div>'
           f'<div class="tieude">GHÉP MÁY VỚI NGƯỜI · THEO ĐỀ XUẤT 25 NGƯỜI</div></div>'
           f'<div class="dau-phai"><b>Bản đề xuất, nhiều ô còn chờ xác nhận</b><br>Ngày {d["ngay"]} · bản {d["phien_ban"]} · Trang 2/3: máy và người</div>']
    out.append('<div class="chu-giai-2"><span class="cx">CHỜ XÁC NHẬN</span> = phiếu năng lực máy (bản Giám đốc điền) chưa có số, không tự điền. '
               '<span class="gd">GIẢ ĐỊNH</span> = vị trí làm việc giả định của đề xuất, cần số máy thật để kiểm. '
               'Máy chủ chốt (<span class="ck">★</span>) luôn có một người chính và một người dự phòng đã đào tạo chéo. '
               '<b>Tình trạng máy: các máy trong hồ sơ năng lực máy đều đang dùng (Giám đốc xác nhận 23/11/2026).</b></div>')
    out.append('<div class="p2body">')
    for xuong, nhan in [("CN1", "XƯỞNG CN1 ĐÔNG HÒA · 19 người (11 sản xuất, 8 gián tiếp) · 1.000 m² gồm văn phòng chính"), ("CN2", "XƯỞNG CN2 PHƯỚC TÂN · 6 người sản xuất, chưa có văn phòng riêng · 1.000 m² xưởng và 500 m² kho bãi")]:
        out.append(f'<div class="xuong"><div class="xt">{nhan}</div>')
        out.append('<div class="mhead"><span>Máy, khu làm việc</span><span></span><span>Người chính</span><span></span><span>Người dự phòng</span><span>Ghi chú và điểm chờ xác nhận</span></div>')
        for m in [x for x in d["so_do_may"] if x["noi"] == xuong]:
            sao = ' <span class="ck">★</span>' if m.get("chu_chot") else ""
            ro = "".join(f'<span class="ro">{e(r)}</span>' for r in m["ro"])
            ch = "".join(chip(c["pos"], c["n"], c.get("ghi", "")) for c in m["chinh"])
            dp = "".join(chip(c["pos"], c["n"], c.get("ghi", "")) for c in m["du_phong"])
            tag = "".join(f'<span class="tgi"><span class="cx">CHỜ XÁC NHẬN</span> <span class="tx">{e(c)}</span></span>' for c in m["cho"])
            if m["gia_dinh"]:
                tag = f'<span class="tgi"><span class="gd">GIẢ ĐỊNH</span> <span class="tx">{e(m["gia_dinh"])}</span></span>' + tag
            if m["ghi"]:
                tag += f'<span class="gc">{e(m["ghi"])}</span>'
            out.append(f'<div class="mrow"><div class="mc"><b>{e(m["ten"])}</b>{sao}<br>{ro}</div>'
                       f'<div class="ar">▶</div><div class="pc">{ch}</div><div class="ar d">▷</div><div class="pc">{dp}</div><div class="tg">{tag}</div></div>')
        out.append("</div>")
    out.append('</div>')
    out.append('<div class="cuoi2"><b>Sức chứa (kiểm sơ bộ theo diện tích hồ sơ chung).</b> CN1: 19 người (11 sản xuất, 8 gián tiếp) trên 1.000 m², khoảng 53 m² mỗi người, đã gồm máy, văn phòng, kho. '
               'CN2: 6 người trên 1.000 m² xưởng, khoảng 167 m² mỗi người, cộng 500 m² kho bãi. <b>Mặt bằng không phải điểm nghẽn ở 25 người; điểm nghẽn là số máy và số bàn hàn.</b> '
               'Chưa kiểm: diện tích chiếm của từng máy, chiều cao nhà xưởng, chỗ để hàng chờ. '
               '<b>Nếu xưởng chật: giảm người ở khâu phụ (phụ máy, lắp ráp), không giảm thợ chạy máy chính; tăng ca thay vì thêm người.</b> '
               '<span class="cx">CHỜ XÁC NHẬN</span> <span class="tx">số máy hàn TIG, MIG, điểm; chia 10 máy mài theo xưởng; cầu trục; xe nâng; xưởng có chạy hai ca không.</span> '
               'Một ca 07h30–16h30, Thứ Hai đến Thứ Bảy (theo đề xuất).</div>')
    return "".join(out)


# ---------------------------------------------------------------- trang 3
def trang3():
    nhom_ten = d["nhom"]
    out = [f'<div class="dau"><div class="cty">{e(d["ten_cong_ty"])}</div>'
           f'<div class="tieude">BẢNG ĐỊNH BIÊN 25 NGƯỜI (21 VỊ TRÍ) VÀ KẾT QUẢ TỰ KIỂM</div></div>'
           f'<div class="dau-phai"><b>Bản đề xuất để Giám đốc so sánh, chưa phải quyết định</b><br>Ngày {d["ngay"]} · bản {d["phien_ban"]} · Trang 3/3: bảng định biên</div>']
    rows = ['<table class="bang"><thead><tr><th>STT</th><th>Vị trí</th><th>Số người</th><th>Nơi làm việc</th><th>Báo cáo cho</th><th>Nhóm</th></tr></thead><tbody>']
    ten_bc = lambda i: "Hội đồng thành viên (ngoài 25)" if i == "hdtv" else P[i]["ten"].split(" (")[0]
    for k, p in enumerate(d["positions"], 1):
        nh = nhom_ten[p["nhom"]]
        cls = {"QL": "q", "HT": "h", "SX": "s"}[p["nhom"]]
        if "doc_lap" in p["co"]:
            cls, nh = "c", nh + ", báo cáo thẳng Giám đốc"
        rows.append(f'<tr class="{cls}"><td>{k}</td><td>{e(p["ten"])}</td><td class="so">{p["sl"]}</td><td>{e(noi_chu(p))}</td><td>{e(ten_bc(p["bao_cao"]))}</td><td>{e(nh)}</td></tr>')
    rows.append(f'<tr class="tong"><td></td><td>Tổng</td><td class="so">{SO["tong"]}</td><td>CN1 {SO["noi"]["CN1"]}, CN2 {SO["noi"]["CN2"]}</td><td colspan="2">Quản lý {SO["nhom"]["QL"]} · hỗ trợ {SO["nhom"]["HT"]} · sản xuất {SO["nhom"]["SX"]}</td></tr>')
    rows.append('<tr class="ngoai"><td></td><td>Kế toán trưởng (thuê dịch vụ ngoài)</td><td class="so">ngoài 25</td><td>Dịch vụ ngoài</td><td colspan="2">Không tính vào định biên</td></tr>')
    rows.append("</tbody></table>")
    out.append('<div class="trai">' + "".join(rows) + "</div>")

    ds = list(KQ)
    if BO_CUC is not None:
        ds.append({"ma": "B1", "ten": "Bố cục đo trên trình duyệt: không chữ tràn, không ô chồng, không phần tử ra ngoài trang",
                   "dat": BO_CUC == "BO-CUC-OK", "muc": "DAT" if BO_CUC == "BO-CUC-OK" else "LOI",
                   "chi_tiet": "Cả 3 trang A3" if BO_CUC == "BO-CUC-OK" else BO_CUC[:200]})
    dat = sum(1 for k in ds if k["muc"] == "DAT")
    tong = sum(1 for k in ds if k["muc"] != "LUU_Y")
    lop_ds = "ds" if dat == tong else "ds loi"
    rr = [f'<div class="phai"><div class="ct">KẾT QUẢ TỰ KIỂM</div><div class="{lop_ds}">{dat}/{tong} phép kiểm đạt</div><table class="kq">']
    for k in ds:
        if k["muc"] == "LUU_Y":
            rr.append(f'<tr class="ly"><td class="dau-ky">!</td><td><b>Lưu ý.</b> Phó Giám đốc Kinh doanh thuộc nhóm quản lý nhưng chưa có người báo cáo; Trưởng kỹ thuật có 1. Không vi phạm khoảng 4–7 vì không dẫn đội, Giám đốc cân nhắc.</td></tr>')
            continue
        ten = k["ten"].replace(" (cũng không vừa đặt hàng vừa giữ kho)", "")
        ky = '<td class="dau-ky ok">✓</td>' if k["muc"] == "DAT" else '<td class="dau-ky">✗</td>'
        rr.append(f'<tr>{ky}<td><b>{e(ten)}.</b> <span>{e(k["chi_tiet"])}</span></td></tr>')
    rr.append("</table></div>")
    out.append("".join(rr))
    return "".join(out)


# ---------------------------------------------------------------- bảng md
def ghi_md():
    nh = d["nhom"]
    dong = [f"# Bảng định biên 25 người, 21 vị trí (đề xuất, bản {d['phien_ban']}, {d['ngay']})", "",
            "Nguồn phương án: `00_TONG QUAN\\HR-00_DeXuatCoCau25_DocLap_v0.1.md` (mục 3). **Chỉ là đề xuất để Giám đốc so sánh, chưa phải quyết định.** "
            "Sinh tự động từ `du_lieu_dinh_bien.json`; sơ đồ ba trang A3 ở `SO-DO-TO-CHUC-25_v0.1.pdf`.", "",
            "| STT | Vị trí | Số người | Nơi làm việc | Báo cáo cho | Nhóm |", "|---|---|---|---|---|---|"]
    ten_bc = lambda i: "Hội đồng thành viên (ngoài 25)" if i == "hdtv" else P[i]["ten"].split(" (")[0]
    for k, p in enumerate(d["positions"], 1):
        n = nh[p["nhom"]] + (", báo cáo thẳng Giám đốc" if "doc_lap" in p["co"] else "")
        dong.append(f"| {k} | {p['ten']} | {p['sl']} | {noi_chu(p)} | {ten_bc(p['bao_cao'])} | {n} |")
    dong.append(f"| | **Tổng** | **{SO['tong']}** | CN1 {SO['noi']['CN1']}, CN2 {SO['noi']['CN2']} | | Quản lý {SO['nhom']['QL']} · hỗ trợ {SO['nhom']['HT']} · sản xuất {SO['nhom']['SX']} |")
    dong.append("| | Kế toán trưởng (thuê dịch vụ ngoài) | ngoài 25 | Dịch vụ ngoài | | Không tính vào định biên |")
    # bảng 25 suất: mỗi người một dòng, để giao tuyển dụng và đếm tay được
    dong += ["", "## Bảng 25 suất (mỗi người một dòng)", "",
             "Cùng dữ liệu với bảng trên, tách theo từng người để đếm và giao việc tuyển dụng. Mã suất chỉ dùng trong bảng này.", "",
             "| Suất | Vị trí | Nơi làm việc | Báo cáo cho | Nhóm | Tổ |", "|---|---|---|---|---|---|"]
    n = 0
    for p in d["positions"]:
        for j in range(1, p["sl"] + 1):
            n += 1
            ten = p["ten"] + (f" ({j}/{p['sl']})" if p["sl"] > 1 else "")
            to = d["to"][p["to"]] if p["to"] else ""
            dong.append(f"| {n:02d} | {ten} | {p['noi']} | {ten_bc(p['bao_cao'])} | {nh[p['nhom']]} | {to} |")
    assert n == 25, n
    dong += ["", "## Số liệu", "",
             f"- Tổng {SO['tong']} người: CN1 {SO['noi']['CN1']}, CN2 {SO['noi']['CN2']}.",
             f"- Quản lý {SO['nhom']['QL']} ({SO['pct']['QL']}%), chuyên môn hỗ trợ {SO['nhom']['HT']} ({SO['pct']['HT']}%), sản xuất trực tiếp {SO['nhom']['SX']} ({SO['pct']['SX']}%); gián tiếp {SO['gian_tiep']} ({round(SO['gian_tiep']*100/25)}%).",
             f"- Ba tổ sản xuất: Gia công tấm CN1 {SO['to']['GCT']}, Hàn và hoàn thiện CN1 {SO['to']['HAN']}, Tổ CN2 {SO['to']['CN2']}.",
             "- Số người báo cáo: Giám đốc 5; Quản đốc 4; ba người phụ trách tổ 4, 5, 5.",
             "", "## Lưu ý", "",
             "- Phó Giám đốc Kinh doanh thuộc nhóm quản lý nhưng chưa có người báo cáo; Trưởng kỹ thuật có 1 người báo cáo. Khoảng 4–7 chỉ áp cho người dẫn đội; Giám đốc cân nhắc.",
             "- Chức danh \"Quản đốc Sản xuất\" và \"Đại diện ISO kiêm Trưởng kỹ thuật\" là đề xuất, chờ Giám đốc chọn.",
             "- Kết quả tự kiểm: `KET-QUA-TU-KIEM.md`."]
    with open(os.path.join(THU_MUC, "BANG-DINH-BIEN-25.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(dong) + "\n")


CSS = r"""
:root{--q:#1F3A5F;--h:#3A6EA5;--hbg:#E6EEF7;--c:#1E7A46;--cbg:#E3F3EA;--s:#C8741A;--sbg:#FFF1DF;--sto:#FFD9A8;--ink:#1c2430;--mut:#55606e;--cx:#B35A00;}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff;color:var(--ink);font-family:"Segoe UI",Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:420mm 297mm;margin:0}
.page{position:relative;width:420mm;height:297mm;overflow:hidden;page-break-after:always;break-after:page;background:#fff}
.page:last-child{page-break-after:auto;break-after:auto}
body[data-only] .page{display:none}
body[data-only="1"] #p1,body[data-only="2"] #p2,body[data-only="3"] #p3{display:block}
body[data-only]{width:420mm;height:297mm;overflow:hidden}
svg.ln-svg{z-index:1;position:absolute;left:0;top:0;width:420mm;height:297mm}
.ln{stroke:#3d4a5c;stroke-width:.5;fill:none}
.ln.dut{stroke-dasharray:2.2 1.6;stroke:#666}
.ln.qc{stroke:var(--c);stroke-width:.9}
.dau{position:absolute;left:10mm;top:8mm;width:260mm;height:20mm}
.cty{font-size:9.5pt;font-weight:700;letter-spacing:.04em;color:var(--q)}
.tieude{font-size:20pt;font-weight:800;color:var(--ink);margin-top:1mm;line-height:1.1}
.dau-phai{position:absolute;right:10mm;top:9mm;width:140mm;text-align:right;font-size:9.5pt;line-height:1.35;color:var(--mut)}
.dau-phai b{color:var(--cx)}
.box{z-index:2;position:absolute;border:.5mm solid #444;padding:1.4mm 2mm;overflow:hidden;line-height:1.18;background:#fff}
.box .t{font-size:10pt;font-weight:700}
.box .m{font-size:9pt;font-weight:600;margin-top:.5mm}
.box .n{font-size:8.5pt;margin-top:.6mm;color:#2f3a49}
.box.q{background:var(--q);border-color:var(--q);color:#fff}.box.q .n{color:#dbe6f4}
.box.h{background:var(--hbg);border-color:var(--h)}
.box.c{background:var(--cbg);border:1.2mm double var(--c)}
.box.s{background:var(--sbg);border-color:var(--s);border-left-width:1.6mm}
.box.s.to{background:var(--sto);border-width:.6mm;border-left-width:1.6mm}
.box.o{background:#fff;border:.5mm dashed #666;color:#333}
.box.hdtv{background:#EEF0F3;border-color:#444;text-align:center}
.box.hdtv .t{font-size:10pt}
.band{position:absolute;z-index:0;background:#FFF8EE;border:.4mm solid #F0C998;border-radius:2mm}
.nhan-duong{position:absolute;font-size:8pt;font-style:italic;color:#555;text-align:center;background:#fff;line-height:1.1}
.card.dt p{font-size:8.8pt;line-height:1.25;margin-bottom:1.6mm}.card.dt p.ket{font-weight:700;color:var(--c);border-top:.3mm solid #c5ccd6;padding-top:1.4mm}
.band-nhan{position:absolute;font-size:9pt;font-weight:700;color:var(--s);text-align:center}
.card{position:absolute;border:.4mm solid #9aa5b3;border-radius:1.5mm;padding:2.2mm 3mm;background:#fff}
.ct{font-size:9pt;font-weight:800;letter-spacing:.06em;color:var(--q);margin-bottom:1.6mm}
.lg{display:flex;gap:2.5mm;font-size:8.8pt;line-height:1.2;margin-bottom:2mm;align-items:flex-start}
.lg .sw{position:relative;flex:0 0 11mm;height:7mm;padding:0;display:block}
.lg-ghi{font-size:8.5pt;color:var(--mut);margin-top:2mm;line-height:1.25}
.so .lon{font-size:36pt;font-weight:800;color:var(--q);line-height:1}.so .lon span{font-size:13pt;font-weight:600}
.dong{display:flex;justify-content:space-between;font-size:10pt;padding:1.1mm 0;border-bottom:.2mm solid #dde2e8}
.dong b{font-weight:800}.dong.dam{border-top:.5mm solid var(--q);margin-top:1mm}.dong.dam span,.dong.dam b{font-weight:800;color:var(--q)}
.chip{display:inline-block;width:3.2mm;height:3.2mm;margin-right:1.6mm;vertical-align:-.3mm;border:.3mm solid #444}
.chip.q{background:var(--q)}.chip.h{background:var(--hbg);border-color:var(--h)}.chip.s{background:var(--sbg);border-color:var(--s)}
.thanh{display:flex;height:5mm;margin:2.5mm 0 1.5mm;border:.3mm solid #444}
.thanh i{display:block;height:100%}.thanh i.q{background:var(--q)}.thanh i.h{background:#9DBDE0}.thanh i.s{background:#F2B25F}
.phu{font-size:8.8pt;color:var(--mut);margin-top:2mm}
.cau{font-size:8.8pt;padding-left:4.5mm;line-height:1.25}.cau li{margin-bottom:1mm}
.chan{position:absolute;font-size:8.5pt;line-height:1.3;color:var(--mut);border-top:.3mm solid #9aa5b3;padding-top:1.5mm}
.chan div+div{margin-top:1mm}
/* trang 2 */
.chu-giai-2{position:absolute;left:10mm;top:27mm;width:400mm;font-size:9.5pt;line-height:1.3;color:#2b3542}
.cx{display:inline-block;font-size:8pt;font-weight:800;letter-spacing:.03em;padding:.2mm 1.6mm;border:.35mm solid var(--cx);color:#6b3500;background:repeating-linear-gradient(135deg,#FFE9B8,#FFE9B8 1.2mm,#FFF6DD 1.2mm,#FFF6DD 2.4mm)}
.gd{display:inline-block;font-size:8pt;font-weight:800;padding:.2mm 1.6mm;border:.35mm dashed #6b3500;color:#6b3500;background:#fff}
.ck{color:var(--c);font-weight:800}
.p2body{position:absolute;left:10mm;top:40mm;width:400mm}
.xuong{position:relative;width:400mm;margin-bottom:5mm}
.xt{background:var(--q);color:#fff;font-weight:800;font-size:10.5pt;padding:1.4mm 3mm;letter-spacing:.03em}
.mhead,.mrow{display:grid;grid-template-columns:92mm 6mm 80mm 6mm 80mm 136mm;column-gap:0}
.mhead{font-size:8.5pt;font-weight:800;color:var(--mut);padding:1mm 0 .6mm;border-bottom:.4mm solid #444}
.mrow{border-bottom:.25mm solid #c5ccd6;padding:1.1mm 0;min-height:15.5mm;align-items:center}
.mc{font-size:10.5pt;line-height:1.2;padding-right:2mm}.mc b{font-size:10.5pt}
.ro{display:inline-block;font-size:8.8pt;color:var(--mut);margin-right:2.5mm}
.ar{text-align:center;font-size:10pt;color:var(--q)}.ar.d{color:#8a96a6}
.pc{display:flex;flex-direction:column;gap:.8mm}
.chip2{font-size:9.5pt;line-height:1.15;padding:.7mm 1.8mm;border:.4mm solid;border-left-width:1.5mm}
.chip2.s{background:var(--sbg);border-color:var(--s)}.chip2.h{background:var(--hbg);border-color:var(--h)}
.chip2 span{color:#2f3a49}
.chip-t{font-size:9pt;font-style:italic;color:var(--mut);padding:.7mm 1.8mm;border:.35mm dashed #8a96a6}
.tg{font-size:8.8pt;line-height:1.3;padding-left:3mm;display:flex;flex-wrap:wrap;gap:1.2mm 3mm;align-items:center}.tgi{display:inline-block;white-space:nowrap}.gc{flex:0 0 100%}.tx{color:#4a3a1a}.gc{color:#2f3a49;font-style:italic}
.cuoi2{position:absolute;left:10mm;top:261mm;width:400mm;font-size:9pt;line-height:1.35;border:.4mm solid #9aa5b3;border-radius:1.5mm;padding:2mm 3mm;background:#FAFBFC}
/* trang 3 */
.trai{position:absolute;left:10mm;top:30mm;width:250mm}
table.bang{border-collapse:collapse;width:250mm;font-size:10pt}
.bang th{background:var(--q);color:#fff;text-align:left;padding:1.5mm 2mm;font-size:9.5pt}
.bang td{padding:1.45mm 2mm;border-bottom:.25mm solid #c5ccd6;vertical-align:middle;line-height:1.15}
.bang td.so,.bang th:nth-child(3){text-align:center}.bang td:first-child{text-align:center;width:11mm;color:var(--mut)}
.bang th:nth-child(1){width:11mm}.bang th:nth-child(2){width:88mm}.bang th:nth-child(3){width:17mm}.bang th:nth-child(4){width:50mm}.bang th:nth-child(5){width:44mm}
.bang tr.q td{background:#DCE5F0;font-weight:700}.bang tr.h td{background:var(--hbg)}.bang tr.c td{background:var(--cbg)}.bang tr.c td:first-child{border-left:1.2mm double var(--c)}.bang tr.s td{background:var(--sbg)}
.bang tr.tong td{border-top:.6mm solid var(--q);font-weight:800;background:#fff;color:var(--q)}
.bang tr.ngoai td{border-bottom:none;font-style:italic;color:var(--mut)}
.bang tr.ngoai td{border:.3mm dashed #666}
.phai{position:absolute;left:266mm;top:30mm;width:144mm;border:.4mm solid #9aa5b3;border-radius:1.5mm;padding:3mm}
.ds.loi{color:#B00020}.ds{font-size:16pt;font-weight:800;color:var(--c);margin:-.5mm 0 2mm}
table.kq{border-collapse:collapse;width:100%}
.kq td{padding:1.7mm 1mm;border-bottom:.2mm solid #dde2e8;font-size:9.5pt;line-height:1.22;vertical-align:top}
.kq td.dau-ky{width:6mm;text-align:center;font-weight:800;color:var(--cx)}.kq td.ok{color:var(--c)}
.kq span{color:var(--mut)}
.kq tr.ly td{background:#FFF6DD}
#bao-cao-bo-cuc{display:none}
@media print{#bao-cao-bo-cuc{display:none}}
"""

JS = r"""
(function(){
 var m=(location.hash||'').match(/^#p?(\d)$/); if(m){document.body.setAttribute('data-only',m[1]);}
 window.addEventListener('load',function(){
  var out=[], PX=3.7795;
  document.querySelectorAll('.page').forEach(function(pg){
   var pr=pg.getBoundingClientRect();
   var shown = getComputedStyle(pg).display!=='none';
   if(!shown){ pg.style.display='block'; pr=pg.getBoundingClientRect(); }
   var list=[].slice.call(pg.querySelectorAll('.box:not(.sw),.card,.chan,.cuoi2,.chu-giai-2,.mrow,.xuong,.trai,.phai,.dau,.dau-phai,.band-nhan'));
   list.forEach(function(el){
     if(el.scrollHeight>el.clientHeight+1.5||el.scrollWidth>el.clientWidth+1.5) out.push(pg.id+' TRAN '+el.className+' | '+el.textContent.slice(0,45)+' | '+el.scrollHeight+'>'+el.clientHeight+' '+el.scrollWidth+'>'+el.clientWidth);
     var r=el.getBoundingClientRect();
     if(r.right>pr.right+1||r.bottom>pr.bottom+1||r.left<pr.left-1||r.top<pr.top-1) out.push(pg.id+' NGOAI-TRANG '+el.className+' | '+el.textContent.slice(0,40));
   });
   var bx=[].slice.call(pg.querySelectorAll('.box:not(.sw),.card,.chan,.cuoi2'));
   for(var i=0;i<bx.length;i++)for(var j=i+1;j<bx.length;j++){
     var a=bx[i].getBoundingClientRect(),b=bx[j].getBoundingClientRect();
     if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1) out.push(pg.id+' CHONG '+bx[i].textContent.slice(0,25)+' <> '+bx[j].textContent.slice(0,25));
   }
   // trang theo dòng chảy: nội dung dưới cùng không vượt chân trang
   if(pg.id==='p2'){
     var x=[].slice.call(pg.querySelectorAll('.xuong')), c=pg.querySelector('.cuoi2');
     x.forEach(function(el){var r=el.getBoundingClientRect(); var cr=c.getBoundingClientRect(); if(r.bottom>cr.top-1) out.push('p2 CHONG xuong-voi-khung-cuoi '+Math.round(r.bottom-cr.top)+'px');});
     if(x.length==2){var a=x[0].getBoundingClientRect(),b=x[1].getBoundingClientRect(); if(a.bottom>b.top-1) out.push('p2 CHONG xuong1-voi-xuong2 '+Math.round(a.bottom-b.top)+'px');}
   }
   if(pg.id==='p3'){
     var t=pg.querySelector('table.bang').getBoundingClientRect(); if(t.bottom>pr.bottom-20) out.push('p3 BANG-SAT-DAY '+Math.round(pr.bottom-t.bottom)+'px');
     var ph=pg.querySelector('.phai').getBoundingClientRect(); if(ph.bottom>pr.bottom-20) out.push('p3 KHUNG-KIEM-SAT-DAY '+Math.round(pr.bottom-ph.bottom)+'px');
   }
   if(!shown) pg.style.display='';
  });
  var el=document.getElementById('bao-cao-bo-cuc'); el.textContent=out.length?out.join('\n'):'BO-CUC-OK'; el.setAttribute('data-n',out.length);
 });
})();
"""


def dung_html():
    b1, l1 = trang1()
    html = f"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sơ đồ tổ chức đề xuất 25 người</title>
<style>{CSS}</style></head><body>
<section class="page" id="p1"><svg class="ln-svg" viewBox="0 0 420 297" xmlns="http://www.w3.org/2000/svg">{l1}</svg>{b1}</section>
<section class="page" id="p2">{trang2()}</section>
<section class="page" id="p3">{trang3()}</section>
<pre id="bao-cao-bo-cuc"></pre>
<script>{JS}</script></body></html>"""
    with open(os.path.join(THU_MUC, TEN + ".html"), "w", encoding="utf-8") as f:
        f.write(html)


def edge(args):
    import tempfile
    import shutil
    prof = tempfile.mkdtemp(prefix="vkg_edge_")
    HO_SO_TAM.append(prof)
    return subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                           "--user-data-dir=" + prof] + args, capture_output=True, text=True, timeout=120, encoding="utf-8", errors="replace")


HO_SO_TAM = []


def cho_tep(path, truoc, giay=40):
    """Edge chạy không đầu có thể trả về trước khi ghi xong: chờ tệp mới và kích thước đứng yên."""
    import time
    cu, het = -1, time.time() + giay
    while time.time() < het:
        if os.path.exists(path) and os.path.getmtime(path) >= truoc:
            kt = os.path.getsize(path)
            if kt > 0 and kt == cu:
                return True
            cu = kt
        time.sleep(0.7)
    return False


def da_ghi_moi(path, truoc):
    """Tệp có được ghi mới sau mốc thời gian không (Edge có lúc trả mã 0 mà không ghi)."""
    return os.path.exists(path) and os.path.getmtime(path) >= truoc


def xuat():
    f = os.path.join(THU_MUC, TEN + ".html")
    import pathlib
    uri = pathlib.Path(f).as_uri()
    import time, tempfile, shutil
    loi = []
    for lan in range(3):  # thử lại vì Edge chạy không đầu có lúc không ghi tệp
        t0 = time.time() - 1
        pdf = os.path.join(THU_MUC, TEN + ".pdf")
        edge(["--no-pdf-header-footer", "--print-to-pdf=" + pdf, uri])
        if cho_tep(pdf, t0):
            break
    else:
        loi.append("PDF không ghi được")
    for n in (1, 2, 3):
        png = os.path.join(THU_MUC, f"{TEN}_trang{n}.png")
        for lan in range(3):
            t0 = time.time() - 1
            edge(["--window-size=1588,1123", "--force-device-scale-factor=2", "--virtual-time-budget=3000",
                  "--screenshot=" + png, uri + f"#p{n}"])
            if cho_tep(png, t0):
                break
        else:
            loi.append(f"PNG trang {n} không ghi được")
    tmp = os.path.join(tempfile.gettempdir(), "vkg_dom.txt")
    if os.path.exists(tmp):
        os.remove(tmp)  # tránh đọc nhầm báo cáo cũ
    prof = tempfile.mkdtemp(prefix="vkg_edge_")
    ps = ("$p = Start-Process -FilePath '%s' -ArgumentList @('--headless=new','--disable-gpu','--no-first-run','--user-data-dir=%s',"
          "'--virtual-time-budget=3000','--dump-dom','%s') -Wait -PassThru -NoNewWindow -RedirectStandardOutput '%s'") % (EDGE, prof, uri, tmp)
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, timeout=180)
    shutil.rmtree(prof, ignore_errors=True)
    dom = ""
    if os.path.exists(tmp):
        with open(tmp, encoding="utf-8", errors="replace") as fi:
            dom = fi.read()
    for pth in HO_SO_TAM:
        shutil.rmtree(pth, ignore_errors=True)
    HO_SO_TAM.clear()
    if loi:
        print("LOI XUAT:", "; ".join(loi))
    m = re.search(r'<pre id="bao-cao-bo-cuc"[^>]*>(.*?)</pre>', dom, re.S)
    rep = H.unescape(m.group(1)).strip() if m else "KHONG-DOC-DUOC-BAO-CAO"
    print("BAO CAO BO CUC:\n" + rep)
    return rep


def ghi_hinh():
    with open(os.path.join(THU_MUC, "hinh_hoc_trang1.json"), "w", encoding="utf-8") as f:
        json.dump(HINH, f, ensure_ascii=False, indent=1)


def mot_luot():
    global KQ
    dung_html()          # dựng trang 1 trước để có hình học
    ghi_hinh()
    KQ, _ = K.chay_kiem(d, os.path.join(THU_MUC, TEN + ".html"))
    dung_html()          # dựng lại để trang 3 có đủ kết quả (quét chữ, hình học)
    ghi_hinh()
    KQ, so = K.chay_kiem(d, os.path.join(THU_MUC, TEN + ".html"))
    return so


if __name__ == "__main__":
    ghi_md()
    so = mot_luot()
    bo_cuc = None
    if "--xuat" in sys.argv:
        bo_cuc = xuat()                  # lượt 1: đo bố cục
        BO_CUC = bo_cuc
        so = mot_luot()                  # đưa kết quả bố cục vào trang 3
        bo_cuc = xuat()                  # lượt 2: xuất bản cuối và đo lại
        if bo_cuc != BO_CUC:
            BO_CUC = bo_cuc
            so = mot_luot()
            bo_cuc = xuat()
    dat, tong = K.ghi_ket_qua(KQ, so, bo_cuc=bo_cuc)
    print(f"Tự kiểm số liệu và hình: {dat}/{tong}")
    for k in KQ:
        if k["muc"] == "LOI":
            print("LOI", k["ma"], k["chi_tiet"])
