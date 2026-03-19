import numpy as np
from scipy.stats import median_test

from flask_monitoringdashboard.core.reporting.questions.report_question import (
    ReportAnswer,
    ReportQuestion,
)
from flask_monitoringdashboard.database import session_scope
from flask_monitoringdashboard.database.request import get_latencies_sample


class MedianLatencyReportAnswer(ReportAnswer):
    def __init__(
            self,
            is_significant,
            latencies_sample=None,
            baseline_latencies_sample=None,
            percentual_diff=None,
            median=None,
            baseline_median=None,
    ):
        super().__init__('MEDIAN_LATENCY')

        self._is_significant = is_significant

        self._baseline_latencies_sample = baseline_latencies_sample
        self._latencies_sample = latencies_sample

        self._percentual_diff = percentual_diff

        self._baseline_median = baseline_median
        self._median = median

    def meta(self):
        return dict(
            latencies_samples=dict(
                baseline=self._baseline_latencies_sample,
                comparison=self._latencies_sample
            ),
            median=self._median,
            baseline_median=self._baseline_median,
            percentual_diff=self._percentual_diff,
        )

    def is_significant(self):
        return self._is_significant


class MedianLatency(ReportQuestion):
    def get_answer(self, endpoint, requests_criterion, baseline_requests_criterion):
        pass
