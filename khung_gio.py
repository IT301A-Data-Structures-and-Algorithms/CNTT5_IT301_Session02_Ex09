DIGITS = "0123456789"


def is_two_digits(text):
    return len(text) == 2 and text[0] in DIGITS and text[1] in DIGITS


def parse_hour(text):
    text = text.strip()
    if len(text) != 5 or text[2] != ":":
        return None
    hour_text = text[:2]
    minute_text = text[3:]
    if not is_two_digits(hour_text) or not is_two_digits(minute_text):
        return None
    hour = int(hour_text)
    minute = int(minute_text)
    if hour > 23 or minute > 59:
        return None
    return hour


def count_by_hour(times):
    # 24 ô đếm cố định, không phụ thuộc số dòng: bộ nhớ phụ O(1)
    counts = [0] * 24
    invalid = 0
    # Duyệt danh sách đúng một lần, mỗi dòng xử lý O(1): thời gian O(n)
    for text in times:
        hour = parse_hour(text)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid


def peak_hour_message(times):
    counts, invalid = count_by_hour(times)
    peak = 0
    # Chỉ duyệt 24 ô, không sắp xếp: O(1). Dùng > nên khi bằng nhau giữ giờ sớm hơn
    for hour in range(1, 24):
        if counts[hour] > counts[peak]:
            peak = hour
    if counts[peak] == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    return f"Giờ cao điểm: {peak:02d}:00 - {peak:02d}:59 ({counts[peak]} đơn). Bỏ qua {invalid} dòng lỗi."


times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05"]
print(f'parse_hour(" 09:05 "): {parse_hour(" 09:05 ")} | parse_hour("24:10"): {parse_hour("24:10")}')
counts, invalid = count_by_hour(times)
print(f"Số đơn lúc 20 giờ: {counts[20]} | số dòng lỗi: {invalid}")
print(peak_hour_message(times))
print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
print(peak_hour_message(["00:05", "23:40", "00:59"]))
print(peak_hour_message(["24:00", "ab:cd"]))
print(peak_hour_message([]))