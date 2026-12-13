from collections import defaultdict
from pathlib import Path
import time

def load_fragments(file_path : str)->list[str]:
    text = Path(file_path).read_text(encoding="utf-8")

    tokens = text.split("\n")
    return [t.strip() for t in tokens if t.strip()]

def build_graph(fragments: list[str]) -> dict[ int, list[int]]:
    starts_with: dict[str, list[int]] = defaultdict(list)
    for idx, frag in enumerate(fragments):
        starts_with[frag[:2]].append(idx)

    adj: dict[int, list[int]] = {i: [] for i in range(len(fragments))}
    for i, frag in enumerate(fragments):
        suffix = frag[-2:]
        for j in starts_with.get(suffix, []):
            if i != j:
                adj[i].append(j)
    return adj

def find_longest_chain(fragments: list[str]) -> list[int]:
    n = len(fragments)
    if n == 0:
        return []

    adj = build_graph(fragments)

    for u in adj:
        adj[u].sort(key=lambda v: len(adj[v]), reverse=True)

    best_path: list[int] = []
    current_path: list[int] = []
    visited = [False] * n

    def dfs(u: int) -> None:
        nonlocal best_path
        current_path.append(u)
        visited[u] = True
        if len(current_path) > len(best_path):
            best_path = current_path.copy()
        for v in adj[u]:
            if not visited[v]:
                dfs(v)
        visited[u] = False
        current_path.pop()
    start_nodes = sorted(range(n), key=lambda i: len(adj[i]), reverse=True)
    for start in start_nodes:
        if not adj[start] and best_path:
            continue
        dfs(start)

    return best_path

def format_sequence(fragments: list[str], indices: list[int]) -> str:
    if not indices:
        return ""
    result = fragments[indices[0]]
    for idx in indices[1:]:
        frag = fragments[idx]
        if len(result) >= 2 and len(frag) >= 2 and result[-2:] == frag[:2]:
            result += frag[2:]
        else:
            result += frag
    return result

def main() -> None:
    file_path = "main_test"
    start_time = time.perf_counter()

    fragments = load_fragments(file_path)
    best_indices = find_longest_chain(fragments)
    sequence = format_sequence(fragments, best_indices)

    elapsed = time.perf_counter() - start_time
    print(f"Кількість фрагментів у файлі: {len(fragments)}")
    print(f"Довжина найкращого ланцюжка: {len(best_indices)}")
    print("\nЛанцюжок фрагментів:")
    print(" & ".join(fragments[i] for i in best_indices))
    print("\nПідсумкова послідовність:")
    print(sequence)





if __name__ == "__main__":
    main()