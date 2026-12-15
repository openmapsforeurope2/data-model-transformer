# def function_name(context):

    ibz = context['data'].get('ibz')

    if ibz == 10:
        return 1301
    elif ibz in [20, 21, 22, 23]:
        return 1302
    elif ibz == 30:
        return 1308
    elif ibz in [45, 46]:
        return 1310
    elif ibz in [42, 43]:
        return 1311
    elif ibz in [40, 41]:
        return 1312
    elif ibz in [50, 51, 52, 53, 55, 56]:
        return 1313
    elif ibz == 62:
        return 1314
    elif ibz in [60, 61]:
        return 1315
    elif ibz == 64:
        return 1316
    elif ibz == 63:
        return 1317
    elif ibz == 65:
        return 1321
    elif ibz in [80, 81, 82, 83, 85, 86, 87, 88]:
        return 1325
    elif ibz == 19:
        return 1341
    elif ibz == 29:
        return 1342
    elif ibz == 49:
        return 1344
    elif ibz == 59:
        return 1345
    elif ibz == 69:
        return 1346
    elif ibz == 89:
        return 1348
    else:
        return -32768