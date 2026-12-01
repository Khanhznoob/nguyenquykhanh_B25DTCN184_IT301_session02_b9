def parse_hour(text):
    if not isinstance(text, str):
        return None
    text = text.strip()
    if len(text) != 5 or text[2] != ":":
        return None
    if not (text[:2].isdigit() and text[3:].isdigit()):
        return None
    hour = int(text[:2])
    minute = int(text[3:])
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour
    return None

def count_by_hour(times):
    counts = [0] * 24
    invalid = 0
    for text in times:
        hour = parse_hour(text)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid

def peak_hour_message(times):
    counts, invalid = count_by_hour(times)
    if sum(counts) == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    peak = 0
    for hour in range(1, 24):
        if counts[hour] > counts[peak]:
            peak = hour
    return (
        f"Giờ cao điểm: {peak:02d}:00 - {peak:02d}:59 "
        f"({counts[peak]} đơn). Bỏ qua {invalid} dòng lỗi."
    )