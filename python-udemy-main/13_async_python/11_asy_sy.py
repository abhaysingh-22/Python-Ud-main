# Synchronous Programming
# Definition: Operations execute one after another in sequence
# Execution: Each task must complete before the next one starts
# Blocking: The program waits for each operation to finish
# Example: Traditional Python code where functions run sequentially


from datetime import time


def sync_example():
    print("Task 1")  # Executes first
    time.sleep(2)    # Blocks for 2 seconds
    print("Task 2")  # Executes after Task 1 completes
    
    
    
# Asynchronous Programming
# Definition: Operations can start and run concurrently without waiting for each other
# Execution: Multiple tasks can be in progress simultaneously
# Non-blocking: Program continues executing other tasks while waiting
# Example: Using asyncio in Python

import asyncio
async def async_example():
    print("Task 1 starts")  # Executes immediately
    await asyncio.sleep(2)   # Non-blocking wait
    print("Task 1 completes")
    
    print("Task 2 starts")   # Can run concurrently
    await asyncio.sleep(1)
    print("Task 2 completes")