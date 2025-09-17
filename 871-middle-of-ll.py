class Solution:
    def middleNode(self, head: ListNode) -> ListNode:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next        # move slow by 1
            fast = fast.next.next   # move fast by 2
        return slow
