import re
from one_input import code1

number_zero=0
starting_point=50
code = re.findall(r"[L|R]\d+", code1)
print(code)
for i in range (len(code)):
  if code[i].startswith("L"):
    code[i]=int(code[i].replace("L",""))
    starting_point = abs((starting_point-int(code[i]))%100)
  elif code[i].startswith("R"):
    code[i]=int(code[i].replace("R",""))
    starting_point = abs((starting_point+int(code[i]))%100)
  if starting_point==0:
    number_zero+=1
print("Number of zeros:",number_zero)