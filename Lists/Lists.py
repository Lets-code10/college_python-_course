# first define a variable then list --
l1 = [1,"Anuj",True] # list ko denoted [] se karte hain.. where l1 is variable
print(type(l1)) #type function se check kar sakte ho .. ye list hain bhi nhi

# for Jupitar - 
print([1, "Chocolate",True])
# Agar tumhe dekhna hain ye bhi list hain ya nhi - then ye karo - 
print(type([4,"Thank you"]))

# abb thora practice - 
A = [1,"Doremon"]
B = [12,3,4,A]
print(B)
# abb change karte hain a ki 0 index wali value ko "Nobita mein" 
A[0] = "Nobita" 
print(B) # output = [12,3,4,["Nobita","Doremon"]]

# abb Doremon ke "m" ko print karte hain... i mean string ko index karke m print karte hain -
print(B[3][1][4]) #output = m