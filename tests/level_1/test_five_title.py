from unittest import result

from functions.level_1.five_title import change_copy_item


def test_change_copy_item():

    additional_copy_text = 'Copy of'

    title1 = 'title '*2
    max_main_item_title_length1 = 100
    result1= f'{additional_copy_text} {title1}'
    
    assert change_copy_item(title1, max_main_item_title_length1) == result1


    title2 = title1
    max_main_item_title_length2 = 10
    result2= f'{title2}'

    assert change_copy_item(title2, max_main_item_title_length2) == result2


    title3 = f'{additional_copy_text} {title2}'
    max_main_item_title_length3 = 100
    result3= f'{additional_copy_text} {title2} (2)'

    assert change_copy_item(title3, max_main_item_title_length3) == result3


    title4 = result3
    max_main_item_title_length4 = 100
    result4= f'{additional_copy_text} {title2} (3)'
  
    assert change_copy_item(title4, max_main_item_title_length4) == result4