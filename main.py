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

def play_game(player_name):
    score = 0
    print(f"\nنوبت {player_name} است.")
    for question in questions:
        print(question["question"])
        for option in question["options"]:
            print(option)
        while True:
            user_answer = input(
                "lotfan gozine mored nazar ro vared kon (A/B/C/D): "
            ).strip().upper()
            if user_answer in ("A", "B", "C", "D"):
                break
            print("فقط گزینه‌های A، B، C یا D را وارد کنید.")

        if user_answer == question["answer"]:
            print("dorost!")
            score += 1
        else:
            print("ghalat!")

    print(f"امتیاز {player_name}: {score} از {len(questions)}")
    return score


def main():
    while True:
        start_game = input("آیا می‌خواهید وارد بازی شوید؟ (بله/خیر): ").strip()
        if start_game in ("بله", "خیر"):
            break
        print("لطفاً «بله» یا «خیر» وارد کنید.")

    if start_game == "بله":
        player_one = input("نام بازیکن اول: ").strip() or "بازیکن اول"
        player_two = input("نام بازیکن دوم: ").strip() or "بازیکن دوم"

        score_one = play_game(player_one)
        score_two = play_game(player_two)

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
