import re
from three_input import txt
txt1 ="""987654321111111
811111111111119
234234234234278
818181911112111"""
maximum_1 = 0
maximum_2 = 0

txt = re.split(r"^(.+)$", txt)
txt = re.split(r"\n",txt[0])
txt.pop(0)
txt.pop(-1)
for i in range(len(txt)):
    if (max(txt[i]) == txt[i][-1]):
        max_at_end = max(txt[i])
        location = txt[i].find(str(max_at_end))
        new_text = txt[i][:location] + txt[i][location+1:]
        new_maxi = max(new_text)
        maximum_1+=int(new_maxi+max_at_end)
    
    elif (max(txt[i]) != txt[i][-1]):
        maxi = int(max(txt[i]))
        location = txt[i].find(str(maxi))
        best__of_secound = 0
        for j in range (location+1, len(txt[i])):
            if int(txt[i][j]) > int(best__of_secound):
                best__of_secound = txt[i][j]
        maximum_2+= int(str(maxi)+str(best__of_secound))
        
print("max was at end",maximum_1)
print("max wasnt at end",maximum_2)
                  
print(maximum_1+maximum_2)

