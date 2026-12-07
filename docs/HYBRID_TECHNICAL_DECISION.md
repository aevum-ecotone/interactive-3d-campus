# ADR-001：實景底座 + GLB/BIM 互動層 + 骨架角色

狀態：Accepted；垂直切片仍 data-blocked。

- Layer A：UAV/ground photogrammetry → 3D Tiles，或 3DGS → Streamed SOG，負責外部照片級外觀與地形。
- Layer B：清理後 GLB/BIM／依真實資料重建，負責近景建築、完整室內、門、樓梯、電梯、collision、navmesh 與語意。
- Layer C：skinned GLB 玩家、NPC、家具、設備與營運資料。

Runtime：TypeScript/Vite、Three.js、Rapier 3D、three-mesh-bvh、Recast navmesh，以及 CesiumJS 或 PlayCanvas reality adapter。所有層使用同一 authoritative CRS → local ENU 轉換，室內外不得傳送到不同座標。

沒有可追溯真實資料不開始實景建模；沒有地理對位不整合；沒有 collision/navmesh 不宣告可玩；沒有合法角色 clips 不宣告真人完成；代表切片未通過前不擴充第二棟建築。
