# def function_name(context):

    # administrative_hierarchy.national_level_name: Bezeichnung der nationalen Ebene in der
    # Landessprache (display 1) und auf Englisch (display 0)

    name_list = []

    de = context['data'].get('desn')
    en = context['data'].get('des_eng')

    if de is not None and de != "":
        name_list.append({
            "spelling": de,
            "language": "ger",
            "script": "latn",
            "name_status": "official",
            "nativeness": "endonym",
            "spelling_latn": de,
            "country": "de",
            "display": 1
        })
    if en is not None and en != "":
        name_list.append({
            "spelling": en,
            "language": "eng",
            "script": "latn",
            "name_status": "official",
            "nativeness": "exonym",
            "spelling_latn": en,
            "country": "de",
            "display": 0
        })

    return name_list