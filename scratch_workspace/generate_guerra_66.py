import os, sys
sys.path.append(r'C:\Users\Mark\.gemini\antigravity\brain\83c8d1c5-f1d6-45cd-a832-e0b1b6d7612e\scratch')
from build_guerra_common import create_chapter_jsx

# Load exact lines from txt
with open(r'E:\Scan\Verdinha\guerra dos corpos\66\Cap. 66- Mysphinx.txt', encoding='utf-8-sig') as f:
    txt_lines = [l.strip() for l in f if l.strip()]

assert len(txt_lines) == 97, f"Expected 97 lines, got {len(txt_lines)}"

items_meta = [
    # Page 1 (4 items)
    (1, "SSRosehip-Regular", 36, [0,0,0], 250, 1333, 319, 129, True, False),
    (1, "SSRosehip-Regular", 36, [0,0,0], 228, 5200, 391, 239, True, False),
    (1, "CCOriginStory-Regular", 36, [0,0,0], 365, 11127, 196, 83, False, True),
    (1, "CCOriginStory-Regular", 36, [0,0,0], 557, 11541, 187, 80, False, True),

    # Page 2 (7 items)
    (2, "SSRosehip-Regular", 35, [0,0,0], 151, 7744, 478, 252, True, False),
    (2, "CCOriginStory-Italic", 34, [0,0,0], 377, 8941, 146, 85, False, True),
    (2, "CCOriginStory-Italic", 34, [0,0,0], 152, 9498, 363, 178, False, True),
    (2, "CCOriginStory-Italic", 34, [0,0,0], 117, 11574, 280, 123, False, True),
    (2, "CCOriginStory-Italic", 34, [0,0,0], 368, 11776, 334, 271, False, True),
    (2, "CCOriginStory-Italic", 34, [0,0,0], 268, 12534, 187, 156, False, True),
    (2, "CCOriginStory-Italic", 34, [0,0,0], 200, 13720, 443, 204, False, True),

    # Page 3 (16 items)
    (3, "CCJimLee-BoldItalic", 42, [0,0,0], 196, 155, 481, 185, False, True),
    (3, "CCOriginStory-Regular", 36, [0,0,0], 180, 1679, 362, 226, False, True),
    (3, "CCJimLee-BoldItalic", 42, [0,0,0], 219, 2877, 291, 154, False, True),
    (3, "CCJimLee-BoldItalic", 42, [0,0,0], 353, 3175, 402, 181, False, True),
    (3, "CCOriginStory-Regular", 36, [0,0,0], 84, 3956, 282, 143, False, True),
    (3, "CCOriginStory-Regular", 35, [0,0,0], 290, 4175, 417, 273, False, True),
    (3, "CCJimLee-BoldItalic", 42, [0,0,0], 281, 5561, 386, 161, False, True),
    (3, "CCOriginStory-Regular", 36, [0,0,0], 510, 6871, 96, 43, False, True),
    (3, "CCOriginStory-Regular", 36, [0,0,0], 209, 8232, 366, 166, False, True),
    (3, "CCOriginStory-Regular", 36, [0,0,0], 422, 8944, 234, 81, False, True),
    (3, "CCOriginStory-Regular", 34, [0,0,0], 81, 9966, 460, 250, False, True),
    (3, "CCOriginStory-Regular", 34, [0,0,0], 289, 10294, 482, 314, False, True),
    (3, "CCOriginStory-Regular", 35, [0,0,0], 332, 11972, 354, 279, False, True),
    (3, "CCOriginStory-Regular", 35, [0,0,0], 72, 12766, 434, 192, False, True),
    (3, "CCOriginStory-Regular", 36, [0,0,0], 437, 13075, 278, 131, False, True),
    (3, "CCOriginStory-Regular", 34, [0,0,0], 232, 13839, 435, 341, False, True),

    # Page 4 (8 items)
    (4, "CCOriginStory-Regular", 35, [0,0,0], 354, 128, 376, 181, False, True),
    (4, "CCOriginStory-Regular", 36, [0,0,0], 114, 1100, 283, 131, False, True),
    (4, "CCJimLee-BoldItalic", 44, [0,0,0], 207, 7300, 382, 180, False, True),
    (4, "CCOriginStory-Regular", 35, [0,0,0], 53, 8875, 405, 260, False, True),
    (4, "CCOriginStory-Regular", 36, [0,0,0], 412, 9182, 341, 185, False, True),
    (4, "CCOriginStory-Italic", 34, [0,0,0], 277, 11139, 262, 84, False, True),
    (4, "CCOriginStory-Regular", 36, [0,0,0], 144, 12706, 480, 190, False, True),
    (4, "CCJimLee-BoldItalic", 44, [0,0,0], 199, 13548, 372, 77, False, True),

    # Page 5 (10 items)
    (5, "CCJimLee-BoldItalic", 38, [0,0,0], 242, 843, 378, 233, False, True),
    (5, "CCOriginStory-Regular", 36, [0,0,0], 149, 1575, 442, 235, False, True),
    (5, "CCOriginStory-Regular", 36, [0,0,0], 376, 2651, 310, 211, False, True),
    (5, "CCOriginStory-Italic", 34, [0,0,0], 173, 4708, 238, 85, False, True),
    (5, "CCOriginStory-Italic", 34, [0,0,0], 280, 6611, 301, 150, False, True),
    (5, "CCOriginStory-Italic", 34, [0,0,0], 196, 8379, 442, 191, False, True),
    (5, "CCOriginStory-Italic", 34, [0,0,0], 67, 9171, 351, 172, False, True),
    (5, "CCOriginStory-Italic", 34, [0,0,0], 349, 9450, 389, 184, False, True),
    (5, "CCOriginStory-Italic", 34, [0,0,0], 270, 10563, 262, 81, False, True),
    (5, "CCOriginStory-Italic", 34, [0,0,0], 163, 11259, 496, 244, False, True),

    # Page 6 (11 items)
    (6, "CCOriginStory-Italic", 34, [0,0,0], 115, 12058, 411, 178, False, True),
    (6, "CCOriginStory-Italic", 35, [0,0,0], 264, 13295, 340, 170, False, True),
    (6, "CCOriginStory-Regular", 36, [0,0,0], 213, 4000, 389, 200, False, True),
    (6, "CCOriginStory-Regular", 36, [0,0,0], 292, 4822, 250, 110, False, True),
    (6, "CCOriginStory-Regular", 36, [0,0,0], 125, 6420, 313, 87, False, True),
    (6, "CCOriginStory-Regular", 36, [0,0,0], 354, 6634, 279, 150, False, True),
    (6, "CCOriginStory-Italic", 34, [0,0,0], 225, 8342, 330, 187, False, True),
    (6, "CCOriginStory-Italic", 34, [0,0,0], 233, 9471, 347, 223, False, True),
    (6, "CCOriginStory-Regular", 36, [0,0,0], 140, 11591, 532, 240, False, True),
    (6, "CCOriginStory-Regular", 36, [0,0,0], 191, 13252, 321, 80, False, True),
    (6, "CCOriginStory-Regular", 36, [0,0,0], 209, 14347, 419, 93, False, True),

    # Page 7 (8 items)
    (7, "CCOriginStory-Regular", 36, [0,0,0], 278, 6647, 223, 109, False, True),
    (7, "CCOriginStory-Regular", 36, [0,0,0], 188, 8171, 421, 200, False, True),
    (7, "CCOriginStory-Regular", 36, [0,0,0], 83, 10078, 345, 206, False, True),
    (7, "CCOriginStory-Regular", 34, [0,0,0], 284, 10686, 390, 215, False, True),
    (7, "CCOriginStory-Regular", 34, [0,0,0], 454, 11055, 285, 171, False, True),
    (7, "CDXAmraam-Regular", 34, [0,0,0], 116, 11465, 218, 136, False, True),
    (7, "CCOriginStory-Regular", 35, [0,0,0], 209, 12925, 415, 260, False, True),
    (7, "CCOriginStory-Regular", 36, [0,0,0], 276, 14235, 229, 154, False, True),

    # Page 8 (15 items)
    (8, "CCOriginStory-Regular", 36, [0,0,0], 62, 560, 351, 180, False, True),
    (8, "CCOriginStory-Regular", 35, [0,0,0], 402, 796, 321, 229, False, True),
    (8, "CCOriginStory-Regular", 36, [0,0,0], 114, 1963, 301, 73, False, True),
    (8, "CCOriginStory-Regular", 35, [0,0,0], 78, 2530, 419, 210, False, True),
    (8, "CCOriginStory-Regular", 35, [0,0,0], 350, 3590, 350, 220, False, True),
    (8, "CCOriginStory-Regular", 35, [0,0,0], 113, 4190, 319, 230, False, True),
    (8, "CCOriginStory-Regular", 36, [0,0,0], 372, 5314, 338, 163, False, True),
    (8, "CCOriginStory-Regular", 36, [0,0,0], 210, 6964, 279, 173, False, True),
    (8, "CCOriginStory-Regular", 36, [0,0,0], 448, 7219, 212, 75, False, True),
    (8, "CCOriginStory-Regular", 36, [0,0,0], 193, 9372, 295, 134, False, True),
    (8, "CCOriginStory-Regular", 36, [0,0,0], 60, 10649, 345, 132, False, True),
    (8, "CCOriginStory-Regular", 35, [0,0,0], 342, 12091, 399, 196, False, True),
    (8, "CCOriginStory-Regular", 34, [0,0,0], 108, 12952, 410, 244, False, True),
    (8, "CCOriginStory-Regular", 35, [0,0,0], 101, 14133, 387, 170, False, True),
    (8, "CCOriginStory-Regular", 35, [0,0,0], 351, 14458, 359, 166, False, True),

    # Page 9 (13 items)
    (9, "CCOriginStory-Regular", 35, [0,0,0], 144, 137, 277, 201, False, True),
    (9, "DJBJournalingFont", 28, [0,0,0], 650, 900, 130, 80, False, False),
    (9, "CCOriginStory-Regular", 35, [0,0,0], 83, 1527, 368, 289, False, True),
    (9, "CCOriginStory-Regular", 35, [0,0,0], 95, 2887, 429, 185, False, True),
    (9, "CCOriginStory-Regular", 35, [0,0,0], 393, 3208, 328, 214, False, True),
    (9, "CCOriginStory-Regular", 34, [0,0,0], 90, 4775, 354, 218, False, True),
    (9, "CCOriginStory-Regular", 35, [0,0,0], 414, 5051, 267, 142, False, True),
    (9, "CCOriginStory-Regular", 35, [0,0,0], 140, 5687, 394, 255, False, True),
    (9, "CCOriginStory-Regular", 35, [0,0,0], 331, 6900, 396, 181, False, True),
    (9, "CCOriginStory-Regular", 35, [0,0,0], 163, 7651, 310, 188, False, True),
    (9, "CCOriginStory-Regular", 35, [0,0,0], 352, 8555, 339, 160, False, True),
    (9, "CCOriginStory-Regular", 35, [0,0,0], 286, 10005, 385, 265, False, True),
    (9, "CCOriginStory-Regular", 36, [0,0,0], 269, 13159, 275, 163, False, True),

    # Page 10 (5 items)
    (10, "CCOriginStory-Italic", 34, [0,0,0], 96, 938, 626, 520, False, True),
    (10, "CCOriginStory-Regular", 34, [0,0,0], 182, 3620, 440, 270, False, True),
    (10, "CCOriginStory-Regular", 35, [0,0,0], 303, 4912, 443, 254, False, True),
    (10, "CCOriginStory-Regular", 36, [0,0,0], 191, 5714, 364, 250, False, True),
    (10, "CCOriginStory-Regular", 36, [0,0,0], 200, 7998, 399, 400, False, True)
]

assert len(items_meta) == 97, f"Meta items count {len(items_meta)} != 97"

plan_66 = {}
for idx, (p, font, size, col, x, y, w, h, is_upper, is_just) in enumerate(items_meta):
    if p not in plan_66:
        plan_66[p] = []
    text_content = txt_lines[idx]
    plan_66[p].append({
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
    out_jsx = r'E:\Scan\Verdinha\guerra dos corpos\66\letreirar_66.jsx'
    create_chapter_jsx(66, plan_66, out_jsx)
    print("Cap 66 JSX successfully created!")
