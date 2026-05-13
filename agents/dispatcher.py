import logging
from typing import Dict, List, Any
from concurrent.futures import ThreadPoolExecutor, as_completed

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("DispatcherAgent")


class DispatcherAgent:
    """负责接收变异列表，分发任务给其他 Agent，并协调整体流程"""

    def __init__(self, annotator, retriever, reasoner, reporter):
        self.annotator = annotator
        self.retriever = retriever
        self.reasoner = reasoner
        self.reporter = reporter

    def process_sample(self, variants: List[Dict[str, Any]]) -> Dict[str, Any]:
        """处理一批变异（例如一个样本的所有候选变异）"""
        logger.info(f"开始处理样本，共 {len(variants)} 个变异")

        # 1. 注释
        annotated = self.annotator.annotate_batch(variants)
        logger.info("注释完成")

        # 2. 并行检索外部数据库（使用线程池）
        with ThreadPoolExecutor(max_workers=5) as executor:
            future_to_var = {
                executor.submit(self.retriever.retrieve, var): var
                for var in annotated
            }
            for future in as_completed(future_to_var):
                var = future_to_var[future]
                try:
                    external_data = future.result()
                    var["external_data"] = external_data
                except Exception as e:
                    logger.error(f"检索变异 {var.get('id')} 失败: {e}")
                    var["external_data"] = {}

        # 3. 推理（每个变异独立执行长链推理）
        for var in annotated:
            var["acmg_result"] = self.reasoner.evaluate(var)

        # 4. 生成报告
        report = self.reporter.generate_report(annotated)
        return {
            "sample_id": "SAMPLE_001",
            "total_variants": len(annotated),
            "report": report,
            "detailed_results": annotated,
        }
