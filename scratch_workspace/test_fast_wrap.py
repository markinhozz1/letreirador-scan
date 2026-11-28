def fast_wrap_balloon(text, max_chars_middle=22):
    words = text.strip().split()
    if not words:
        return ""
    if len(words) <= 3 and len(text) < max_chars_middle:
        return text

    total_chars = sum(len(w) for w in words) + len(words) - 1
    target_lines = max(2, round(total_chars / (max_chars_middle * 0.75)))
    
    # Calculate target character budget for each line according to ellipse
    coeffs = []
    for i in range(target_lines):
        y = -0.85 + (1.7 * (i + 0.5) / target_lines)
        coeffs.append(max(0.45, (1.0 - y * y) ** 0.5))
    
    max_c = max(coeffs)
    budgets = [round(max_chars_middle * (c / max_c)) for c in coeffs]
    
    # Greedy/Optimal partition using simple DP:
    # dp(word_idx, line_idx) -> best split
    memo = {}
    def solve(w_idx, l_idx):
        if w_idx == len(words) and l_idx == target_lines:
            return 0, []
        if w_idx == len(words) or l_idx == target_lines:
            return float('inf'), []
        
        state = (w_idx, l_idx)
        if state in memo:
            return memo[state]
            
        target_budget = budgets[l_idx]
        best_cost = float('inf')
        best_lines = []
        
        curr_words = []
        curr_len = 0
        for next_w in range(w_idx, len(words)):
            w = words[next_w]
            new_len = curr_len + len(w) + (1 if curr_words else 0)
            curr_words.append(w)
            curr_len = new_len
            
            # Line penalty
            diff = abs(curr_len - target_budget)
            penalty = diff * diff
            if curr_len > target_budget * 1.25:
                penalty += (curr_len - target_budget) * 20
            if len(curr_words) == 1 and len(words) > 4:
                penalty += 80
            last_w = curr_words[-1].lower()
            if last_w in ['o', 'a', 'os', 'as', 'um', 'uma', 'de', 'do', 'da', 'dos', 'das', 'em', 'no', 'na', 'com', 'por', 'pra', 'e', 'que', 'se']:
                penalty += 35
                
            rem_cost, rem_lines = solve(next_w + 1, l_idx + 1)
            total = penalty + rem_cost
            if total < best_cost:
                best_cost = total
                best_lines = [" ".join(curr_words)] + rem_lines
                
        memo[state] = (best_cost, best_lines)
        return memo[state]

    _, lines = solve(0, 0)
    if not lines:
        # Fallback simple wrap
        lines = []
        cur = []
        cur_l = 0
        for w in words:
            if cur_l + len(w) + 1 > max_chars_middle and cur:
                lines.append(" ".join(cur))
                cur = [w]
                cur_l = len(w)
            else:
                cur.append(w)
                cur_l += len(w) + 1
        if cur:
            lines.append(" ".join(cur))
            
    return "\r".join(lines)

# Test speed on long 38-word speech
sample = "Como o senhor deve ter ouvido do relatório do irmão sênior depois da nossa missão ao Culto Demoníaco… O Culto de Sangue manipulou o Culto Demoníaco no passado e causou um banho de sangue em nossa seita…"
import time
t0 = time.time()
wrapped = fast_wrap_balloon(sample, max_chars_middle=26)
t1 = time.time()
print(f"Time taken: {(t1-t0)*1000:.2f}ms")
print("Wrapped:")
for l in wrapped.split('\r'):
    print(f"  | {l.center(32)} |")
