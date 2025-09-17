class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        prev = None
        curr = head
        while curr:
            nxt = curr.next    # save next node
            curr.next = prev   # reverse the link
            prev = curr        # move prev forward
            curr = nxt         # move curr forward
        return prev
