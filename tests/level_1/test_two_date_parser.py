from functions.level_1.two_date_parser import compose_datetime_from
import datetime


def test_compose_datetime_from():

    date = datetime.date.today()
    date_ = "tomorrow"
    time_ = "15:15"
    if date_ == "tomorrow":
        date += datetime.timedelta(days=1)
    hour_str, minute_str = time_.strip().split(":")

    result = datetime.datetime(
        date.year,
        date.month,
        date.day,
        int(hour_str),
        int(minute_str),
    )

    assert compose_datetime_from(date_, time_) == result

    date = datetime.date.today()
    date_1 = "today"
    if date_1 == "tomorrow":
        date += datetime.timedelta(days=1)
    
    result1 = datetime.datetime(
        date.year,
        date.month,
        date.day,
        int(hour_str),
        int(minute_str),
    )
    assert compose_datetime_from(date_1, time_) == result1