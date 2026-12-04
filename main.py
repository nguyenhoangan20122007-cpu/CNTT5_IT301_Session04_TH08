from combo import make_menu, money, parse_budget, count_combos_v1, count_combos_v2, best_combo, benchmark

SIZES = (16, 18, 20)


def show_menu():
    print()
    print("===== GRABFOOD - CƠM TẤM PHÚC LỘC THỌ =====")
    print("1. Xem thực đơn")
    print("2. Gợi ý combo sát ngân sách")
    print("3. Đếm số combo trong ngân sách")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def read_budget():
    text = input("Ngân sách (đồng): ")
    try:
        return parse_budget(text)
    except ValueError:
        raise ValueError("Ngân sách phải là số nguyên từ 10.000 đến 2.000.000") from None


def suggest_menu(menu):
    selected = best_combo(menu, read_budget())
    if not selected:
        print("Không có món nào vừa ngân sách.")
        return
    total = sum(price for _, _, price in selected)
    names = ", ".join(name for _, name, _ in selected)
    print(f"Combo {money(total)} ({len(selected)} món): {names}")


def count_menu(prices):
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        count_combos = count_combos_v1
    elif choice == "2":
        count_combos = count_combos_v2
    else:
        print("Lựa chọn không hợp lệ.")
        return
    budget = read_budget()
    count = count_combos(prices, budget)
    print(f"Có {count} combo trong {money(budget)}.")


def benchmark_menu():
    print("số món | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for size, first_ms, second_ms in benchmark(SIZES):
        print(f"{size} | {first_ms:.3f} | {second_ms:.3f}")


def main():
    menu = make_menu()
    prices = [price for _, _, price in menu]
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                for code, name, price in menu:
                    print(f"{code} | {name} | {money(price)}")
            elif choice == "2":
                suggest_menu(menu)
            elif choice == "3":
                count_menu(prices)
            elif choice == "4":
                benchmark_menu()
            elif choice == "5":
                print("Chúc ngon miệng!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
