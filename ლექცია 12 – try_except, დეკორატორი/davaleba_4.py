def filter_by_ending(string_list, ending):
    try:
        return list(filter(lambda word: word.endswith(ending), string_list))
    except TypeError as e:
        return f"TypeError: {e}"
    except AttributeError as e:
        return f"AttributeError: {e}"
    except Exception as e:
        return f"Exception: {e}"