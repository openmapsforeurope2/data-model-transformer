# def function_name(context):

    data = context['data']

    # Condominium (BSG = 2, gemeinschaftliches deutsch-luxemburgisches Hoheitsgebiet): seperate country code XX
    # With the German country code 'DE' as prefix shn would be ambiguouse for level 1 and 2
    iso = 'XX' if data['bsg'] == 2 else 'DE'

    # --- Input -----------------------------------------------------------------------------------
    # shn is derived from ars_0
    # ARS_0: LL R KK VVVV GGG  ->  SN_L, SN_R, SN_K, SN_V1+SN_V2, SN_G
    a = data['ars_0']
    ade = data['ade']    
    fk_s3 = data['fk_s3'] 
    sn_l, sn_r, sn_k, v1, v2, sn_g = a[0:2], a[2], a[3:5], a[5:7], a[7:9], a[9:12]

    # --- Components ------------------------------------------------------------------------------
    # 3./4. Stelle: Regierungsbezirk bzw. 3. Stelle des Kreisschluessels
    r_part = (sn_r + '0') if fk_s3 == 'R' else ('0' + sn_r)
    # Kreis (2 Stellen): Stadtstaaten (SN_K = 00) erhalten ab Kreisebene 01
    k_part = '01' if (ade > 3 and sn_k == '00') else sn_k
    # V-Teil (3 Stellen) und G-Teil (3 Stellen) mit Ausnahmen
    LETTERS = 'ABCDEFGHKL'   # 0..9
    g_part = sn_g
    if ade > 5 and sn_g == '000':
        # Gemeinde ohne Gemeindeanteil (z. B. kreisfreie Stadt): sonst identisch mit der Kreis-SHN
        v_part, g_part = '001', '001'
    elif ade == 5 and sn_g == '000' and v1 == '00' and v2 == '00':
        v_part, g_part = '001', '000'
    elif v1[0] == '5':
        v_part = v1[1] + v2
    elif (v1[0] == '0' and ade >= 5) or (v1[0] == '9' and sn_l != '01'):
        v_part = LETTERS[int(v1[1])] + v2 
    else:
        v_part = '0' + v2

    # --- Result: shn of the upper level -----------------------------------------------------------
    # ADE: 1 Staat, 2 Land, 3 Regierungsbezirk, 4 Kreis, 5 Verwaltungsgemeinschaft, 6 Gemeinde
    ZERO = '0' * 12
    if ade <= 1:
        return 'void_unk'
    if ade == 2:
        return 'DE' + ZERO
    land = 'DE' + sn_l
    if ade == 3:
        return land.ljust(14, '0')
    # Kreis-SHN (ohne V- und G-Teil)
    kreis = 'DE' + sn_l + r_part + ('01' if sn_k == '00' else sn_k)
    if ade == 4:
        if fk_s3 == 'R' and sn_r != '0':
            return ('DE' + sn_l + sn_r + '0').ljust(14, '0')   # Regierungsbezirk vorhanden
        return land.ljust(14, '0')
    if ade == 5:
        return kreis.ljust(14, '0')
    # =============================================================================================
    # BEFRISTETE AUSNAHMEN - nur noch gueltig bis 31.12.2025 (siehe de_au_shn): die beiden gemeindefreien Gebiete
    # gehoeren zu einem Amt -> uebergeordnete Einheit ist das Amt (Left(SHN, 8) + V-Teil des Amts + 000)
    TEMP_V_PART = {'010539105105': '323', '010609014014': '053'}
    if a in TEMP_V_PART:
        return (kreis + TEMP_V_PART[a]).ljust(14, '0')
    # =============================================================================================
    # ade == 6: Gemeinde -> Verwaltungsgemeinschaft, falls vorhanden (V1+V2 != 0000), sonst Kreis
    if (v1 + v2) != '0000':
        return (kreis + v_part).ljust(14, '0')
    return kreis.ljust(14, '0')