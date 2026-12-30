# coding=utf8
## Copyright (c) 2026 Martti Anttila
##
## This program is free software; you can redistribute it and/or
## modify it under the terms of the GNU General Public License
## as published by the Free Software Foundation; either version 2
## of the License, or (at your option) any later version.
##
## This program is distributed in the hope that it will be useful,
## but WITHOUT ANY WARRANTY; without even the implied warranty of
## MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
## GNU General Public License for more details.


from collector.metric_store import MetricStore, LoadingCollector
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from flow.router_entry import RouterEntry

class PackageUpdateCollector(LoadingCollector):
    ''' Update channel and installed RouterOS version of the router
        Join with mtik_exporter_routeros_latest_version_info on channel to see if an update is available
    '''
    key, name = 'package_update', 'PackageUpdateCollector'
    def __init__(self, router_id: dict[str, str]):
        self.metric_store = MetricStore(router_id, ['channel', 'installed_version'])

        # Metrics
        self.metric_store.create_info_metric('package_update', 'Update channel and installed RouterOS version')

    def load_data(self, router_entry: 'RouterEntry'):
        # Only reads the stored settings, does not make the router check for updates
        update_record = router_entry.rest_api.get('system/package/update')
        if update_record:
            self.metric_store.set_metrics([update_record])
