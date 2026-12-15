height = float(input("请输入身高(米): "))
weight = float(input("请输入体重(kg): "))

bmi = weight / (height ** 2)
print(f"你的BMI是: {bmi:.2f}")
