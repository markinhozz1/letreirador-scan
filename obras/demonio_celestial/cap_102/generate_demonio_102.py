import os, sys, json
sys.path.append(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch')
from build_guerra_common import wrap_balloon_text, to_js_unicode

# Load exact lines from txt
txt_path = r'E:\Scan\Verdinha\Demonio celestial\102\psd_limpos\Cap 102 - Lockard.txt'
with open(txt_path, encoding='utf-8-sig') as f:
    raw_lines = [l.strip() for l in f if l.strip()]

assert len(raw_lines) == 137, f"Expected 137 lines, got {len(raw_lines)}"

# Font presets for Demonio Celestial:
# 1. Fala Normal: CCOriginStory-Regular
# 2. Pensamento: CCOriginStory-Italic (TT)
# 3. Grito: CCAdamKubert-Bold
# 3.1. Grito Especial: harmless
# 4. Quadrado: CCTallTales-Regular (TT)
# 4. Sistema: GloucesterMT-ExtraCondensed
# 5. Fala Fora: CCPrinceOfDarkness-Regular
# 6. Fala Pequena: HandofSeanPro-Regular

# Definition of all 137 items across 15 pages:
# Each item: (page, font, size, color, x, y, w, h, is_tt, is_just110)
# Default color is [0, 0, 0]

items_meta = [
    # ==================== PAGE 01 (10 lines) ====================
    # 001: 3… 6… 7…
    (1, "CCOriginStory-Regular", 36, [0,0,0], 148, 3647, 302, 84, False, True),
    # 002: Par! É par!
    (1, "CCAdamKubert-Bold", 42, [0,0,0], 304, 5577, 398, 171, False, True),
    # 003: O Mestre Byeok venceu!
    (1, "CCAdamKubert-Bold", 44, [0,0,0], 113, 5974, 496, 179, False, True),
    # 004: *Uaaaau! (crowd shout)
    (1, "HandofSeanPro-Regular", 28, [0,0,0], 280, 6250, 240, 70, False, False),
    # 005: …
    (1, "CCOriginStory-Regular", 36, [0,0,0], 449, 6949, 142, 59, False, True),
    # 006: *Mestre Byeok! A gente venceu!
    (1, "HandofSeanPro-Regular", 28, [0,0,0], 120, 8900, 320, 150, False, False),
    # 007: Os dados…
    (1, "CCOriginStory-Regular", 36, [0,0,0], 348, 10840, 342, 78, False, True),
    # 008: Não foi você quem mexeu neles?
    (1, "CCOriginStory-Regular", 35, [0,0,0], 136, 11537, 335, 211, False, True),
    # 009: Mas eu tinha certeza… Naquela hora, você…
    (1, "CCOriginStory-Regular", 35, [0,0,0], 323, 12270, 370, 195, False, True),
    # 010: Eu não mexi neles.
    (1, "CCOriginStory-Regular", 36, [0,0,0], 201, 13834, 390, 144, False, True),

    # ==================== PAGE 02 (8 lines) ====================
    # 011: Em vez disso, eu mexi com você.
    (2, "CCOriginStory-Regular", 35, [0,0,0], 187, 1236, 428, 148, False, True),
    # 012: …?!!
    (2, "CCOriginStory-Regular", 36, [0,0,0], 366, 2158, 227, 121, False, True),
    # 013: Do início ao fim, fui a única a mover os dados.
    (2, "CCOriginStory-Regular", 35, [0,0,0], 101, 3709, 487, 281, False, True),
    # 014: Então, eu tava… Caindo direto nas mãos dele…
    (2, "CCOriginStory-Italic", 34, [0,0,0], 236, 4144, 464, 224, True, True),
    # 015: Orquestrando a minha própria derrota?
    (2, "CCOriginStory-Italic", 34, [0,0,0], 154, 5614, 500, 181, True, True),
    # 016: Bom! Agora que o jogo acabou…
    (2, "CCOriginStory-Regular", 35, [0,0,0], 95, 6751, 423, 184, False, True),
    # 017: Podemos acertar as contas?
    (2, "CCOriginStory-Regular", 36, [0,0,0], 284, 8071, 396, 150, False, True),
    # 018: Senhor, Nok Cheonhak chegou.
    (2, "CCOriginStory-Regular", 36, [0,0,0], 149, 12445, 501, 213, False, True),

    # ==================== PAGE 03 (13 lines) ====================
    # 019: Manda ele entrar.
    (3, "CCOriginStory-Regular", 36, [0,0,0], 276, 395, 280, 171, False, True),
    # 020: Eu o saúdo, meu lorde.
    (3, "CCOriginStory-Regular", 36, [0,0,0], 203, 1950, 406, 139, False, True),
    # 021: Espero que tenha passado bem.
    (3, "CCOriginStory-Regular", 36, [0,0,0], 189, 3737, 445, 128, False, True),
    # 022: Sim.
    (3, "CCOriginStory-Regular", 36, [0,0,0], 132, 4642, 267, 82, False, True),
    # 023: Como tão progredindo as coisas com as tropas que teriam sido deixadas pra trás por Hyeokryeon Hwi e Hyeokryeon Gyun?
    (3, "CCOriginStory-Regular", 34, [0,0,0], 81, 4947, 567, 224, False, True),
    # 024: A reorganização delas tá ocorrendo sem nenhum problema específico.
    (3, "CCOriginStory-Regular", 35, [0,0,0], 78, 6947, 462, 222, False, True),
    # 025: Também tô separando aqueles que possam ser úteis.
    (3, "CCOriginStory-Regular", 35, [0,0,0], 231, 7321, 443, 233, False, True),
    # 026: Todos os homens restantes se juntaram a nós?
    (3, "CCOriginStory-Regular", 35, [0,0,0], 96, 8283, 442, 187, False, True),
    # 027: Nem todos.
    (3, "CCOriginStory-Regular", 36, [0,0,0], 345, 8866, 347, 158, False, True),
    # 028: Alguns se juntaram à Guilda Mercante da Lua Dourada, jurando vingar seu antigo lorde.
    (3, "CCOriginStory-Regular", 34, [0,0,0], 123, 10722, 590, 200, False, True),
    # 029: Vingá-lo?
    (3, "CCOriginStory-Regular", 36, [0,0,0], 124, 11446, 330, 70, False, True),
    # 030: Sim.
    (3, "CCOriginStory-Regular", 36, [0,0,0], 178, 13569, 172, 87, False, True),
    # 031: A essa altura, eles provavelmente tão a caminho de atacar Byeok Taesan junto com a Seita dos Nove Dragões da Guilda Mercante da Lua Dourada.
    (3, "CCOriginStory-Regular", 34, [0,0,0], 149, 13810, 552, 279, False, True),

    # ==================== PAGE 04 (9 lines) ====================
    # 032: Ouvi dizer que o líder da guilda mercante, Pyeong Jarim, ficou tão furioso por ter perdido sua casa de apostas que reuniu todos os homens sob seu comando.
    (4, "CCOriginStory-Regular", 34, [0,0,0], 98, 1936, 604, 287, False, True),
    # 033: Ele declarou que, dessa vez, pegaria Byeok Taesan…
    (4, "CCOriginStory-Regular", 35, [0,0,0], 130, 4024, 544, 230, False, True),
    # 034: Heh.
    (4, "CCOriginStory-Regular", 36, [0,0,0], 459, 5548, 189, 96, False, True),
    # 035: Uahahaha!
    (4, "CCAdamKubert-Bold", 44, [0,0,0], 213, 6596, 408, 210, False, True),
    # 036: Aqueles tolos patéticos acham que conseguem derrotar Byeok Taesan?!
    (4, "CCOriginStory-Regular", 35, [0,0,0], 111, 8836, 472, 233, False, True),
    # 037: Tão correndo às cegas pra própria morte!
    (4, "CCOriginStory-Regular", 35, [0,0,0], 191, 9305, 515, 241, False, True),
    # 038: …
    (4, "CCOriginStory-Regular", 36, [0,0,0], 190, 10132, 137, 60, False, True),
    # 039: Haah… Muito bem.
    (4, "CCOriginStory-Regular", 36, [0,0,0], 382, 11743, 338, 138, False, True),
    # 040: Se estão tão ansiosos pra morrer, vou usá-los com prazer.
    (4, "CCOriginStory-Regular", 35, [0,0,0], 151, 13799, 529, 245, False, True),

    # ==================== PAGE 05 (5 lines) ====================
    # 041: Enquanto eles atacam Byeok Taesan, nós atacaremos Wuhan.
    (5, "CCOriginStory-Regular", 35, [0,0,0], 157, 117, 489, 258, False, True),
    # 042: Não importa o quão forte ele seja, não pode estar em dois lugares ao mesmo tempo.
    (5, "CCOriginStory-Regular", 35, [0,0,0], 150, 1450, 500, 220, False, True),
    # 043: E agora, o que você vai fazer, Byeok Taesan?
    (5, "CCOriginStory-Regular", 35, [0,0,0], 211, 2391, 434, 286, False, True),
    # 044: Vai lutar contra os inimigos à sua frente ou defender Wuhan?
    (5, "CCOriginStory-Regular", 35, [0,0,0], 160, 3400, 480, 240, False, True),
    # 045: Guilda Mercante do Céu Sombrio.
    (5, "CCTallTales-Regular", 36, [0,0,0], 234, 8601, 343, 132, True, False),

    # ==================== PAGE 06 (11 lines) ====================
    # 046: Desde que voltei do Clã Hwangbo, meu controle sobre a energia da alma se tornou mais refinado.
    (6, "CCOriginStory-Italic", 34, [0,0,0], 142, 271, 527, 218, True, True),
    # 047: O homem que conheci lá
    (6, "CCOriginStory-Italic", 34, [0,0,0], 209, 1388, 386, 183, True, True),
    # 048: Não desperdiçava nem um resquício de energia da alma.
    (6, "CCOriginStory-Italic", 34, [0,0,0], 177, 3100, 476, 223, True, True),
    # 049: Depois que voltei, tentei aplicar esse mesmo método econômico…
    (6, "CCOriginStory-Italic", 34, [0,0,0], 181, 3901, 560, 195, True, True),
    # 050: E agora consigo ocultar a presença até mesmo de uma hospedaria desse tamanho.
    (6, "CCOriginStory-Italic", 34, [0,0,0], 92, 5210, 510, 284, True, True),
    # 051: Agora, só preciso testar até que ponto consigo enganar a percepção das pessoas…
    (6, "CCOriginStory-Italic", 34, [0,0,0], 200, 5626, 514, 255, True, True),
    # 052: …!!
    (6, "CCOriginStory-Regular", 36, [0,0,0], 298, 7632, 187, 125, False, True),
    # 053: Haa…
    (6, "CCOriginStory-Regular", 36, [0,0,0], 130, 8500, 240, 101, False, True),
    # 054: Eles não conseguem me deixar em paz nem por um momento?
    (6, "CCOriginStory-Regular", 35, [0,0,0], 248, 9278, 461, 229, False, True),
    # 055: Bom, isso veio em boa hora.
    (6, "CCOriginStory-Regular", 35, [0,0,0], 200, 11950, 420, 140, False, True),
    # 056: Posso aproveitar essa chance pra testar.
    (6, "CCOriginStory-Regular", 35, [0,0,0], 200, 12850, 440, 150, False, True),

    # ==================== PAGE 07 (10 lines) ====================
    # 057: O-O que diabos tá acontecendo?!
    (7, "CCAdamKubert-Bold", 42, [0,0,0], 301, 4931, 392, 200, False, True),
    # 058: Líder da Seita dos Nove Dragões, Gu Cheol.
    (7, "CCTallTales-Regular", 35, [0,0,0], 237, 6151, 361, 186, True, False),
    # 059: Tenho certeza de que é aqui…
    (7, "CCOriginStory-Regular", 35, [0,0,0], 111, 7050, 419, 221, False, True),
    # 060: Onde diabos foi parar?
    (7, "CCOriginStory-Regular", 35, [0,0,0], 303, 8457, 393, 181, False, True),
    # 061: Uma guilda mercante daquele tamanho não sumiria simplesmente da noite pro dia…
    (7, "CCOriginStory-Regular", 34, [0,0,0], 164, 9473, 533, 209, False, True),
    # 062: Urgh!
    (7, "CCAdamKubert-Bold", 42, [0,0,0], 459, 9906, 222, 120, False, True),
    # 063: Ugh…!
    (7, "CCOriginStory-Regular", 36, [0,0,0], 376, 11443, 261, 119, False, True),
    # 064: L-Líder da seita! O que houve?!
    (7, "CCAdamKubert-Bold", 40, [0,0,0], 44, 11905, 367, 156, False, True),
    # 065: Droga, é uma formação!
    (7, "CCAdamKubert-Bold", 42, [0,0,0], 293, 12836, 390, 141, False, True),
    # 066: Tragam um mestre de encantamentos imediatamente!
    (7, "CCAdamKubert-Bold", 42, [0,0,0], 293, 13164, 395, 238, False, True),

    # ==================== PAGE 08 (14 lines) ====================
    # 067: Hmm…
    (8, "CCOriginStory-Regular", 36, [0,0,0], 426, 85, 228, 89, False, True),
    # 068: Que estranho…
    (8, "CCOriginStory-Regular", 36, [0,0,0], 269, 1550, 200, 100, False, True),
    # 069: Isso… Não é uma formação.
    (8, "CCOriginStory-Regular", 35, [0,0,0], 142, 2200, 480, 160, False, True),
    # 070: O quê? Não é uma formação?
    (8, "CCAdamKubert-Bold", 42, [0,0,0], 180, 3600, 460, 160, False, True),
    # 071: Então tá me dizendo que tá simplesmente invisível?!
    (8, "CCAdamKubert-Bold", 42, [0,0,0], 150, 4300, 500, 180, False, True),
    # 072: Sim. Não tem sinal de uma formação ou de qualquer mecanismo.
    (8, "CCOriginStory-Regular", 35, [0,0,0], 140, 5500, 520, 200, False, True),
    # 073: Peço desculpas, mas não sei explicar esse fenômeno.
    (8, "CCOriginStory-Regular", 35, [0,0,0], 150, 6200, 500, 180, False, True),
    # 074: Você chama isso de explicaç…
    (8, "CCAdamKubert-Bold", 42, [0,0,0], 97, 6750, 468, 180, False, True),
    # 075: Hm, líder da seita?
    (8, "CCOriginStory-Regular", 36, [0,0,0], 165, 7869, 251, 123, False, True),
    # 076: O quê?!
    (8, "CCAdamKubert-Bold", 44, [0,0,0], 451, 8103, 226, 82, False, True),
    # 077: Se não é uma formação, não podemos só entrar andando?
    (8, "CCOriginStory-Regular", 35, [0,0,0], 97, 8379, 469, 160, False, True),
    # 078: Só entrar andando?
    (8, "CCOriginStory-Regular", 36, [0,0,0], 248, 9189, 342, 166, False, True),
    # 079: Ele tem um ponto. Não sinto nenhuma energia particularmente perigosa.
    (8, "CCOriginStory-Italic", 34, [0,0,0], 149, 11795, 499, 141, True, True),
    # 080: Além disso, se eu voltar de mãos vazias, o comandante do esquadrão vai…
    (8, "CCOriginStory-Italic", 34, [0,0,0], 174, 13317, 481, 128, True, True),

    # ==================== PAGE 09 (7 lines) ====================
    # 081: Muito bem.
    (9, "CCOriginStory-Regular", 36, [0,0,0], 166, 103, 269, 69, False, True),
    # 082: Todos os membros da Seita dos Nove Dragões, avancem com máxima vigilância!
    (9, "CCAdamKubert-Bold", 42, [0,0,0], 159, 375, 522, 191, False, True),
    # 083: Sim, senhor!
    (9, "CCAdamKubert-Bold", 44, [0,0,0], 398, 1630, 125, 89, False, True),
    # 084: É maior do que eu esperava.
    (9, "CCOriginStory-Regular", 35, [0,0,0], 291, 12068, 310, 159, False, True),
    # 085: Vamos nos separar e vasculhar a partir daqui.
    (9, "CCOriginStory-Regular", 35, [0,0,0], 160, 12394, 386, 173, False, True),
    # 086: Terceiro e Quarto Dragões, vão pela direita. O resto, vá pela esquerda…
    (9, "CCOriginStory-Regular", 35, [0,0,0], 173, 13377, 465, 194, False, True),
    # 087: Hã?
    (9, "CCOriginStory-Regular", 36, [0,0,0], 498, 13707, 181, 87, False, True),

    # ==================== PAGE 10 (10 lines) ====================
    # 088: As unidades do Terceiro e Quarto Dragões sumiram…
    (10, "CCOriginStory-Regular", 35, [0,0,0], 171, 1473, 458, 139, False, True),
    # 089: A-As outras unidades também?!
    (10, "CCAdamKubert-Bold", 42, [0,0,0], 206, 3173, 405, 129, False, True),
    # 090: O que diabos tá acontecendo?!
    (10, "CCAdamKubert-Bold", 42, [0,0,0], 119, 3980, 373, 185, False, True),
    # 091: Pra onde todo mundo sumiu num espaço aberto desses?!
    (10, "CCAdamKubert-Bold", 42, [0,0,0], 265, 4363, 453, 244, False, True),
    # 092: Eu também não sei! De repente, eles simplesmente…
    (10, "CCAdamKubert-Bold", 42, [0,0,0], 95, 5914, 473, 234, False, True),
    # 093: Bom, os adversários foram divididos em grupos adequados.
    (10, "CCOriginStory-Regular", 35, [0,0,0], 78, 6816, 447, 176, False, True),
    # 094: Isso deve render uma disputa marcial bem decente.
    (10, "CCOriginStory-Regular", 35, [0,0,0], 218, 7182, 445, 213, False, True),
    # 095: Então, podemos começar?
    (10, "CCOriginStory-Regular", 36, [0,0,0], 159, 9015, 497, 145, False, True),
    # 096: Q-Quem são vocês?! De onde vocês surgiram…?!
    (10, "CCAdamKubert-Bold", 42, [0,0,0], 238, 12166, 445, 198, False, True),
    # 097: Harin, chegou a hora de testar a esgrima que você aprimorou.
    (10, "CCOriginStory-Regular", 35, [0,0,0], 77, 13100, 509, 210, False, True),

    # ==================== PAGE 11 (8 lines) ====================
    # 098: Hehehe… Eu também tava torcendo por isso, Ancião.
    (11, "CCOriginStory-Regular", 35, [0,0,0], 166, 2046, 467, 225, False, True),
    # 099: …?!!
    (11, "CCOriginStory-Regular", 36, [0,0,0], 518, 2768, 124, 81, False, True),
    # 100: Naquela noite…
    (11, "CCTallTales-Regular", 36, [0,0,0], 229, 4847, 351, 102, True, False),
    # 101: O tilintar das lâminas ressoou sem parar pelo campo de treinamento da Guilda Mercante do Céu Sombrio.
    (11, "CCTallTales-Regular", 35, [0,0,0], 90, 5800, 613, 238, True, False),
    # 102: Compartilhando o mesmo espaço, mas incapazes de sentir uns aos outros…
    (11, "CCTallTales-Regular", 35, [0,0,0], 132, 8907, 536, 213, True, False),
    # 103: Eles caíram…
    (11, "CCTallTales-Regular", 36, [0,0,0], 134, 10117, 310, 104, True, False),
    # 104: Se levantaram novamente…
    (11, "CCTallTales-Regular", 36, [0,0,0], 344, 10637, 386, 108, True, False),
    # 105: Então caíram, e se levantaram mais uma vez.
    (11, "CCTallTales-Regular", 35, [0,0,0], 163, 14524, 471, 243, True, False),

    # ==================== PAGE 12 (6 lines) ====================
    # 106: Como se pra provar que o treino deles não tinha sido em vão…
    (12, "CCTallTales-Regular", 35, [0,0,0], 128, 603, 541, 249, True, False),
    # 107: Os companheiros de Byeok Taesan continuavam superando seus limites.
    (12, "CCTallTales-Regular", 35, [0,0,0], 127, 2403, 545, 295, True, False),
    # 108: Aquela noite intensa passou…
    (12, "CCTallTales-Regular", 36, [0,0,0], 94, 3694, 427, 190, True, False),
    # 109: E quando a primeira luz se infiltrou no céu ao leste…
    (12, "CCTallTales-Regular", 35, [0,0,0], 259, 5621, 458, 221, True, False),
    # 110: Os únicos ainda de pé no campo de treinamento…
    (12, "CCTallTales-Regular", 35, [0,0,0], 166, 6513, 494, 208, True, False),
    # 111: Eram o povo do Byeok Taesan.
    (12, "CCTallTales-Regular", 36, [0,0,0], 130, 13379, 553, 195, True, False),

    # ==================== PAGE 13 (13 lines) ====================
    # 112: Ah, o senhor tá aqui, Mestre Byeok!
    (13, "CCOriginStory-Regular", 36, [0,0,0], 299, 1959, 375, 164, False, True),
    # 113: Olha! No fim das contas, nós…
    (13, "CCOriginStory-Regular", 36, [0,0,0], 258, 3060, 413, 137, False, True),
    # 114: Harin, você ainda tem o hábito de avançar sem pensar.
    (13, "CCOriginStory-Regular", 35, [0,0,0], 193, 3713, 531, 209, False, True),
    # 115: O quê?
    (13, "CCOriginStory-Regular", 36, [0,0,0], 81, 4885, 264, 83, False, True),
    # 116: Na Chunggil, desde que aprendeu a Espada da Mente, você ficou fixado demais nesse único golpe.
    (13, "CCOriginStory-Regular", 34, [0,0,0], 191, 5380, 530, 229, False, True),
    # 117: B-Bom…
    (13, "CCOriginStory-Regular", 36, [0,0,0], 143, 5913, 228, 117, False, True),
    # 118: E mais importante, por que insistir em aguentar todos os ataques que o adversário desfere contra você?
    (13, "CCOriginStory-Regular", 34, [0,0,0], 74, 7543, 545, 238, False, True),
    # 119: Tudo o que precisa fazer é acertá-los antes que eles te acertem.
    (13, "CCOriginStory-Regular", 35, [0,0,0], 302, 7964, 410, 199, False, True),
    # 120: Todos vocês…
    (13, "CCOriginStory-Regular", 36, [0,0,0], 62, 9264, 274, 152, False, True),
    # 121: Se continuarem assim, vão acabar morrendo.
    (13, "CCOriginStory-Regular", 35, [0,0,0], 299, 10502, 403, 202, False, True),
    # 122: *Haa…
    (13, "HandofSeanPro-Regular", 28, [0,0,0], 250, 12050, 200, 60, False, False),
    # 123: Bom, ainda assim…
    (13, "CCOriginStory-Regular", 36, [0,0,0], 152, 13332, 363, 77, False, True),
    # 124: Pelo menos agora podem se chamar de meus homens sem me envergonhar.
    (13, "CCOriginStory-Regular", 34, [0,0,0], 216, 13636, 469, 192, False, True),

    # ==================== PAGE 14 (10 lines) ====================
    # 125: E-Ele elogiou a gente, não elogiou?
    (14, "CCOriginStory-Regular", 35, [0,0,0], 119, 3281, 363, 121, False, True),
    # 126: Não tenho certeza. Acho que sim?
    (14, "CCOriginStory-Regular", 35, [0,0,0], 357, 4241, 370, 135, False, True),
    # 127: *Ele também pareceu um pouco irritado.
    (14, "HandofSeanPro-Regular", 28, [0,0,0], 223, 4408, 279, 129, False, False),
    # 128: Aquela expressão no rosto dele agora há pouco…
    (14, "CCOriginStory-Italic", 34, [0,0,0], 369, 4884, 316, 165, True, True),
    # 129: Quando eu era pequena, eu via isso de vez em quando, mas só quando ele tava realmente feliz.
    (14, "CCOriginStory-Italic", 34, [0,0,0], 174, 6131, 486, 191, True, True),
    # 130: A partir de certo momento, ele parou completamente de fazer essa cara.
    (14, "CCOriginStory-Italic", 34, [0,0,0], 264, 7302, 447, 202, True, True),
    # 131: Eu ficava preocupada em segredo…
    (14, "CCOriginStory-Italic", 34, [0,0,0], 273, 8288, 417, 181, True, True),
    # 132: Mas agora…
    (14, "CCOriginStory-Italic", 34, [0,0,0], 134, 9411, 330, 78, True, True),
    # 133: Ele finalmente tá sorrindo desse jeito de novo.
    (14, "CCOriginStory-Italic", 34, [0,0,0], 173, 10415, 464, 139, True, True),
    # 134: Que alívio.
    (14, "CCOriginStory-Italic", 35, [0,0,0], 213, 12355, 287, 112, True, True),

    # ==================== PAGE 15 (3 lines) ====================
    # 135: Então essa é Wuhan.
    (15, "CCOriginStory-Regular", 36, [0,0,0], 350, 1700, 350, 150, False, True),
    # 136: Byeok Taesan. Enquanto você estiver fora, vou destruir tudo o que você preza.
    (15, "CCOriginStory-Regular", 35, [0,0,0], 73, 3636, 520, 243, False, True),
    # 137: Quando você voltar… Não vai restar nada.
    (15, "CCOriginStory-Regular", 35, [0,0,0], 150, 5650, 500, 180, False, True)
]

assert len(items_meta) == 137, f"Items meta count {len(items_meta)} != 137"

plan_102 = {}
for idx, (p, font, size, col, x, y, w, h, is_tt, is_just) in enumerate(items_meta):
    if p not in plan_102:
        plan_102[p] = []
    
    text_content = raw_lines[idx]
    # If starts with *, strip the asterisk for rendering
    if text_content.startswith('*'):
        text_content = text_content[1:].strip()
        
    plan_102[p].append({
        "text": text_content,
        "font": font,
        "size": size,
        "color": col,
        "x": x,
        "y": y,
        "w": w,
        "h": h,
        "is_tt": is_tt,
        "is_just110": is_just
    })

def generate_jsx(output_jsx_path):
    psd_dir = r'E:/Scan/Verdinha/Demonio celestial/102/psd_limpos'
    
    jsx_lines = []
    jsx_lines.append("// Script de Letreiramento - Demonio Celestial Cap 102")
    jsx_lines.append("#target photoshop")
    jsx_lines.append("app.preferences.rulerUnits = Units.PIXELS;")
    jsx_lines.append("app.preferences.typeUnits = TypeUnits.PIXELS;")
    jsx_lines.append("app.displayDialogs = DialogModes.NO;")
    jsx_lines.append("")
    jsx_lines.append(f"var psdDir = '{psd_dir}';")
    jsx_lines.append("")
    jsx_lines.append("function setAutoLeadingPercentage(layer, percentVal) {")
    jsx_lines.append("    try {")
    jsx_lines.append("        var desc = new ActionDescriptor();")
    jsx_lines.append("        var ref = new ActionReference();")
    jsx_lines.append('        ref.putEnumerated(charIDToTypeID("TxLr"), charIDToTypeID("Ordn"), charIDToTypeID("Trgt"));')
    jsx_lines.append('        desc.putReference(charIDToTypeID("null"), ref);')
    jsx_lines.append("        var textDesc = new ActionDescriptor();")
    jsx_lines.append("        var pStyleDesc = new ActionDescriptor();")
    jsx_lines.append('        pStyleDesc.putDouble(stringIDToTypeID("autoLeadingPercentage"), percentVal);')
    jsx_lines.append("        var pList = new ActionList();")
    jsx_lines.append("        var rangeDesc = new ActionDescriptor();")
    jsx_lines.append('        rangeDesc.putInteger(stringIDToTypeID("from"), 0);')
    jsx_lines.append('        rangeDesc.putInteger(stringIDToTypeID("to"), 9999);')
    jsx_lines.append('        rangeDesc.putObject(stringIDToTypeID("paragraphStyle"), stringIDToTypeID("paragraphStyle"), pStyleDesc);')
    jsx_lines.append('        pList.putObject(stringIDToTypeID("paragraphStyleRange"), rangeDesc);')
    jsx_lines.append('        textDesc.putList(stringIDToTypeID("paragraphStyleRange"), pList);')
    jsx_lines.append('        desc.putObject(charIDToTypeID("T   "), charIDToTypeID("TxLr"), textDesc);')
    jsx_lines.append('        executeAction(charIDToTypeID("setd"), desc, DialogModes.NO);')
    jsx_lines.append("    } catch(e) {}")
    jsx_lines.append("}")
    jsx_lines.append("")
    jsx_lines.append("function addText(doc, textStr, fontName, fontSize, colR, colG, colB, left, top, width, height, isJust110, isTT) {")
    jsx_lines.append("    var artLayer = doc.artLayers.add();")
    jsx_lines.append("    artLayer.kind = LayerKind.TEXT;")
    jsx_lines.append("    var txt = artLayer.textItem;")
    jsx_lines.append("    txt.kind = TextType.PARAGRAPHTEXT;")
    jsx_lines.append("    txt.position = [left, top];")
    jsx_lines.append("    txt.width = width;")
    jsx_lines.append("    txt.height = height;")
    jsx_lines.append("    try {")
    jsx_lines.append("        txt.font = fontName;")
    jsx_lines.append("    } catch(e) {")
    jsx_lines.append('        txt.font = "Arial";')
    jsx_lines.append("    }")
    jsx_lines.append("    txt.size = fontSize;")
    jsx_lines.append("    txt.justification = Justification.CENTER;")
    jsx_lines.append("    txt.antiAliasMethod = AntiAlias.SHARP;")
    jsx_lines.append("    var c = new SolidColor();")
    jsx_lines.append("    c.rgb.red = colR; c.rgb.green = colG; c.rgb.blue = colB;")
    jsx_lines.append("    txt.color = c;")
    jsx_lines.append("    ")
    jsx_lines.append("    if (isTT) {")
    jsx_lines.append("        try {")
    jsx_lines.append("            txt.capitalization = TextCase.ALLCAPS;")
    jsx_lines.append("        } catch(e) {}")
    jsx_lines.append("    }")
    jsx_lines.append("    ")
    jsx_lines.append("    txt.contents = textStr;")
    jsx_lines.append("    ")
    jsx_lines.append("    if (isJust110) {")
    jsx_lines.append("        txt.autoLeading = false;")
    jsx_lines.append("        txt.leading = Math.round(fontSize * 1.10 * 10) / 10;")
    jsx_lines.append("        setAutoLeadingPercentage(artLayer, 1.10);")
    jsx_lines.append("    } else {")
    jsx_lines.append("        txt.autoLeading = true;")
    jsx_lines.append("    }")
    jsx_lines.append("    return artLayer;")
    jsx_lines.append("}")
    jsx_lines.append("")
    jsx_lines.append("function removePreviousTextLayers(doc) {")
    jsx_lines.append("    for (var i = doc.artLayers.length - 1; i >= 0; i--) {")
    jsx_lines.append("        if (doc.artLayers[i].kind == LayerKind.TEXT) {")
    jsx_lines.append("            doc.artLayers[i].remove();")
    jsx_lines.append("        }")
    jsx_lines.append("    }")
    jsx_lines.append("}")
    jsx_lines.append("")
    
    for p in range(1, 16):
        fname = f"{p:02d}.psd"
        items = plan_102.get(p, [])
        jsx_lines.append(f"// ================= Page {p:02d} =================")
        jsx_lines.append(f"var file_{p:02d} = new File(psdDir + '/{fname}');")
        jsx_lines.append(f"if (file_{p:02d}.exists) {{")
        jsx_lines.append(f"    var currentDoc = app.open(file_{p:02d});")
        jsx_lines.append(f"    currentDoc.suspendHistory('Letreirar Demonio Celestial P{p:02d}', 'letreirar_p{p:02d}()');")
        jsx_lines.append("    currentDoc.save();")
        jsx_lines.append("    currentDoc.close(SaveOptions.SAVECHANGES);")
        jsx_lines.append("}")
        jsx_lines.append(f"function letreirar_p{p:02d}() {{")
        jsx_lines.append("    var doc = app.activeDocument;")
        jsx_lines.append("    removePreviousTextLayers(doc);")
        
        for idx, item in enumerate(items, 1):
            text_str = item["text"]
            font = item["font"]
            size = item["size"]
            cr, cg, cb = item["color"]
            x, y, w, h = item["x"], item["y"], item["w"], item["h"]
            is_tt = item.get("is_tt", False)
            is_just110 = item.get("is_just110", False)
            
            if is_tt:
                text_formatted = text_str.upper()
            else:
                text_formatted = text_str
                
            # Balanced wrapping
            target_chars = min(22, max(14, int((w * 0.70) / max(1, (size * 0.52)))))
            wrapped = wrap_balloon_text(text_formatted, max_chars_middle=target_chars)
            lines = wrapped.split('\n')
            n_lines = len(lines)
            
            # Vertical and horizontal centering in balloon
            leading = size * 1.10 if is_just110 else size * 1.20
            text_h = (n_lines - 1) * leading + size
            
            cx = x + (w / 2.0)
            cy = y + (h / 2.0)
            
            b_width = int(round(min(w, max(w * 0.85, 200))))
            b_left = max(0, int(round(cx - (b_width / 2.0))))
            b_top = max(0, int(round(cy - (text_h / 2.0) - 4)))
            b_height = int(round(text_h + 35))
            
            txt_escaped = to_js_unicode('\r'.join(lines))
            just110_flag = "true" if is_just110 else "false"
            tt_flag = "true" if is_tt else "false"
            
            jsx_lines.append(f"    // Balloon {idx}")
            jsx_lines.append(f'    addText(doc, "{txt_escaped}", "{font}", {size}, {cr}, {cg}, {cb}, {b_left}, {b_top}, {b_width}, {b_height}, {just110_flag}, {tt_flag});')
        
        jsx_lines.append("}")
        jsx_lines.append("")

    jsx_content = '\n'.join(jsx_lines)
    with open(output_jsx_path, 'w', encoding='utf-8') as f:
        f.write(jsx_content)
    print(f"Created JSX at: {output_jsx_path}")

if __name__ == '__main__':
    out_jsx = r'E:\Scan\Verdinha\Demonio celestial\102\letreirar_102.jsx'
    generate_jsx(out_jsx)
