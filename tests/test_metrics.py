import unittest

from benchmark.metrics import (
    PersonEvaluation,
    compute_platform_scores,
    compute_query_metrics,
)


class CategoryCoverageTest(unittest.TestCase):
    def test_category_coverage_uses_its_own_task_completion_rate(self):
        qualified = PersonEvaluation(relevance_grade=1.0)
        recruiting = [
            compute_query_metrics(
                "r1", "example", "recruiting", [qualified], requested_k=1
            ),
            compute_query_metrics("r2", "example", "recruiting", [], requested_k=1),
        ]
        other = compute_query_metrics(
            "b1", "example", "b2b", [qualified], requested_k=1
        )

        scores = compute_platform_scores("example", [*recruiting, other])
        filtered = compute_platform_scores("example", recruiting)

        self.assertEqual(filtered.effective_coverage, 25.0)
        self.assertEqual(
            scores.by_category["recruiting"]["effective_coverage"],
            filtered.effective_coverage,
        )
        self.assertEqual(scores.by_category["b2b"]["effective_coverage"], 100.0)
