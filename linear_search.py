import random
import time


def linear_search(numbers, target):
    """
    Линейный поиск.
    Возвращает индекс найденного элемента или -1, если элемент не найден.
    """
    for index, value in enumerate(numbers):
        if value == target:
            return index
    return -1


def create_svg_graph(sizes, times, filename="search_time_graph.svg"):
    width = 700
    height = 450
    left = 70
    right = 40
    top = 50
    bottom = 70

    graph_width = width - left - right
    graph_height = height - top - bottom

    max_size = max(sizes)
    max_time = max(times)

    points = []

    for size, elapsed_time in zip(sizes, times):
        x = left + (size / max_size) * graph_width
        y = height - bottom - (elapsed_time / max_time) * graph_height
        points.append((x, y))

    polyline_points = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)

    svg = f'''<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
    <rect width="100%" height="100%" fill="white"/>

    <text x="{width / 2}" y="25" text-anchor="middle" font-size="20">
        Зависимость времени линейного поиска от размера списка
    </text>

    <line x1="{left}" y1="{height - bottom}" x2="{width - right}" y2="{height - bottom}" stroke="black"/>
    <line x1="{left}" y1="{top}" x2="{left}" y2="{height - bottom}" stroke="black"/>

    <text x="{width / 2}" y="{height - 20}" text-anchor="middle" font-size="16">
        Размер списка
    </text>

    <text x="20" y="{height / 2}" text-anchor="middle" font-size="16" transform="rotate(-90 20,{height / 2})">
        Время выполнения, сек
    </text>

    <polyline points="{polyline_points}" fill="none" stroke="blue" stroke-width="3"/>
    '''

    for size, elapsed_time, point in zip(sizes, times, points):
        x, y = point
        svg += f'''
    <circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="red"/>
    <text x="{x:.2f}" y="{y - 12:.2f}" text-anchor="middle" font-size="13">
        {elapsed_time:.6f}
    </text>
    <text x="{x:.2f}" y="{height - bottom + 22}" text-anchor="middle" font-size="13">
        {size}
    </text>
        '''

    svg += "\n</svg>"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(svg)


def main():
    result_lines = []

    result_lines.append("Линейный поиск и сложности алгоритмов")
    result_lines.append("=" * 45)
    result_lines.append("")

    result_lines.append("1. Проверка функции linear_search")
    result_lines.append("-" * 45)

    test_numbers = [5, 12, 7, 25, 3, 18]
    test_target = 25
    test_result = linear_search(test_numbers, test_target)

    result_lines.append(f"Список: {test_numbers}")
    result_lines.append(f"Искомый элемент: {test_target}")
    result_lines.append(f"Результат: индекс {test_result}")
    result_lines.append("")

    result_lines.append("2. Поиск в списке из 100 случайных чисел")
    result_lines.append("-" * 45)

    random.seed(42)
    numbers = [random.randint(1, 1000) for _ in range(100)]

    targets = [
        numbers[0],
        numbers[50],
        numbers[-1],
        1001
    ]

    result_lines.append(f"Список из 100 случайных чисел:")
    result_lines.append(str(numbers))
    result_lines.append("")

    for target in targets:
        result = linear_search(numbers, target)

        if result != -1:
            result_lines.append(f"Элемент {target} найден. Индекс: {result}")
        else:
            result_lines.append(f"Элемент {target} не найден. Результат: {result}")

    result_lines.append("")
    result_lines.append("3. Сравнение времени выполнения")
    result_lines.append("-" * 45)

    sizes = [10, 100, 1000]
    times = []

    for size in sizes:
        current_list = list(range(size))
        target = -1

        start_time = time.perf_counter()

        for _ in range(10000):
            linear_search(current_list, target)

        end_time = time.perf_counter()

        elapsed_time = end_time - start_time
        times.append(elapsed_time)

        result_lines.append(f"Размер списка: {size}, время: {elapsed_time:.6f} секунд")

    create_svg_graph(sizes, times)

    result_lines.append("")
    result_lines.append("График сохранён в файл: search_time_graph.svg")

    with open("results.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(result_lines))

    print("\n".join(result_lines))


if __name__ == "__main__":
    main()
