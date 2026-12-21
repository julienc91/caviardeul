import logging
import os

try:
    import sentry_sdk
    from sentry_sdk.integrations.logging import LoggingIntegration
except ImportError:
    print("Sentry integration is disabled")
else:
    sentry_dsn = os.environ.get("SENTRY_DSN")
    if not sentry_dsn:
        print("Sentry integration is disabled")
    else:
        sentry_environment = os.environ.get("SENTRY_ENVIRONMENT", "dev")
        sentry_release = os.environ.get("VERSION") or None
        traces_sample_rate = float(os.environ.get("SENTRY_TRACES_SAMPLE_RATE", "1.0"))
        profiles_sample_rate = float(
            os.environ.get("SENTRY_PROFILES_SAMPLE_RATE", "1.0")
        )
        sensitive_terms = {
            "mode": "denylist",
            "terms": ["forwarded", "-ip", "remote-", "via", "-user"],
        }
        sentry_sdk.init(
            dsn=sentry_dsn,
            environment=sentry_environment,
            release=sentry_release,
            traces_sample_rate=traces_sample_rate,
            profile_session_sample_rate=profiles_sample_rate,
            profile_lifecycle="trace",
            integrations=[LoggingIntegration(event_level=logging.ERROR)],
            data_collection={
                "user_info": False,
                "cookies": sensitive_terms,
                "http_headers": {"request": sensitive_terms},
                "url_query_params": sensitive_terms,
                "database_query_data": False,
                "queues": False,
            },
        )
