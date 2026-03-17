
class LinearSearch:

    def solution(self,arr,element):

        is_present=False

        for num in arr:

            if num==element:

                is_present=True

                break

        return is_present
        
linearsearch_instance=LinearSearch()

arr=[10,12,13,14,15]
element=10 

print(linearsearch_instance.solution(arr,element))