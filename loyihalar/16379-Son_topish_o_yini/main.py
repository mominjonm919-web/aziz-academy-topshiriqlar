# Son topish o'yini
# 1-qator: kompyuter o'ylagan son (haqiqiy o'yinda random.randint(1, 100))
# Keyingi qatorlar: o'yinchining taxminlari, 'exit' to'xtatadi
sir = int(input())
urinish = 0
while True:
    s = input().strip()
    if s == 'exit':
        break
    try:
        g = int(s)
    except ValueError:
        print('Faqat son kiriting')
        continue
    if g < 1 or g > 100:
        print('1 dan 100 gacha son ayting')
        continue
    urinish += 1
    if urinish == 7 and g != sir:
        print(f"Yutqazdingiz! Son: {sir}")
        break
    if g < sir:
        print('Kattaroq son ayting')
    elif g > sir:
        print("Kichikroq son ayting")
    else:
        print(f"Topdingiz! Urinishlar: {urinish}")
        break