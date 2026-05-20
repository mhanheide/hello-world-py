def greet(name):
    print(f"Hello, {name}!")

def countdown(n):
    for i in range(n, 0, -1):
        print(i)
    print("Go!")

if __name__ == "__main__":
    greet("World")
    countdown(3)
