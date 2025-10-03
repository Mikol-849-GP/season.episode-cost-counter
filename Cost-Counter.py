def calculate_total():
    mode = input("Buy by [E]pisode or [S]eason? ").strip().lower()

    if mode == 'e':
        price = float(input("Price per episode: "))
        count = int(input("Number of episodes: "))
    elif mode == 's':
        price = float(input("Price per season: "))
        count = int(input("Number of seasons: "))
    else:
        print("Invalid choice.")
        return

    total = price * count
    print(f"Total cost: {total:.2f}")

if __name__ == "__main__":
    calculate_total()
