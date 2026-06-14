def has_cycle(graph: dict[str, list[str]]) -> bool:
    visitados = set()
    caminho_atual = set()

    def dfs(node: str) -> bool:
        if node in caminho_atual:
            return True

        if node in visitados:
            return False

        caminho_atual.add(node)

        for vizinhos in graph.get(node, []):
            if dfs(vizinhos):
                return True

        caminho_atual.remove(node)
        visitados.add(node)

        return False

    for node in graph:
        if node not in visitados:
            if dfs(node):
                return True

    return False
