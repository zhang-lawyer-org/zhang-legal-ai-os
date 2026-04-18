#!/usr/bin/env python3
"""
九章法律AI操作系统 - OS内核
Legal AI OS Kernel
"""

import asyncio
import json
from typing import Dict, List, Optional, Any, Callable
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
import re


class IntentType(Enum):
    """意图类型"""
    CONTRACT_REVIEW = "contract_review"      # 合同审查
    LITIGATION = "litigation"                # 诉讼相关
    COMPLIANCE = "compliance"                # 合规咨询
    LEGAL_RESEARCH = "legal_research"        # 法律检索
    CASE_ANALYSIS = "case_analysis"          # 案例分析
    STRATEGY = "strategy"                    # 策略建议
    DOCUMENT = "document"                    # 文书生成
    GENERAL = "general"                      # 通用咨询


@dataclass
class UserIntent:
    """用户意图"""
    raw_input: str                          # 原始输入
    intent_type: IntentType                 # 意图类型
    confidence: float                       # 置信度
    entities: Dict[str, Any] = field(default_factory=dict)  # 实体提取
    context: Dict[str, Any] = field(default_factory=dict)   # 上下文


@dataclass
class SkillTask:
    """技能任务"""
    skill_name: str                         # 技能名称
    skill_id: str                           # 技能ID
    params: Dict[str, Any]                  # 调用参数
    priority: int = 0                       # 优先级
    dependencies: List[str] = field(default_factory=list)  # 依赖任务
    output_key: str = ""                    # 输出键名


@dataclass
class ExecutionPlan:
    """执行计划"""
    intent: UserIntent                      # 用户意图
    tasks: List[SkillTask]                  # 任务列表
    workflow: str = "sequential"            # 工作流类型
    estimated_time: int = 0                 # 预估时间(秒)


@dataclass
class ExecutionResult:
    """执行结果"""
    success: bool                           # 是否成功
    output: Dict[str, Any]                  # 输出结果
    execution_time: float                   # 执行时间
    tasks_completed: int                    # 完成任务数
    errors: List[str]                       # 错误信息


class IntentEngine:
    """
    意图识别引擎
    
    解析用户输入，识别法律相关意图
    """
    
    # 意图关键词映射
    INTENT_KEYWORDS = {
        IntentType.CONTRACT_REVIEW: [
            "合同", "审查", "协议", "条款", "违约", "审核"
        ],
        IntentType.LITIGATION: [
            "起诉", "诉讼", "打官司", "胜诉", "判决", "法院", "被告", "原告",
            "胜率", "预测", "策略"
        ],
        IntentType.COMPLIANCE: [
            "合规", "风险", "违法", "违规", " GDPR", "数据", "隐私"
        ],
        IntentType.LEGAL_RESEARCH: [
            "检索", "查询", "法条", "法规", "法律", "规定", "第几条"
        ],
        IntentType.CASE_ANALYSIS: [
            "案例", "判例", "类似", "参考", "分析", "裁判"
        ],
        IntentType.STRATEGY: [
            "策略", "建议", "方案", "怎么做", "如何应对", "最优"
        ],
        IntentType.DOCUMENT: [
            "文书", "起诉状", "答辩状", "合同", "协议", "生成", "起草"
        ]
    }
    
    def __init__(self):
        self.context_history: List[Dict] = []
    
    def parse(self, user_input: str, context: Optional[Dict] = None) -> UserIntent:
        """
        解析用户意图
        
        Args:
            user_input: 用户输入文本
            context: 上下文信息
            
        Returns:
            UserIntent对象
        """
        # 关键词匹配识别意图
        intent_scores = {}
        
        for intent_type, keywords in self.INTENT_KEYWORDS.items():
            score = 0
            for keyword in keywords:
                if keyword in user_input:
                    score += 1
            intent_scores[intent_type] = score
        
        # 选择最高分的意图
        if intent_scores:
            best_intent = max(intent_scores.items(), key=lambda x: x[1])
            intent_type = best_intent[0]
            confidence = min(best_intent[1] / 3, 1.0)  # 归一化
        else:
            intent_type = IntentType.GENERAL
            confidence = 0.5
        
        # 提取实体
        entities = self._extract_entities(user_input)
        
        return UserIntent(
            raw_input=user_input,
            intent_type=intent_type,
            confidence=confidence,
            entities=entities,
            context=context or {}
        )
    
    def _extract_entities(self, text: str) -> Dict[str, Any]:
        """提取实体信息"""
        entities = {}
        
        # 提取金额
        amount_pattern = r'(\d+(?:\.\d+)?)\s*(万|亿)?\s*(元|人民币)?'
        amounts = re.findall(amount_pattern, text)
        if amounts:
            entities['amount'] = amounts[0][0] + (amounts[0][1] or '')
        
        # 提取案件类型
        case_types = ['合同纠纷', '劳动争议', '侵权', '离婚', '继承', '股权']
        for ct in case_types:
            if ct in text:
                entities['case_type'] = ct
                break
        
        # 提取法院
        court_pattern = r'(.+?)(?:高级|中级|基层)?人民法院'
        courts = re.findall(court_pattern, text)
        if courts:
            entities['court'] = courts[0] + '人民法院'
        
        return entities


class SkillScheduler:
    """
    技能调度器
    
    根据意图生成执行计划，调度技能执行
    """
    
    # 技能映射表
    SKILL_MAP = {
        IntentType.CONTRACT_REVIEW: [
            {"name": "合同审查", "id": "zhang-contract-review", "params": {}},
            {"name": "风险评估", "id": "zhang-risk-assessment", "params": {}}
        ],
        IntentType.LITIGATION: [
            {"name": "胜率预测", "id": "zhang-litigation-predictor", "params": {}},
            {"name": "策略建议", "id": "zhang-litigation-strategy", "params": {}},
            {"name": "成本计算", "id": "zhang-litigation-calculator", "params": {}}
        ],
        IntentType.CASE_ANALYSIS: [
            {"name": "案例分析", "id": "zhang-case-analyzer", "params": {}},
            {"name": "类案检索", "id": "zhang-case-search", "params": {}},
            {"name": "法官分析", "id": "zhang-judge-analytics", "params": {}}
        ],
        IntentType.LEGAL_RESEARCH: [
            {"name": "法律检索", "id": "zhang-legal-research", "params": {}},
            {"name": "法规查询", "id": "zhang-law-database", "params": {}}
        ],
        IntentType.STRATEGY: [
            {"name": "策略生成", "id": "zhang-strategy-generator", "params": {}},
            {"name": "方案对比", "id": "zhang-solution-comparison", "params": {}}
        ],
        IntentType.DOCUMENT: [
            {"name": "文书生成", "id": "zhang-doc-generator", "params": {}}
        ],
        IntentType.COMPLIANCE: [
            {"name": "合规检查", "id": "zhang-compliance-check", "params": {}},
            {"name": "风险评估", "id": "zhang-risk-assessment", "params": {}}
        ],
        IntentType.GENERAL: [
            {"name": "通用咨询", "id": "zhang-general-legal", "params": {}}
        ]
    }
    
    def create_plan(self, intent: UserIntent) -> ExecutionPlan:
        """
        创建执行计划
        
        Args:
            intent: 用户意图
            
        Returns:
            ExecutionPlan对象
        """
        # 获取对应技能列表
        skill_configs = self.SKILL_MAP.get(intent.intent_type, [])
        
        tasks = []
        for i, config in enumerate(skill_configs):
            task = SkillTask(
                skill_name=config["name"],
                skill_id=config["id"],
                params={**config["params"], **intent.entities},
                priority=i,
                output_key=f"task_{i}_output"
            )
            tasks.append(task)
        
        # 确定工作流类型
        workflow = "parallel" if len(tasks) <= 3 else "sequential"
        
        return ExecutionPlan(
            intent=intent,
            tasks=tasks,
            workflow=workflow,
            estimated_time=len(tasks) * 10
        )


class OSKernel:
    """
    九章法律AI操作系统内核
    
    核心职责:
    1. 意图识别
    2. 任务调度
    3. 技能执行
    4. 结果合成
    """
    
    def __init__(self):
        self.intent_engine = IntentEngine()
        self.scheduler = SkillScheduler()
        self.skill_registry: Dict[str, Callable] = {}
        self.context_manager = {}
        
        # 统计
        self.stats = {
            'requests': 0,
            'success': 0,
            'failed': 0
        }
    
    def register_skill(self, skill_id: str, handler: Callable):
        """注册技能"""
        self.skill_registry[skill_id] = handler
        print(f"✅ 技能已注册: {skill_id}")
    
    async def process(self, user_input: str, 
                     user_id: str = "default",
                     context: Optional[Dict] = None) -> ExecutionResult:
        """
        处理用户请求
        
        Args:
            user_input: 用户输入
            user_id: 用户ID
            context: 上下文
            
        Returns:
            ExecutionResult对象
        """
        self.stats['requests'] += 1
        start_time = datetime.now()
        
        print(f"\n{'='*60}")
        print(f"🤖 九章AI OS 处理请求")
        print(f"{'='*60}")
        print(f"用户: {user_id}")
        print(f"输入: {user_input}")
        
        try:
            # Step 1: 意图识别
            print("\n🔍 Step 1: 意图识别...")
            intent = self.intent_engine.parse(user_input, context)
            print(f"   意图类型: {intent.intent_type.value}")
            print(f"   置信度: {intent.confidence:.2%}")
            print(f"   提取实体: {intent.entities}")
            
            # Step 2: 创建执行计划
            print("\n📋 Step 2: 创建执行计划...")
            plan = self.scheduler.create_plan(intent)
            print(f"   任务数: {len(plan.tasks)}")
            print(f"   工作流: {plan.workflow}")
            for task in plan.tasks:
                print(f"   - {task.skill_name} ({task.skill_id})")
            
            # Step 3: 执行任务
            print("\n⚙️  Step 3: 执行任务...")
            results = await self._execute_plan(plan)
            
            # Step 4: 结果合成
            print("\n📝 Step 4: 结果合成...")
            final_output = self._synthesize_results(results, intent)
            
            self.stats['success'] += 1
            
            execution_time = (datetime.now() - start_time).total_seconds()
            
            print(f"\n✅ 处理完成! 耗时: {execution_time:.2f}秒")
            print(f"{'='*60}\n")
            
            return ExecutionResult(
                success=True,
                output=final_output,
                execution_time=execution_time,
                tasks_completed=len(plan.tasks),
                errors=[]
            )
            
        except Exception as e:
            self.stats['failed'] += 1
            print(f"\n❌ 处理失败: {e}")
            
            return ExecutionResult(
                success=False,
                output={},
                execution_time=0,
                tasks_completed=0,
                errors=[str(e)]
            )
    
    async def _execute_plan(self, plan: ExecutionPlan) -> Dict[str, Any]:
        """执行计划"""
        results = {}
        
        if plan.workflow == "parallel":
            # 并行执行
            tasks = [
                self._execute_task(task, results)
                for task in plan.tasks
            ]
            await asyncio.gather(*tasks, return_exceptions=True)
        else:
            # 串行执行
            for task in plan.tasks:
                await self._execute_task(task, results)
        
        return results
    
    async def _execute_task(self, task: SkillTask, 
                           results: Dict[str, Any]) -> None:
        """执行单个任务"""
        print(f"   执行: {task.skill_name}")
        
        handler = self.skill_registry.get(task.skill_id)
        
        if handler:
            try:
                result = await handler(task.params)
                results[task.output_key] = result
                print(f"   ✅ {task.skill_name} 完成")
            except Exception as e:
                print(f"   ❌ {task.skill_name} 失败: {e}")
                results[task.output_key] = {"error": str(e)}
        else:
            # 模拟执行
            print(f"   ⏳ {task.skill_name} (模拟)")
            results[task.output_key] = {
                "skill": task.skill_id,
                "status": "simulated",
                "message": f"{task.skill_name} 执行完成(模拟)"
            }
    
    def _synthesize_results(self, results: Dict[str, Any], 
                           intent: UserIntent) -> Dict[str, Any]:
        """合成最终结果"""
        return {
            "intent": {
                "type": intent.intent_type.value,
                "confidence": intent.confidence,
                "entities": intent.entities
            },
            "results": results,
            "summary": self._generate_summary(intent, results),
            "recommendations": self._generate_recommendations(intent, results),
            "timestamp": datetime.now().isoformat()
        }
    
    def _generate_summary(self, intent: UserIntent, 
                         results: Dict[str, Any]) -> str:
        """生成摘要"""
        summaries = {
            IntentType.CONTRACT_REVIEW: "已完成合同审查，识别出X个风险点",
            IntentType.LITIGATION: "已预测胜率为X%，建议采取Y策略",
            IntentType.CASE_ANALYSIS: "已分析X个相似案例，提供参考意见",
            IntentType.GENERAL: "已提供法律咨询服务"
        }
        return summaries.get(intent.intent_type, "处理完成")
    
    def _generate_recommendations(self, intent: UserIntent,
                                  results: Dict[str, Any]) -> List[str]:
        """生成建议"""
        return [
            "建议咨询专业律师获取具体方案",
            "可根据分析结果进一步细化策略",
            "关注相关法规的最新变化"
        ]
    
    def get_stats(self) -> Dict[str, int]:
        """获取统计"""
        return self.stats.copy()


# 便捷函数
async def legal_os_process(user_input: str, **kwargs) -> ExecutionResult:
    """便捷函数: 处理法律请求"""
    kernel = OSKernel()
    return await kernel.process(user_input, **kwargs)


if __name__ == '__main__':
    # 测试
    async def test():
        kernel = OSKernel()
        
        test_inputs = [
            "帮我审查这个合同",
            "起诉对方违约，胜率有多少",
            "找一下类似的劳动争议案例",
            "最新数据安全法有什么变化"
        ]
        
        for input_text in test_inputs:
            result = await kernel.process(input_text)
            print(f"\n结果: {result.success}")
            if result.success:
                print(f"输出: {json.dumps(result.output, ensure_ascii=False, indent=2)[:500]}")
    
    asyncio.run(test())
