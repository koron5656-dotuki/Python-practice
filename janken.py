import random  # ← サイコロを振る機能を持ってくる(正確には「読み込む」)

hands = ["グー", "チョキ", "パー"]

while True:
    my = input("じゃんけん…(0=グー 1=チョキ 2=パー): ")

    if my not in ["0", "1", "2"]:
        print("0, 1, 2 のどれかで入力してください")
        continue  # ← 下に進まず、while の最初に戻る

    you = hands[int(my)]          # あなたの手
    cpu = random.choice(hands)    # CPUの手(ランダム)

    print(f"あなた: {you} / CPU: {cpu}")

    if you == cpu:
        print("あいこ!")
    elif (you == "グー" and cpu == "チョキ") or \
         (you == "チョキ" and cpu == "パー") or \
         (you == "パー" and cpu == "グー"):
        print("あなたの勝ち!")
    else:
        print("あなたの負け...")

    answer = input("もう1回?(y/n): ").lower().strip()
    if answer != "y":
        print("おつかれさまでした!")
        break
