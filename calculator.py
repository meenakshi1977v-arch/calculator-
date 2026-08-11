def addition (num1,num2):
    print("addition")
    ans=num1+num2 
    return ans
def subtraction(num1,num2):
  print('subtraction')
  return num1-num2 
def multiplication(num1,num2):
  print('multiplication')
  return num1*num2
def divition(num1,num2):
  print('divtion')
  return num1/num2
def power(num1,num2):
  print('power')
  return num1**num2
history=[]
answer=0
while True:
    button=(int(input('enter buttom:')))
  
    if button==7:
      break
    elif button==6:
      print(history,'history')
      continue
    elif button == 8:

        print("Prev_Ans:", answer)

        num1 = answer
        num2 = int(input("Enter 2nd number: "))
        button2 = int(input("Choose operation "))

        if button2 == 1:
            answer = addition(num1, num2)
        elif button2 == 2:
            answer = subtraction(num1, num2)
        elif button2 == 3:
            answer = multiplication(num1, num2)
        elif button2 == 4:
            answer = divition(num1, num2)
        elif button2 == 5:
            answer = power(num1, num2)
        else:
            print("Invalid operation")
            continue   
        print('answer',answer)
    else: 
     num1= int(input('enter 1st num'))
     num2= int(input('enter 2st num'))
   
     if button==1:
      answer=addition(num1,num2)
      print(answer)
     elif button==2:
      answer=subtraction(num1,num2) 
      print(answer)
     elif button==3:
      answer=multiplication(num1,num2)
      print(answer)
     elif button==4:
      answer=divition(num1,num2)
      print(answer)
     elif button==5:
      answer=power(num1,num2)
      print(answer)
    
     else:
      print('invalid button') 
      continue
    history.append(answer)