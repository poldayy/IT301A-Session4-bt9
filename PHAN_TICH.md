# Bài 9: Tra cứu giao dịch theo mã cho tổng đài MoMo

## 1. Phân tích Input/Output

| Hàm | Input | Output |
|---|---|---|
| `normalize(code)` | `code: str` | `str`: bỏ khoảng trắng hai đầu và chuyển thành chữ hoa. |
| `find_transaction(codes, target, index=0)` | `codes: list[str]`, `target: str`, `index: int` (không âm) | `int`: vị trí đầu tiên khớp kể từ `index`, hoặc `-1` nếu không tìm thấy. |
| `count_matches(codes, target, index=0)` | `codes: list[str]`, `target: str`, `index: int` (không âm) | `int`: số phần tử khớp kể từ `index`, hoặc `0` nếu không có. |
| `search_message(codes, target)` | `codes: list[str]`, `target: str` | `str`: thông báo tìm thấy (dòng tính từ 1), cảnh báo trùng, không tìm thấy hoặc mã trống. |

Hai hàm đệ quy chuẩn hóa cả mã đang xét và mã cần tìm trước khi so sánh. Không thay đổi danh sách ban đầu. Với `index >= len(codes)`, trả về `-1` hoặc `0` tương ứng. Chỉ xét vị trí bắt đầu không âm theo ý nghĩa nghiệp vụ của đề bài.

| Trường hợp | `find_transaction` | `count_matches` | `search_message` |
|---|---|---|---|
| Tìm thấy một mã | Vị trí đầu tiên (từ 0) | 1 | Thông báo mã chuẩn hóa và dòng (từ 1) |
| Không tìm thấy | -1 | 0 | Không tìm thấy giao dịch... |
| Bẫy 1: chữ thường, khoảng trắng | So sánh sau chuẩn hóa | Đếm sau chuẩn hóa | Hiển thị mã chuẩn hóa |
| Bẫy 2: mã trùng | Vị trí khớp đầu tiên | Tổng số lần khớp | Dòng đầu tiên và cảnh báo trùng nếu số khớp > 1 |
| Bẫy 3: danh sách rỗng | -1 | 0 | Không tìm thấy (với mã không trống) |
| Bẫy 4: mã trống | -1 nếu không có mã rỗng sau chuẩn hóa | 0 nếu không có mã rỗng sau chuẩn hóa | Mã giao dịch trống, vui lòng nhập lại. |
| Bẫy 5: 600 mã, mục tiêu duy nhất ở cuối | 599 | 1 | Tìm thấy ... ở dòng 600. |

Việc từ chối mã trống thuộc `search_message`. Hai hàm cấp thấp vẫn thực hiện đúng quy tắc so sánh chuỗi đã chuẩn hóa; nếu dữ liệu chứa mã rỗng thì chúng có thể tìm/đếm mã rỗng. `normalize` với chuỗi chỉ chứa khoảng trắng trả về chuỗi rỗng.

## 2. Ba câu hỏi kiểm tra đệ quy

### 2.1. find_transaction

1. **Trường hợp cơ sở:** nếu `index >= len(codes)`, trả về `-1`. Nếu mã tại `index` khớp mục tiêu sau chuẩn hóa, trả về `index` ngay. Nhờ duyệt từ trái sang phải, đó là vị trí khớp đầu tiên trong phạm vi xét.
2. **Phần ghép:** nếu mã hiện tại không khớp, trả nguyên kết quả `find_transaction(codes, target, index + 1)`. Không cộng 1 vào kết quả vì vị trí trả về là chỉ số tuyệt đối trong list gốc.
3. **Tiến về cơ sở:** mỗi lời gọi tăng `index` thêm 1. Khi không tìm thấy sớm, cuối cùng `index` đạt `len(codes)` và dừng.

### 2.2. count_matches

1. **Trường hợp cơ sở:** nếu `index >= len(codes)`, trả về `0`, vì không còn phần tử để đếm.
2. **Phần ghép:** cộng `1` nếu mã hiện tại khớp, hoặc `0` nếu không khớp, với kết quả `count_matches(codes, target, index + 1)`.
3. **Tiến về cơ sở:** mỗi lời gọi tăng `index` thêm 1, cuối cùng duyệt hết danh sách và dừng.

## 3. So sánh cắt list và truyền index

Giả sử duyệt hết n giao dịch từ index 0 và có một lời gọi cơ sở ở cuối.

### Cách 1: cắt `codes[1:]`

Mỗi lần cắt tạo một list mới chứa các tham chiếu tới phần tử còn lại. Các kích thước lần lượt là `n-1, n-2, ..., 1, 0`.

Tổng số tham chiếu phần tử phải sao chép:

`(n-1) + (n-2) + ... + 1 + 0 = n(n-1)/2`.

Với 600 giao dịch: `600 × 599 / 2 = 179700` tham chiếu bị sao chép. Nếu tìm thấy sớm thì số bản sao ít hơn, nhưng trường hợp xấu nhất vẫn O(n²) thời gian và O(n²) bộ nhớ phụ do các list con còn tồn tại trong stack.

### Cách 2: truyền index

Mọi lời gọi dùng chung list ban đầu, chỉ tăng index thêm 1. Tổng số phần tử list bị sao chép là **0**. Thời gian O(n), bộ nhớ phụ O(n) do call stack. Đây là phương án được chọn.

## 4. Chạy tay find_transaction(["A", "B", "C"], "C")

| Lời gọi | index | Mã hiện tại | Hành động | Giá trị trả về |
|---|---:|---|---|---:|
| 1 | 0 | A | Không khớp, gọi index 1 | 2 |
| 2 | 1 | B | Không khớp, gọi index 2 | 2 |
| 3 | 2 | C | Khớp, dừng | 2 |

Quá trình gọi: `index 0 -> index 1 -> index 2`.

Quá trình quay lui: `index 2 trả 2 -> index 1 trả 2 -> index 0 trả 2`.

Kết quả là index 2, tương ứng dòng 3.

## 5. Call stack với 600 giao dịch

Khi mã cần tìm nằm ở dòng 600 và không xuất hiện trước đó, stack của `find_transaction` lúc sâu nhất có dạng:

```text
Đỉnh stack (lời gọi mới nhất)
+-----------------------------------------+
| find_transaction(..., index=599)        | -> Khớp, trả 599
+-----------------------------------------+
| find_transaction(..., index=598)        | -> Chờ kết quả
+-----------------------------------------+
| find_transaction(..., index=597)        |
+-----------------------------------------+
| ...                                     |
+-----------------------------------------+
| find_transaction(..., index=1)          |
+-----------------------------------------+
| find_transaction(..., index=0)          |
+-----------------------------------------+
Đáy stack của hàm đệ quy
```

Có 600 khung của `find_transaction` cùng tồn tại. Nếu gọi thông qua `search_message`, còn có khung của hàm đó và các khung bên ngoài. Sau khi tìm xong, stack được tháo hết trước khi gọi `count_matches`. Hàm đếm duyệt cả danh sách và có thêm khung cơ sở ở `index=600`, tức tối đa 601 khung của hàm đếm. Các lời gọi ngắn của `normalize` cũng có thể thêm một khung tạm thời.

Môi trường Python chạy thử có giới hạn đệ quy 1000. 600 giao dịch chạy thành công trong kịch bản bình thường. Với 5000 giao dịch, nếu cần duyệt hết hoặc tìm ở gần cuối, Python thường phát sinh `RecursionError` do vượt giới hạn đệ quy; tìm thấy sớm có thể vẫn thành công, nhưng hàm đếm vẫn cần duyệt hết.

Đề xuất khi mở rộng hệ thống: dùng vòng lặp duyệt index (O(n) thời gian, O(1) bộ nhớ phụ nếu độ dài mã bị chặn), hoặc nếu cần giữ đệ quy, chia phạm vi chỉ số thành hai nửa và xử lý nửa trái trước, đạt O(log n) độ sâu stack khi triển khai đúng. Không nên chỉ tăng `sys.setrecursionlimit()` tùy tiện vì có thể làm tăng rủi ro tài nguyên. Bài hiện tại vẫn dùng đệ quy tuyến tính đúng yêu cầu.

## 6. Bộ dữ liệu thử

Dữ liệu A: `["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]`.

Dữ liệu B: `[]`.

Dữ liệu C: `["MM0001", "MM0002", ..., "MM0600"]` (600 mã khác nhau).

Mỗi bộ kết quả dưới đây theo thứ tự `(find_transaction, count_matches, search_message)`. Tham số index chỉ áp dụng cho hai hàm đệ quy; `search_message` luôn tìm từ đầu list.

| STT | Input (list, target, index) | Kết quả mong đợi trước khi chạy | Kết quả chạy thật | Trạng thái |
|---:|---|---|---|---|
| 1 | A, `"MM2403"`, 0 | `(2, 1, "Tìm thấy MM2403 ở dòng 3.")` | `(2, 1, "Tìm thấy MM2403 ở dòng 3.")` | PASS |
| 2 | A, `"mm2405 "`, 0 | `(4, 1, "Tìm thấy MM2405 ở dòng 5.")` | `(4, 1, "Tìm thấy MM2405 ở dòng 5.")` | PASS |
| 3 | A, `" MM2402 "`, 0 | `(1, 2, "Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).")` | `(1, 2, "Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).")` | PASS |
| 4 | A, `"MM9999"`, 0 | `(-1, 0, "Không tìm thấy giao dịch MM9999.")` | `(-1, 0, "Không tìm thấy giao dịch MM9999.")` | PASS |
| 5 | B, `"MM2401"`, 0 | `(-1, 0, "Không tìm thấy giao dịch MM2401.")` | `(-1, 0, "Không tìm thấy giao dịch MM2401.")` | PASS |
| 6 | A, `"   "`, 0 | `(-1, 0, "Mã giao dịch trống, vui lòng nhập lại.")` | `(-1, 0, "Mã giao dịch trống, vui lòng nhập lại.")` | PASS |
| 7 | C, `" mm0600 "`, 0 | `(599, 1, "Tìm thấy MM0600 ở dòng 600.")` | `(599, 1, "Tìm thấy MM0600 ở dòng 600.")` | PASS |
| 8 | A, `"MM2402"`, 2 | `(3, 1, "Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).")` | `(3, 1, "Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).")` | PASS |
| 9 | A, `"MM2402"`, 5 | `(-1, 0, "Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).")` | `(-1, 0, "Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).")` | PASS |

Đã chạy kiểm thử độc lập với 9 bộ dữ liệu trên, đồng thời so sánh list trước và sau khi gọi các hàm để xác nhận không sửa list. Tất cả đều đạt. Chưa chạy được `kiem_tra.py` vì tệp kiểm thử chính thức không được cung cấp.

## 7. Độ phức tạp

Giả sử độ dài mã giao dịch bị chặn (chuẩn hóa và so sánh một mã là O(1)). Với n giao dịch và index ban đầu bằng 0:

| Hàm | Thời gian tốt nhất | Thời gian xấu nhất | Bộ nhớ phụ xấu nhất (gồm call stack) |
|---|---|---|---|
| `find_transaction` | O(1) | O(n) | O(n) |
| `count_matches` | O(n) | O(n) | O(n) |
| `search_message` | O(1) nếu mã trống | O(n) | O(n) |

Nếu mã có độ dài tối đa L và không coi L là hằng số, thời gian xấu nhất là O(nL); bộ nhớ phụ có thể lên tới O(nL) do các chuỗi mục tiêu đã chuẩn hóa trong khung đệ quy.

### Số lời gọi đệ quy của search_message

Tính cả lời gọi đầu tiên và lời gọi cơ sở của mỗi hàm, với n là số giao dịch:

- Mã trống: 0 lời gọi hai hàm đệ quy.
- Không tìm thấy: `find_transaction` gọi `n+1` lần; không gọi `count_matches`. Tổng `n+1` lần.
- Tìm thấy lần đầu tại index k (0 <= k < n): `find_transaction` gọi `k+1` lần; `count_matches` gọi `n+1` lần. Tổng `n+k+2` lần.
- Tìm thấy ở cuối danh sách (k = n-1): tổng `2n+1` lời gọi, là trường hợp xấu nhất đối với n >= 1. Với n = 600: `600+601 = 1201` lời gọi.

Hai hàm chạy nối tiếp, không lồng vào nhau, nên độ sâu stack không cộng thành 1201. Độ sâu lớn nhất của hai hàm với 600 phần tử là 601 khung (chưa tính các hàm bao ngoài và lời gọi chuẩn hóa tạm thời). Tổng thời gian O(n) + O(n) = O(n); bộ nhớ phụ O(n).

## 8. Kết quả chạy chương trình

```text
Tìm thấy MM2403 ở dòng 3.
Tìm thấy MM2405 ở dòng 5.
Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).
Không tìm thấy giao dịch MM9999.
Không tìm thấy giao dịch MM2401.
Mã giao dịch trống, vui lòng nhập lại.
```

Ghi chú: Do đề bài chỉ cung cấp đặc tả, không cung cấp file khởi đầu, mã nguồn tái tạo `normalize` bằng `code.strip().upper()` và kịch bản chạy thử theo đúng hành vi yêu cầu. Khi tích hợp vào file gốc của lớp, giữ nguyên những phần có sẵn nếu chúng khác về cách trình bày.
