import random

# ---------------- Naive String Matching ----------------
def naive_search(text, pattern):
    n, m = len(text), len(pattern)

    if m > n:
        return [], 0

    matches = []
    comparisons = 0

    for i in range(n - m + 1):
        j = 0
        while j < m:
            comparisons += 1
            if text[i + j] != pattern[j]:
                break
            j += 1

        if j == m:
            matches.append(i)

    return matches, comparisons


# ---------------- KMP Algorithm ----------------
def compute_lps(pattern):
    m = len(pattern)
    lps = [0] * m

    length = 0
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):
    n, m = len(text), len(pattern)

    if m > n:
        return [], 0

    lps = compute_lps(pattern)

    matches = []
    comparisons = 0

    i = 0  # index for text
    j = 0  # index for pattern

    while i < n:
        comparisons += 1

        if text[i] == pattern[j]:
            i += 1
            j += 1

            if j == m:
                matches.append(i - j)
                j = lps[j - 1]

        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return matches, comparisons


# ---------------- Rabin-Karp Algorithm ----------------
def rabin_karp(text, pattern, q=101):
    n, m = len(text), len(pattern)

    if m > n:
        return [], 0

    d = 256
    h = pow(d, m - 1, q)

    p_hash = 0
    t_hash = 0

    matches = []
    comparisons = 0

    # Initial hash values
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q

    # Slide pattern over text
    for s in range(n - m + 1):

        if p_hash == t_hash:
            for k in range(m):
                comparisons += 1

                if text[s + k] != pattern[k]:
                    break
            else:
                matches.append(s)

        # Calculate next window hash
        if s < n - m:
            t_hash = (
                d * (t_hash - ord(text[s]) * h)
                + ord(text[s + m])
            ) % q

            if t_hash < 0:
                t_hash += q

    return matches, comparisons


# ---------------- Main Program ----------------
def main():
    # Example test
    text = "AABAACAADAABAABA"
    pattern = "AABA"

    print("Text    :", text)
    print("Pattern :", pattern)

    m1, c1 = naive_search(text, pattern)
    m2, c2 = kmp_search(text, pattern)
    m3, c3 = rabin_karp(text, pattern)

    print("\nResults:")
    print(f"Naive Search : Matches = {m1}, Comparisons = {c1}")
    print(f"KMP Search   : Matches = {m2}, Comparisons = {c2}")
    print(f"Rabin-Karp   : Matches = {m3}, Comparisons = {c3}")

    # Performance Comparison
    print("\nPerformance Comparison on 10,000-character Text")

    text_large = ''.join(random.choices('ABCD', k=10000))

    patterns = [
        "ABCDE",
        "ABCDABCDAB",
        "ABCDABCDABCDABCDABCD",
        "ABCD" * 12 + "AB"
    ]

    print("\n{:<15} {:>12} {:>12} {:>12}".format(
        "Pattern Length", "Naive", "KMP", "Rabin-Karp"))
    print("-" * 55)

    for p in patterns:
        _, c1 = naive_search(text_large, p)
        _, c2 = kmp_search(text_large, p)
        _, c3 = rabin_karp(text_large, p)

        print("{:<15} {:>12} {:>12} {:>12}".format(
            len(p), c1, c2, c3))


if __name__ == "__main__":
    main()
