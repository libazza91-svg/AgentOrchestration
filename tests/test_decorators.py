import pytest
from src.sdk.decorators import task


class TestTaskDecoratorRetries:
    """task() decorator — retries validation."""

    def test_retries_zero_is_valid(self):
        @task(name="t", retries=0)
        async def fn():
            pass
        assert fn.__task_config__["retries"] == 0

    def test_retries_positive_is_valid(self):
        @task(name="t", retries=3)
        async def fn():
            pass
        assert fn.__task_config__["retries"] == 3

    def test_retries_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative integer"):
            @task(name="t", retries=-1)
            async def fn():
                pass

    def test_retries_non_integer_raises(self):
        with pytest.raises(ValueError, match="non-negative integer"):
            @task(name="t", retries=1.5)
            async def fn():
                pass

    def test_retries_bool_raises(self):
        with pytest.raises(ValueError, match="non-negative integer"):
            @task(name="t", retries=True)
            async def fn():
                pass

    def test_retries_string_raises(self):
        with pytest.raises(ValueError, match="non-negative integer"):
            @task(name="t", retries="3")
            async def fn():
                pass

    def test_default_retries_is_zero(self):
        @task(name="t")
        async def fn():
            pass
        assert fn.__task_config__["retries"] == 0

    def test_task_config_stored_correctly(self):
        @task(name="test_task", retries=2, timeout=60)
        async def fn():
            pass
        assert fn.__task_config__ == {
            "name": "test_task",
            "retries": 2,
            "timeout": 60,
        }
