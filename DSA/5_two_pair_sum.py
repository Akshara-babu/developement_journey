
"two pair sum"

arr=[2,3,4,5]

sum=8

arr.sort()

left=0

right=len(arr)-1

while(left<right):

    current_sum=arr[right]+arr[left]

    if current_sum==sum:

        print(arr[left],arr[right])

        break

    elif current_sum<sum:

        left+=1

    else: 

        right-=1

        
"""
sort arr
set left->0->end of array
loop till left<right:
calculate current sum ie curr_sum=arr[left]+arr[right]
case1: cur_sum==target-display arr[left],arr[right]
case2:curr_sum<target:left+1
case 2 :curr_sum>target:right->right-1
"""
