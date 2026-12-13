try:
    x1 = int(input("Birinchi katak ustunini kiriting (1-8): "))
    y1 = int(input("Birinchi katak qatorini kiriting (1-8): "))
    x2 = int(input("Ikkinchi katak ustunini kiriting (1-8): "))
    y2 = int(input("Ikkinchi katak qatorini kiriting (1-8): "))
except ValueError:
    print("Xato: koordinatalar butun son bo‘lishi kerak.")
    raise SystemExit(1)

if any(koordinata < 1 or koordinata > 8 for koordinata in (x1, y1, x2, y2)):
    print("Xato: shaxmat koordinatalari 1 dan 8 gacha bo‘lishi kerak.")
    raise SystemExit(1)

if (x1 + y1) % 2 == (x2 + y2) % 2:
    print("Kataklar bir xil rangda.")
else:
    print("Kataklar turli rangda.")
