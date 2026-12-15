# def function_name(context):

    # BDOT10k attribute POLOZENIE (position relative to the ground surface):
    #   hydrography : 'na powierzchni' | 'nad powierzchnią' | 'pod powierzchnią'
    #   transport   : 'na powierzchni gruntu' | 'ponad powierzchnią gruntu poziom N' | 'pod powierzchnią gruntu'
    # The comparison is done on the beginning of the value so that both
    # spellings are handled.
    position = context['data'].get('polozenie')

    if position is None or str(position).strip() == "":
        return "void_unk"

    position = str(position).strip().lower()

    if position.startswith("na powierzchni"):
        return "on_ground_surface"

    if position.startswith("pod powierzchni"):
        return "underground"

    if position.startswith("nad powierzchni") or position.startswith("ponad powierzchni"):
        return "suspended_or_elevated"

    return "void_unk"
