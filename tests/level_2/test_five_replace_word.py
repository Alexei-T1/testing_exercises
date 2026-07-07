
from functions.level_2.five_replace_word import replace_word


def test__replace_word__base_replace_text_replaceFrom_replaceTo_is_correct():
    text1 = 'Время — это единственный ресурс, который нельзя вернуть. " \
    "Мы часто тратим время на сомнения, " \
    "рутину и чужие ожидания. Но сейчас самое время взять жизнь в свои руки.'
    replace_from = 'время'
    replace_to = 'жизнь'

    text_valid = " ".join(text1.lower().split()).replace(replace_from, replace_to)

    assert replace_word(text1, replace_from, replace_to).lower() == text_valid

def test__replace_word__replace_text_is_empty_replaceFrom_replaceTo():
    text2 = ''
    replace_from = 'время'
    replace_to = 'жизнь'

    text_valid = " ".join(text2.lower().split()).replace(replace_from, replace_to)

    assert replace_word(text2, replace_from, replace_to).lower() == text_valid

def test__replace_word__replace_text__replaceFrom_is_space_replaceTo():
    text1 = 'Время — это единственный ресурс, который нельзя вернуть. " \
    "Мы часто тратим время на сомнения, " \
    "рутину и чужие ожидания. Но сейчас самое время взять жизнь в свои руки.'
    replace_from = " "
    replace_to = "жизнь"

    text_valid = " ".join(text1.lower().split())

    assert replace_word(text1, replace_from, replace_to).lower() == text_valid

def test__replace_word__replace_text__replaceFrom_is_empty_replaceTo():
    text1 = 'Время — это единственный ресурс, который нельзя вернуть. " \
    "Мы часто тратим время на сомнения, " \
    "рутину и чужие ожидания. Но сейчас самое время взять жизнь в свои руки.'
    replace_from = ""
    replace_to = "жизнь"

    text_valid = " ".join(text1.lower().split())

    assert replace_word(text1, replace_from, replace_to).lower() == text_valid