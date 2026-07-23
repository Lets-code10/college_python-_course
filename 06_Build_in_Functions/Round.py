a = 4.3
b = 4.7

# agar tumhe iss umber ka round karna hain .. 
print(round(a))
print(round(b))

# pay attention plaese round fuction ka rule -
# agar tumhara number ".5" se chota hain then output point se aage ka number ayega .. like 'a' aur agar ".5"se bada hain then output next number ayega .. just like 'b'
# but agar tumhara number = '.5' hain then "bamker's rounding " ke hisab se hoga
#  when the number ends in '.5' (exactly halfway between two integers) - 1.if the nearest integer is even , python rounds to the even number 2. if the nearest integer is odd , python rounds to the the next even number

c = 4.5
print(round(c))

d = 5.5
print(round(d))