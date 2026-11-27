def calculate_final_price(a,d) :
    
    try :
        result = a*(d/100)
        print("Result = %0.2f " %result)
        
    except ValueError :
        print("Error!")

price = float(input("Enter price : "))
discount = float(input("Enter discount : "))

calculate_final_price(price, discount)