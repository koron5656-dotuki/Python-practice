import random  

hands = ["グー", "チョキ", "パー"]

while True:
    my = input("じゃんけん…(0=グー 1=チョキ 2=パー): ")

    if my not in ["0", "1", "2"]:
        print("0, 1, 2 のどれかで入力してください")
        continue  

    you = hands[int(my)]         
    cpu = random.choice(hands)    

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
