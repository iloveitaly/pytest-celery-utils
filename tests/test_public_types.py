"""Static checks that public return types stay explicit."""

from typing import Any, assert_type

from celery import Celery, Task

from pytest_celery_utils import CeleryTestUtils, __version__, dig
from pytest_celery_utils.version import get_version, is_local_source_checkout


def check_public_api() -> None:
    data = {"a": {"b": 1}}
    assert_type(dig("a.b", data), object)
    assert_type(dig(["a", "b"], data, default=42), object)

    app = Celery("types", broker="redis://localhost:6379/0")
    utils = CeleryTestUtils(app)
    assert_type(utils, CeleryTestUtils)
    assert_type(utils.get_all_queued_tasks(), list[dict[str, Any]])
    assert_type(utils.jobs_of_type("app.tasks.example"), list[dict[str, Any]])
    assert_type(utils.count_jobs_of_type("app.tasks.example"), int)
    assert_type(__version__, str)
    assert_type(get_version(), str)
    assert_type(is_local_source_checkout(), bool)


def check_task_argument(task: Task) -> None:
    utils = CeleryTestUtils(Celery("types", broker="redis://localhost:6379/0"))
    assert_type(utils.jobs_of_type(task), list[dict[str, Any]])
    assert_type(utils.count_jobs_of_type(task), int)
