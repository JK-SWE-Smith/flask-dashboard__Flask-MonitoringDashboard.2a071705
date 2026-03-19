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
        with session_scope() as db_session:
            # Get latencies samples
            latencies_sample = get_latencies_sample(db_session, endpoint, requests_criterion)
            baseline_latencies_sample = get_latencies_sample(db_session, endpoint, baseline_requests_criterion)

            # Convert to numpy arrays for calculations
            latencies = np.array(latencies_sample)
            baseline_latencies = np.array(baseline_latencies_sample)

            # Calculate medians
            median = np.median(latencies) if len(latencies) > 0 else None
            baseline_median = np.median(baseline_latencies) if len(baseline_latencies) > 0 else None

            # Calculate percentual difference
            if median is not None and baseline_median is not None and baseline_median != 0:
                percentual_diff = ((median - baseline_median) / baseline_median) * 100
            else:
                percentual_diff = None

            # Perform median test to check statistical significance
            is_significant = False
            if len(latencies) > 0 and len(baseline_latencies) > 0:
                statistic, p_value, table, is_significant = median_test(latencies, baseline_latencies)

            return MedianLatencyReportAnswer(
                is_significant=is_significant,
                latencies_sample=latencies_sample,
                baseline_latencies_sample=baseline_latencies_sample,
                percentual_diff=percentual_diff,
                median=median,
                baseline_median=baseline_median,
            )
