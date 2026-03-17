
class father:

    def coaching_skill(self):

        print("coaching skill")

    # def cooking_skill(self):

    #     print("father cooking_skill")
class mother:

    def cooking_skill(self):

        print("cooking_skill")

class child(father,mother): #child inherit multiple class 
    pass

child_instance=child()

child_instance.cooking_skill()  # cooking skill working on 1 st father class bcz child(father,mother)  1st inherit father

child_instance.coaching_skill()