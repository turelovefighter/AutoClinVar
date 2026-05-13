import logging
from typing import Dict, List, Any

logger = logging.getLogger("AnnotatorAgent")


class AnnotatorAgent:
    """模拟 ANNOVAR / SnpEff 注释，实际可替换为真实命令行调用"""

    # 模拟的注释数据库（基因、转录本、功能影响）
    MOCK_ANNOTATIONS = {
        "BRCA1:c.5266dupC": {
            "gene": "BRCA1",
            "transcript": "NM_007294.4",
            "hgvs_c": "c.5266dupC",
            "hgvs_p": "p.Gln1756ProfsTer74",
            "consequence": "frameshift_variant",
            "exon": 20,
        },
        "TP53:c.524G>A": {
            "gene": "TP53",
            "transcript": "NM_000546.6",
            "hgvs_c": "c.524G>A",
            "hgvs_p": "p.Arg175His",
            "consequence": "missense_variant",
            "exon": 5,
        },
        "CFTR:c.1521_1523delCTT": {
            "gene": "CFTR",
            "transcript": "NM_000492.4",
            "hgvs_c": "c.1521_1523delCTT",
            "hgvs_p": "p.Phe508del",
            "consequence": "inframe_deletion",
            "exon": 11,
        },
    }

    def annotate_batch(self, variants: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """对每个变异添加注释信息"""
        annotated = []
        for var in variants:
            var_id = var.get("id", "")
            if var_id in self.MOCK_ANNOTATIONS:
                ann = self.MOCK_ANNOTATIONS[var_id].copy()
                var.update(ann)
            else:
                var["gene"] = "Unknown"
                var["consequence"] = "unknown"
            annotated.append(var)
        return annotated
