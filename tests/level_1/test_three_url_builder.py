from functions.level_1.three_url_builder import build_url

url_ = 'url_url.com'
end_ = 'index'

def test_build_url():
    url_ = 'url_url.com'
    end_ = 'index'
    params = None

    result = f'{url_}/{end_}{'?' + '&'.join([f'{k}={v}' for (k, v) in params.items()]) 
                             if params else ''}'
    assert build_url(url_, end_) == result


    params1 = {'name': 'Fedor', '№': 3001, 'time': True}

    result1 = f'{url_}/{end_}{'?' + '&'.join([f'{k}={v}' for (k, v) in params1.items()]) 
                             if params1 else ''}'
    assert build_url(url_, end_, params1) == result1