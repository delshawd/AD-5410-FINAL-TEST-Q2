def main():
    size = int(input("Enter grid size (1-8): "))

    if size < 1 or size > 8:
        print("Invalid grid size.")
        return

    corner = input("Enter corner (TL, TR, BL, BR): ")
    stop = int(input("Enter stopping number: "))

    grid = []

    for row in range(size):
        grid.append([0] * size)

    for row in range(size):
        for col in range(size):

            if corner == "TL":
                value = row + col + 1

            elif corner == "TR":
                value = row + size - col

            elif corner == "BL":
                value = size - row + col

            elif corner == "BR":
                value = 2 * size - row - col - 1

            else:
                print("Invalid corner.")
                return

            if value <= stop:
                grid[row][col] = value

    for row in grid:
        print(row)

if __name__ == "__main__":
    main()
