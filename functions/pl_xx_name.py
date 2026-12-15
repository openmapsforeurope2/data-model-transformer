# def function_name(context):

    # BDOT10k: the name (attribute NAZWA) is taken from the Polish register of
    # geographical names (PRNG) -> endonym in Polish, official status.
    nazwa = context['data'].get('nazwa')

    name_list = []

    if nazwa is not None and str(nazwa).strip() != "":
        spelling = str(nazwa).strip()
        # spelling_latn: Polish letters replaced by Latin letters (rules of tab spelling_latn)
        # latin = spelling.translate(str.maketrans('ąĄćĆęĘłŁńŃóÓśŚźŹżŻ', 'aAcCeElLnNoOsSzZzZ'))
        name_list.append({
            "spelling": spelling,
            "language": "pol",
            "script": "latn",
            "name_status": "official",
            "nativeness": "endonym",
            "spelling_latn": spelling,
            "country": "pl",
            "display": 1
        })

    return name_list