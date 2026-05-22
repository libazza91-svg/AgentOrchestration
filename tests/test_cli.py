import pytest
from src.cli.main import validate_agent_id


class TestValidateAgentId:
    def test_valid_uuid(self):
        assert validate_agent_id("123e4567-e89b-42d3-a456-426614174000") is not None

    def test_valid_uuid_v4(self):
        assert validate_agent_id("f47ac10b-58cc-4372-a567-0e02b2c3d479") is not None

    def test_invalid_short_string_raises(self):
        with pytest.raises(SystemExit):
            validate_agent_id("abc")

    def test_invalid_random_text_raises(self):
        with pytest.raises(SystemExit):
            validate_agent_id("not-a-uuid")

    def test_invalid_empty_string_raises(self):
        with pytest.raises(SystemExit):
            validate_agent_id("")

    def test_invalid_wrong_format_raises(self):
        with pytest.raises(SystemExit):
            validate_agent_id("123e4567-e89b-42d3-a456")  # truncated

    def test_invalid_uppercase_raises(self):
        with pytest.raises(SystemExit):
            validate_agent_id("123E4567-E89B-42D3-A456-426614174000")

    def test_valid_returns_agent_id(self):
        result = validate_agent_id("00000000-0000-4000-8000-000000000000")
        assert result == "00000000-0000-4000-8000-000000000000"
