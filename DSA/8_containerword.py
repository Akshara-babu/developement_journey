source="traviduxtechnology"

target="vridautx"

present=True

for ch in target:

    if ch not in source:

        present=False

        break

print(present)

#___________________________________________________________

class containerword:

    def solution(self,source:str,target:str):

        present=True

        for ch in target:

            if ch not in source:

                present=False
                break

        return present
    
cnw_instance=containerword()

print(cnw_instance.solution("traviduxtechnology","vridautx"))

#_____________________________________________



