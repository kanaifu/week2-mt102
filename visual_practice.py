def calculate_total(items):
    """Calculate the sum of all items."""
    x = 0
    for item in items:
        x = x + item
    return x

def calculate_average(items):
    total = calculate_total(items)
    count = len(items)
    return total / count

def calculate_median(items):
    count = len(items)
    new_items = sorted(items)
    if count % 2 == 0:
        return calculate_average(new_items[count // 2 - 1 : count // 2 + 1])
    else:
        return new_items[count // 2]

def main():
    numbers = [1, 2, 3, 4, 5]
    print(calculate_total(numbers))
    print(calculate_average(numbers))
    print(calculate_median(numbers))

if __name__=="__main__":
    main()
