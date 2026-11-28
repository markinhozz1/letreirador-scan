def wrap_balloon_text(text, max_chars_middle=22):
    """
    Harmonic balloon wrap algorithm (diamond/ellipse shape).
    Breaks text so middle lines are widest and top/bottom lines are narrower,
    preventing orphan words (widows) and unnatural breaks.
    """
    words = text.strip().split()
    if not words:
        return ""
    if len(words) <= 3 and len(text) < max_chars_middle:
        return text

    total_chars = sum(len(w) for w in words) + len(words) - 1
    
    # Estimate target number of lines based on max_chars_middle
    # In an ellipse, the average line width is ~ 70-80% of the max width.
    target_lines = max(2, round(total_chars / (max_chars_middle * 0.75)))
    
    # Ellipse width coefficients for each line (normalized 0.0 to 1.0)
    # Line at relative position y in [-1, 1] has width sqrt(1 - y^2)
    coeffs = []
    for i in range(target_lines):
        # normalize to [-0.85, 0.85] to keep edges readable
        y = -0.85 + (1.7 * (i + 0.5) / target_lines)
        w_factor = max(0.45, (1.0 - y * y) ** 0.5)
        coeffs.append(w_factor)
    
    # Distribute words into target_lines trying to match the coefficient profile
    best_lines = None
    min_penalty = float('inf')
    
    # Dynamic programming / greedy search for best word split
    def evaluate(split_indices):
        lines = []
        last = 0
        for idx in split_indices:
            lines.append(" ".join(words[last:idx]))
            last = idx
        lines.append(" ".join(words[last:]))
        
        penalty = 0
        max_len = max(len(l) for l in lines)
        if max_len > max_chars_middle * 1.25:
            penalty += 1000 * (max_len - max_chars_middle)
            
        for i, line in enumerate(lines):
            expected_ratio = coeffs[i] / max(coeffs)
            actual_ratio = len(line) / max(1, max_len)
            diff = (actual_ratio - expected_ratio)
            penalty += diff * diff * 50
            # Extra penalty for 1-word lines (orphans)
            if len(line.split()) == 1 and len(words) > 4:
                penalty += 150
            # Extra penalty for ending lines with prepositions/articles
            last_w = line.split()[-1].lower()
            if last_w in ['o', 'a', 'os', 'as', 'um', 'uma', 'de', 'do', 'da', 'dos', 'das', 'em', 'no', 'na', 'nos', 'nas', 'com', 'por', 'pra', 'pro', 'e', 'que', 'se']:
                penalty += 40
        return penalty, lines

    from itertools import combinations
    n_words = len(words)
    if n_words - 1 >= target_lines - 1:
        for cuts in combinations(range(1, n_words), target_lines - 1):
            p, lines = evaluate(cuts)
            if p < min_penalty:
                min_penalty = p
                best_lines = lines
    
    if not best_lines:
        return text
    return "\n".join(best_lines)

# Test with actual texts from 01.psd
samples = [
    "Mestra! Eu cheguei com o Jovem Mestre Lee!",
    "Posso entrar?",
    "Entre, benfeitor!",
    "Esse é o chá Tieguanyin de Anxi.",
    "Eu mesma preparei."
]

print("=== AUTOMATIC HARMONIC WRAP TEST ===")
for s in samples:
    print(f"Original: {s}")
    wrapped = wrap_balloon_text(s, max_chars_middle=22)
    print("Wrapped:")
    for l in wrapped.split('\n'):
        print(f"   | {l.center(24)} |")
    print("-" * 40)
