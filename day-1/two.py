import re
from one_input import code1


code2="""L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""

number_zero=0
number_zero_two=0
starting_point=50
navigator=0
code = re.findall(r"[L|R]\d+", code1)

def goes_through_zero(code):
  global navigator
  global number_zero_two
  global starting_point
  for i in range (len(code)):
    step = 0
    if code[i].startswith("L"):
      step = int(code[i].replace("L",""))
      for i in range(step):
        starting_point -= 1
        starting_point = abs(starting_point%100)
        if starting_point==0:
          number_zero_two+=1

    elif code[i].startswith("R"):
      step = int(code[i].replace("R",""))
      for i in range(step):
        starting_point += 1
        starting_point = abs(starting_point%100)
        if starting_point==0:
          number_zero_two+=1
  print("Number of zeros 2:",number_zero_two)

goes_through_zero(code)
