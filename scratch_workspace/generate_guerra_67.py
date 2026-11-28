import os, sys
sys.path.append(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch')
from build_guerra_common import create_chapter_jsx

# Load exact lines from txt
with open(r'E:\Scan\Verdinha\guerra dos corpos\67\Cap. 67- Mysphinx.txt', encoding='utf-8-sig') as f:
    txt_lines = [l.strip() for l in f if l.strip()]

assert len(txt_lines) == 115, f"Expected 115 lines, got {len(txt_lines)}"

# Definition of the 115 items across pages 1 to 10
# Each item: (page, font, size, color, x, y, w, h, is_uppercase, is_just110)
# Default for normal: CCOriginStory-Regular, size 35-36, [0,0,0], is_just110=True
# Default for thought: CCOriginStory-Italic, size 34, [0,0,0], is_just110=True
# Default for scream: CCJimLee-BoldItalic, size 42-44, [0,0,0], is_just110=True
# Default for narration: SSRosehip-Regular, size 35-36, [0,0,0], is_uppercase=True
# Default for secondary/sfx: DJBJournalingFont, size 28, [0,0,0]

items_meta = [
    # Page 1 (15 items)
    # 001: Um favor?
    (1, "CCOriginStory-Regular", 36, [0,0,0], 327, 1320, 298, 70, False, True),
    # 002: Como alguém que tem estado ao seu lado até agora…
    (1, "CCOriginStory-Regular", 35, [0,0,0], 227, 2027, 439, 139, False, True),
    # 003: Eu tenho te visto ansioso, e também egoísta às vezes…
    (1, "CCOriginStory-Regular", 35, [0,0,0], 271, 3079, 351, 180, False, True),
    # 004: Mas também vi que você é o tipo de pessoa que trabalha mais duro que qualquer um quando se compromete a fazer alguma coisa.
    (1, "CCOriginStory-Regular", 34, [0,0,0], 79, 3720, 503, 264, False, True),
    # 005: Mesmo que você seja estranho e difícil de entender às vezes…
    (1, "CCOriginStory-Regular", 35, [0,0,0], 327, 4804, 415, 222, False, True),
    # 006: Eu tive a sensação que você é uma pessoa bem gentil.
    (1, "CCOriginStory-Regular", 35, [0,0,0], 249, 6468, 393, 241, False, True),
    # 007: Você nunca foi reconhecido na sua vida…
    (1, "CCOriginStory-Regular", 35, [0,0,0], 94, 7405, 366, 143, False, True),
    # 008: E teve uma infância infeliz, mas…
    (1, "CCOriginStory-Regular", 35, [0,0,0], 277, 7658, 376, 143, False, True),
    # 009: Mesmo assim, você ainda sabe como reconhecer os outros pelo seu trabalho duro e suas habilidades…
    (1, "CCOriginStory-Regular", 34, [0,0,0], 54, 8687, 474, 268, False, True),
    # 010: E você não desconta o seu ressentimento nas outras pessoas.
    (1, "CCOriginStory-Regular", 35, [0,0,0], 278, 9056, 457, 180, False, True),
    # 011: Useu, você
    (1, "CCOriginStory-Regular", 36, [0,0,0], 259, 9959, 286, 67, False, True),
    # 012: É uma pessoa mais admirável do que consegue imaginar.
    (1, "CCOriginStory-Regular", 35, [0,0,0], 173, 10797, 447, 212, False, True),
    # 013: Esse é o primeiro e último favor…
    (1, "CCOriginStory-Regular", 35, [0,0,0], 93, 12664, 311, 139, False, True),
    # 014: Que estou te pedindo.
    (1, "CCOriginStory-Regular", 36, [0,0,0], 340, 13579, 237, 139, False, True),
    # 015: Você pode…
    (1, "CCOriginStory-Regular", 36, [0,0,0], 226, 14555, 369, 66, False, True),

    # Page 2 (12 items)
    # 016: Se amar um pouco mais do que agora?
    (2, "CCOriginStory-Regular", 35, [0,0,0], 153, 1268, 526, 229, False, True),
    # 017: Eu…
    (2, "CCOriginStory-Italic", 34, [0,0,0], 355, 3873, 91, 59, False, True),
    # 018: Ainda não sou…
    (2, "CCOriginStory-Italic", 34, [0,0,0], 126, 5535, 268, 54, False, True),
    # 019: A pessoa admirável que você acha que sou.
    (2, "CCOriginStory-Italic", 34, [0,0,0], 248, 5735, 410, 139, False, True),
    # 020: Porque ainda não consegui provar isso.
    (2, "CCOriginStory-Italic", 34, [0,0,0], 200, 6518, 434, 139, False, True),
    # 021: Ainda não consegui encontrar…
    (2, "CCOriginStory-Italic", 34, [0,0,0], 87, 7853, 398, 138, False, True),
    # 022: Nenhuma prova que sou competente.
    (2, "CCOriginStory-Italic", 34, [0,0,0], 326, 8140, 348, 97, False, True),
    # 023: Mas não se preocupe.
    (2, "CCOriginStory-Italic", 34, [0,0,0], 240, 8885, 255, 104, False, True),
    # 024: Não falta muito.
    (2, "CCOriginStory-Italic", 34, [0,0,0], 288, 9928, 449, 104, False, True),
    # 025: Se eu me tornar o primeiro aqui e me tornar alguém que ninguém possa ignorar…
    (2, "CCOriginStory-Italic", 34, [0,0,0], 170, 10787, 479, 243, False, True),
    # 026: Então eu finalmente vou ser capaz de me amar.
    (2, "CCOriginStory-Italic", 34, [0,0,0], 232, 12477, 389, 212, False, True),
    # 027: Espera só.
    (2, "CCOriginStory-Italic", 34, [0,0,0], 115, 13375, 387, 62, False, True),

    # Page 3 (9 items)
    # 028: Estou quase lá!
    (3, "CCJimLee-BoldItalic", 42, [0,0,0], 243, 717, 361, 127, False, True),
    # 029: Acha que vai conseguir fazer isso?
    (3, "CCOriginStory-Regular", 36, [0,0,0], 240, 4957, 412, 176, False, True),
    # 030: Você não é nada!
    (3, "CCJimLee-BoldItalic", 44, [0,0,0], 71, 5772, 425, 74, False, True),
    # 031: Porra, aquele desgraçado…
    (3, "CCOriginStory-Italic", 34, [0,0,0], 128, 7456, 243, 97, False, True),
    # 032: Ele sempre foi tão grande assim?
    (3, "CCOriginStory-Italic", 34, [0,0,0], 358, 8287, 342, 163, False, True),
    # 033: Ainda assim, vai ficar tudo bem. Agora não estou mais tão longe.
    (3, "CCOriginStory-Italic", 34, [0,0,0], 188, 9878, 397, 179, False, True),
    # 034: Eu…
    (3, "CCOriginStory-Italic", 34, [0,0,0], 331, 10799, 160, 68, False, True),
    # 035: Estou quase lá.
    (3, "CCOriginStory-Italic", 34, [0,0,0], 258, 12297, 313, 127, False, True),
    # 036: O número atual de jogadores, excluindo a campeã
    (3, "SSRosehip-Regular", 36, [0,0,0], 193, 14656, 381, 172, True, False),

    # Page 4 (15 items)
    # 037: É doze.
    (4, "SSRosehip-Regular", 36, [0,0,0], 249, 764, 341, 67, True, False),
    # 038: As seis pessoas que vencerem essa partida…
    (4, "SSRosehip-Regular", 35, [0,0,0], 151, 1590, 308, 137, True, False),
    # 039: Alcançarão o rank rubi…
    (4, "SSRosehip-Regular", 35, [0,0,0], 306, 1796, 389, 95, True, False),
    # 040: E os seis perdedores…
    (4, "SSRosehip-Regular", 35, [0,0,0], 408, 2776, 253, 95, True, False),
    # 041: Vão participar de uma partida de rank.
    (4, "SSRosehip-Regular", 35, [0,0,0], 118, 3319, 268, 178, True, False),
    # 042: Os três vencedores dessa partida não vão ser capazes de avançar mais,
    (4, "SSRosehip-Regular", 34, [0,0,0], 97, 4413, 400, 223, True, False),
    # 043: Mas serão ranqueados do sete ao dez (um rank que inclui o campeão) e serão classificados como rubis.
    (4, "SSRosehip-Regular", 34, [0,0,0], 227, 4690, 505, 220, True, False),
    # 044: A partida de rank só decide quem vai se classificar como rubi…
    (4, "CCOriginStory-Regular", 35, [0,0,0], 66, 5495, 444, 139, False, True),
    # 045: Então, se quisermos continuar avançando, temos que vencer a próxima partida com certeza, certo?
    (4, "CCOriginStory-Regular", 34, [0,0,0], 201, 6700, 538, 226, False, True),
    # 046: Isso mesmo!
    (4, "CCOriginStory-Regular", 36, [0,0,0], 202, 7405, 360, 64, False, True),
    # 047: Ei, acho que já te falei que ia cortar essa coisa estranha fora!!!
    (4, "CCOriginStory-Regular", 35, [0,0,0], 74, 9012, 445, 196, False, True),
    # 048: Que tal, useu?
    (4, "CCOriginStory-Regular", 36, [0,0,0], 170, 10130, 328, 60, False, True),
    # 049: Está fofo e confortável, né?
    (4, "CCOriginStory-Regular", 35, [0,0,0], 336, 10329, 354, 139, False, True),
    # 050: Hm… Mhm…
    (4, "CCOriginStory-Regular", 36, [0,0,0], 137, 11138, 318, 62, False, True),
    # 051: É mais fofo do que eu esperava…
    (4, "CCOriginStory-Regular", 35, [0,0,0], 341, 12145, 390, 97, False, True),

    # Page 5 (13 items)
    # 052: Uuuuugh!!!
    (5, "CCJimLee-BoldItalic", 44, [0,0,0], 173, 135, 460, 102, False, True),
    # 053: Ei!!! Coloca força nisso!!!
    (5, "CCJimLee-BoldItalic", 42, [0,0,0], 103, 1735, 404, 163, False, True),
    # 054: Sniff… sim, madame.
    (5, "DJBJournalingFont", 28, [0,0,0], 450, 3030, 251, 102, False, False),
    # 055: Essa guerra dos corpos teve muitas variáveis e situações inesperadas.
    (5, "CCOriginStory-Regular", 35, [0,0,0], 111, 3686, 410, 222, False, True),
    # 056: Soube que tem sido especialmente popular.
    (5, "CCOriginStory-Regular", 35, [0,0,0], 381, 3998, 361, 138, False, True),
    # 057: Entre todos, claro que a pessoa chamando mais atenção…
    (5, "CCOriginStory-Regular", 35, [0,0,0], 292, 5013, 444, 222, False, True),
    # 058: Sou eu!
    (5, "CCOriginStory-Regular", 36, [0,0,0], 337, 6621, 130, 70, False, True),
    # 059: Kya! Isso mesmo! É você, bonitão!
    (5, "CCOriginStory-Regular", 35, [0,0,0], 393, 7314, 310, 181, False, True),
    # 060: Wham
    (5, "DJBJournalingFont", 32, [0,0,0], 74, 8326, 350, 259, False, False),
    # 061: Mas não posso baixar a minha guarda.
    (5, "CCOriginStory-Regular", 35, [0,0,0], 150, 9961, 305, 138, False, True),
    # 062: O inimigo mais poderoso que temos agora é a…
    (5, "CCOriginStory-Regular", 35, [0,0,0], 259, 10233, 407, 138, False, True),
    # 063: …
    (5, "CCOriginStory-Regular", 36, [0,0,0], 540, 11450, 70, 32, False, True),
    # 064: Aira.
    (5, "CCOriginStory-Regular", 36, [0,0,0], 352, 13092, 126, 68, False, True),

    # Page 6 (11 items)
    # 065: Isso mesmo. E já que ela pode ser a nossa próxima oponente…
    (6, "CCOriginStory-Regular", 35, [0,0,0], 143, 104, 426, 184, False, True),
    # 066: Provavelmente deveríamos estar preparados.
    (6, "CCOriginStory-Regular", 35, [0,0,0], 398, 390, 283, 138, False, True),
    # 067: Não tem nenhum jeito de lutar contra ela?
    (6, "CCOriginStory-Regular", 36, [0,0,0], 351, 1478, 278, 150, False, True),
    # 068: Na verdade… essa é a primeira vez que vejo um caso como o dela também.
    (6, "CCOriginStory-Regular", 34, [0,0,0], 144, 2258, 375, 226, False, True),
    # 069: Não tenho certeza de como lidar com isso.
    (6, "CCOriginStory-Regular", 35, [0,0,0], 405, 2542, 293, 139, False, True),
    # 070: Podemos nos preparar minuciosamente, mas as suas táticas vão mudar infinitamente…
    (6, "CCOriginStory-Regular", 34, [0,0,0], 83, 3638, 454, 263, False, True),
    # 071: Dependendo dos oponentes que o seu cavaleiro devorar.
    (6, "CCOriginStory-Regular", 35, [0,0,0], 357, 3972, 345, 180, False, True),
    # 072: Além disso, agora as batalhas são todas entre os jogadores que são realmente habilidosos.
    (6, "CCOriginStory-Regular", 34, [0,0,0], 52, 4686, 502, 222, False, True),
    # 073: Não consigo imaginar quão forte o cavaleiro dela vai ficar depois de devorar oponentes tão formidáveis.
    (6, "CCOriginStory-Regular", 34, [0,0,0], 264, 5940, 465, 264, False, True),
    # 074: Então você está dizendo que…
    (6, "CCOriginStory-Regular", 36, [0,0,0], 264, 6771, 284, 113, False, True),
    # 075: Por enquanto, não temos outra escolha senão rezar pra não lutarmos contra a Aira na próxima.
    (6, "CCOriginStory-Regular", 34, [0,0,0], 286, 7808, 388, 264, False, True),

    # Page 7 (11 items)
    # 076: Useu!
    (7, "CCOriginStory-Regular", 36, [0,0,0], 156, 99, 160, 69, False, True),
    # 077: Agora vamos te dar as informações sobre o jogador que foi pareado com você para essa rodada!
    (7, "SSRosehip-Regular", 35, [0,0,0], 170, 285, 553, 286, True, False),
    # 078: Todas as combinações foram verificadas completamente para serem justas e aleatórias.
    (7, "SSRosehip-Regular", 35, [0,0,0], 196, 2278, 416, 179, True, False),
    # 079: Você pode conferir os detalhes do processo de seleção através dos documentos oficiais em uma data posterior.
    (7, "SSRosehip-Regular", 35, [0,0,0], 275, 3332, 438, 264, True, False),
    # 080: Com isso, o oponente que irá enfrentar agora…
    (7, "SSRosehip-Regular", 35, [0,0,0], 375, 4199, 365, 180, True, False),
    # 081: É Valmor.
    (7, "CCOriginStory-Regular", 36, [0,0,0], 247, 8180, 317, 69, False, True),
    # 082: Ufa…
    (7, "CCOriginStory-Regular", 36, [0,0,0], 297, 9842, 241, 108, False, True),
    # 083: Useu?
    (7, "CCOriginStory-Regular", 36, [0,0,0], 235, 10554, 172, 69, False, True),
    # 084: Que sorte a minha. Peguei um fraquinho.
    (7, "CCOriginStory-Regular", 35, [0,0,0], 333, 11730, 313, 136, False, True),
    # 085: Vou aproveitar essa oportunidade…
    (7, "CCOriginStory-Regular", 35, [0,0,0], 154, 12481, 317, 97, False, True),
    # 086: Pra te mostrar o que é força de verdade, garoto.
    (7, "CCOriginStory-Regular", 35, [0,0,0], 363, 13517, 325, 184, False, True),

    # Page 8 (12 items)
    # 087: Vou te ensinar uma lição de verdade!!!
    (8, "CCJimLee-BoldItalic", 42, [0,0,0], 123, 1057, 537, 128, False, True),
    # 088: Nããoooo!!!
    (8, "CCJimLee-BoldItalic", 46, [0,0,0], 129, 2910, 557, 113, False, True),
    # 089: Temos um vencedor!!!
    (8, "CCJimLee-BoldItalic", 44, [0,0,0], 160, 3949, 470, 203, False, True),
    # 090: Incrível!!! Useu sai vitorioso novamente!!!
    (8, "CCJimLee-BoldItalic", 42, [0,0,0], 143, 5716, 535, 216, False, True),
    # 091: Com isso, useu está um passo mais perto da partida final!!!
    (8, "CCJimLee-BoldItalic", 42, [0,0,0], 62, 6549, 505, 213, False, True),
    # 092: Huff
    (8, "DJBJournalingFont", 28, [0,0,0], 124, 7550, 149, 106, False, False),
    # 093: E assim ele se classifica para o rank rubi!!!
    (8, "CCJimLee-BoldItalic", 42, [0,0,0], 311, 7808, 424, 163, False, True),
    # 094: Huff
    (8, "DJBJournalingFont", 28, [0,0,0], 507, 8456, 134, 100, False, False),
    # 095: Bom trabalho. Conseguimos assegurar o rank rubi.
    (8, "CCOriginStory-Regular", 35, [0,0,0], 55, 11150, 436, 139, False, True),
    # 096: Tivemos sorte. Aquela partida não foi fácil.
    (8, "CCOriginStory-Regular", 35, [0,0,0], 384, 12171, 348, 139, False, True),
    # 097: Mas o rank rubi é tão bom assim?
    (8, "CCOriginStory-Regular", 36, [0,0,0], 446, 13001, 307, 180, False, True),
    # 098: É o rank logo abaixo do campeão, então tem muito mais benefícios que os outros~
    (8, "CCOriginStory-Regular", 34, [0,0,0], 65, 13342, 449, 221, False, True),

    # Page 9 (11 items)
    # 099: !!!
    (9, "CCJimLee-BoldItalic", 42, [0,0,0], 553, 2733, 221, 190, False, True),
    # 100: Oh!! S-Sinto muito!!!
    (9, "CCJimLee-BoldItalic", 40, [0,0,0], 144, 1747, 326, 105, False, True),
    # 101: É uma emergência, então tô com pressa…
    (9, "CCOriginStory-Regular", 35, [0,0,0], 393, 1936, 330, 179, False, True),
    # 102: Você está bem? Está machucado…
    (9, "CCOriginStory-Regular", 35, [0,0,0], 266, 5652, 409, 113, False, True),
    # 103: Como ousa, seu pirralho de rank ouro?
    (9, "CCJimLee-BoldItalic", 40, [0,0,0], 84, 6349, 406, 163, False, True),
    # 104: Olha por onde anda…
    (9, "CCJimLee-BoldItalic", 40, [0,0,0], 316, 7546, 413, 113, False, True),
    # 105: T-Tô tudo bem. Só toma mais cuidado na próxima.
    (9, "CCOriginStory-Regular", 35, [0,0,0], 96, 9622, 313, 180, False, True),
    # 106: Oh! Você é o useu, né?!
    (9, "CCOriginStory-Regular", 36, [0,0,0], 122, 10812, 281, 140, False, True),
    # 107: Eu gostei demais da sua partida!! Vou continuar torcendo por você!!!
    (9, "CCOriginStory-Regular", 35, [0,0,0], 242, 11037, 397, 222, False, True),
    # 108: *Se quiser ser superior, isso significa que alguém tem que ser inferior a você.
    (9, "CCOriginStory-Italic", 34, [0,0,0], 134, 13510, 534, 132, False, True),
    # 109: Então, ao querer ser superior, naturalmente quer dizer que você quer menosprezar os outros.
    (9, "CCOriginStory-Italic", 34, [0,0,0], 217, 14329, 401, 263, False, True),

    # Page 10 (6 items)
    # 110: Acha mesmo que você é diferente de mim?
    (10, "CCOriginStory-Italic", 34, [0,0,0], 242, 843, 350, 262, False, True),
    # 111: …
    (10, "CCOriginStory-Regular", 36, [0,0,0], 348, 4045, 70, 32, False, True),
    # 112: Obrigado por esperarem tanto.
    (10, "CCOriginStory-Regular", 36, [0,0,0], 262, 5319, 326, 163, False, True),
    # 113: Deixe-me anunciar o seu próximo confronto, Aira. O seu oponente vai ser…
    (10, "CCOriginStory-Regular", 35, [0,0,0], 300, 6785, 429, 180, False, True),
    # 114: Rudin.
    (10, "CCOriginStory-Regular", 36, [0,0,0], 247, 9742, 280, 70, False, True),
    # 115: *Continua…
    (10, "DJBJournalingFont", 28, [0,0,0], 179, 13395, 443, 64, False, False)
]

assert len(items_meta) == 115, f"Meta items count {len(items_meta)} != 115"

plan_67 = {}
for idx, (p, font, size, col, x, y, w, h, is_upper, is_just) in enumerate(items_meta):
    if p not in plan_67:
        plan_67[p] = []
    text_content = txt_lines[idx]
    plan_67[p].append({
        "text": text_content,
        "font": font,
        "size": size,
        "color": col,
        "x": x,
        "y": y,
        "w": w,
        "h": h,
        "is_uppercase": is_upper,
        "is_just110": is_just
    })

if __name__ == '__main__':
    out_jsx = r'E:\Scan\Verdinha\guerra dos corpos\67\letreirar_67.jsx'
    create_chapter_jsx(67, plan_67, out_jsx)
    print("Cap 67 JSX successfully created!")
