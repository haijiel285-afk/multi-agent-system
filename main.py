import asyncio
from agents import Agent
from system import MultiAgentSystem
async def main():
 agents=[Agent("A1"),Agent("A2"),Agent("A3")]
 tasks=["收集用户反馈","生成日报","分析销售数据"]
 sys=MultiAgentSystem(agents)
 r=await sys.distribute_tasks(tasks)
 print("\n===== 汇总 =====")
 [print(f"{k}: {v}") for k,v in r.items()]

asyncio.run(main())