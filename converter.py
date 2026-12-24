#10進数を2進数に変換
num = input("Enter a number: ")
num = int(num)
num_2 = ""
while True:
    num_2 = num_2 + str(num % 2) 
    num = num // 2
    if num == 0:
        break
num_2 = num_2[::-1]
print(f"your number is: {num_2}")
