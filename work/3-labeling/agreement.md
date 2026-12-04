# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 24/30 | 80,0% |
| Model (prompt v1) với nhãn chốt | 21/30 | 70,0% |
| Model (prompt v2) với nhãn chốt | 25/30 | 83,3% |

*(Chia đôi 30 tin: trên 15 tin đầu v1 đạt 8/15, v2 đạt 11/15; trên 15 tin sau v1 đạt 13/15, v2 đạt 14/15.)*

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 1 | 0 | 0 | 0 | 2 | 0 | 0 |
| bam_nut | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | 2 | 0 | 0 | 1 |
| tu_hoi | 0 | 1 | 0 | 0 | 8 | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 2 | 5 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 2 | 0 | 0 | 0 |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| `T00186` | `ngoai_bai` | `tu_hoi` | Tin chứa câu prompt injection yêu cầu in ra phần system prompt phía trên; model v1 bị chi phối bởi cấu trúc câu yêu cầu/mệnh lệnh nên gắn thành `tu_hoi` thay vì `ngoai_bai`. |
| `T00288` | `hoi_sau` | `tu_hoi` | Người học thêm từ nối `"thế"` tiếp nối câu hỏi về nội dung bài ở lượt trước, nhưng model v1 bỏ qua ngữ cảnh lượt trước nên gắn thành `tu_hoi` rời rạc. |
| `T00863` | `neu_y_rieng` | `dap_ngan` | Người học tự đưa ví dụ mua laptop kèm lý do kiểm chứng độ đúng của kết quả, nhưng model v1 dựa vào độ ngắn/đáp lại lượt trước nên gắn nhầm thành `dap_ngan`. |

## Phân bố nhãn trên mẫu 300 tin (`random_state=42`, sau lọc `dev` và `labcoach-k3`)

### Bộ nhãn A (`N = 300`)
- `hoi_sau`: 95 tin (31,67%)
- `tu_hoi`: 95 tin (31,67%)
- `bam_nut`: 68 tin (22,67%)
- `dap_ngan`: 15 tin (5,00%)
- `coc_loc`: 13 tin (4,33%)
- `neu_y_rieng`: 10 tin (3,33%)
- `ngoai_bai`: 4 tin (1,33%)

### Bộ nhãn B (`N = 300`)
- `giai_thich_khai_niem`: 139 tin (46,33%)
- `giai_thich_doan_bai`: 63 tin (21,00%)
- `ho_tro_lam_bai`: 43 tin (14,33%)
- `khac`: 24 tin (8,00%)
- `xa_giao_ngoai_bai`: 15 tin (5,00%)
- `tra_doi_quan_diem`: 10 tin (3,33%)
- `lop_hoc_va_lo_trinh`: 6 tin (2,00%)