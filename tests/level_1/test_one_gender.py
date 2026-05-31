from functions.level_1.one_gender import genderalize


def test_genderalize():
    assert genderalize( 'жора', 'валя', "male") == 'жора'
