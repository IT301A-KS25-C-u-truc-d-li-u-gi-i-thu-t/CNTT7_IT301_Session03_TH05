"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    # """Chức năng 1: hỏi số lượt k (số nguyên dương), in k lượt gần nhất "<i>. <HH:MM> | <mã thẻ>"."""
    # raise NotImplementedError
    text = input("Số lượt cần xem: ").strip()

    if not text.isdecimal() or int(text) == 0:
        raise ValueError("Số lượt phải là số nguyên dương")

    k = int(text)
    rows = latest(logs, k)

    for i in range(len(rows)):
        log = rows[i]
        print(f"{i + 1}. {to_text(log[1])} | {log[0]}")


def add_menu(logs):
    # """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc "Lỗi: <thông báo>"."""
    # raise NotImplementedError
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt: ")

    log = add_swipe(logs, card, time_text)

    print(f"Đã ghi lượt {log[0]} lúc {to_text(log[1])}. Tổng {len(logs)} lượt.")


def search_menu(logs):
    # """Chức năng 3, menu phụ: 1 số lượt của một thẻ, 2 giờ đông nhất."""
    # raise NotImplementedError
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    choice = input("Chọn tra cứu: ")

    if choice == "1":
        card = input("Mã thẻ: ").strip().upper()

        if len(card) != 6 or not card.startswith("VT") or not card[2:].isdecimal():
            raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

        count = count_card(logs, card)

        print(f"Thẻ {card} quẹt {count} lượt.")

    elif choice == "2":
        hour, count = busiest_hour(logs)

        if hour is None:
            print("Chưa có lượt quẹt nào.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {count} lượt.")

    else:
        print("Lựa chọn không hợp lệ.")



def benchmark_menu():
    # """Chức năng 4: in bảng thời gian của hai thao tác với n = 20.000, 40.000, 80.000 và tỉ lệ so với n trước đó."""
    # raise NotImplementedError
    rows = benchmark(SIZES)

    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")

    for i in range(len(rows)):
        n, count_ms, busiest_ms = rows[i]

        if i == 0:
            print(f"{n} | {count_ms:.2f} | {busiest_ms:.2f}")

        else:
            previous = rows[i - 1]

            count_ratio = count_ms / previous[1]
            busiest_ratio = busiest_ms / previous[2]

            print(f"{n} | {count_ms:.2f} (x{count_ratio:.1f}) | {busiest_ms:.2f} (x{busiest_ratio:.1f})")



def main():
    # """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    # raise NotImplementedError
    logs = make_logs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        try:
            if choice == "1":
                latest_menu(logs)

            elif choice == "2":
                add_menu(logs)

            elif choice == "3":
                search_menu(logs)

            elif choice == "4":
                benchmark_menu()

            elif choice == "5":
                print("Đã lưu nhật ký. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")



if __name__ == "__main__":
    main()
