def load_expenses(filename="expenses.txt"):
    expenses = []
    try:
        with open(filename, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    date, category, amount = line.strip().split(",")
                    expenses.append((date, category, float(amount)))
    except FileNotFoundError:
        print("Файл не знайдено. Створюємо пустий список.")
    return expenses


def show_summary(expenses):
    if not expenses:
        print("Поки що немає витрат.")
        return
    
    total = sum(amount for _, _, amount in expenses)
    by_category = {}
    for _, cat, amt in expenses:
        by_category[cat] = by_category.get(cat, 0) + amt
    
    print(f"\nВсього витрачено: {total:.2f} грн")
    print("\nПо категоріях:")
    for cat, summa in sorted(by_category.items(), key=lambda x: x[1], reverse=True):
        print(f"{cat:.<20} {summa:>7.2f} грн")


if __name__ == "__main__":
    ex = load_expenses()
    show_summary(ex)
    # Приклад файлу expenses.txt:
    # 2025-01-03,Кафе,185
    # 2025-01-04,Транспорт,48
    # 2025-01-05,Продукти,1240
