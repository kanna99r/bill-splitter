import argparse
import decimal


def main():
    parser = argparse.ArgumentParser(description='Bill splitter')
    parser.add_argument("total", type=decimal.Decimal)
    parser.add_argument("people", type=int)
    args = parser.parse_args()
    total = args.total
    people = args.people
    try:
        result = f"{total / people:.2f}"
    except (ArithmeticError, ValueError) as error:
        parser.error(str(error))
    print(result)


if __name__ == "__main__":
    main()
