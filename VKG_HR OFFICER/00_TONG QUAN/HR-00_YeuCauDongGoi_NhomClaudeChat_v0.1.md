# Yêu cầu đóng gói nội dung nhóm HR bên Claude chat (v0.1, 22/11/2026)

Mục đích: nhóm HR bên Claude chat (claude.ai) xuất toàn bộ nội dung đã làm thành file chữ để HR-00 (Claude Code) đối chiếu với bộ tài liệu đang có, bổ sung chỗ thiếu, đánh giá chỗ trùng để giữ bản tốt hơn hoặc loại bỏ. Sau khi đóng gói xong, Giám đốc tắt nhóm bên Claude chat.

## 1. Cách làm (Giám đốc)

1. Tạo thư mục nháp: `C:\Users\VINH\Downloads\HR_CHUYEN_TU_CLAUDE_CHAT_2026-11-22\` (chỉ để chứa file nháp, không để file nào ngoài lô này).
2. Mở từng chat / Project của nhóm HR bên Claude chat, dán nguyên văn **mục 2** (đoạn "Gửi nhóm HR bên Claude chat") rồi lưu từng file kết quả vào thư mục trên. Nếu một chat không xuất hết được, yêu cầu "tiếp phần 2, 3 …" cho đến khi hết; mỗi chat nguồn tạo một thư mục con tên theo chat (ví dụ `chat-01-hop-dong`).
3. Không dán vào đó giấy tờ có dữ liệu cá nhân thật (căn cước, lương từng người, số tài khoản, sức khỏe). Nếu trong chat đã có thì ghi "có dữ liệu cá nhân, không xuất", không dán ra.
4. Xong, nhắn HR-00 đường dẫn thư mục nháp và tổng dung lượng (nếu trên 200 MB hoặc trên 300 file thì báo trước để HR-00 đọc theo từng đợt).

## 2. Gửi nhóm HR bên Claude chat (dán nguyên văn)

> Bạn là nhóm HR của công ty Việt Khoa (VKG). Tôi sắp chuyển toàn bộ công việc HR sang hệ thống khác và tắt nhóm này. Hãy đóng gói MỌI nội dung đã làm trong cuộc trò chuyện và Project này thành các file chữ, để người nhận đối chiếu và bổ sung. Làm đúng các quy tắc sau.
>
> **A. Xuất nguyên văn, không tóm tắt.** Mỗi tài liệu đã soạn (quy trình, quy chế, nội quy, quyết định, hợp đồng mẫu, mô tả công việc, biểu mẫu, bảng KPI, kế hoạch tuyển dụng, kế hoạch đào tạo, danh mục, checklist, email mẫu, thông báo…) chép NGUYÊN VĂN BẢN MỚI NHẤT vào một file `.md` (UTF-8). Tên file: `<mã nếu có>_<tên ngắn không dấu>_v<số bản>.md`. Nếu có nhiều bản, chỉ xuất bản mới nhất nguyên văn và liệt kê các bản cũ ở mục lục. Bảng giữ dạng bảng Markdown. Không viết lại, không rút gọn, không sửa chữ.
>
> **B. File `00_MucLuc.md`.** Bảng gồm: số thứ tự, mã, tên, loại, phiên bản, ngày tạo hoặc sửa gần nhất (nếu biết), trạng thái (nháp / đã được người dùng duyệt / đã dùng thật), tên file, cuộc trò chuyện nguồn.
>
> **C. File `01_QuyetDinh_GiaDinh.md`.** Mọi quyết định của người dùng (Giám đốc) và mọi giả định đã dùng: số người, cơ cấu tổ chức, mức lương, hệ số, thời hạn, người phụ trách, hai xưởng, quy ước đặt mã, quy ước văn phong. Mỗi dòng ghi: nội dung, ai quyết, ngày (nếu biết), còn hiệu lực không.
>
> **D. File `02_CanCuPhapLy.md`.** Mọi căn cứ pháp luật đã dùng: tên văn bản, số hiệu, điều khoản, nội dung đã dùng để làm gì, và mức chắc chắn: (1) đã đọc nguyên văn từ nguồn chính thức, (2) qua bài viết hoặc trang tin, (3) theo trí nhớ của bạn. Nếu bạn nhớ không chắc, ghi rõ "không chắc". KHÔNG bịa số điều, số hiệu. Nếu không còn nhớ căn cứ của một nội dung, ghi "không rõ căn cứ".
>
> **E. File `03_ViecMo.md`.** Việc đang dở, câu hỏi chưa có trả lời, chỗ ghi "cần xác nhận", dữ liệu còn thiếu, hạn chót đã nêu.
>
> **F. File `04_ChiDan_DuAn.md`.** Chỉ dẫn của dự án và các quy ước làm việc (custom instructions, nội dung chỉ dẫn dự án, văn phong, mẫu trình bày, danh sách file kiến thức của Project nếu có: chỉ liệt kê tên file, không dán lại). Ghi những bài học đã rút ra (lỗi hay gặp, điều người dùng đã sửa hoặc dặn).
>
> **G. File `05_BieuMau_DuLieuMau.md`.** Mọi biểu mẫu, bảng tính mẫu, dữ liệu mẫu đã tạo ở dạng chữ (nếu là bảng tính, xuất cấu trúc: tên sheet, cột, công thức chính, ví dụ vài dòng). Không có số liệu cá nhân thật.
>
> **H. Dữ liệu cá nhân.** Không xuất căn cước, lương từng người, số tài khoản, thông tin sức khỏe, địa chỉ nhà riêng. Nếu thấy trong chat, ghi "có dữ liệu cá nhân, không xuất" ở mục lục.
>
> **I. Trung thực.** Phần nào không nhớ hoặc không còn trong cuộc trò chuyện, ghi "không còn dữ liệu"; không bịa lại, không đoán.
>
> **J. Chia lượt.** Nếu quá dài, làm từng phần theo mục lục (mỗi phần tối đa vài file), đánh dấu "phần 1/n", chờ tôi gõ "tiếp" rồi làm phần sau. Cuối cùng liệt kê: tổng số file đã xuất, số mục trong mục lục, và những gì chưa xuất kèm lý do.
>
> **K. Tự kiểm trước khi kết thúc.** Đối chiếu mục lục với danh sách file đã xuất: mỗi mục lục có một file; không file nào thiếu; không đoạn nào bị cắt giữa chừng (nêu "đã kiểm đủ" hoặc liệt kê chỗ thiếu).

## 3. Phía HR-00 làm gì khi nhận (Claude Code)

1. Chỉ đọc đúng thư mục nháp (theo quy tắc OneDrive/ổ C của Giám đốc: ước lượng số file và dung lượng trước, đọc từng đợt, không quét cây OneDrive, không mở PDF/ảnh chỉ để tìm chữ). Ổ C còn khoảng 6 GB nên không sao chép hàng loạt.
2. Đọc `00_MucLuc.md` và `01`–`05`, đối chiếu với bộ hiện có (QT-02..05, NS-01..19, QC-001, NQ-001, QC-002, QĐ-001..007, HD-xx, JD, ST-04, KPI, kế hoạch tuyển dụng, đào tạo).
3. Phân loại từng mục:
   - **Thiếu:** hồ sơ hiện chưa có → đề xuất bổ sung (soạn theo quy ước 3 bản, không đưa thẳng vào bộ nộp).
   - **Trùng:** so với bản hiện có theo C1–C7, căn cứ pháp lý (mức chắc chắn), nhận diện VKG → giữ bản tốt hơn, ghi lý do; chỗ tốt của bản bên kia thì chép vào bản giữ lại.
   - **Mâu thuẫn:** khác số liệu, quyết định, căn cứ → không tự chọn; lập câu hỏi ngắn cho Giám đốc qua HTQT-00.
   - **Loại bỏ:** lỗi thời, không phù hợp quy ước, căn cứ không rõ → ghi lý do, lưu `99_LUU TRU`, không xóa file.
4. Căn cứ pháp lý bên kia đưa là dữ liệu cần xác minh, không phải nguồn; chỉ dùng khi đã đối chiếu (đánh giá viên đối chiếu hằng tuần theo quyết định 22/11).
5. Kết quả: đã hoàn tất 22/11/2026; giá trị cần dùng đã đưa thẳng vào các tài liệu hiện hành, bản đối chiếu lưu ở `99_LUU TRU\ClaudeChat_GoiGoc_2026-11-22\`.
6. Nhắc lại: tài liệu nhận từ Downloads còn dùng thì lưu vào đúng thư mục nguồn của việc và ghi đường dẫn; Giám đốc chạy Free up space thường xuyên.
