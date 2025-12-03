import re
from two_input import txt1
txt = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124"""
code_split =[]
all1 =0
all = 0
code = re.split(r",", txt1)

def is_repeated_substring(s):
    global all1  
    if re.match(r"^(.+)\1+$", s) != None:
        #print(s,":", pattern.match(s))
        all1 += int(s)
    return(all1)

for i in range (len(code)):
    code_split.append(re.split(r"-",code[i]))

for i, j in code_split:
    for k in range(int(i),int(j)+1):
        k = str(k)
        first_part, second_part = k[:len(k)//2], k[len(k)//2:]
        if (first_part == second_part):
            all += int(first_part+second_part)
        chuj = is_repeated_substring(k)

print(chuj)
        