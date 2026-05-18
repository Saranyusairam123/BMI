while True:
    def Bmi_cal():
        Weight=int(input("Enter Your Weight:"))
        height=float(input("enter yout Height:"))
        bmi=Weight/(height*height)
        print("Your BMI Points:",bmi)
        if bmi<=18.5:
            print("Under weight")
        elif bmi>=18.5 and bmi<=24.9:
            print("Healthy Weight")
        elif bmi>=25.0 and bmi<=29.9:
            print("Over Weight")
        else:
            print("Un healthy")
    print("choose options:1.Add Data\n 2. Exit")
    options=int(input("Choose your Option:"))
    if options==1:
        Bmi_cal()
    else:
        break
        
    
