import timeit
from functools import lru_cache

SAMPLE_MENU = [
    ["CT01", "Cơm tấm sườn", 55000], ["CT02", "Cơm tấm sườn bì chả", 69000], ["CT03", "Canh khổ qua", 25000],
    ["CT04", "Trà đá", 5000], ["CT05", "Chả trứng thêm", 15000], ["CT06", "Nước sâm", 18000], ["CT07", "Sườn thêm", 30000],
]


def make_menu():
    return [m[:] for m in SAMPLE_MENU]


def make_big_prices(n):
    return [5000 + (k * 7919) % 60 * 1000 for k in range(n)]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_budget(text):
    text = text.strip()
    if not text.isdigit() or not 10000 <= int(text) <= 2000000:
        raise ValueError("Ngân sách phải là số nguyên từ 10.000 đến 2.000.000")
    return int(text)


def count_combos_v1(prices, budget):
    if budget < 0:
        return 0
    size = len(prices)

    def count(index, total):
        if index == size:
            return int(total <= budget)
        next_index = index + 1
        return count(next_index, total) + count(next_index, total + prices[index])

    return count(0, 0) - 1


def count_combos_v2(prices, budget):
    if budget < 0:
        return 0
    ordered_prices = sorted(prices)
    size = len(ordered_prices)
    if sum(ordered_prices) <= budget:
        return (1 << size) - 1

    @lru_cache(maxsize=None)
    def count(index, remaining):
        if index == size or ordered_prices[index] > remaining:
            return 1
        next_index = index + 1
        return count(next_index, remaining) + count(next_index, remaining - ordered_prices[index])

    result = count(0, budget)
    count.cache_clear()
    return result - 1


def best_combo(menu, budget):
    if budget < 0:
        return []
    size = len(menu)

    @lru_cache(maxsize=None)
    def choose(index, remaining):
        if index == size:
            return 0, ()

        next_index = index + 1
        skip_total, skip_indices = choose(next_index, remaining)
        price = menu[index][2]
        if price <= remaining:
            take_total, later_indices = choose(next_index, remaining - price)
            take_total += price
            if take_total > skip_total or (
                take_total == skip_total and len(later_indices) + 1 <= len(skip_indices)
            ):
                return take_total, (index,) + later_indices
        return skip_total, skip_indices

    _, indices = choose(0, budget)
    choose.cache_clear()
    if indices:
        return [menu[index] for index in indices]
    free_item = next((item for item in menu if item[2] == 0), None)
    return [free_item] if free_item is not None else []


def benchmark(sizes, budget=150000, number=1):
    rows = []
    for size in sizes:
        prices = make_big_prices(size)
        first_seconds = timeit.timeit(lambda: count_combos_v1(prices, budget), number=number)
        second_seconds = timeit.timeit(lambda: count_combos_v2(prices, budget), number=number)
        rows.append((size, first_seconds * 1000 / number, second_seconds * 1000 / number))
    return rows
