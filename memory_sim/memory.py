from .block import Block

class Memory:
    def __init__(self, total_size):
        self.total_size = total_size
        self.blocks = [Block(total_size)]
    
    def utilization(self):
        used = sum(b.size for b in self.blocks if not b.free)
        return used / self.total_size * 100

    def external_frag(self):
        return sum(b.size for b in self.blocks if b.free)
    
    def internal_frag(self):
        return 0  # optionally calculate if needed
