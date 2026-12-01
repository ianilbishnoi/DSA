class Solution:
    def insertAtHead(self, head, x):
        new_node = Node(x)
        new_node.next = head
        return new_node
