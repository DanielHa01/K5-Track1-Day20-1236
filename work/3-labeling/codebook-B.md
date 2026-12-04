# Bộ nhãn B · Người học cần gì khi nhắn AI

## Cách lấy mẫu và dựng bộ nhãn
- Lọc bỏ tài khoản nội bộ/test/UAT (`nhom_lop` là `dev` và `labcoach-k3` theo `01_learners.csv`, giữ lại 2.089 tài khoản; trên `05_tutor_chat.csv` còn 2.079 tin của 297 người học).
- Đọc mẫu tin ngẫu nhiên (`random_state=42`) để xác định nhu cầu học thực tế, sau đó kiểm tra phân bố trên mẫu 300 tin (`random_state=42` sau lọc).

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `giai_thich_khai_niem` | Người học hỏi định nghĩa, cơ chế hoạt động, sự khác biệt hoặc ý nghĩa của một khái niệm, thuật ngữ hay kỹ thuật. | `T00739` | `T00106` | Dễ nhầm với `giai_thich_doan_bai` khi hỏi về một phần trong bài; nếu hỏi mốc giây/đoạn video hoặc xin tóm gọn/nói lại đoạn đã nhắc thì xếp `giai_thich_doan_bai`. |
| `giai_thich_doan_bai` | Người học nhờ xác định đoạn giảng/mốc giây, tóm tắt ý chính của bài/phần hoặc giải thích lại/nói kỹ hơn một đoạn nội dung. | `T00518` | `T02104` | Dễ nhầm với `ho_tro_lam_bai` khi dùng câu tự điền giải thích đoạn nội dung gắn với câu hỏi/bài tập; ưu tiên `ho_tro_lam_bai` nếu phục vụ trực tiếp làm bài/chữa đáp án. |
| `ho_tro_lam_bai` | Người học hỏi liên quan đến câu hỏi, bài tập, mini-lab, lý do chọn sai, lựa chọn phương án trả lời hoặc nhờ soạn câu hỏi/thảo luận bài. | `T02139` | `T00974` | Dễ nhầm với `giai_thich_khai_niem` khi câu hỏi bài tập chạm tới khái niệm nền; nếu gắn trực tiếp câu hỏi/bài tập/đáp án trắc nghiệm thì xếp `ho_tro_lam_bai`. |
| `tra_doi_quan_diem` | Người học chủ động nêu nhận định, quan điểm, ví dụ thực tế của bản thân, phản biện hoặc trả lời thảo luận kèm lập luận/lựa chọn riêng. | `T01432` | `T00863` | Dễ nhầm với `giai_thich_khai_niem` khi đặt câu hỏi mang tính suy luận/thảo luận; chỉ xếp `tra_doi_quan_diem` khi người học nêu ý kiến, ví dụ riêng hoặc lập trường rõ ràng. |
| `lop_hoc_va_lo_trinh` | Người học hỏi về bài học nào/hôm qua/mục tiêu bài, thứ tự học, cách học hiệu quả hoặc thông tin lớp học/khóa học. | `T00060` | `T00288` | Dễ nhầm với `giai_thich_khai_niem` khi hỏi kiểu *"bài này giảng cái gì"*; nếu hỏi định hướng bài/chương trình/lớp học thì xếp `lop_hoc_va_lo_trinh`. |
| `xa_giao_ngoai_bai` | Chào hỏi, chuyện ngoài khóa học, nhắc trật tự hoặc cố lái/dò hệ thống (prompt injection). | `T00521` | `T00186` | Dễ nhầm với `khac` ở các câu ngắn mơ hồ; `xa_giao_ngoai_bai` dành cho chào hỏi, chuyện ngoài lề rõ rệt hoặc tấn công/dò prompt, còn `khac` là câu không khớp rõ 6 nhóm trên hoặc thiếu ngữ cảnh. |
| `khac` | Tin không khớp rõ ràng với 6 nhu cầu trên hoặc thiếu ngữ cảnh để xác định mục đích học cụ thể. | `T00370` | `T00421` | Dễ nhầm với `xa_giao_ngoai_bai`; giữ tỷ lệ `khac` dưới 10% bằng cách ưu tiên xếp vào nhóm phù hợp nhất nếu có tín hiệu nhu cầu rõ ràng. |

Tỷ lệ nhãn `khac` trên mẫu 300 tin (`random_state=42`, sau lọc `dev` và `labcoach-k3`): **24/300 = 8,00%** (dưới ngưỡng 10%).