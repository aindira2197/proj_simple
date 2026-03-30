import random

sonlar = [random.randint(1, 100) for _ in range(10)]

print("Ro‘yxat:", sonlar)
print("Eng katta:", max(sonlar))
print("Eng kichik:", min(sonlar))
