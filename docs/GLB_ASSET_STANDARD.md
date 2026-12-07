# GLB Asset Standard

正式資產採 glTF 2.0／GLB，單位公尺、Y-up、local ENU。GLB 只用於清理後建築近景、完整室內、角色、家具、互動物件與 collision proxy；大範圍實景使用 3D Tiles 或 Streamed SOG。

每個資產必須有 source、license、SHA-256、CRS transform、LOD、PBR/KTX2、collision、animations 和 reviewer。角色需 humanoid skeleton，必要 clips：Idle、Walk、Run、TurnLeft、TurnRight、StairsUp、StairsDown、DoorInteract、ElevatorInteract。

材質採 metallic-roughness PBR；Base Color/Emissive 為 sRGB，Normal/ORM 為 linear；KTX2 ETC1S 用於低頻貼圖、UASTC 用於 normal/mask/signage。Meshopt 優先用於動畫與一般資產；Draco 僅用於量測證明有利的靜態幾何。

Render mesh 不可作動態 collider。門、電梯使用 kinematic collider；樓梯保留真實 tread 並另有 traversal collision。缺少正式資產時顯示錯誤，不可載入舊程序化方盒 fallback。
