import numpy as np
from scipy.stats import median_test

from flask_monitoringdashboard.core.reporting.questions.report_question import (
    ReportAnswer,
    ReportQuestion,
)
from flask_monitoringdashboard.database import session_scope
from flask_monitoringdashboard.database.request import get_latencies_sample


class MedianLatencyReportAnswer(ReportAnswer):

    def __init__(self, is_significant, latencies_sample=None,
        baseline_latencies_sample=None, percentual_diff=None, median=None,
        baseline_median=None):
        """TODO: Implement this function"""
        self.is_significant = is_significant
        self.latencies_sample = latencies_sample
        self.baseline_latencies_sample = baseline_latencies_sample
        self.percentual_diff = percentual_diff
        self.median = median
        self.baseline_median = baseline_median

    def meta(self):
        """TODO: Implement this function"""
        return {
            'percentual_diff': self.percentual_diff,
            'median': self.median,
            'baseline_median': self.baseline_median,
        }

    def is_significant(self):
        """TODO: Implement this function"""
        return self.is_significant


class MedianLatency(ReportQuestion):
    def get_answer(self, endpoint, requests_criterion, baseline_requests_criterion):
        pass
