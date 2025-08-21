# Question 1: Merge k Sorted Lists
# You are given an array of k linkedlist heads, each list being sorted in ascending order. Write
# a function to merge all the lists into one sorted linked list and return its head.
# Example:
# Input: lists = [[1-&gt;4-&gt;5],[1-&gt;3-&gt;4],[2-&gt;6]]
# Output: 1-&gt;1-&gt;2-&gt;3-&gt;4-&gt;4-&gt;5-&gt;6
# # Explanation: The merged linked list in ascending order.


# //Approch:
# BrutForce : Create a helper function to merge two linked lists and then use it to merge all the lists one by one.It takes O(n*k) time where n is the average length of the linked lists and k is the number of linked lists.
# Optimised :
# We can solve this problem using a helper funtion to merge two linked list and then use a heap to store the heads of linked list.
# We can then pop the smallest element from the heap and add it to the merged linked list. We repeat this process until all elements are merged.

import heapq
class ListNode:
    def __init__(self, val=0,next=None):
        self.val=val
        self.next=next
class Solution:
    def mergeKLists(self,lists):
        heap=[]
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap,(node.val, i, node))
        dummy=ListNode(0)
        curr=dummy
        while heap:
            val, i, node = heapq.heappop(heap)
            curr.next=node
            curr=curr.next
            if node.next:
                heapq.heappush(heap, (node.next.val,i,node.next))
        return dummy.next
def build(arr):
    dummy=ListNode(0)
    curr=dummy
    for num in arr:
        curr.next=ListNode(num)
        curr=curr.next
    return dummy.next

def print_ll(head):
    res=[]
    while head:
        res.append((head.val))
        head = head.next
    print((res))
if __name__ == "__main__":
    lists=[
        build([1, 4, 5]),
        build([1, 3, 4]),
        build([2, 6])
    ]
    sol = Solution()
    merged = sol.mergeKLists(lists)
    print_ll(merged)
