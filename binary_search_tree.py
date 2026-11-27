class biniarySearchNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
    
    def insert(self, newnode):
        if newnode.value == self.value:
            return self
        if newnode.value > self.value:
            if self.right is None:
                self.right = newnode
            else:
                self.right.insert(newnode)
        
        if self.left is None:
            self.left = newnode
        else:
            self.left.insert(newnode)
    
    def pre_order(self) -> list:
        if self is None:
            return []
        
        result = []
        result.append(self.value)
        
        if self.left is None:result.append(None)
        else:result += self.left.pre_order()
        
        if self.right is None:result.append(None)
        else:result += self.right.pre_order()
        
        return result
                
                
    

a = [3,2,4,5,6,1,2]
a_nodes = [biniarySearchNode(value=i) for i in a]
root = a_nodes.pop(0)
for i in a_nodes:
    root.insert(i)
print(root.pre_order())