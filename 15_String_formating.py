# structure - ("{}".fromat(value))

print("{} {} {}".format(1,2,3)) # isko aise samjho, ki pehla "{}"(it is called Placeholder) =0 index, dusra "{}" = 1 index and tisra"{}" = 2 index,, aur format ke baad jo value hain unko according to index unn bracket ke space mein show karta hain (1=0.2=1, 3=2) 

# ek aur example -
print("{} plus {} equals to {}".format(2,2,"Four"))

# let say tumhe 1st "{}" mein 2 index mein jo value hain usse show karana hain.. to isko aise code karna hain

#Numbered Placeholder -

print("{1} {0} {2}".format(1,2,3))
#abb dekho '1' first {} mein show ho raha hain.. but isko 2nd {} show karna chahiye tha..