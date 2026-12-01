"""Báo cáo khách hàng thân thiết của gian hàng Shopee."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    clean = [b.strip().upper() for b in buyers]
    result = []
    for b in clean:
        if clean.count(b) >= min_orders and b not in result:
            result.append(b)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp nhanh hơn cho dữ liệu lớn: chuẩn hóa, sắp xếp rồi đếm theo nhóm."""
    if not buyers:
        return []

    sorted_buyers = sorted(b.strip().upper() for b in buyers)
    result = []
    current = sorted_buyers[0]
    count = 1

    for i in range(1, len(sorted_buyers)):
        b = sorted_buyers[i]
        if b == current:
            count += 1
        else:
            if count >= min_orders:
                result.append(current)
            current = b
            count = 1

    if count >= min_orders:
        result.append(current)

    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH02", "KH01"], 2),
        (["KH01", "kh01 "], 2),
        (["kh01 ", "kh01 ", "kh01 "], 2),
        (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["KH02", "KH02", "KH02", "kh02", "kh02", "kh02"], 2),
    ]

    for i, (buyers, min_orders) in enumerate(test_cases, 1):
        print(f"Bộ {i}:")
        print("  loyal_customers     :", loyal_customers(buyers, min_orders))
        print("  loyal_customers_fast:", loyal_customers_fast(buyers, min_orders))
