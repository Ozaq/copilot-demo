def flatten(nested):
    result = []
    for item in nested:
        if type(item) == list:
            result += flatten(item)
        else:
            result.append(item)
    return result
