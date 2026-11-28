def read_records():
    records = []
    try:
        with open("scores.txt") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                try:
                    name, score = line.split(",")
                    records.append([name, int(score)])
                except ValueError:
                    continue  
    except FileNotFoundError:
        print("File not found.")
        return None
    return records


def main():
    records = read_records()
    if records is None:
        return

    # 2.a Reading records
    for name, score in records:
        if name == "Karim":
            print(score)
    print(len(records))  

    # 2.b Updating the scoreboard
    updated = []
    for name, score in records:
        if name == "Nour":
            continue 
        if name == "Maya":
            score = 88 
        updated.append([name, score])

    with open("scores.txt", "w") as file:
        for name, score in updated:
            file.write(f"{name},{score}\n")

    with open("pass.txt", "w") as file:
        for name, score in updated:
            if score >= 60:
                file.write(f"{name}\n")


if __name__ == "__main__":
    main()
