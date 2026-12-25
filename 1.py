def squares_gen(n):
    """Генерирует квадраты чисел от 1 до n включительно."""
    for i in range(1, n + 1):
        yield i ** 2


gen = squares_gen(4)
for val in gen:
    print(val)