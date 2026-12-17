import pytest

from media_agent.nvidia import parse_json


@pytest.mark.parametrize("raw", [
    '{"a": 1}',
    '```json\n{"a": 1}\n```',
    '<think>let me think {not json}</think>\n{"a": 1}',
    'Sure! {"a": 1}',
])
def test_parse_json_variants(raw):
    assert parse_json(raw) == {"a": 1}


def test_parse_json_rejects_garbage():
    with pytest.raises(ValueError):
        parse_json("no json here")
