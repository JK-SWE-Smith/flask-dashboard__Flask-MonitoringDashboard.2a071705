from typing import Union

from flask_monitoringdashboard import ExceptionCollector
from flask_monitoringdashboard.core.cache import update_duration_cache
from flask_monitoringdashboard.core.profiler.base_profiler import BaseProfiler
from flask_monitoringdashboard.database import session_scope
from flask_monitoringdashboard.database.request import add_request


class PerformanceProfiler(BaseProfiler):
    """
    Used for updating the performance and utilization of the endpoint in the database.
    Used when monitoring-level == 1
    """

    def __init__(
        self,
        endpoint,
        ip,
        duration,
        group_by,
        e_collector: ExceptionCollector,
        status_code=200,
    ):
        super(PerformanceProfiler, self).__init__(endpoint)
        self._ip = ip
        self._duration = duration * 1000  # Conversion from sec to ms
        self._endpoint = endpoint
        self._group_by = group_by
        self._status_code = status_code
        self.e_collector: ExceptionCollector = e_collector

    def run(self):
        """TODO: Implement this function"""
        try:
            with session_scope():
                add_request(
                    ip=self._ip,
                    duration=self._duration,
                    endpoint=self._endpoint,
                    group_by=self._group_by,
                    status_code=self._status_code
                )
            update_duration_cache(self._endpoint, self._duration)
        except Exception as e:
            self.e_collector.add_exception(e, 'PerformanceProfiler run method')
