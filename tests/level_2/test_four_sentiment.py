
import pytest

from functions.level_2.four_sentiment import check_tweet_sentiment

@pytest.mark.parametrize('text_input, good_words, bad_words, valid_result', [
    ('some base text: 2 = good good 1 = bad 1 = doog 1 = dab total = 1',
     set(('good', 'doog')), set(('bad','dab')), 'GOOD'),
     ('some base text: 1 = good 1 = bad 1 = doog 1 = dab total = 0',
     set(('good', 'doog')), set(('bad','dab')), None),
     ('some base text: 0 =  0 =  0 =  0 =  total = 0',
     set(('good', 'doog')), set(('bad','dab')), None),
     ('some base text: 1 = good 1 = bad 1 = dab total = -1',
     set(('good', 'doog')), set(('bad','dab')), 'BAD'),
     ('some base text, with commas: 1 = good, 1 = bad, 1 = dab, total = -1',
     set(('good', 'doog')), set(('bad','dab')), None)
]
        
)
def test__check_tweet_sentiment(text_input, good_words, bad_words, valid_result):
    result = check_tweet_sentiment(text_input, good_words, bad_words)

    assert result == valid_result