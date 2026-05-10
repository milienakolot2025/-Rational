from rational import Rational

def evaluate_expression(expr):
    tokens = expr.split()

    new_tokens = []
    for t in tokens:
        if '/' in t:
            new_tokens.append(f'Rational("{t}")')
        elif t.isdigit():
            new_tokens.append(f'Rational({t})')
        else:
            new_tokens.append(t)

    expr = " ".join(new_tokens)
    return eval(expr)


def main():
    with open("input01.txt", "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            try:
                result = evaluate_expression(line)

                print("Вираз:", line)
                print("Результат:", result)
                print("Десяткове:", result())
            except Exception as e:
                print("Помилка:", line)
                print("Причина:", e)

            print("-" * 50)


if __name__ == "__main__":
    main()