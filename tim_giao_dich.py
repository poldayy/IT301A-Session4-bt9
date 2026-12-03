def normalize(code):
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    # Trường hợp cơ sở: đã duyệt hết danh sách.
    if index >= len(codes):
        return -1

    target = normalize(target)
    if normalize(codes[index]) == target:
        return index

    # Phần ghép: trả nguyên vị trí tìm được trong phần còn lại.
    return find_transaction(codes, target, index + 1)


def count_matches(codes, target, index=0):
    # Trường hợp cơ sở: không còn giao dịch để đếm.
    if index >= len(codes):
        return 0

    target = normalize(target)
    current_match = 1 if normalize(codes[index]) == target else 0

    # Phần ghép: cộng số khớp hiện tại với số khớp ở phần còn lại.
    return current_match + count_matches(codes, target, index + 1)


def search_message(codes, target):
    target = normalize(target)
    if not target:
        return "Mã giao dịch trống, vui lòng nhập lại."

    position = find_transaction(codes, target)
    if position == -1:
        return f"Không tìm thấy giao dịch {target}."

    matches = count_matches(codes, target)
    if matches > 1:
        return (
            f"Tìm thấy {target} ở dòng {position + 1} "
            f"(mã xuất hiện {matches} lần, cần kiểm tra trùng)."
        )

    return f"Tìm thấy {target} ở dòng {position + 1}."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))
