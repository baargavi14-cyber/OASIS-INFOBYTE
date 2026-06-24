def calculate_bmi():
    while True:
        try:
            weight=float(input("enter oyour weight in kg"))
            height=float(input("enter your height in m"))

            if weight<=0 or height<=0:
                print("weight and height must be greater than 0")

                continue
            bmi=weight/(height**2)

            print("/nyour BMI is:",round(bmi,2))

            if bmi<18.5:
                print("category: UNDER WEIGHT")
                print("suggestion:Eat a balanced diet and consult a neutritionist.")
                print()

            elif bmi<25:
                print("category:Normal weight")
                print("suggestion:maintain your healthy lifestyle.")
                print()

            elif bmi<30:
                print("category:overweight")
                print("suggestion:exercise regularly and eat healthy foods")
                print()

            else:
                print("category:Obese")
                print("suggestion:consult a healthcare profesional")
                print()

                break

        except ValueError:
                print("invalid input! please enter numbers only.")

while True:
    print("\n====BMI CALULATOR====")
    calculate_bmi()

    print("reached after calculate_bmi()")

    choice=input("\nDo you want to continue again? (yes/No):").lower()

    if choice!="yes":
        print("THANKYOU FOR USING BMI CALCULATOR!")
        break
