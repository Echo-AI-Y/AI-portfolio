height = float(input("请输入身高(米): "))
weight = float(input("请输入体重(kg): "))

bmi = weight / (height ** 2)
print(f"你的BMI是: {bmi:.2f}")

if bmi < 18.5:
    print("偏瘦，注意补充营养")
elif bmi < 24:
    print("正常，保持得不错")
elif bmi < 28:
    print("偏胖，适当运动一下")
else:
    print("肥胖，需要健康管理")