#!/usr/bin/env python3
"""
九章法律AI操作系统 - Demo演示
"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from kernel.os_kernel import OSKernel, legal_os_process


async def demo_contract_review():
    """Demo: 合同审查"""
    print("\n" + "="*60)
    print("📄 Demo 1: 合同审查场景")
    print("="*60)
    
    kernel = OSKernel()
    
    user_input = "帮我审查这份买卖合同，对方是一家贸易公司，合同金额100万"
    result = await kernel.process(user_input)
    
    print(f"\n✅ 执行结果: {'成功' if result.success else '失败'}")
    print(f"⏱️  执行时间: {result.execution_time:.2f}秒")
    print(f"📊 完成任务: {result.tasks_completed}个")
    
    return result


async def demo_litigation_prediction():
    """Demo: 诉讼预测"""
    print("\n" + "="*60)
    print("⚖️  Demo 2: 诉讼胜率预测场景")
    print("="*60)
    
    kernel = OSKernel()
    
    user_input = "想起诉对方违约不付款，有书面合同和转账记录，预测下胜率"
    result = await kernel.process(user_input)
    
    print(f"\n✅ 执行结果: {'成功' if result.success else '失败'}")
    print(f"⏱️  执行时间: {result.execution_time:.2f}秒")
    print(f"📊 完成任务: {result.tasks_completed}个")
    
    return result


async def demo_case_analysis():
    """Demo: 案例分析"""
    print("\n" + "="*60)
    print("🔍 Demo 3: 案例分析场景")
    print("="*60)
    
    kernel = OSKernel()
    
    user_input = "找一下北京市朝阳区法院判的类似建设工程合同纠纷案例"
    result = await kernel.process(user_input)
    
    print(f"\n✅ 执行结果: {'成功' if result.success else '失败'}")
    print(f"⏱️  执行时间: {result.execution_time:.2f}秒")
    print(f"📊 完成任务: {result.tasks_completed}个")
    
    return result


async def demo_complex_task():
    """Demo: 复杂任务编排"""
    print("\n" + "="*60)
    print("🎯 Demo 4: 复杂任务编排 - 一站式诉讼准备")
    print("="*60)
    
    kernel = OSKernel()
    
    user_input = """
    我要起诉一家房地产公司违约，购房合同签了但他们不交房。
    合同金额200万，我有购房合同、付款凭证、催款记录。
    请帮我：
    1. 预测胜率
    2. 分析应该选择哪个法院
    3. 生成起诉状
    4. 计算诉讼成本
    """
    
    result = await kernel.process(user_input)
    
    print(f"\n✅ 执行结果: {'成功' if result.success else '失败'}")
    print(f"⏱️  执行时间: {result.execution_time:.2f}秒")
    print(f"📊 完成任务: {result.tasks_completed}个")
    
    return result


async def main():
    """主函数"""
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║           九章法律AI操作系统 - Demo演示                     ║")
    print("║                  zhang-legal-ai-os v1.0                     ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    
    # 运行所有Demo
    await demo_contract_review()
    await demo_litigation_prediction()
    await demo_case_analysis()
    await demo_complex_task()
    
    # 统计
    print("\n" + "="*60)
    print("📊 系统统计")
    print("="*60)
    
    kernel = OSKernel()
    stats = kernel.get_stats()
    print(f"总请求: {stats['requests']}")
    print(f"成功: {stats['success']}")
    print(f"失败: {stats['failed']}")
    
    print("\n🎉 Demo演示完成!")
    print("\n九章法律AI操作系统 - 让每位律师都拥有AI超能力!")


if __name__ == '__main__':
    asyncio.run(main())
