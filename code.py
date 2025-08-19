import sympy
from sympy import pi ,E ,sqrt,log,factorial,Abs,sin,cos,tan,cot,sec,csc,sinh,cosh,tanh,coth,sech,csch 
from sympy import asin,acos,atan,acot,asec,acsc,asinh,acosh,atanh,acoth,asech,acsch
print("you can use arithmetic operators like + or - or * or / or // or % or ** ")
print("and you can use\n1-abs\n2-pi or e \n3-log\n4-sqr\n5-factorial")
print("you can use trigonomitric function  ")
print("you can use hyperpolic_functions ")
while True:
       the_operation = input("Enter a math expression or 'exit': ").strip().lower()

       valid_operation={
           "pi":pi,
           "e":E,
           "sqrt":sqrt,
           "log":log,
           "factorial":factorial,
           "abs":Abs,
           }
       trigonomitric_function={
                "sin": sin,
                "cos": cos,
                "tan": tan,
                "cot": cot,
                "sec": sec,
                "csc": csc,
             }
       hyperpolic_functions={
                "sinh": sinh,
                "cosh": cosh,
                "tanh": tanh,
                "coth": coth,
                "sech": sech,
                "csch": csch,
             }
       a_trigonomitric_function={
                "asin": asin,
                "acos": acos,
                "atan": atan,
                "acot": acot,
                "asec": asec,
                "acsc": acsc,
            }
       a_hyperpolic_function={
                "asinh": asinh,
                "acosh": acosh,
                "atanh": atanh,
                "acoth": acoth,
                "asech": asech,
                "acsch": acsch,
            }

       all_finctions= valid_operation | trigonomitric_function | hyperpolic_functions | a_trigonomitric_function |a_hyperpolic_function
            
       if the_operation == "exit":
           break
       
       try:
          result=sympy.sympify(the_operation,locals=all_finctions)

          value=result.evalf()
          try:
              
           if float(value)==int( value):   
            print(int(value))
           else:
                print(value)
          except:
              ValueError("you should enter numbers only ")     
       except Exception as error:
             print(f"you have a {error}")