# def function_name(context):

    # BDOT10k SZEROKOSC = mean width (m) of the segment, recorded with a
    # precision of 0.5 m. ECRM expects an integer range -> floor of the value.
    width = context['data'].get('szerokosc')

    if width is None:
        return -32768

    return int(width // 1)
