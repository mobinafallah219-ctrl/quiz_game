import msvcrt
import time


questions=[
    {
    "question": "behtarin bazikon footbal?",
    "options": ["A) Messi", "B) Ronlado", "c) Neymar", "D) Mbappe"],
    "answer": "A"
    },
    {
    "question": "behtarin mashin donya?",
        "options": ["A) pride", "B) BMW", "c)benz", "D) kahavar"],
        "answer": "B"
    },
    {

    "question": "behtarin keshvar donya?",
            "options": ["A) iran", "B) iran", "c) iran", "D) persia"],
            "answer": "D"
    }
]

def get_timed_answer(seconds):
    deadline = time.monotonic() + seconds
    answer = ""
    print(f"گزینه را تا {seconds} ثانیه وارد کنید: ", end="", flush=True)

    while time.monotonic() < deadline:
        if not msvcrt.kbhit():
            time.sleep(0.01)
            continue

        char = msvcrt.getwch()
        if char in ("\x00", "\xe0"):
            msvcrt.getwch()
        elif char in ("\r", "\n"):
            print()
            answer = answer.strip().upper()
            if answer in ("A", "B", "C", "D"):
                return answer
            print("فقط گزینه‌های A، B، C یا D را وارد کنید.")
            answer = ""
        elif char == "\b":
            if answer:
                answer = answer[:-1]
                print("\b \b", end="", flush=True)
        elif char.isprintable():
            answer += char
            print(char, end="", flush=True)

    print("\nزمان تمام شد!")
    return None


def play_game(player_one, player_two):
    players = (player_one, player_two)
    scores = [0, 0]

    for question in questions:
        print(f"\n{question['question']}")
        for option in question["options"]:
            print(option)

        for player_index, player_name in enumerate(players):
            print(f"\nنوبت {player_name} است.")
            user_answer = get_timed_answer(10)

            if user_answer == question["answer"]:
                print("پاسخ درست!")
                scores[player_index] += 1
            elif user_answer is not None:
                print("پاسخ نادرست!")

            print(
                f"امتیاز فعلی: {player_one} {scores[0]} - "
                f"{player_two} {scores[1]}"
            )

    return scores


def main():
    while True:
        start_game = input("آیا می‌خواهید وارد بازی شوید؟ (بله/خیر): ").strip()
        if start_game in ("بله", "خیر"):
            break
        print("لطفاً «بله» یا «خیر» وارد کنید.")

    if start_game == "بله":
        player_one = input("نام بازیکن اول: ").strip() or "بازیکن اول"
        player_two = input("نام بازیکن دوم: ").strip() or "بازیکن دوم"

        score_one, score_two = play_game(player_one, player_two)

        print(f"\nنتیجه: {player_one} {score_one} - {player_two} {score_two}")
        print(f"مجموع امتیازهای دو بازیکن: {score_one + score_two}")

        if score_one > score_two:
            print(f"{player_one} برنده شد!")
        elif score_two > score_one:
            print(f"{player_two} برنده شد!")
        else:
            print("بازی مساوی شد!")
    else:
        print("بازی شروع نشد.")


if __name__ == "__main__":
    main()
