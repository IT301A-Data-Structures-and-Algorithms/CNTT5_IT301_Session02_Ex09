import contextlib
import inspect
import io
import tracemalloc

with contextlib.redirect_stdout(io.StringIO()):
    import khung_gio

parse_hour = khung_gio.parse_hour
count_by_hour = khung_gio.count_by_hour
peak_hour_message = khung_gio.peak_hour_message


def check_parse_valid():
    cases = [("20:15", 20), (" 09:05 ", 9), ("00:00", 0), ("23:59", 23), ("\t12:30\n", 12)]
    for text, expected in cases:
        actual = parse_hour(text)
        if actual != expected or type(actual) is not int:
            return False, f"parse_hour({text!r}) trả về {actual!r}, cần {expected}"
    return True, "Đọc đúng giờ, kể cả khi thừa khoảng trắng"


def check_parse_invalid():
    cases = ["24:10", "07:60", "9:05", "ab:cd", "", "   ", "20-15", "20:5", "120:15", "2a:15", "-1:15", "+1:15", "²0:15", "20:15:00"]
    for text in cases:
        actual = parse_hour(text)
        if actual is not None:
            return False, f"parse_hour({text!r}) trả về {actual!r}, cần None"
    return True, "Chuỗi sai định dạng hoặc ngoài khoảng trả về None, không dừng chương trình"


def check_count_by_hour():
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05"]
    result = count_by_hour(times)
    if not isinstance(result, tuple) or len(result) != 2:
        return False, "count_by_hour phải trả về bộ (counts, số dòng lỗi)"
    counts, invalid = result
    if not isinstance(counts, list) or len(counts) != 24:
        return False, "counts phải là list đúng 24 ô"
    expected = [0] * 24
    expected[9], expected[13], expected[20], expected[21] = 1, 1, 3, 1
    if counts != expected:
        return False, f"counts = {counts}, cần {expected}"
    if invalid != 3:
        return False, f"Số dòng lỗi là {invalid}, cần 3"
    if count_by_hour([]) != ([0] * 24, 0):
        return False, "Danh sách rỗng phải trả về ([0] * 24, 0)"
    return True, "Đếm đúng 24 ô và số dòng lỗi"


def check_peak_message():
    cases = [
        (["20:15", "20:47", "13:30", "20:59", "24:10"], "Giờ cao điểm: 20:00 - 20:59 (3 đơn). Bỏ qua 1 dòng lỗi."),
        (["13:10", "08:00", "13:55", "08:30"], "Giờ cao điểm: 08:00 - 08:59 (2 đơn). Bỏ qua 0 dòng lỗi."),
        (["23:10", "00:00", "23:55", "00:30"], "Giờ cao điểm: 00:00 - 00:59 (2 đơn). Bỏ qua 0 dòng lỗi."),
        (["05:01"], "Giờ cao điểm: 05:00 - 05:59 (1 đơn). Bỏ qua 0 dòng lỗi."),
        (["23:01", "23:59", "7:00"], "Giờ cao điểm: 23:00 - 23:59 (2 đơn). Bỏ qua 1 dòng lỗi."),
    ]
    for times, expected in cases:
        actual = peak_hour_message(times)
        if actual != expected:
            return False, f"Với {times} nhận {actual!r}, cần {expected!r}"
    return True, "Chọn giờ sớm hơn khi bằng nhau, hiển thị giờ đủ 2 chữ số"


def check_no_valid():
    cases = [
        (["24:10", "ab:cd"], "Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi."),
        ([], "Chưa có đơn hàng hợp lệ. Bỏ qua 0 dòng lỗi."),
        (["", " ", "99:99"], "Chưa có đơn hàng hợp lệ. Bỏ qua 3 dòng lỗi."),
    ]
    for times, expected in cases:
        actual = peak_hour_message(times)
        if actual != expected:
            return False, f"Với {times} nhận {actual!r}, cần {expected!r}"
    return True, "Không có đơn hợp lệ thì báo đúng thông báo"


def check_complexity():
    source = inspect.getsource(count_by_hour) + inspect.getsource(peak_hour_message)
    for banned in ["sorted(", ".sort(", ".append(", "dict(", "{}", "Counter", ".count("]:
        if banned in source:
            return False, f"Dùng {banned}: không được sắp xếp hay lưu lại từng đơn"
    times = [f"{i % 24:02d}:{i % 60:02d}" for i in range(200000)]
    tracemalloc.start()
    peak_hour_message(times)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    if peak > 5000:
        return False, f"Bộ nhớ phụ {peak} byte với 200.000 dòng, không phải O(1)"
    return True, f"Không sắp xếp, không lưu từng đơn; bộ nhớ phụ {peak} byte với 200.000 dòng"


checks = [
    ("Mục 1 - parse_hour đọc đúng giờ", check_parse_valid),
    ("Mục 2 - parse_hour bỏ dòng lỗi", check_parse_invalid),
    ("Mục 3 - count_by_hour", check_count_by_hour),
    ("Mục 4 - Giờ cao điểm", check_peak_message),
    ("Mục 5 - Không có đơn hợp lệ", check_no_valid),
    ("Mục 6 - 24 ô đếm, bộ nhớ O(1)", check_complexity),
]

passed = 0
for name, check in checks:
    try:
        ok, message = check()
    except Exception as error:
        ok, message = False, f"Lỗi khi chạy: {type(error).__name__}: {error}"
    status = "ĐẠT" if ok else "CHƯA ĐẠT"
    print(f"{name}: {status} - {message}")
    if ok:
        passed += 1

print(f"Kết quả: {passed}/{len(checks)} mục đạt")