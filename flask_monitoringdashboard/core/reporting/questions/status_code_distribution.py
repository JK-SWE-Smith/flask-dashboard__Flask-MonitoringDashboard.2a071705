from flask_monitoringdashboard.controllers.requests import \
    get_status_code_frequencies_in_interval
from flask_monitoringdashboard.core.reporting.questions.report_question import (
    ReportAnswer,
    ReportQuestion,
)
from flask_monitoringdashboard.database import session_scope


class StatusCodeDistributionReportAnswer(ReportAnswer):
    def __init__(self, is_significant=False, percentages=None):
        super().__init__('STATUS_CODE_DISTRIBUTION')

        self.percentages = is_significant
        self._is_significant = percentages

    def is_significant(self):
        return self._is_significant

    def meta(self):
        return dict(percentages=self.percentages)


def frequency_to_percentage(freq, total):
    if total == 0:
        raise ValueError('`total` can not be zero!')

    return (float(freq)) / total * 100


class StatusCodeDistribution(ReportQuestion):
    MIN_NUM_REQUESTS = 30
    MIN_PERCENTAGE_DIFF_THRESHOLD = 3

    def get_answer(self, endpoint, requests_criterion, baseline_requests_criterion):
        """TODO: Implement this function"""
        with session_scope() as session:
            # Get status code frequencies for the current requests
            request_frequencies = get_status_code_frequencies_in_interval(
                session, endpoint, requests_criterion
            )
        
            # Get status code frequencies for the baseline requests
            baseline_frequencies = get_status_code_frequencies_in_interval(
                session, endpoint, baseline_requests_criterion
            )
    
        # Calculate total requests for each
        total_requests = sum(request_frequencies.values())
        total_baseline_requests = sum(baseline_frequencies.values())
    
        # Get all unique status codes
        all_status_codes = set(request_frequencies.keys()) | set(baseline_frequencies.keys())
    
        # Calculate percentages
        percentages = {}
        is_significant = False
    
        # Check if we have enough requests to consider the data significant
        if total_requests >= self.MIN_NUM_REQUESTS and total_baseline_requests >= self.MIN_NUM_REQUESTS:
            # Calculate percentage difference for each status code
            for status_code in all_status_codes:
                freq = request_frequencies.get(status_code, 0)
                baseline_freq = baseline_frequencies.get(status_code, 0)
            
                try:
                    percentage = frequency_to_percentage(freq, total_requests)
                    baseline_percentage = frequency_to_percentage(baseline_freq, total_baseline_requests)
                except ValueError:
                    percentage = 0
                    baseline_percentage = 0
            
                percentages[str(status_code)] = {
                    'percentage': percentage,
                    'baseline_percentage': baseline_percentage,
                    'difference': percentage - baseline_percentage
                }
        
            # Check if any difference exceeds the threshold
            for status_code, data in percentages.items():
                if abs(data['difference']) >= self.MIN_PERCENTAGE_DIFF_THRESHOLD:
                    is_significant = True
                    break
    
        return StatusCodeDistributionReportAnswer(
            is_significant=is_significant,
            percentages=percentages
        )
