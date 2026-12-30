

# 01 Simple calculator programs

def calculator(a:int, b:int):
    print(f"Additon of two given number {a+b}")
    
    print(f"Substraction of two given number {a-b}")
    
    print(f"Multiplication of two given number {a*b}")
    
    print(f"Division of two given number {a/b}")
    
    print(f"Modulus of two given number {a%b}")
    
    print(f"Floor division of two given number {a//b}")
    
    print(f"Exponentiation of two given number {a**b}")
 
 
 
# 02 Find the perimeter and area of the rectangle and get the input from user

def getTheRectAreaPerimeter(l, w):
    # area of rectangle is l * w
    print(f"Area of the rectangle is {l * w}")
    
    
    # perimeter of rect 2 * (l+w)
    print(f"perimeter of the rectangle is {2* (l + w)}")

if __name__=="__main__":
    l = int(input("Enter the length of rect "))
    w = int(input("Enter the width rect "))
    getTheRectAreaPerimeter(l, w)
    
    


