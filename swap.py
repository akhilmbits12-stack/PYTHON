str1=input("enter first string:")
str2=input("enter second string:")
a=list(str1)
b=list(str2)
c=a[0]
a[0]=b[0]
b[0]=c
str1="".join(a)
str2="".join(b)
print(str1+" "+str2)
