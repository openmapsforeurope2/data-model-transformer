# def function_name(context):

    # VG25 (BKG): GEN = geographischer Name der Verwaltungseinheit.
    # Gemaess ECRM v1.0 gilt: ist die Schreibweise bereits lateinisch, ist spelling_latn = spelling.
    # RGS / SPR (nur ueber die Views vg25_*_rgs vorhanden): Name in Regional- bzw. Minderheitensprache
    # (dan, dsb, frr, hsb, nds, stq; ISO 639-3) aus der Tabelle vgtb_rgs_vg.
    data = context['data']
    gen = data.get('gen')
    rgs = data.get('rgs')
    spr = data.get('spr')

    # Annahmen zu den Regionalnamen (bitte bestaetigen):
    #   name_status = void_unk (die Quelle sagt nichts zum Status)
    #   display = 0 (Name wird nicht angezeigt, label bleibt GEN)
    REGIONAL_STATUS = "void_unk"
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
        name_list.append({
            "spelling": spelling,
            "language": str(spr).strip(),
            "script": "latn",
            "name_status": REGIONAL_STATUS,
            "nativeness": "endonym",
            "spelling_latn": spelling,
            "country": "de",
            "display": REGIONAL_DISPLAY
        })

    # JSON-Array als Text zurueckgeben (ensure_ascii=False), damit Umlaute, ss und die Buchstaben der
    # Regionalsprachen erhalten bleiben: convertEncodedCharacters() in dump.py kennt nur einen Teil.
    if len(name_list) == 0:
        return name_list
    return context['json'].dumps(name_list, ensure_ascii=False)
