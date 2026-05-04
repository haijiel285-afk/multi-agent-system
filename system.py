import asyncio
from agents import Agent
class MultiAgentSystem:
 def __init__(self,agents): self.agents=agents
 async def distribute_tasks(self,tasks): import asyncio; results={a.name:[] for a in self.agents}; cs=[self._assign_task(self.agents[i%len(self.agents)],t,results) for i,t in enumerate(tasks)]; await asyncio.gather(*cs); return results
 async def _assign_task(self,a,t,res): r=await a.perform_task(t); res[a.name].append(r)