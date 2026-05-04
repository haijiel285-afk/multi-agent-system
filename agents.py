import asyncio, random
class Agent:
 def __init__(self,name): self.name=name
 async def perform_task(self,task): import random, asyncio; d=random.uniform(0.5,2.0); await asyncio.sleep(d); r=f"Agent {self.name} 完成 {task} 用时 {d:.2f}s"; print(r); return r