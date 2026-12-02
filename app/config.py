"""Application settings."""

from datetime import timedelta, timezone

# The business runs on WIB (UTC+7). Timestamps are stored in UTC.
LOCAL_TZ = timezone(timedelta(hours=7))
