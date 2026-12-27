FREE_HOURS = 2
RATE = 5
DAILY_CAP = RATE * 5
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4

def parking_fee(hours):
    """
    import hours as int :195
    hours that vehicle parked to calculate fees for it.
    return fees as int
    """
    if hours <= FREE_HOURS:
        return 0
    fee = RATE * (hours- FREE_HOURS)
    if fee > DAILY_CAP:
        fee = DAILY_CAP
    return fee

def is_valid_code(code):
    """
    import code as string
    calculate length of string to check is it valid code for parking or not!
    return True or False
    """
    if len(code) < MIN_LEN: 
        return False
    if len(code) > MAX_LEN:
        return False
    if " " in code:
        return False
    return True