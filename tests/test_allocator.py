# tests/test_allocator.py
import pytest
from memory_sim.memory import Memory
from memory_sim.allocator import Allocator

def test_first_fit_allocate_and_deallocate():
    mem = Memory(100)
    alloc = Allocator(mem, strategy="first")
    assert alloc.allocate(30, pid=1) is True
    assert alloc.allocate(20, pid=2) is True
    # free pid1
    assert alloc.deallocate(1) is True
    # after deallocate coalesce keeps contiguous free blocks
    alloc.deallocate(2)
    # all memory should be free and one block
    assert len(mem.blocks) == 1
    assert mem.blocks[0].free is True
    assert mem.blocks[0].size == 100

def test_paging_rounding():
    mem = Memory(100, page_size=16)
    alloc = Allocator(mem, strategy="first")
    # request 10 -> will be rounded to 16
    assert alloc.allocate(10, pid=1) is True
    # allocated block size should be 16
    allocated = [b for b in mem.blocks if not b.free][0]
    assert allocated.size == 16
