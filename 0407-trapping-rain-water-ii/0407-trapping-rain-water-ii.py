import heapq


class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:
        if not heightMap or len(heightMap) < 3 or len(heightMap[0]) < 3:
            return 0

        m, n = len(heightMap), len(heightMap[0])
        visited = [[False] * n for _ in range(m)]
        heap: list[tuple[int, int, int]] = []  # (effective_boundary_height, r, c)

        # Seed the min-heap with all outer boundary cells
        for r in range(m):
            for c in (0, n - 1):
                if not visited[r][c]:
                    visited[r][c] = True
                    heapq.heappush(heap, (heightMap[r][c], r, c))

        for c in range(n):
            for r in (0, m - 1):
                if not visited[r][c]:
                    visited[r][c] = True
                    heapq.heappush(heap, (heightMap[r][c], r, c))

        water = 0
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        while heap:
            wall_height, r, c = heapq.heappop(heap)

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    neighbor_height = heightMap[nr][nc]

                    # Water level at (nr, nc) is capped by the lowest enclosing wall reached so far
                    if wall_height > neighbor_height:
                        water += wall_height - neighbor_height

                    # The new boundary height becomes max(wall_height, neighbor_height)
                    heapq.heappush(heap, (max(wall_height, neighbor_height), nr, nc))

        return water