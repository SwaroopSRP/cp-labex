class Solution:
    def hasCycle(self, head: ListNode) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next          # move by 1
            fast = fast.next.next     # move by 2
            if slow == fast:          # pointers meet → cycle
                return True
        return False                   # reached end → no cycle
