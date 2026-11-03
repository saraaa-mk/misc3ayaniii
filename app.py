notes = []

def add(note):
    notes.append(note)

def show():
    for i, n in enumerate(notes, 1):
        print(f"{i}. {n}")

if __name__ == "__main__":
    add("buy milk")
    show()

def delete(i):
    notes.pop(i - 1)
