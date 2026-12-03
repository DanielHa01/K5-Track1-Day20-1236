# Chặng 2 · Đo và dựng dashboard

**Phạm vi:** dữ liệu xuất đến 30/11/2026, giờ Việt Nam. Cửa sổ chính **07/10–30/11**; Sổ hiểu bài **17–30/11**. Giữ 2.089 tài khoản sau lọc. Các tỷ lệ dưới đây làm tròn hai chữ số; dashboard làm tròn một chữ số.

**Trả lời bước đầu cho sếp:** có dấu vết học và tự diễn đạt đúng, nhưng chưa đủ bằng chứng kết luận Preclass giúp hiểu bài **trước buổi lớp** hoặc AI gây ra cải thiện. Có 209/590 người có video hợp lệ đạt độ phủ ≥80% ít nhất một video; 206/595 người hoạt động dùng Snoop. Sau khi sổ ra mắt, 14 người có ít nhất một bản tự viết đúng cốt lõi **theo nhận xét Snoop được AI đọc lại**. Chưa có lịch lớp, điểm vận dụng trước/sau hay chuẩn đánh giá của giảng viên.

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | Activation proxy 7 ngày: **163/511 = 31,90%** | Trong người mới được quan sát, đạt ≥80% nội dung một video ít nhất một lần trong ngày D0–D6; chỉ lấy D0 từ 07/10 đến 24/11, không có hành động quan sát trước 07/10 | 01: `ma_hv`, `nhom_lop`; D0 từ 02/04/05/08: `ma_hv`, `thoi_diem_vn`, 07: `tao_luc_vn`; 04: `video`, `cac_doan_da_xem`; 03: `video`, `do_dai_giay` | Output; proxy của lần đầu tiếp nhận bài, **chưa phải hiểu bài** | Mốc hành động gần việc bắt đầu học hơn ngày nhập danh sách tài khoản; đạt 80% chỉ là nấc sớm trước tự kiểm tra hiểu |
| 2 | Engagement theo nhịp tuần: **235/651 = 36,10%** | Tỷ lệ cặp người–tuần có ≥2 ngày học có hành vi trên các cặp có ≥1 ngày học, trong 7 tuần trọn 12/10–29/11 | 04: `ma_hv`, `thoi_diem_vn`, `cac_doan_da_xem`; 05: `ma_hv`, `thoi_diem_vn`; 07: `ma_hv`, `tao_luc_vn`, `che_do`, `hoc_vien_viet` | Output | Đo nhịp quay lại học thay cho số lần mở tab; gắn với nhịp theo đợt ở Chặng 1, không thưởng cho việc hỏi AI thật nhiều |
| 3 | Retention W1: **87/367 = 23,71%** | Người có ngày học D0 trong cửa sổ chính, đủ D0–D13; có ít nhất một ngày học ở D7–D13 | Cùng nguồn/cột ngày học của metric 2; mốc ngày lịch từ `thoi_diem_vn` / `tao_luc_vn` | Output; duy trì hành vi học, chưa xác nhận duy trì giá trị | Phân biệt quay lại tuần sau với nhiều phiên trong cùng một ngày; phù hợp tổng hợp theo tuần của Chặng 1 |
| 4 | North Star tạm thời: **9 người / 18 ý**, bản cuối cập nhật 24–30/11; tuần 17–23/11: **5 người / 7 ý** | Số người có ≥1 ý tự viết được phân loại `core_correct` theo nhận xét Snoop; bản cuối cập nhật trong kỳ. Cả 17–30/11: **14 người, 25 ý** | 07: `ma_hv`, `module`, `y_chinh`, `che_do`, `hoc_vien_viet`, `snoop_nhan_xet`, `cap_nhat_luc_vn`; nhãn và khóa dòng trong `work/2-notebook-outcome-labels.csv` | **Outcome proxy**, chưa kiểm chuẩn giảng viên | Gần core action tự diễn đạt đúng của Chặng 1 hơn lượt mở/nhắn. Chỉ báo hẹp cho sổ; chưa đo được giá trị người học nhận qua video/chat mà không viết sổ |
| 5 | Hoàn thành video: **2.096/4.950 = 42,34%** | Cặp người × video có độ phủ ≥80%, chỉ tính cặp có độ dài hợp lệ; gộp tất cả đoạn thực phát trong cửa sổ, đoạn trùng chỉ một lần | 04: `ma_hv`, `video`, `thoi_diem_vn`, `cac_doan_da_xem`; 03: `video`, `do_dai_giay` | Output | Đo đã tiếp nhận bao nhiêu nội dung; là chỉ báo sớm trước khi tự diễn đạt, không thay cho bằng chứng hiểu |
| 6 | Adoption Snoop: **206/595 = 34,62%** | Người hoạt động có ≥1 tin được `Trợ giảng Snoop` trả lời; **có tính tin bấm nút**. Bỏ hai mẫu nút còn **177/595 = 29,75%** | 05: `ma_hv`, `thoi_diem_vn`, `agent_tra_loi`, `cau_hoc_vien_viet`; active từ 02/04/05/07/08, xem N2 | Output | Đo độ phủ trợ giúp để gỡ chỗ vướng; chưa gọi là tỷ lệ tự đặt câu hỏi hoặc được AI giúp hiểu |
| 7 | Adoption sổ có viết: **25/317 = 7,89%** | Người hoạt động từ ngày sổ ra mắt có ≥1 bản `che_do=viet`, `hoc_vien_viet` không trống; mỗi người chỉ một lần | 07: `ma_hv`, `tao_luc_vn`, `che_do`, `hoc_vien_viet`; 02/04/05/07/08 cho active từ 17/11 | Output | Viết là bước cần trước khi có thể đánh giá nội dung; chỉ mở tab chưa đủ. Mẫu số không phạt tính năng chưa tồn tại trước 17/11 |
| 8 | Guardrail: p95 độ trễ Snoop **5,597 giây** | Nearest-rank: sắp tăng độ trễ, lấy phần tử thứ `ceil(0,95 × N)`; **N=1.535** tin Snoop có độ trễ trong cửa sổ, **0** tin thiếu | 05: `thoi_diem_vn`, `agent_tra_loi`, `do_tre_ms` | Output chất lượng phục vụ; **chỉ số canh chừng** | Nếu đẩy adoption AI mà trả lời chậm, người học có thể bỏ cuộc. So trước/sau: 5,276 → 5,828 giây; chưa chứng minh việc dùng nhiều gây chậm |

**Activation:** ngày hành động đầu được quan sát D0, không dùng ngày tạo tài khoản · lần đầu tích lũy đủ ≥80% một video · 7 ngày lịch D0–D6. Loại người đã có dấu vết trước 07/10 khỏi cohort “mới quan sát”; loại D0 sau 24/11 vì chưa đủ 7 ngày. Mỗi người chỉ tính một lần. Nguồn log chưa đầy đủ trước các ngày bắt đầu ghi, vì vậy không khẳng định D0 là lần đầu dùng thật. **Activation theo core value thực sự** phải là lần đầu diễn đạt/vận dụng đúng sau khi học; data hiện chưa đo đáng tin ở quy mô toàn bộ người học.

**Ngày học có hành vi:** có đoạn video phát >0 giây ở 04, có tin gửi AI ở 05 (kể cả bấm nút), hoặc tạo bản sổ tự viết không trống ở 07 (`che_do=viet`). Gom theo người × ngày Việt Nam. Không tính riêng mở tab, đăng nhập hay lời AI tự hiện. Tin gửi AI vẫn có thể là chào hỏi/thử hệ thống; chưa có nhãn nội dung Chặng 3 nên đây là proxy, không xác nhận mọi ngày đều học sâu. Mẫu số engagement chỉ gồm tuần có hành vi học; không phải toàn bộ người–tuần hoặc retention.

**Retention (6 thành phần):**
1. **Ai:** tài khoản giữ lại sau N1, có ít nhất một ngày học có hành vi từ 07/10 đến 30/11; không yêu cầu đã activation.
2. **Mốc bắt đầu:** ngày học có hành vi đầu tiên **quan sát trong cửa sổ**, D0. Bao gồm người có thể đã dùng trước cửa sổ, không gọi đây là new-user retention.
3. **Hành vi tính là quay lại:** có ít nhất một ngày học có hành vi ở D7–D13. Mở app nhiều lần trong ngày D0 không đủ.
4. **Nhịp:** tuần 7 ngày tính tương đối từ D0, phù hợp dùng theo đợt/ngày nội dung của Chặng 1; không mặc định phải dùng hằng ngày.
5. **Kỳ đo:** tuần kế tiếp W1 = D7–D13; đủ quan sát cả ngày D13. D0 đến hết 17/11 mới được vào mẫu số.
6. **Mẫu số:** 367 người đủ thời gian theo dõi; tử số 87 người. Còn 79/446 người có ngày học nhưng chưa đủ tuổi cohort, không coi họ là rời bỏ. Đây là retention hành vi, chưa phải retention của việc hiểu/vận dụng đúng.

**North Star:** số người có bản tự viết đúng cốt lõi theo rubric/Snoop, tạm dùng cho sổ từ 17/11. **Chỉ báo sớm:** đạt độ phủ video ≥80%, sau đó tạo ý tự viết. **Chỉ số canh chừng:** p95 độ trễ Snoop. Có thể gian North Star bằng chép lời AI hoặc Snoop chấm dễ: cần giảng viên kiểm chuẩn và bài vận dụng/nhớ lại, không thưởng chỉ theo số chữ hay số nhận xét.

**Rubric outcome:** AI đọc `snoop_nhan_xet`, phân biệt `core_correct` (nội dung cốt lõi đã đúng, góp ý chỉ mở rộng), `partial` (thiếu ý cốt lõi), `incorrect` (sai cơ chế/khái niệm), `unreviewed` (không có nhận xét). Trong **93 ý tự viết** sau lọc: **25 đúng cốt lõi, 49 thiếu ý, 19 sai**. Không lấy mọi lời khen của Snoop làm đạt; không suy ra trước/sau tiến bộ vì file 07 chỉ giữ bản cuối. North Star theo **ngày cập nhật bản cuối**, không phải ngày đầu hiểu hoặc lịch sử điểm đúng. Nhãn do AI dựa trên đánh giá AI có thể sai đồng thời; đây là outcome proxy, chưa là kết quả học tập được kiểm chuẩn.

## Ba giả thuyết
1. **H1:** người học có dùng Snoop có tỷ lệ đạt ≥80% ít nhất một video cao hơn, vì có nơi gỡ chỗ vướng. Kiểm mô tả trong cùng cửa sổ chính, chỉ người có video hợp lệ; không giả định hỏi xảy ra trước hoàn thành.
2. **H2:** người học viết Sổ hiểu bài có tỷ lệ dùng Snoop cao hơn người hoạt động chưa viết, vì chủ động tự kiểm tra và tìm giải thích. Cả hai hành vi đo trong **17–30/11**.
3. **H3:** người học nhờ Snoop nhận xét sổ lại ≥2 lần có tỷ lệ có bản đúng cốt lõi cao hơn người viết chỉ nhờ tối đa một lần, vì có cơ hội tự sửa. Chỉ kiểm được liên hệ với bản cuối; data không có bản nháp để chứng minh tiến bộ.

## Lọc tài khoản (Bước 2)

- **Loại 26/2.115 tài khoản:** `nhom_lop=dev` (5) và `labcoach-k3` (21), dựa trên vai trò nhóm nội bộ/hỗ trợ thay vì tên/mã người. Trong toàn bộ log, nhóm dev có **1.278 dòng video, 134 tin chat, 228 dòng app**; 3/5 có hoạt động. Nhóm coach không có hành động quan sát. Không có nhóm tên UAT/test rõ ràng khác; không khẳng định đã phát hiện toàn bộ UAT ẩn.
- **Giữ 53 tài khoản `(không ghi)`:** thiếu tên lớp không đủ căn cứ gọi là test. Có 9 người có hành động trong toàn log, 7 trong cửa sổ chính; toàn nhóm có 30 tin chat, 191 dòng video. Độ nhạy nếu bỏ thêm nhóm này: active **595 → 588**; hoàn thành video **2.096/4.950 = 42,34% → 2.095/4.930 = 42,49%**, chênh **+0,15 điểm %**.
- **Không loại người im lặng chỉ vì không dùng:** sau lọc có **1.406/2.089 = 67,30%** tài khoản chưa có hành động ở 02/04/05/07/08 trong toàn khoảng quan sát. Đây không chứng minh chưa bao giờ dùng ngoài khoảng log. Lớp 2A: **0/148** có hành động; 2B: **1/148** trong toàn log, **0** trong cửa sổ chính. Chia cho toàn bộ tài khoản chủ yếu phản ánh triển khai danh sách lớp, khác adoption trong người hoạt động.
- **Ảnh hưởng lọc:** active **598 → 595**; video đạt độ phủ **2.105/5.029 = 41,86% → 2.096/4.950 = 42,34%**; AI adoption **208/598 = 34,78% → 206/595 = 34,62%**. Không vì ảnh hưởng nhỏ mà bỏ qua lọc vai trò.
- Đọc CSV bằng `utf-8-sig` để bỏ BOM tên cột. Khóa người đều có trong file 01. Không sửa file gốc. Không tự điền độ dài thiếu hoặc coi độ trễ thiếu là 0. Thời gian đã ở giờ Việt Nam, không cộng thêm 7 giờ.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Loại `dev`, `labcoach-k3`; giữ không ghi lớp | **2.089** tài khoản; **595** active; video **2.096/4.950 = 42,34%** | Giữ toàn bộ tài khoản | **2.115** tài khoản; **598** active; video **2.105/5.029 = 41,86%** | Vai trò nội bộ/hỗ trợ khác người học; không suy đoán test chỉ vì thiếu tên lớp. Số video cùng cửa sổ 07/10–30/11 |
| N2 | Ai hoạt động, khoảng nào | Hợp hành động ở 02 trừ logout, 04, 05, 07, 08; chỉ 07/10–30/11. Một người chỉ chat vẫn hợp lệ; 06 tự hiện không đủ | **595** người; Snoop **206/595 = 34,62%** | Gom toàn bộ khoảng có của từng nguồn, từ 16/09 chat trở đi | **683** người; riêng dựa file app trong toàn log chỉ **608** | Cửa sổ chung tránh chat được quan sát dài hơn video. Trong cửa sổ chính app-only tình cờ cũng ra **595**, chat không có app **0**, không vì thế dùng app làm điều kiện bắt buộc |
| N3 | Xem hết; một lượt là gì | Một lượt phân tích = cặp người × video có dấu vết trong kỳ. Độ phủ thực phát gộp đoạn ≥80%; chỉ cặp có độ dài | **2.096/4.950 = 42,34%** cặp; **209/590 = 35,42%** người đạt ít nhất một video | Vẫn cùng cặp/mẫu số, nhưng chỉ cần có `video_ended`; nếu đếm mỗi lần mở thì thành đơn vị khác | **1.981/4.950 = 40,02%** cặp; **212/590 = 35,93%** người. Có **9.706** dòng mở, so với **4.981** cặp tất cả | Có thể tua đến cuối mà không xem đủ; cũng có thể xem đủ 80% rồi dừng trước cuối. Đo nội dung đã phát thay vì chạm giây cuối. Không lấy tử số cặp chia cho số lần mở |
| N4 | Ai dùng sổ; mẫu số | Phải có ≥1 ý `viet` không trống; mẫu số người hoạt động **17–30/11** | **25/317 = 7,89%** | Chỉ cần mở sổ, cùng mẫu số; hoặc giữ tử số viết nhưng chia mọi tài khoản | Mở: **115/317 = 36,28%**. Viết / mọi tài khoản giữ lại: **25/2.089 = 1,20%** | Mở ≠ viết. Giữ khoảng sau ra mắt cho cả tử và mẫu; 317 active chưa chứng minh cả 317 đã thấy điểm vào tính năng, nên chưa gọi là exposure conversion |
| N5 | Thế nào là quay lại | Đếm ≥2 **ngày học có hành vi**, đồng thời dùng W1 cố định cho metric retention | **233/446 = 52,24%** người có ngày học đã học ở ≥2 ngày; W1 **87/367 = 23,71%** | ≥2 `session_started` bất kỳ trong kỳ, không cần khác ngày hay học | **330/579 = 56,99%** người mở phiên | Số phiên phụ thuộc mở/đóng app, tab lâu không tự sinh lần học mới. **93** người có ≥2 phiên nhưng chỉ 1 ngày học. Hai tỷ lệ đầu khác tập nền; nếu cùng chia **595** active thì **233/595 = 39,16%** so với **330/595 = 55,46%**; cả hai vẫn không thay W1 |

**N3 chi tiết:** 6/130 video thiếu độ dài; có 31 cặp chạm chúng trong kỳ nên tách khỏi 4.950 cặp hợp lệ. Trong cặp hợp lệ: **90** có ended nhưng chưa đủ 80%; **205** đủ 80% nhưng không ended. Ví dụ `HV413E00 × d08-r1-v04`: tua từ 0 lên 158,4 giây, phát 158,4–170,5 rồi ended, chỉ phủ **7,10%**. Có **947** cặp tổng độ dài đoạn nếu cộng thẳng vượt 100%; gộp khoảng mới đo độ phủ đúng. Giới hạn đoạn về `[0, do_dai_giay]`; đoạn gửi trống không bổ sung nội dung. Không có đoạn chỉ có nghĩa **chưa có bằng chứng phát đủ**, không khẳng định người học thực sự không xem.

**N5 giới hạn:** cùng một người mở tab cả tuần có thể chỉ có một phiên, nhưng vẫn có hành vi học vào nhiều ngày; cần lấy thời điểm hành vi, không suy số ngày từ độ dài phiên. Ở chiều ngược lại, nhiều phiên cùng ngày chưa là quay lại theo nhịp tuần.

## Kiểm tay 10 cặp người × video (Bước 4)

**AI đọc các dòng log của 10 cặp và đối chiếu độc lập bằng phép gộp khoảng: khớp 10/10 với code. Chưa có xác nhận kiểm tay của hai người trong nhóm.** Không ghi nhận phần này là người học đã kiểm tay. Mẫu ngẫu nhiên cố định `random.Random(20261203).sample(sorted(valid_pairs), 10)`, không chọn chỉ ca dễ. Bằng chứng số lưu ở [2-video-check.json](2-video-check.json); không xuất chữ người học.

| # | Người × video | Các đoạn sau gộp, giây | Nội dung đã phát / độ dài | AI kết luận ≥80% | Code |
|---|---|---|---|---|---|
| 1 | `HV32F23B × d03-r2-v01` | 0–19,3; 62,1–69 | 26,2 / 229,2 = **11,43%** | Chưa đủ | Chưa đủ |
| 2 | `HV142B6E × d03-r2-v06` | 0–116,2 | 116,2 / 190,9 = **60,87%** | Chưa đủ | Chưa đủ |
| 3 | `HV413E00 × d08-r1-v04` | 158,4–170,5 | 12,1 / 170,5 = **7,10%** | Chưa đủ dù có ended | Chưa đủ |
| 4 | `HV73A392 × d05-v01-gia-thuyet-nao-test-truoc` | Không có đoạn; chỉ mở | 0 / 601,3 = **0% ghi nhận** | Chưa có bằng chứng đủ | Chưa đủ |
| 5 | `HV66CBDC × d06-r1-v06` | 0–166,8 | 166,8 / 251,9 = **66,22%** | Chưa đủ | Chưa đủ |
| 6 | `HV739156 × d04-r3-v04` | 0–150,4 | 150,4 / 150,4 = **100%** | Đủ | Đủ |
| 7 | `HV27DCAD × d01-r1-v02` | Không có đoạn; chỉ mở | 0 / 369,8 = **0% ghi nhận** | Chưa có bằng chứng đủ | Chưa đủ |
| 8 | `HVE1F2C5 × d04-r3-v03` | 0–162,9; đoạn 0–3,8 lặp không cộng lại | 162,9 / 162,9 = **100%** | Đủ | Đủ |
| 9 | `HV871FA0 × d01-r1-v03` | 0–195,1; xem lại ngày khác vẫn gộp một lần | 195,1 / 195,1 = **100%** | Đủ | Đủ |
| 10 | `HV34D7BF × d04-r3-v01` | 0–233,3; 108,3–115,1 nằm trong đoạn đã phát | 233,3 / 233,3 = **100%** | Đủ | Đủ |

Không lệch giữa tính bằng chữ ở bảng và code. Ca 3 lệch với luật `video_ended`, đúng lý do cần ngã rẽ N3. Ca 2 có nhiều đoạn chồng lấn; ca 8–10 có xem lặp. Hai người trong nhóm cần đọc lại log và ký xác nhận trước khi tự nhận đạt yêu cầu kiểm tay của Gate 2.

## Đối chiếu với AI (Bước 4)

**Cách thực hiện:** Codex trong phiên hiện tại đọc cùng CSV và đưa câu trả lời thô dưới đây, sau đó đối chiếu theo luật đã chốt. Không có lượt hỏi mô hình thứ hai; đây là kiểm độ nhạy của định nghĩa, **không phải kiểm chứng độc lập**. Không thể xác nhận cấu hình “không dùng dữ liệu để huấn luyện” của tài khoản từ repo; nhóm cần kiểm tra thiết lập công cụ trước khi dùng làm bằng chứng chính thức theo đề. Không gửi data sang dịch vụ AI khác trong phần triển khai này.

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):

  > Nếu lấy toàn bộ 2.115 tài khoản và coi có ít nhất một `video_ended` là xem hết, tỷ lệ là 214/2.115 = 10,12%.

- **Số theo luật chọn:** **209/590 = 35,42%** người có video hợp lệ đạt ≥80% ít nhất một video, sau lọc và trong 07/10–30/11. Nếu hỏi trên người hoạt động cùng kỳ: **209/595 = 35,13%**; không đổi mẫu số ngầm. KPI trên dashboard là **tỷ lệ cặp video** 2.096/4.950 = 42,34%, khác đơn vị người.
- **Khác ở đâu:** câu AI dùng toàn bộ tài khoản, không lọc nội bộ, lấy ended và toàn thời gian video. Để cô lập khác biệt định nghĩa, cùng tập lọc/cùng kỳ/cùng 590 người xem hợp lệ: ended **212/590 = 35,93%**; độ phủ **209/590 = 35,42%**. Chọn độ phủ đúng hơn cho câu “thực phát ≥80% nội dung”; ended đúng cho câu “trình phát chạm cuối”. Không bên nào chứng minh hiểu bài.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI (dán nguyên):

  > Nếu tính người từng có tin được Snoop trả lời trên toàn bộ thời gian chat, tỷ lệ là 293/2.115 = 13,85%.

- **Số theo luật chọn:** **206/595 = 34,62%** người hoạt động trong 07/10–30/11 dùng Snoop, có tính tin bấm nút. Nếu tính mọi agent: **208/595 = 34,96%**. Có **1.535** tin Snoop, trong đó **525** tin khớp hai mẫu tự điền. Bỏ các mẫu này, người còn ít nhất một tin khác là **177/595 = 29,75%**.
- **Khác ở đâu:** AI lấy toàn bộ tài khoản làm mẫu và chat từ tháng 9, không cùng kỳ với KPI video. Theo câu hỏi adoption trong người đang dùng app, luật chọn có mẫu số phù hợp hơn. Cách 13,85% vẫn trả lời được độ phủ trên danh sách tài khoản nhưng phải ghi rõ phạm vi. Regex hai mẫu chỉ đo cách gửi; chưa phân loại chất lượng câu hỏi/chủ động và không thay bộ nhãn A Chặng 3. Không suy “100% trừ tỷ lệ hỏi” là người đã hiểu.

## Dashboard (Bước 5)

**Ảnh toàn bộ dashboard:** [dashboard.png](dashboard/dashboard.png). **Nguồn mở trực tiếp tại máy:** [dashboard.html](dashboard/dashboard.html). **Số tổng hợp:** [aggregates.json](dashboard/aggregates.json). **Tái lập:** `python3 work/dashboard/build_dashboard.py`; luật và cách chạy ở [README](dashboard/README.md). Không cần thư viện ngoài hoặc kết nối mạng để mở dashboard. File HTML/JSON chỉ chứa số tổng hợp, không mã người học hoặc chữ trao đổi/bản viết.

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| Người có hoạt động | **595** | Có hành động trong 07/10–30/11. Hai kỳ 14 ngày: 03–16/11 **434**, 17–30/11 **317** | Thẻ là số đếm; kèm phạm vi **595/2.089** tài khoản giữ lại | Output |
| Video đạt độ phủ ≥80% | **42,34%** | **2.096** cặp gộp đoạn đạt 80%; cùng mẫu nếu chỉ ended **40,02%** | **4.950** cặp người × video có độ dài | Output |
| Có dùng Snoop | **34,62%** | **206** người có tin Snoop trả lời, gồm tin nút; hai kỳ **125/434 = 28,80% → 102/317 = 32,18%** | **595** active trong cửa sổ chính; từng kỳ so sánh có mẫu riêng | Output |
| Retention W1 | **23,71%** | **87** người quay lại học D7–D13; cùng cohort ở D0 là **367/367**, sang W1 **87/367** | **367** người có D0≤17/11, đủ D0–D13 | Output, hành vi học |
| Viết Sổ hiểu bài | **7,89%** | **25** người tạo ý tự viết; so với chỉ mở sổ **115/317 = 36,28%** | **317** active từ 17/11 | Output |
| North Star tạm: tự diễn đạt đúng ý | **9 người**, 18 ý bản cuối cập nhật 24–30/11; tuần trước **5 người**, 7 ý | Có ≥1 ý đúng cốt lõi theo Snoop/AI; cả 14 ngày **14 người, 25 ý** | Số đếm, **không phải tỷ lệ**; dân số đủ điều kiện là người viết sổ trong kỳ. Kèm tỷ lệ phụ cả 14 ngày **14/317 = 4,42%** active sau ra mắt | **Outcome proxy**; chưa được giảng viên kiểm chuẩn |

Các kỳ so sánh có độ dài ghi rõ; không tính mức tăng adoption là cải thiện nhân quả do sổ. 30/11 là ngày xuất dữ liệu, log dừng khoảng 17 giờ nên ngày cuối có thể chưa đủ. Không so sánh tổng 55 ngày với tổng 14 ngày như cùng kỳ.

### B. Theo tính năng

- **Video — phần nào được phát ít hơn?** Trục x là 10 đoạn vị trí 0–100%; trục y là số cặp người × video phát ít nhất nửa nội dung đoạn đó, sau gộp khoảng. Đoạn 0–10% có **2.583** cặp, 90–100% có **2.082**; không lấy vị trí tua xa nhất làm đã xem. Biểu đồ mô tả mức phủ tại từng đoạn, **không phải survival curve** và không khẳng định mỗi người bỏ ở đúng một mốc. Người có dấu vết mở nhưng không đoạn phát vẫn nằm trong mẫu tỷ lệ hoàn thành; không có đoạn có thể do thiếu log. Để biết chỗ khó cụ thể, cần tách từng video và kiểm nội dung, không chỉ xem đường gộp.
- **Trợ giảng AI — được hỏi khi nào, ở đoạn nào?** Scatter gộp **ngày học × phút vị trí video**, diện tích chấm theo số tin Snoop để nguồn chỉ chứa tổng hợp. Có **1.316/1.535** tin có vị trí/ngày học, **219** tin thiếu không vẽ. Điểm tập trung nhất là ngày học 1, phút 3–4: **103** tin; ngày học 4, phút 3–4: **58** tin. Không nối `video` file 05 trực tiếp với file 03/04; một ngày học có nhiều video nên không chuẩn hóa vị trí sang % bằng độ dài tùy ý. Biểu đồ giờ Việt Nam bổ sung: 09–10h có **179** tin, 22–23h **128**, 23–24h **127**; đây là giờ gửi, không biết đã gần giờ lên lớp chưa. Guardrail p95 nằm cùng phần AI, không thêm thẻ KPI thứ 7.
- **Sổ hiểu bài — sau ra mắt ai đi tới đâu?** Ngày 17–30/11, đếm người mở ở 08, người tạo ý `viet` không trống ở 07, người được nhận xét `che_do=viet`, `lan_nho_nhan_xet≥2` ở 08. Tổng người duy nhất cả kỳ: **115 mở → 25 viết → 13 nhờ nhận xét lại**; **6 người/7 ý có nội dung ôn**. Tổng ngày không bằng tổng người duy nhất cả kỳ. Đỉnh 27/11 có **45 mở, 8 viết, 5 nhờ nhận xét lại**, chưa biết có đợt nhắc/lớp học nào tạo ra đỉnh này. Nhận xét lần ≥2 không chứng minh đã viết lại vì không có lịch sử bản nháp; không thay nhãn bằng “đã sửa sau góp ý”.

### C. Phân nhóm người dùng (điền ở Chặng 4)

Giữ khu vực riêng trên dashboard, ghi rõ “Chặng 4”. Chưa phân nhóm theo chủ động hoặc viết chân dung pro user vì ngoài phạm vi Chặng 2. Bảng nhóm lớp trong dữ liệu tổng hợp chỉ dùng kiểm việc lọc và độ phủ triển khai, không coi đó là các phân khúc hành vi đã hoàn thành.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | Hai luật video không thay thế nhau: **40,02%** cặp có ended, **42,34%** đạt độ phủ ≥80%; **90** ended nhưng chưa đủ, **205** đủ nhưng không ended. Ca `HV413E00 × d08-r1-v04` chỉ phát **7,10%** dù ended | Có người tua đến cuối; người khác xem phần lớn rồi dừng hoặc log ended thiếu. Hai câu hỏi đo khác nhau | Dùng độ phủ làm KPI tiếp nhận nội dung, giữ ended để chẩn đoán. Kiểm luồng tua/resume và đánh giá nội dung ở đoạn giảm mạnh; không lấy ended làm bằng chứng hiểu |
| 2 | Sau ra mắt, **25/115 = 21,74%** người mở sổ có tự viết; **14/25 = 56%** người viết có ít nhất một bản đúng cốt lõi theo Snoop/AI | Điểm vào sổ có thể dễ thấy hơn việc bắt đầu viết; người viết là nhóm tự chọn nên chất lượng cao không đại diện người mở hay toàn bộ lớp. Bản cuối có thể đã chép hoặc nhận nhiều hỗ trợ | Thử gợi ý bắt đầu một ý, đo chuyển mở→viết và chất lượng cùng lúc. Giảng viên kiểm chuẩn 25 ý đạt và mẫu ý chưa đạt; thêm bài vận dụng/ôn sau vài ngày |
| 3 | **H2 phù hợp liên hệ mô tả:** 17–30/11, **18/25 = 72%** người viết sổ dùng Snoop, so với **84/292 = 28,77%** active chưa viết, chênh **43,23 điểm %** | Có thể cả hai cùng phản ánh tính chủ động hoặc mức sử dụng sẵn có; chưa biết AI khiến họ viết hoặc sổ khiến họ hỏi | So sánh cùng tiến độ/độ tích cực trước ra mắt, kiểm thứ tự hành vi và kết quả hiểu bài; nếu thử dẫn sang sổ sau hỏi AI, đo outcome và p95, không chỉ tăng tin |

**Kết quả ba giả thuyết:**

- **H1:** phù hợp liên hệ mô tả: **138/205 = 67,32%** người xem có dùng Snoop đạt ≥80% ít nhất một video, so với **71/385 = 18,44%** người xem chưa dùng. **Chưa đủ data để nói do AI**: không khống chế số video, mức chủ động hay thứ tự hỏi–xem.
- **H2:** phù hợp liên hệ mô tả với số ở insight 3; **chưa đủ để kết luận nhân quả**.
- **H3:** hướng quan sát phù hợp nhưng yếu: **8/13 = 61,54%** người nhờ nhận xét lại có bản đúng cốt lõi, so với **6/12 = 50%** người viết còn lại. Mẫu nhỏ, tự chọn, chỉ có bản cuối; **chưa đủ data kết luận nhờ nhận xét lại làm tiến bộ**.

**Kiểm tra tái lập:** `python3 -m unittest discover -s work/dashboard -p 'test_*.py'` kiểm đoạn trùng/đoạn ngoài độ dài, tua tới cuối không đủ hoàn thành, thiếu độ dài, cửa sổ W1 và cohort chưa đủ tuổi. Chạy lại build tạo cùng số tổng hợp, không sửa `data/`.

**Phần cần người trong nhóm xác nhận để qua Gate 2 đúng nghĩa:** kiểm tay 10 cặp, kiểm thiết lập không dùng dữ liệu huấn luyện của công cụ AI; nếu giữ outcome proxy thì kiểm chuẩn với giảng viên. Report không nhận các bước xác nhận của con người là đã làm.
