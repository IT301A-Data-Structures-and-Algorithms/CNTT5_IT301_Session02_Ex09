1. Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
=>
    * parse_hour(text):
        + Đầu vào: text là chuỗi str dạng "HH:MM"
        + Đầu ra: giờ là số nguyên int từ 0 đến 23, hoặc None nếu không hợp lệ
        + Trường hợp thường: "20:15" -> 20
        + Bẫy 1 (thừa khoảng trắng): " 09:05 " -> strip() thành "09:05" -> 9
        + Bẫy 2 (sai định dạng, ngoài khoảng): "24:10", "07:60", "9:05", "ab:cd", "" -> None
    * count_by_hour(times):
        + Đầu vào: times là list các chuỗi
        + Đầu ra: bộ (counts, invalid) với counts là list đúng 24 số nguyên, invalid là số dòng lỗi
        + Trường hợp thường: kịch bản chạy thử -> counts[20] = 3, invalid = 3
        + Bẫy 1: dòng thừa khoảng trắng vẫn cộng vào đúng ô giờ
        + Bẫy 2: dòng lỗi không cộng vào ô nào, chỉ tăng invalid lên 1, chương trình không dừng
        + Bẫy 5: list rỗng -> ([0] * 24, 0); toàn dòng lỗi -> 24 ô bằng 0, invalid = số dòng
    * peak_hour_message(times):
        + Đầu vào: times là list các chuỗi
        + Đầu ra: chuỗi str thông báo cho người bán
        + Trường hợp thường: "Giờ cao điểm: 20:00 - 20:59 (3 đơn). Bỏ qua 3 dòng lỗi."
        + Bẫy 3 (hai giờ bằng nhau): ["13:10", "08:00", "13:55", "08:30"] -> giờ 8 và 13 cùng 2 đơn, chọn giờ 8 sớm hơn
        + Bẫy 4 (giờ một chữ số): giờ 0 -> "00:00 - 00:59", giờ 8 -> "08:00 - 08:59"
        + Bẫy 5 (không có đơn hợp lệ): "Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi."
--------------------------------------------------------------
2. Thiết kế giải pháp: vì sao 24 ô đếm đủ để tìm giờ cao điểm mà không cần lưu từng đơn? Vẽ 24 ô đếm sau khi xử lý danh sách trong kịch bản chạy thử (chỉ cần ghi các ô khác 0).
=>
    * Người bán chỉ cần biết giờ nào nhiều đơn nhất và bao nhiêu đơn, không cần biết từng đơn đặt lúc mấy phút hay thứ tự các đơn.
    * Một ngày chỉ có 24 khung giờ, nên mỗi đơn hợp lệ chỉ cần cộng 1 vào ô của giờ đó rồi bỏ đi.
    * Duyệt hết danh sách thì 24 ô chứa đủ thông tin để tìm giờ cao điểm.
    -> Số ô luôn là 24 dù có 10 hay 500.000 đơn, nên bộ nhớ phụ là O(1).
    * Kịch bản chạy thử: ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05"]
        + Dòng hợp lệ: 20:15, 09:05, 20:47, 13:30, 21:02, 20:59
        + Dòng lỗi: 24:10, 07:60, 9:05 -> invalid = 3
    * Các ô khác 0:
        ô  9: 1
        ô 13: 1
        ô 20: 3   <- lớn nhất
        ô 21: 1
        (20 ô còn lại bằng 0)
--------------------------------------------------------------
3. Liệt kê các bước kiểm tra một chuỗi trong parse_hour theo thứ tự; vì sao phải kiểm tra độ dài và dấu : trước khi gọi int()?
=>
    * Các bước kiểm tra:
        + B1: Xóa khoảng trắng hai đầu bằng strip()
        + B2: Kiểm tra độ dài đúng 5 ký tự, sai thì trả về None
        + B3: Kiểm tra ký tự ở vị trí 2 là dấu ":", sai thì trả về None
        + B4: Kiểm tra 2 ký tự giờ (vị trí 0, 1) và 2 ký tự phút (vị trí 3, 4) đều là chữ số, sai thì trả về None
        + B5: Đổi sang số bằng int()
        + B6: Kiểm tra giờ không quá 23 và phút không quá 59, sai thì trả về None
        + B7: Trả về giờ
    * Phải kiểm tra trước khi gọi int() vì:
        + int("ab") hay int("") ném ValueError, chương trình dừng giữa chừng, trái yêu cầu bỏ qua dòng lỗi
        + Chuỗi ngắn như "9" không có vị trí 2, gọi text[2] sẽ ném IndexError
        + int() chấp nhận cả "+1", "-1", " 9" nên "+1:15" hay "-1:15" có thể lọt qua nếu chỉ dựa vào int()
    -> Kiểm tra theo thứ tự này thì mọi chuỗi sai đều bị loại trước int(), không cần try/except.
--------------------------------------------------------------
4. Viết mã giả cho peak_hour_message; chỉ rõ chỗ bảo đảm chọn khung giờ sớm hơn khi bằng nhau.
=>
    peak_hour_message(times):
        counts, invalid = count_by_hour(times)
        peak = 0
        với hour từ 1 đến 23:
            nếu counts[hour] > counts[peak]:      <- dùng dấu > (không phải >=)
                peak = hour
        nếu counts[peak] == 0:
            trả về "Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
        trả về "Giờ cao điểm: {peak:02}:00 - {peak:02}:59 ({counts[peak]} đơn). Bỏ qua {invalid} dòng lỗi."
    * Chỗ bảo đảm chọn giờ sớm hơn: duyệt giờ từ nhỏ đến lớn và chỉ đổi peak khi counts[hour] lớn hơn hẳn counts[peak].
    * Gặp giờ muộn hơn có số đơn bằng thì không đổi, nên peak giữ giờ sớm nhất. Nếu dùng >= thì sẽ chọn giờ muộn nhất.
    * counts[peak] == 0 nghĩa là không có đơn hợp lệ (bẫy 5).
    * {peak:02} thêm số 0 ở đầu cho giờ một chữ số (bẫy 4).
--------------------------------------------------------------
5. Tuần sau người bán muốn xem thêm khung giờ vắng nhất (trong các giờ có ít nhất một đơn). Cần thêm gì vào thiết kế? Độ phức tạp có thay đổi không?
=>
    * Không cần đọc lại dữ liệu hay lưu thêm đơn, vì 24 ô đếm đã đủ thông tin.
    * Chỉ cần thêm một vòng duyệt 24 ô (hoặc làm chung trong vòng tìm giờ cao điểm):
        quiet = None
        với hour từ 0 đến 23:
            nếu counts[hour] > 0 và (quiet là None hoặc counts[hour] < counts[quiet]):
                quiet = hour
    * Bỏ qua ô bằng 0 để chỉ xét giờ có đơn.
    * Dùng dấu < để khi bằng nhau vẫn chọn giờ sớm hơn, giống quy ước giờ cao điểm.
    * quiet là None khi không có đơn hợp lệ.
    -> Độ phức tạp không đổi: thêm 24 bước là hằng số, thời gian vẫn O(n), bộ nhớ phụ vẫn O(1) (thêm 1 biến quiet).
--------------------------------------------------------------
6. Độ phức tạp: ghi Big-O thời gian và bộ nhớ phụ của ba hàm theo n (số dòng). So với cách lưu tất cả các giờ vào một list rồi sắp xếp, cách 24 ô đếm khác nhau thế nào về thời gian và bộ nhớ?
=>
    | Hàm | Thời gian | Bộ nhớ phụ |
    |---|---|---|
    | `parse_hour` | O(1): chuỗi hợp lệ chỉ 5 ký tự, số bước kiểm tra cố định | O(1) |
    | `count_by_hour` | O(n): duyệt n dòng đúng một lần, mỗi dòng gọi parse_hour O(1) | O(1): chỉ 24 ô và 1 biến đếm lỗi |
    | `peak_hour_message` | O(n): gọi count_by_hour O(n), duyệt 24 ô là O(1) | O(1) |
    * strip() tạo chuỗi mới cho từng dòng nhưng chỉ vài ký tự và bị bỏ ngay sau mỗi vòng, không tích lũy theo n.
    * List times là đầu vào có sẵn nên không tính vào bộ nhớ phụ.
    * So với cách lưu tất cả giờ vào list rồi sắp xếp:
    | Cách làm | Thời gian | Bộ nhớ phụ |
    |---|---|---|
    | Lưu list giờ rồi sắp xếp | O(n log n) do sắp xếp | O(n): list chứa giờ của mọi đơn |
    | 24 ô đếm | O(n): duyệt một lần | O(1): luôn 24 ô |
    -> Với gian hàng 500.000 đơn/ngày: cách sắp xếp tốn khoảng 500.000 × 19 ≈ 9.500.000 bước và list 500.000 phần tử; cách 24 ô đếm chỉ khoảng 500.000 bước và 24 ô nhớ.