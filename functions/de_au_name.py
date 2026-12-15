# def function_name(context):

    data = context['data']
    gen = data.get('gen')
    rgs = data.get('rgs')
    spr = data.get('spr')

    REGIONAL_STATUS = "official"
    REGIONAL_DISPLAY = 0

    name_list = []

    if gen is not None and str(gen).strip() != "":
        spelling = str(gen).strip()
        name_list.append({
            "spelling": spelling,
            "language": "ger",
            "script": "latn",
            "name_status": "official",
            "nativeness": "endonym",
            "spelling_latn": spelling,
            "country": "de",
            "display": 1
        })

    if rgs is not None and str(rgs).strip() != "" and spr is not None and str(spr).strip() != "":
        spelling = str(rgs).strip()
        language = str(spr).strip() if spr is not None and str(spr).strip() != "" else "void_unk"
        name_list.append({
            "spelling": spelling,
            "language": language,
            "script": "latn",
            "name_status": REGIONAL_STATUS,
            "nativeness": "endonym",
            "spelling_latn": spelling,
            "country": "de",
            "display": REGIONAL_DISPLAY
        })

    if len(name_list) == 0:
        return name_list
    return context['json'].dumps(name_list, ensure_ascii=False)