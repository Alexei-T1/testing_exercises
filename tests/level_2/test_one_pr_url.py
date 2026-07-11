from unittest import result

import pytest

from functions.level_2.one_pr_url import is_github_pull_request_url

@pytest.mark.parametrize('url_input, valid_result', [
    ('https://github.com/Alexei-T1/testing_exercises/pull/1', True),
    ('https://github.com/Alexei-T1/testing_exercises/', False),
    ('https://github/Alexei-T1/testing_exercises/pull/1', False),
    ('wrong str', False),
    ('', False),
    ])

def test__is_github_pull_request_url__base_wrong_empty_strs(url_input, valid_result):
    result = is_github_pull_request_url(url_input)

    assert result == valid_result