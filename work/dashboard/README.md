# Dashboard Preclass · Chặng 2

## Luật chốt trước khi tính

- Loại `nhom_lop` bằng `dev` hoặc `labcoach-k3`; giữ `(không ghi)` và báo độ nhạy khi bỏ nhóm này. Không tự suy đoán UAT qua tên người.
- Cửa sổ chính: 07/10–30/11/2026, giờ Việt Nam. Sổ: 17–30/11. So sánh hai khối 14 ngày 03–16/11 và 17–30/11; ngày cuối là ngày xuất, có thể chưa đủ 24 giờ.
- Active: có hành động ở 02 (trừ đăng xuất), 04, 05, 07 (ngày tạo) hoặc 08. Lời AI tự hiện ở 06 không tự tạo active. Một người chỉ chat vẫn được tính.
- Ngày học có hành vi: có đoạn video phát >0 giây, tin gửi AI (kể cả bấm nút), hoặc bản sổ `che_do=viet` không trống (ngày tạo). Mở tab/nhận lời AI tự hiện không đủ. Đây là proxy học, chưa xác nhận nội dung tin hữu ích.
- Một lượt xem phân tích = một cặp người × video trong cửa sổ. Gộp đoạn giao nhau, cắt về [0, độ dài], không cộng trùng. Hoàn thành = độ phủ ≥80%; thiếu độ dài thì không chấm hoàn thành, không suy ra là bỏ dở.
- Activation proxy: lần đầu đạt ≥80% một video trong 7 ngày lịch [D0,D6] kể từ ngày đầu quan sát hành động. Chỉ lấy người có D0 trong cửa sổ chính và D0≤24/11, không có hành động ở các nguồn trên trước 07/10. Đây là người mới quan sát, không chắc là mới dùng.
- Retention W1: người có ngày học đầu quan sát D0 trong cửa sổ chính và D0≤17/11; quay lại có ngày học ở [D7,D13]. Mẫu số không bao gồm cohort chưa đủ thời gian quan sát.
- Outcome proxy: có ít nhất một bản `che_do=viet` được phân loại `core_correct` dựa trên nhận xét Snoop: đã đúng nội dung cốt lõi, phần góp ý chỉ mở rộng. `partial` khi thiếu ý cốt lõi; `incorrect` khi sai cơ chế; `unreviewed` khi thiếu nhận xét. Nhãn do AI đọc nhận xét, chưa có chuẩn người/giảng viên; không chứng minh tiến bộ hoặc vận dụng. Chỉ công bố tổng hợp, không xuất nội dung bản viết.
- AI adoption: có tin ở 05 được Snoop trả lời, bao gồm tin do bấm nút; tách số không gồm hai mẫu tự điền để đối chiếu, chưa thay bộ nhãn A ở Chặng 3.
- Guardrail: p95 `do_tre_ms` của tin Snoop có độ trễ, nearest-rank. Báo riêng số thiếu; không coi thiếu là 0.

## Thực hiện và tái lập

1. Kiểm bộ luật bằng các ca đoạn trùng, tua đến cuối, thiếu độ dài và cohort chưa đủ tuổi.
2. Chạy `python3 work/dashboard/build_dashboard.py`: đọc CSV gốc bằng `utf-8-sig`, tạo bảng tổng hợp và HTML.
3. Đối chiếu 10 cặp ngẫu nhiên cố định seed `20261203`; ghi rõ kiểm do AI và phần người học cần kiểm lại trong report.
4. Điền [report](../2-metrics-dashboard.md), xuất ảnh toàn trang và kiểm số/ảnh.

Chạy kiểm tra: `python3 -m unittest discover -s work/dashboard -p 'test_*.py'`.

Mở `dashboard.html` trực tiếp, không cần mạng hoặc cài thư viện. `aggregates.json` chỉ chứa số tổng hợp. Các file nguồn và ảnh không chứa chữ người học. Phần C dành cho Chặng 4.
