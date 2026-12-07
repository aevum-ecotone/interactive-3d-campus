# 混合實景垂直切片效能預算

Desktop：1080p、DPR ≤1.25、p95 ≥45 FPS；整合 GPU：720p、p95 ≥30 FPS。首次可操作 ≤8 s/50 Mbps，入口到室內串流 ≤3 s。

Reality base 起始必要區域 ≤35 MB；80 m 半徑高細節 working set ≤220 MB；chunk 目標 1–4 MB。代表建築 exterior LOD0 ≤40 MB，入口／大廳 zone ≤25 MB，單一 interior zone ≤35 MB。室外可視三角形 ≤3.5M、室內 ≤2M；draw calls 室外 ≤1200、室內 ≤900。

玩家 GLB LOD0 ≤25 MB、≤120k triangles；NPC ≤80k，遠景 ≤12k。同時全品質 skinned characters ≤8。KTX2 mandatory；角色物理、門、電梯與 NPC/navmesh 合計 p95 ≤3 ms。
