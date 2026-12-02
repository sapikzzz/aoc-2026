from collections import Counter

def load_values(path: str) -> Counter:
    with open(path, "r") as file:
        ids_array = []
        for id in file:
            ids_array.append(id.strip())
        ids_counter = Counter(ids_array)
        return ids_counter

def main():
    c = load_values("ids_list.txt")
    result = 1
    for id in c.most_common(3):
        result = result * int(id[0])
    print(result)

if __name__ == "__main__":
    main()
