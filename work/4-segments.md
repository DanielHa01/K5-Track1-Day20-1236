# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Định nghĩa nhóm

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| **Pro user tích cực** | Tổng tin chat $\ge 20$, hoặc $\ge 10$ tin chat kèm $\ge 1$ ý tự viết (`che_do=viet`, không trống) trên Sổ hiểu bài trong 07/10–30/11 | 27 | 4,54% |
| **Chủ động tự hỏi** | Không thuộc nhóm Pro user, có $\ge 3$ tin chat tự viết (không thuộc mẫu câu bấm nút) trong 07/10–30/11 | 77 | 12,94% |
| **Bấm nút / ít nhắn** | Còn lại trong tập người hoạt động: chủ yếu bấm nút mẫu hoặc $< 3$ tin tự viết trong 07/10–30/11 | 491 | 82,52% |

**Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ: cách kiểm và kết quả.**
Đối chiếu danh sách 27 người thuộc nhóm **Pro user tích cực** với `01_learners.csv` theo `ma_hv` và `nhom_lop`: **0/27** tài khoản nằm trong `dev` (5 tài khoản), `labcoach-k3` (21 tài khoản) hoặc `(không ghi)` (53 tài khoản); toàn bộ **27/27** người đều thuộc nhóm `AI20K Level 3-4`.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video (số video xem hết…) | Trợ giảng AI (tin tự viết, trả lời bạn học AI…) | Sổ hiểu bài |
|---|---|---|---|
| **Pro user tích cực** (27 người) | TB **15,11** video đạt độ phủ $\ge 80\%$ / người (23/27 = **85,19%** người đạt $\ge 1$ video) | TB **29,19** tin/người (**18,26** tin tự viết, **10,93** tin bấm nút, **3,78** tin `reply`, TB **3,56** ngày có chat) | TB **1,59** ý tự viết/người (10/27 người có $\ge 1$ ý `viet`; TB **5,26** lần mở sổ) |
| **Chủ động tự hỏi** (77 người) | TB **8,30** video đạt độ phủ $\ge 80\%$ / người (51/77 = **66,23%** người đạt $\ge 1$ video) | TB **8,29** tin/người (**6,87** tin tự viết, **1,42** tin bấm nút, **0,81** tin `reply`, TB **1,75** ngày có chat) | TB **0,03** ý tự viết/người (2/77 người có $\ge 1$ ý `viet`; TB **0,91** lần mở sổ) |
| **Bấm nút / ít nhắn** (491 người) | TB **2,14** video đạt độ phủ $\ge 80\%$ / người (135/491 = **27,49%** người đạt $\ge 1$ video) | TB **0,47** tin/người (**0,22** tin tự viết, **0,25** tin bấm nút, **0,01** tin `reply`, TB **0,25** ngày có chat) | TB **0,10** ý tự viết/người (13/491 người có $\ge 1$ ý `viet`; TB **0,56** lần mở sổ) |

## Chân dung 4 pro user (mỗi người đọc 2)

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| `HVFE6ABE` | 10/11–24/11/2026; **11 ngày** có chat (51 tin), rải sáng 8h–9h, chiều và tối 22h–23h | Hỏi bản chất bài toán, ví dụ thực tế (`T00830`, `T00831`, `T00832`, `T00834`), cơ chế prompt/RAG/chunking (`T00904`, `T01415`, `T01416`), kèm 16 ý tự viết trên sổ | 23 tin tự viết (`tu_hoi`/`hoi_sau`/`neu_y_rieng` gồm 4 `reply`), 28 tin `bam_nut` (tổng 51 tin) | **Sâu thật**: hỏi tiếp nối đa ngày, tự đặt ví dụ đối chiếu và viết 16 ý tự viết trên sổ | **Dùng để hiểu** & tự kiểm chứng khái niệm | Rõ ràng, bám ví dụ; cần kiểm thêm khi câu hỏi ghép nhiều khái niệm | Người 1 |
| `HVE1F2C5` | 10/11–19/11/2026; **4 ngày** có chat (34 tin), tập trung 9h–17h (đỉnh 12h) | Phản biện prompt, đặt giả thuyết tình huống (`T00846`, `T00847`, `T01142`, `T01730`), hỏi ví dụ few-shot/lọc kết quả tool và trao đổi `reply` (`T00857`, `T00860`) | 31 tin tự viết (gồm 11 `reply` và nhiều `neu_y_rieng`/`hoi_sau`), 3 tin `bam_nut` (tổng 34 tin) | **Sâu thật**: lập luận tình huống/điều kiện rõ, đối thoại phản hồi qua nhiều lượt | **Dùng để hiểu** & đối chiếu cách làm | Khá hữu ích cho phản biện/thảo luận; cần nhắc lại ranh giới đề bài | Người 1 |
| `HV2CCF09` | 11/11 và 15/11/2026; **2 ngày** có chat (38 tin), tập trung 9h–10h và 22h–23h | Đào sâu thiết kế agent, xử lý lỗi, idempotency, phân chia agent/tool và đánh giá rủi ro (`T00978`, `T00979`, `T00983`, `T01004`, `T01422`, `T01432`) | 38 tin tự viết (gồm 30 `reply` và 8 `question` nối tiếp), 0 tin `bam_nut` (tổng 38 tin) | **Sâu thật**: tỷ lệ `reply` rất cao (30/38 tin), tranh luận/giải thích cơ chế có lập luận | **Dùng để hiểu** & kiểm chứng nguyên lý hệ thống | Trả lời mạch lạc theo mạch đối thoại; cần kiểm thêm khi kết luận định lượng | Người 2 |
| `HV0C9965` | 23/11 và 24/11/2026; **2 ngày** có chat (72 tin), tập trung 15h và 19h–22h | Gửi hàng loạt câu bấm nút giải thích đoạn bài giảng (`T01785`, `T01786`, `T01787`, `T01788`) | 72 tin `bam_nut`, 0 tin tự viết, 0 `reply` (tổng 72 tin) | **Chủ yếu nhắn nhiều nhờ nút**: 72/72 tin đều là mẫu nút, 0 tin tự diễn đạt và 0 ý tự viết sổ | **Dùng để gỡ nhanh đoạn bài** theo mẫu có sẵn | Đúng trọng tâm đoạn giảng được chọn nhưng thiếu dấu hiệu tự diễn đạt lại | Người 2 |

## So với số đông

- **568/595 (95,46%)** người hoạt động trong cửa sổ chính không thuộc nhóm **Pro user tích cực** (gồm **77** người chủ động tự hỏi và **491** người bấm nút/ít nhắn), trong đó **491/595 (82,52%)** có trung bình chỉ **0,47** tin chat/người và **0,25** ngày có chat.
- Nhóm **Pro user tích cực** (27 người) có mức độ phủ video $\ge 80\%$ cao hơn hẳn (**15,11** video/người so với **8,30** ở nhóm chủ động tự hỏi và **2,14** ở nhóm bấm nút/ít nhắn) cùng **1,59** ý tự viết sổ/người. Tuy nhiên ngay trong nhóm Pro user vẫn có sự phân hóa rõ giữa người tự diễn đạt/phản biện sâu (`HVFE6ABE`, `HVE1F2C5`, `HV2CCF09`) và người đạt số tin cao chủ yếu do bấm nút (`HV0C9965`).

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Tổng số tin chat cao không đồng nghĩa người học tự diễn đạt hoặc lập luận độc lập:** có người gửi tới 72 tin nhưng 100% là câu bấm nút giải thích đoạn bài giảng (`T01785`, `T01786` của `HV0C9965`), trong khi người khác dùng nhiều lượt `reply` và lập luận tình huống để tranh luận/kiểm chứng cơ chế (`T00846`, `T00857` của `HVE1F2C5` và `T00978`, `T01432` của `HV2CCF09`).
2. **Người dùng chủ động sâu thể hiện cả nhịp đào sâu liên ngày lẫn phản biện theo phiên:** có học viên duy trì 11 ngày chat nối tiếp hỏi từ bản chất đến ví dụ thực tế (`T00830`, `T01415` của `HVFE6ABE`), trong khi người khác dồn các lượt hỏi/phản biện cơ chế agent và rủi ro hệ thống trong các phiên tập trung (`T00983`, `T01422` của `HV2CCF09`).

**Đề xuất cho sản phẩm:** Thêm gợi ý bước *"tự tóm tắt/giải thích lại bằng 1–2 câu của bạn"* sau chuỗi câu bấm nút hoặc sau khi hỏi liên tiếp $\ge 3$ lượt, đồng thời tách riêng chỉ số tin tự viết và tin bấm nút trên báo cáo mức độ chủ động.

**Sự kiện còn thiếu:** Thiếu sự kiện xác nhận người học đã đọc/xem lại câu trả lời của AI (`ai_reply_viewed`), thiếu lịch sử lưu các bản nháp trước bản cuối trong Sổ hiểu bài (`notebook_draft_saved`), và thiếu điểm kiểm tra/vận dụng trước và sau buổi lớp.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ): **Chưa đủ chứng cứ**

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **206 người (34,62%)** | Người hoạt động có $\ge 1$ tin được `Trợ giảng Snoop` trả lời (gồm cả tin bấm nút) trong 07/10–30/11 | 595 người hoạt động trong cửa sổ 07/10–30/11 (nếu bỏ hai mẫu nút còn 177/595 = 29,75%) |
| **25 người (7,89%)** | Người hoạt động từ 17/11 có $\ge 1$ ý tự viết (`che_do=viet`, không trống) trên Sổ hiểu bài | 317 người hoạt động giai đoạn 17–30/11 |
| **14 người (4,42% active sau ra mắt; 56,00% người viết sổ)** | Người có $\ge 1$ ý tự viết được phân loại `core_correct` theo nhận xét Snoop trong 17–30/11 (trong đó 9 người/18 ý cập nhật bản cuối 24–30/11) | 317 người hoạt động 17–30/11 (hoặc 25 người có ý tự viết trên sổ) |

**Một đề xuất cho đội sản phẩm:** Tập trung sản phẩm vào việc chuyển người học từ bấm nút/đọc thụ động sang tự diễn đạt ý cốt lõi (như gợi ý viết ý đầu tiên trong Sổ hiểu bài) và tổ chức giảng viên kiểm chuẩn nhãn `core_correct` trước khi mở rộng đầu tư thêm cho AI.

**Một điều tracking còn thiếu:** Lịch buổi lớp kèm mốc thời gian *trước vs. trong vs. sau buổi học* (cùng lịch mở khóa bài/nhắc học) để xác nhận hành vi diễn ra *trước buổi lớp* thay vì chỉ dựa vào ngày/giờ trên log.