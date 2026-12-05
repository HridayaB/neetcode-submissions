# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head

        currNode = head
        nextNode = currNode.next
        prevNode = None

        while currNode:
            currNode.next = prevNode
            prevNode = currNode
            currNode = nextNode
            if currNode.next != None:
                nextNode = currNode.next
            else:
                currNode.next = prevNode
                break 
        
        head = currNode
        return head

        
        


        