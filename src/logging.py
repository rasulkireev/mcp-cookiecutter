import os
import structlog
{% if cookiecutter.use_logfire == 'y' -%}
import logfire
{% endif %}
from dotenv import load_dotenv

load_dotenv()

ENVIRONMENT = os.getenv("ENVIRONMENT")

{% if cookiecutter.use_logfire == 'y' -%}
logfire.configure(environment=ENVIRONMENT)
{%- endif %}

structlog_processors = [
        structlog.contextvars.merge_contextvars,
        structlog.processors.add_log_level,
        structlog.processors.StackInfoRenderer(),
        structlog.dev.set_exc_info,
        structlog.processors.TimeStamper(fmt='%Y-%m-%d %H:%M:%S', utc=False)
]

{% if cookiecutter.use_logfire == 'y' -%}
structlog_processors.append(logfire.StructlogProcessor())
{%- endif %}

structlog_processors.append(structlog.dev.ConsoleRenderer())

structlog.configure(
    processors=structlog_processors,
)
logger = structlog.get_logger()
