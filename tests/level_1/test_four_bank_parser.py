from functions.level_1.four_bank_parser import BankCard, SmsMessage, Expense, parse_ineco_expense
import datetime
import decimal

def test_parse_ineco_expense():
    cards = [BankCard('9999', 'Fatuma'), BankCard('9998', 'Fatuma'), BankCard('9997', 'Oleg')]
    text = '100 15, 123459998 25.12.26 14:30 HZ hzhz authcode mamaFatuma'

    sms = SmsMessage(text, 'Fatuma', datetime.datetime.now())

    expense = Expense(
        decimal.Decimal('100'), 
        BankCard('9998', 'Fatuma'),
        'HZ hzhz',
        datetime.datetime.strptime('25.12.26 14:30', '%d.%m.%y %H:%M'),
        )
    
    assert parse_ineco_expense(sms, cards) == expense
