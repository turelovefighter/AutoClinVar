import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents import (
    DispatcherAgent,
    AnnotatorAgent,
    RetrieverAgent,
    ReasonerAgent,
    ReporterAgent,
)


def main():
    # 初始化各个 Agent
    annotator = AnnotatorAgent()
    retriever = RetrieverAgent()
    reasoner = ReasonerAgent()
    reporter = ReporterAgent()
    dispatcher = DispatcherAgent(annotator, retriever, reasoner, reporter)

    # 模拟从 VCF 解析出的变异列表（简化）
    variants = [
        {"id": "BRCA1:c.5266dupC"},
        {"id": "TP53:c.524G>A"},
        {"id": "CFTR:c.1521_1523delCTT"},
        {"id": "Unknown:c.1T>C"},  # 未知变异，用于测试
    ]

    # 运行完整流程
    result = dispatcher.process_sample(variants)

    # 可选：保存 JSON 报告
    import json
    output_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "report_output.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result["report"], f, indent=2, ensure_ascii=False)
    print(f"完整 JSON 报告已保存至 {output_path}")


if __name__ == "__main__":
    main()
