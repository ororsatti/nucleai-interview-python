def task(str, N, alignment):
    words = str.split(" ")

    lines = []
    acc, line = 0, []

    for word in words:
        spaces = len(line)

        if acc + len(word) + spaces > N:
            lines.append(line)
            acc = 0
            line = []

        acc += len(word)
        line.append(word)

    lines.append(line)

    final = ""
    if alignment == "left":
        for line in lines:
            l = " ".join(line) + "\n"
            final += l

    if alignment == "right":
        for line in lines:
            l = " ".join(line)
            final += l.rjust(N) + "\n"

    if alignment == "center":
        for line in lines:
            l = " ".join(line)
            padding = (N - len(l)) // 2
            final += " " * padding + l + "\n"

    return final


def main():
    print(task("My name is Roman", 7, "right"))


if __name__ == "__main__":
    main()
