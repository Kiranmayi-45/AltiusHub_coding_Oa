# Question 2: Sliding Window Median
# Given an array of integers and a window size k, output the median value of each sliding
# window of size k as it moves from the beginning of the array to the end.
# Example:
# Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
# Output: [1,-1,-1,3,5,6]
# //Approach:Sliding Window algorithm 
l=list(map(int,input().split()))
k=int(input())
l=0
r=0
while(r<len(l)):
    for i in range(k):
        if(l[i]<r[i]):
            l[i],r[i]=r[i],l[i]
            r+=1
        else:
            l+1
            r+1
                            