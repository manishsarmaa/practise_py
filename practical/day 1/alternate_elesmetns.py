# question link 'https://www.geeksforgeeks.org/problems/print-alternate-elements-of-an-array/1?page=1&category=Arrays&difficulty=Basic&sortBy=submissions'



# First question m kya h hume alternate index ki value chaiye like index 0,2,4,6..etc
# To iske liye 
# Logic = if index %2==0 then append in new list 
# Elese continue

# For number in arr:                                                  For i in range(len(arr)):
# Ye number or u can say values leta h                       ye index leta h value ka bcz of range



class Solution:
    def getAlternates(self, arr):
        # Code Here
        output = []
        
        for i in range(len(arr)):
            if i % 2 == 0:
                output.append(arr[i])
            else:
                continue
            
        return output
