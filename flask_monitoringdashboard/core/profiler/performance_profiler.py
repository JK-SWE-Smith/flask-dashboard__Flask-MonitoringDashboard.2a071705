from typing import Union

from flask_monitoringdashboard import ExceptionCollector
from flask_monitoringdashboard.core.cache import update_duration_cache
from flask_monitoringdashboard.core.profiler.base_profiler import BaseProfiler
from flask_monitoringdashboard.database import session_scope
from flask_monitoringdashboard.database.request import add_request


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

    def __init__(self, endpoint, ip, duration, group_by, e_collector:
        ExceptionCollector, status_code=200):
        """TODO: Implement this function"""
        self.endpoint = endpoint
        self.ip = ip
        self.duration = duration
        self.group_by = group_by
        self.e_collector = e_collector
        self.status_code = status_code

    def run(self):
        """TODO: Implement this function"""
        update_duration_cache(self.endpoint, self.duration)
        with session_scope() as db_session:
            add_request(db_session, self.endpoint, self.ip, self.duration, self.group_by, self.e_collector, self.status_code)
