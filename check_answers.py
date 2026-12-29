import subprocess
import sys

# (вход, правильный ответ, посчитанный вручную)
TESTS = [
    ("123", 6),    # 1 + 2 + 3
    ("905", 14),   # 9 + 0 + 5
]

for data, expected in TESTS:
    result = subprocess.run(
        ["./solution"], input=data + "\n",
        capture_output=True, text=True, timeout=5,
    )

    if result.returncode != 0:
        print(f"Вход: {data}. Программа завершилась с кодом {result.returncode}")
        print(result.stderr)
        sys.exit(1)

    actual = result.stdout.strip()
    if actual != str(expected):
        print(f"Вход: {data}")
        print(f"Ожидалось: {expected}")
        print(f"Получено: {actual}")
        sys.exit(1)

    print(f"OK: вход {data}, ответ {actual}")

print("Все проверки пройдены")
