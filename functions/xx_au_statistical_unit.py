# def function_name(context):
    
    su = context['data'].get('su')

    if su == 1:
        return "nuts_1"
    elif su == 2:
        return "nuts_2"
    elif su == 3:
        return "nuts_3"
    elif su == 5:
        return "lau"
    elif su == 9:
        return "no_statistical_relation"
    else:
        return "void_unk"