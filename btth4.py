MAX_CHANCE = 5
SECRET_NUMBER = 27
winner = False
for i in range(1,MAX_CHANCE +1):
    your_choice = int(input(f"Lượt đoán {i} "))
    if your_choice == SECRET_NUMBER:
        print("=> Chúc mừng ! Bạn đã đoán chính xác mã số may mắn")
        winner = True
        break
    elif your_choice < SECRET_NUMBER :
        print("Gợi ý: Số của bạn nhỏ hơn số may mắn!")
    else:
        print("Gợi ý: Số của bạn lớn hơn số may mắn!")
if not winner:
    print("Rất tiếc! bạn đã hết 5 lượt đoán")