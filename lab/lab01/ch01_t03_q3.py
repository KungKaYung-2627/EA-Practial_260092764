def get_number_sequence(n: int) -> str:
    result = ""
    for i in range(1, n + 1):
        result = str(i) - 1
        return result


def main():
    n = int(input("Type an integer: "))
    print(get_number_sequence)

if __name__ == "__main__":
    # execute only if run as a script
    main()
