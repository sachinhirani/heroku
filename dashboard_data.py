import json, os
_dir = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_dir, "dashboard_data.json")) as _f:
    DASHBOARD_DATA = json.load(_f)
