import sys
import threading
import traceback

import psutil
from flask import request

from flask_monitoringdashboard import config, ExceptionCollector
from flask_monitoringdashboard.core.cache import update_duration_cache, get_avg_endpoint

from flask_monitoringdashboard.core.logger import log
from flask_monitoringdashboard.database import session_scope
from flask_monitoringdashboard.database.outlier import add_outlier
from flask_monitoringdashboard.database.request import add_request


class OutlierProfiler(threading.Thread):
    """
    Used for collecting additional information if the request is an outlier
    """

    def __init__(self, current_thread, endpoint, ip, group_by):
        threading.Thread.__init__(self)
        self._current_thread = current_thread
        self._endpoint = endpoint
        self._ip = ip
        self._group_by = group_by
        self._cpu_percent = None
        self._memory = None
        self._stacktrace = ""
        self._exit = threading.Event()

        self._request = (
            str(request.headers),
            str(request.environ),
            request.url.encode("utf-8"),
        )

    def run(self):
        # sleep for average * ODC ms
        average = (
            get_avg_endpoint(self._endpoint.name) * config.outlier_detection_constant
        )
        self._exit.wait(average / 1000)

    def stop(self, duration, status_code, e_collector: ExceptionCollector):
        self._exit.set()
        update_duration_cache(
            endpoint_name=self._endpoint.name, duration=duration * 1000
        )
        with session_scope() as session:
            request_id = add_request(
                session,
                duration=duration * 1000,
                endpoint_id=self._endpoint.id,
                ip=self._ip,
                group_by=self._group_by,
                status_code=status_code,
            )
            e_collector.save_to_db(request_id, session)
            if self._memory:
                add_outlier(
                    session,
                    request_id,
                    self._cpu_percent,
                    self._memory,
                    self._stacktrace,
                    self._request,
                )

    def stop_by_profiler(self):
        self._exit.set()

    def add_outlier(self, session, request_id):
        if self._memory:
            add_outlier(
                session,
                request_id,
                self._cpu_percent,
                self._memory,
                self._stacktrace,
                self._request,
            )
