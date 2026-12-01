# HomeWork 09 — Khung giờ đặt hàng cao điểm

> Bài toán: từ danh sách thời điểm đặt hàng dạng `"HH:MM"` trong một ngày, tìm khung giờ có nhiều đơn nhất.
> Ràng buộc: chỉ duyệt danh sách **một lần**, **không lưu lại từng đơn**, chỉ dùng **24 ô đếm**, nên bộ nhớ phụ là O(1).

---

## Phần 1 — Phân tích và thiết kế giải pháp

### 1.1. Phân tích Input / Output

#### `parse_hour(text)`

| | Mô tả |
|---|---|
| **Input** | `text: str`, một dòng thời điểm, có thể thừa khoảng trắng hoặc sai định dạng |
| **Output** | `int` từ 0 đến 23 nếu hợp lệ, `None` nếu không hợp lệ |

| Trường hợp | Ví dụ input | Output |
|---|---|---|
| Thường | `"20:15"` | `20` |
| Bẫy 1: thừa khoảng trắng | `" 09:05 "` | `9` |
| Bẫy 2: giờ ngoài khoảng | `"24:10"` | `None` |
| Bẫy 2: phút ngoài khoảng | `"07:60"` | `None` |
| Bẫy 2: thiếu số 0 ở đầu | `"9:05"` | `None` (chỉ có 4 ký tự) |
| Bẫy 2: không phải chữ số | `"ab:cd"` | `None` |
| Bẫy 2: chuỗi rỗng | `""` | `None` |
| Bẫy 4: giờ 0 | `"00:30"` | `0` (là số `0`, **không phải** `None`) |

#### `count_by_hour(times)`

| | Mô tả |
|---|---|
| **Input** | `times: list[str]`, danh sách thời điểm đặt (có thể rỗng) |
| **Output** | `tuple(list[int], int)`: (list đúng 24 số nguyên, số dòng không hợp lệ). `counts[h]` là số đơn trong giờ `h`. |

| Trường hợp | Ví dụ input | Output |
|---|---|---|
| Thường | `["20:15", "20:47", "13:30"]` | ô 13 = 1, ô 20 = 2, các ô khác = 0; lỗi = `0` |
| Bẫy 1 | `[" 09:05 "]` | ô 9 = 1; lỗi = `0` |
| Bẫy 2 | `["24:10", "07:60", "9:05"]` | `[0]*24`, lỗi = `3` |
| Bẫy 5: rỗng | `[]` | `[0]*24`, lỗi = `0` |
| Bẫy 5: toàn lỗi | `["ab:cd", ""]` | `[0]*24`, lỗi = `2` |

#### `peak_hour_message(times)`

| | Mô tả |
|---|---|
| **Input** | `times: list[str]` |
| **Output** | `str`, thông báo cho người bán |

| Trường hợp | Ví dụ input | Output |
|---|---|---|
| Thường | danh sách trong kịch bản chạy thử | `Giờ cao điểm: 20:00 - 20:59 (3 đơn). Bỏ qua 3 dòng lỗi.` |
| Bẫy 3: hai giờ bằng nhau | `["13:10", "08:00", "13:55", "08:30"]` | `Giờ cao điểm: 08:00 - 08:59 (2 đơn). Bỏ qua 0 dòng lỗi.` |
| Bẫy 4: giờ một chữ số | `["00:10", "23:59", "00:45", "23:00"]` | `Giờ cao điểm: 00:00 - 00:59 (2 đơn). Bỏ qua 0 dòng lỗi.` |
| Bẫy 5: toàn lỗi | `["ab:cd", ""]` | `Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi.` |
| Bẫy 5: rỗng | `[]` | `Chưa có đơn hàng hợp lệ. Bỏ qua 0 dòng lỗi.` |

---

### 1.2. Thiết kế giải pháp: vì sao 24 ô đếm là đủ?

- Câu hỏi chỉ cần biết **mỗi giờ có bao nhiêu đơn**, không cần biết đơn đó đặt lúc mấy phút hay là đơn thứ mấy. Sau khi đọc được giờ `h`, thông tin duy nhất cần giữ lại là "giờ `h` có thêm 1 đơn", tức là `counts[h] += 1`. Đơn đó có thể bỏ đi ngay.
- Một ngày chỉ có **24 giờ** (0 đến 23), nên chỉ có 24 giá trị khác nhau để đếm. Dù có 10 đơn hay 500.000 đơn thì vẫn chỉ cần 24 ô. Bộ nhớ không tăng theo n, nên là **O(1)**.
- Khi đã có 24 ô, giờ cao điểm là ô có giá trị lớn nhất. Tìm nó chỉ cần duyệt 24 ô (một số lần cố định), không cần quay lại danh sách đơn.

**Danh sách trong kịch bản chạy thử:**

```python
orders = ["20:15", " 09:05 ", "20:47", "13:30", "24:10",
          "21:02", "07:60", "20:05", "9:05"]
```

| Dòng | `parse_hour` | Tác động |
|---|---|---|
| `"20:15"` | 20 | `counts[20]` = 1 |
| `" 09:05 "` | 9 | `counts[9]` = 1 |
| `"20:47"` | 20 | `counts[20]` = 2 |
| `"13:30"` | 13 | `counts[13]` = 1 |
| `"24:10"` | None | lỗi = 1 |
| `"21:02"` | 21 | `counts[21]` = 1 |
| `"07:60"` | None | lỗi = 2 |
| `"20:05"` | 20 | `counts[20]` = 3 |
| `"9:05"` | None | lỗi = 3 |

**24 ô đếm sau khi xử lý (chỉ ghi các ô khác 0):**

```
 giờ :   9    13    20    21
       ┌────┬─────┬─────┬─────┐
 đếm : │ 1  │  1  │  3  │  1  │      các ô còn lại = 0
       └────┴─────┴─────┴─────┘
 số dòng lỗi = 3
```

Ô lớn nhất là `counts[20] = 3`, nên giờ cao điểm là **20:00 - 20:59 (3 đơn)**.

---

### 1.3. Các bước kiểm tra một chuỗi trong `parse_hour`

1. **Kiểm tra kiểu:** nếu `text` không phải `str` thì trả về `None` (phòng dữ liệu ghép từ nhiều nguồn có `None` hoặc số).
2. **Xóa khoảng trắng hai đầu:** `text = text.strip()`.
3. **Kiểm tra độ dài:** `len(text) == 5`. Nếu không thì trả về `None`. Bước này loại `""`, `"9:05"`, `"123:45"`.
4. **Kiểm tra dấu `:`:** `text[2] == ":"`. Nếu không thì trả về `None`.
5. **Kiểm tra 4 ký tự còn lại đều là chữ số `0`–`9`:** `text[0]`, `text[1]`, `text[3]`, `text[4]`. Bước này loại `"ab:cd"`, `"1 :30"`, `"+1:30"`.
6. **Chuyển sang số:** `hour = int(text[0:2])`, `minute = int(text[3:5])`.
7. **Kiểm tra khoảng giá trị:** `0 <= hour <= 23` và `0 <= minute <= 59`. Bước này loại `"24:10"`, `"07:60"`.
8. Trả về `hour`.

**Vì sao phải kiểm tra độ dài và dấu `:` trước khi gọi `int()`?**

- `int()` **ném lỗi `ValueError`** khi gặp chuỗi không phải số (`int("ab")`, `int("")`). Nếu gọi `int()` ngay, chương trình sẽ **dừng** khi gặp dòng lỗi, vi phạm Bẫy 2.
- Nếu chưa biết chuỗi có đúng 5 ký tự với `:` ở vị trí 2, thì cắt `text[0:2]` và `text[3:5]` sẽ ra sai phần. Ví dụ `"9:05"` cắt ra `"9:"` và `"5"`; `"123:45"` cắt ra `"12"` và `":4"`.
- `int()` lại **dễ dãi** hơn định dạng yêu cầu: `int(" 9")`, `int("+9")`, `int("٠٩")` (chữ số Ả Rập) đều trả về 9. Kiểm tra cấu trúc trước, và chỉ chấp nhận ký tự trong `"0123456789"`, bảo đảm khi đến `int()` thì chuỗi **chắc chắn** là 2 chữ số, nên `int()` không bao giờ lỗi và không nhận nhầm.
- Không dùng `str.isdigit()`, vì `"²".isdigit()` là `True` nhưng `int("²")` lại lỗi.

---

### 1.4. Mã giả `peak_hour_message`

```
HÀM peak_hour_message(times):
    (counts, invalid_count) ← count_by_hour(times)       // O(n), duyệt 1 lần

    peak_hour ← 0
    VỚI hour TỪ 1 ĐẾN 23:                               // 23 lần so sánh, O(1)
        NẾU counts[hour] > counts[peak_hour]:           // ★ so sánh LỚN HƠN NGHIÊM NGẶT
            peak_hour ← hour

    NẾU counts[peak_hour] = 0:                          // Bẫy 5: không có đơn hợp lệ
        TRẢ VỀ "Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    TRẢ VỀ "Giờ cao điểm: {peak_hour:02}:00 - {peak_hour:02}:59 "     // Bẫy 4: 2 chữ số
           + "({counts[peak_hour]} đơn). Bỏ qua {invalid_count} dòng lỗi."
```

**★ Chỗ bảo đảm chọn khung giờ sớm hơn (Bẫy 3):**

- Duyệt giờ **từ nhỏ đến lớn** (0 → 23).
- Chỉ đổi `peak_hour` khi `counts[hour] > counts[peak_hour]` (**lớn hơn hẳn**). Khi hai giờ **bằng nhau**, điều kiện sai, nên `peak_hour` giữ nguyên giờ đã gặp trước, tức là **giờ sớm hơn**.
- Nếu viết `>=`, giờ muộn hơn sẽ ghi đè và kết quả sai. Ví dụ `["13:10", "08:00", "13:55", "08:30"]` sẽ ra 13 thay vì 08.
- Với danh sách rỗng hoặc toàn lỗi, cả 24 ô đều bằng 0, `peak_hour` vẫn là 0 và `counts[0] = 0`. Ta dùng chính điều kiện này để nhận biết Bẫy 5, không cần biến riêng.

---

### 1.5. Mở rộng: khung giờ vắng nhất (trong các giờ có ít nhất một đơn)

**Cần thêm gì vào thiết kế?**

- **Không cần thêm cấu trúc dữ liệu nào.** 24 ô đếm đã chứa đủ thông tin.
- Chỉ thêm một vòng duyệt 24 ô để tìm **giá trị nhỏ nhất trong các ô > 0**:

```
least_hour ← None
VỚI hour TỪ 0 ĐẾN 23:
    NẾU counts[hour] = 0: BỎ QUA                            // không tính giờ không có đơn
    NẾU least_hour = None HOẶC counts[hour] < counts[least_hour]:  // '<' nghiêm ngặt, hòa chọn giờ sớm hơn
        least_hour ← hour
NẾU least_hour = None: "Chưa có đơn hàng hợp lệ."
```

- Lưu ý: khởi tạo bằng `None` (không phải giờ 0), vì giờ 0 có thể bằng 0 đơn và không được chọn. Vòng này có thể gộp chung với vòng tìm giờ cao điểm.
- Nên tách phần "đếm" (`count_by_hour`) khỏi phần "đọc kết quả", để mọi câu hỏi mới (cao điểm, vắng nhất, tổng đơn, trung bình mỗi giờ…) đều dùng lại cùng một list 24 ô.

**Độ phức tạp có thay đổi không?** **Không.** Đếm vẫn là O(n), duyệt 24 ô thêm một lần vẫn là O(24) = O(1). Tổng thời gian O(n), bộ nhớ phụ O(1).

---

### 1.6. Độ phức tạp

Gọi n là số dòng trong `times`. Mỗi chuỗi hợp lệ dài tối đa 5 ký tự sau khi `strip`, nên mọi phép kiểm tra sau `strip` là O(1).

| Hàm | Thời gian | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| `parse_hour(text)` | **O(1)** (*) | **O(1)** | So sánh độ dài, 1 dấu `:`, 4 chữ số, 2 lần `int()` trên chuỗi 2 ký tự |
| `count_by_hour(times)` | **O(n)** | **O(1)** | Duyệt 1 lần, mỗi dòng gọi `parse_hour` O(1); chỉ dùng 24 ô + 1 biến đếm lỗi |
| `peak_hour_message(times)` | **O(n)** | **O(1)** | O(n) cho `count_by_hour` + O(24) duyệt ô đếm |

(*) Nói chính xác, `strip()` tốn thời gian theo độ dài dòng. Với dữ liệu thời gian, mỗi dòng có độ dài giới hạn nên coi là O(1).

**So sánh với cách "lưu tất cả các giờ vào list rồi sắp xếp":**

| Tiêu chí | Lưu list + sắp xếp | 24 ô đếm |
|---|---|---|
| Thời gian | O(n log n) cho sắp xếp, cộng thêm O(n) để đếm các đoạn giống nhau | **O(n)**, một lần duyệt |
| Bộ nhớ phụ | **O(n)**: list n phần tử (500.000 đơn → 500.000 số) | **O(1)**: luôn đúng 24 số |
| Khi chạy cho mọi gian hàng cùng lúc | Bộ nhớ tăng theo tổng số đơn của tất cả gian hàng | Mỗi gian hàng chỉ 24 ô, tổng bộ nhớ chỉ phụ thuộc số gian hàng |
| Chọn giờ sớm hơn khi hòa | Phải xử lý thêm khi đếm từng đoạn | Tự nhiên nhờ duyệt 0 → 23 với `>` |

Cách 24 ô đếm nhanh hơn vì bỏ hẳn bước sắp xếp (đây chính là ý tưởng của *counting sort*: khi miền giá trị nhỏ và cố định, đếm thay cho so sánh). Nó tiết kiệm bộ nhớ vì miền giá trị (24 giờ) không phụ thuộc vào số đơn.

---

## Phần 2 — Triển khai code

### `khung_gio.py`

```python
HOURS_PER_DAY = 24
DIGITS = "0123456789"


def parse_hour(text):
    """Đọc chuỗi "HH:MM" và trả về giờ (0..23); sai định dạng thì trả về None."""
    if not isinstance(text, str):
        return None
    text = text.strip()

    # Kiểm tra cấu trúc trước khi gọi int(): đúng 5 ký tự và dấu ':' ở giữa
    if len(text) != 5 or text[2] != ":":
        return None

    hour_text, minute_text = text[:2], text[3:]
    # Chỉ nhận chữ số ASCII 0-9 (không dùng isdigit vì "²" cũng là digit)
    for ch in hour_text + minute_text:
        if ch not in DIGITS:
            return None

    hour, minute = int(hour_text), int(minute_text)
    if hour > 23 or minute > 59:
        return None
    return hour


def count_by_hour(times):
    """Trả về (list 24 ô đếm, số dòng lỗi). Duyệt một lần: O(n) thời gian, O(1) bộ nhớ phụ."""
    counts = [0] * HOURS_PER_DAY   # 24 ô cố định, không phụ thuộc n -> O(1)
    invalid_count = 0

    for text in times:             # duyệt danh sách đúng một lần -> O(n)
        hour = parse_hour(text)    # O(1): chuỗi tối đa 5 ký tự sau khi strip
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1      # chỉ tăng ô đếm, không lưu lại đơn
    return counts, invalid_count


def peak_hour_message(times):
    """Trả về thông báo giờ cao điểm cho người bán."""
    counts, invalid_count = count_by_hour(times)

    peak_hour = 0
    for hour in range(1, HOURS_PER_DAY):   # 23 lần so sánh, hằng số -> O(1)
        # Dùng '>' (không dùng '>='): khi bằng nhau giữ giờ sớm hơn đã gặp trước
        if counts[hour] > counts[peak_hour]:
            peak_hour = hour

    if counts[peak_hour] == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    return (
        f"Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 "
        f"({counts[peak_hour]} đơn). Bỏ qua {invalid_count} dòng lỗi."
    )


if __name__ == "__main__":
    orders = ["20:15", " 09:05 ", "20:47", "13:30", "24:10",
              "21:02", "07:60", "20:05", "9:05"]
    print(f'parse_hour(" 09:05 "): {parse_hour(" 09:05 ")} | '
          f'parse_hour("24:10"): {parse_hour("24:10")}')
    counts, invalid_count = count_by_hour(orders)
    print(f"Số đơn lúc 20 giờ: {counts[20]} | số dòng lỗi: {invalid_count}")
    print(peak_hour_message(orders))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:10", "23:59", "00:45", "23:00"]))
    print(peak_hour_message(["ab:cd", ""]))
    print(peak_hour_message([]))
```

### Các điểm chính trong code

- **Không sắp xếp, không lưu từng đơn:** `count_by_hour` chỉ giữ `counts` (24 ô) và `invalid_count`. Mỗi chuỗi được đọc xong là bỏ.
- **Bẫy 1:** `text.strip()` ở đầu `parse_hour`.
- **Bẫy 2:** kiểm tra độ dài, dấu `:`, chữ số, khoảng giá trị **trước và quanh** `int()`. Không có chỗ nào có thể ném lỗi, nên chương trình không dừng.
- **Bẫy 3:** duyệt 0 → 23 với `>` nghiêm ngặt.
- **Bẫy 4:** định dạng `{peak_hour:02d}` cho ra `00`, `08`.
- **Bẫy 5:** `counts[peak_hour] == 0` nghĩa là không có đơn hợp lệ.
- **Giờ 0:** dùng `if hour is None`, **không** dùng `if not hour`, vì `not 0` là `True` và sẽ đếm nhầm đơn lúc 00:xx thành dòng lỗi.

### Kết quả chạy `python khung_gio.py`

```
parse_hour(" 09:05 "): 9 | parse_hour("24:10"): None
Số đơn lúc 20 giờ: 3 | số dòng lỗi: 3
Giờ cao điểm: 20:00 - 20:59 (3 đơn). Bỏ qua 3 dòng lỗi.
Giờ cao điểm: 08:00 - 08:59 (2 đơn). Bỏ qua 0 dòng lỗi.
Giờ cao điểm: 00:00 - 00:59 (2 đơn). Bỏ qua 0 dòng lỗi.
Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi.
Chưa có đơn hàng hợp lệ. Bỏ qua 0 dòng lỗi.
```

Kết quả này khớp hoàn toàn với kịch bản chạy thử trong đề.
