a=input("first list of colors:").split(",")
b=input("second list of colors:").split(",")
print("the colors are:")
for color in a:
  if color not in b:
      print(color)
