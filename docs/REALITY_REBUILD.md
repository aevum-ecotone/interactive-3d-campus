# Legacy systems-prototype 重構紀錄

> Superseded by `HYBRID_TECHNICAL_DECISION.md`. 本文件保留舊系統原型的決策歷史，不應用來啟動正式實景資產製作。

## 結論先行

單一 HTML、原生 WebGL、零外部資產可以驗證控制、碰撞、連續世界、門、樓梯、NPC 狀態機與導覽整合；但無法在合理成本內交付可信的真人、自然骨架動畫、材質豐富的十棟完整建築與高擬真校園。正式方案因此調整為「資料與資產管線化的 Web 遊戲專案」，不再把程序化幾何人偶或空房視為完成資產。

目前 repository 中的單檔版本保留為 systems prototype 與資料／互動驗證器。正式實境版本須在後續里程碑導入下列結構。

## 正式技術方案

### Runtime
- Three.js：場景、PBR、骨架動畫、glTF、LOD、陰影與後製。
- Rapier 3D：character controller、capsule cast、碰撞、重力、地面偵測、階梯與坡度。
- three-mesh-bvh：靜態建築碰撞加速與相機遮擋測試。
- Vite + TypeScript：模組、建置、程式碼分割與資產雜湊。
- XState 或明確有限狀態機：玩家、門、電梯、NPC 與導覽狀態。

### Asset pipeline
- Blender 為建築、室內、人物與動畫的來源檔。
- glTF/GLB 為正式 Web runtime 交付格式；使用 glTF Transform 進行 meshopt／Draco、KTX2、材質與 LOD 最佳化。
- 角色必須採可合法再散布、具完整授權紀錄的 humanoid；動畫需同一骨架或透過 Blender 重定向。
- 每項資產在 `assets/manifest.json` 記錄來源、作者、授權、修改、面數、材質、貼圖尺寸、LOD 與碰撞代理。

### World organization
- 校園使用公尺制、Y-up、統一世界座標。
- 戶外與室內保持同一座標；建築按 cell/zone 串流，不使用點擊後切換到原點。
- 每棟建築包含 render mesh、simplified collider、navigation data、door/elevator/stair anchors、audio zones 與 guide points。
- 玩家與 NPC 共用 navmesh／路網；互動物件使用 stable entity ID。

## 里程碑

### M0 — 驗收與架構（本次完成）
- 建立 `REALITY_ACCEPTANCE.md`。
- 停止使用 viewer 測試作為實境完成證據。
- 定義正式 runtime、資產、授權、世界座標與驗證策略。

### M1 — Systems prototype（本次實作目標）
- 校門生成、WASD、滑鼠視角、跑步、重力、地面偵測與碰撞。
- 第一／第三人稱切換及相機跟隨。
- 同一座標中的校門到行政大樓門廳、走廊、樓梯與二樓垂直切片。
- 可互動門、樓梯地面高度、導覽點及移動 NPC。
- 雙語提示與 TTS 沿用探索狀態。
- 使用開發用 articulated mannequin；明確標示不通過 A1 視覺驗收。

### M2 — Asset-backed vertical slice（未完成，正式視覺最低門檻）
- 導入具授權 humanoid、idle/walk/run/turn/stairs/door 動畫。
- 行政大樓完整 PBR 外觀與至少兩層完整室內。
- 使用 Rapier character controller 與 BVH。
- 完整錄製 G 節流程並通過視覺審查。

### M3 — 十棟建築（未完成）
- 逐棟完成外觀、所有宣告樓層、用途空間、設備、消防、標示、LOD、碰撞與導覽。
- 每棟需個別 architectural review 與 walkthrough 測試。

### M4 — 校園營運與 NPC（未完成）
- Navmesh、避讓、排隊、交談、用餐、閱讀、運動及時段排程。
- 音訊環境、環境光探針、天候、進階效能與無障礙路線。

## 資產取得閘門

本執行環境目前無法從 npm/CDN/GitHub 下載 runtime 套件或經授權資產，也沒有使用者提供的 BIM、CAD、照片、材質或角色檔。因此本次不能誠實完成 M2–M4。任何人若要將狀態升級為「實境完成」，必須先提供或核准：

1. 角色模型與動畫的來源及再散布授權。
2. 校園總圖、建築圖、樓層圖、立面、照片或 BIM/CAD。
3. 材質與 HDRI 的授權來源。
4. 真實空間中不可公開資料的遮蔽與安全規則。
5. npm 安裝或已 vendored runtime 依賴。

## 不再接受的完成證據

- 幾何數量、房間卡片數量或「按鈕可點」本身。
- 點擊建築後切換到另一個局部座標場景。
- 以 box/capsule 人偶宣稱真人角色完成。
- 只有 AABB 點擊測試而沒有角色連續行走、碰撞與重力。
- 用同一室內平面複製到十棟建築。
