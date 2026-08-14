# def function ke baare mein itna samajh lo ki function se koi bhi equatons ko run kar sakte hain.. aasani se
# syntax -
# def function_name(parameters):
#      variable = parameters
#      return variable
# parameter = value
# varibale= fumction_name(parameter)
# print(parameter, varibale)
import math

def sqrtroot(x):
    y = math.sqrt(x)
    return y
x = 625
y = sqrtroot(x)
print(x, y)
print(sqrtroot(25)) #another way to call function 

#example number 2

def roots(a,b,c):
    d = sqrtroot(b**2-4*a*c)
    r1 = (-b+d)/2/a
    r2 = (-b-d)/2/a
    return r1, r2
print(roots(1,5,6))
