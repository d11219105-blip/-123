import random


def play_game():
    """Play a single round of the number guessing game."""
    target = random.randint(1, 100)
    max_attempts = 10
    attempts = 0

    print("\n" + "=" * 40)
    print("  🎮 猜數字遊戲 (Number Guessing Game)")
    print("=" * 40)
    print(f"我已選好一個 1 到 100 之間的數字，你有 {max_attempts} 次機會猜出它！")
    print("I've picked a number between 1 and 100. You have 10 attempts!\n")

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        print(f"剩餘次數 / Attempts remaining: {remaining}")

        try:
            guess = int(input("請輸入你的猜測 / Enter your guess: "))
        except ValueError:
            print("⚠️  請輸入一個有效的數字！/ Please enter a valid number!\n")
            continue

        if guess < 1 or guess > 100:
            print("⚠️  請輸入 1 到 100 之間的數字！/ Please enter a number between 1 and 100!\n")
            continue

        attempts += 1

        if guess < target:
            print("📉 太低了！/ Too low!\n")
        elif guess > target:
            print("📈 太高了！/ Too high!\n")
        else:
            print(f"\n🎉 恭喜！你猜對了！答案就是 {target}！")
            print(f"🎉 Correct! The number was {target}!")
            print(f"你用了 {attempts} 次猜出來 / You guessed it in {attempts} attempt(s)!")
            return True, attempts

    print(f"\n😞 很遺憾，次數用完了！正確答案是 {target}。")
    print(f"😞 Out of attempts! The correct number was {target}.")
    return False, max_attempts


def main():
    """Main entry point with statistics tracking and replay loop."""
    wins = 0
    losses = 0
    total_attempts = 0
    games_played = 0

    print("\n歡迎來到猜數字遊戲！/ Welcome to the Number Guessing Game!")

    while True:
        won, attempts = play_game()
        games_played += 1
        total_attempts += attempts

        if won:
            wins += 1
        else:
            losses += 1

        print("\n--- 統計 / Statistics ---")
        print(f"遊戲場次 / Games played : {games_played}")
        print(f"勝場 / Wins            : {wins}")
        print(f"敗場 / Losses          : {losses}")
        avg = total_attempts / games_played
        print(f"平均嘗試次數 / Avg attempts: {avg:.1f}")
        print("-" * 25)

        again = input("\n再玩一局？/ Play again? (y/n): ").strip().lower()
        if again != "y":
            print("\n謝謝遊玩！/ Thanks for playing! 再見 / Goodbye! 👋\n")
            break


if __name__ == "__main__":
    main()
