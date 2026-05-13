import logging
from typing import Dict, Any, List
from datetime import datetime

logger = logging.getLogger("ReporterAgent")


class ReporterAgent:
    """生成结构化报告（JSON, HTML 或 PDF 摘要）"""

    def generate_report(self, annotated_variants: List[Dict[str, Any]]) -> Dict[str, Any]:
        """汇总所有变异的结果，生成报告"""
        report = {
            "generated_at": datetime.now().isoformat(),
            "total_variants": len(annotated_variants),
            "summary": {
                "Pathogenic": 0,
                "Likely Pathogenic": 0,
                "Uncertain Significance": 0,
                "Likely Benign": 0,
                "Benign": 0,
            },
            "variants": [],
        }

        for var in annotated_variants:
            acmg = var.get("acmg_result", {})
            cls = acmg.get("classification", "Unknown")
            report["summary"][cls] = report["summary"].get(cls, 0) + 1

            variant_entry = {
                "id": var.get("id"),
                "gene": var.get("gene"),
                "hgvs_c": var.get("hgvs_c"),
                "consequence": var.get("consequence"),
                "acmg_classification": cls,
                "confidence": acmg.get("confidence"),
                "total_score": acmg.get("total_score"),
                "evidence_codes": [e["code"] for e in acmg.get("evidence", [])],
                "reasoning_summary": acmg.get("reasoning_steps", [])[-3:],
            }
            report["variants"].append(variant_entry)

        # 打印友好摘要到控制台
        self._print_summary(report)
        return report

    def _print_summary(self, report):
        print("\n" + "=" * 50)
        print(f"AutoClinVar 报告 - {report['generated_at']}")
        print(f"共分析 {report['total_variants']} 个变异")
        print("分类统计:")
        for cls, count in report["summary"].items():
            print(f"  {cls}: {count}")
        print("详细列表:")
        for v in report["variants"]:
            print(f"  {v['id']} - {v['acmg_classification']} (置信度 {v['confidence']})")
        print("=" * 50 + "\n")
