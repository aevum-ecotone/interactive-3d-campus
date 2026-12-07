# Legacy systems prototype 實作狀態

> 此文件記錄已移至 `legacy/procedural-prototype` 的舊系統切片。它不再代表產品完成度。正式狀態以 `assets/manifests/campus-assets.json` 與混合實景文件為準；目前為 `data-blocked`。

更新分支：`reality-campus-rebuild`

## 已實作且已自動驗證

### 連續世界垂直切片
- 玩家在南側校門以世界座標 `(0, 0.22, -64)` 生成。
- W/A/S/D 移動、Shift 跑步、Space 跳躍、滑鼠視角、C 第一／第三人稱切換。
- 固定時間物理更新；重力、地面偵測、角色半徑與 X/Z 碰撞。
- 第三人稱跟隨及第一人稱頭部高度鏡頭。
- 校門到行政大樓沿戶外世界座標連續移動。
- 行政大樓入口門有關閉碰撞、E 互動、鉸鏈開啟動畫及開啟後通行。
- 行政大樓門廳、走廊、辦公家具、消防箱、飲水設備、出口標示、實體樓梯與二樓存在於相同世界座標。
- 樓梯地面高度連續變化；測試確認玩家由 `Y=0.22` 走到 `Y=4.22`，沒有按鈕切換場景。
- 二樓導覽點可互動並連動既有中英文 TTS 控制。
- 可沿樓梯返回一樓並由同一扇門離開建築。

### 玩家與 NPC 系統
- 開發用 articulated mannequin 具 pelvis、torso、chest、neck、head、左右 upper/lower arms、hands、upper/lower legs、feet。
- 行走／跑步時以步態相位驅動四肢擺動、身體 bob 與朝向。
- 四名 NPC 以路徑、速度、方向及步態持續巡走。
- 角色與 NPC 只在探索模式顯示；地圖展示模式保持可用。

### 可重演驗證
`tests/reality_flow_test.py` 使用相同的 gameplay update、碰撞、門、樓梯與互動函式，固定 60 Hz 步進完整流程：

1. 校門生成。
2. 跑到行政大樓。
3. 驗證關門阻擋。
4. 開門並進入。
5. 經走廊門洞抵達樓梯。
6. 實際提升到二樓高度。
7. 啟動二樓語音導覽點。
8. 下樓並返回戶外。

## 已實作但未達正式視覺驗收

- 開發用角色具有關節與動畫邏輯，但仍由程序化幾何組成，**不通過 `REALITY_ACCEPTANCE.md` A1 真人視覺基準**。
- NPC 會巡走，但仍使用相同開發骨架與簡單路徑，不具 navmesh 避讓、交談、排隊或完整校園活動。
- 行政大樓連續室內目前是兩層 systems slice，家具與設備可辨識，但未達資產式 PBR 建築品質。
- 原有十棟建築的點選室內模式仍保留作資料驗證器；它不算連續世界完成度。

## 未完成，且不得聲稱完成

1. 經合法授權的真人角色網格、完整 humanoid 骨架、動畫重定向與自然 locomotion blend tree。
2. Rapier character controller、capsule cast、斜坡／台階／天花板偵測及第三人稱相機碰撞。
3. 十棟建築所有樓層的資產式完整室內與連續世界連接。
4. 真實材質、KTX2 貼圖、PBR、lightmap、陰影、反射探針與音訊區域。
5. Navmesh NPC、局部避讓、校園活動排程、交談、候車、用餐、閱讀與運動。
6. BIM／CAD／GIS／測量資料及真實校園配置。
7. G 基準要求的人工連續錄影與正式角色／環境視覺審查。

## 為何沒有假裝完成

目前執行環境不能從 npm、CDN 或 GitHub 下載 Three.js、Rapier、BVH、角色、動畫、材質或 HDRI，也沒有使用者提供的 BIM/CAD/照片。以程序化 box/cylinder 繼續擴充只會重複被明確拒絕的低模方向。因此本次把可驗證範圍定義為 **systems prototype**，並將正式資產與 runtime 遷移列為 M2 之後的必要工作，不把現況標成實境校園完整版本。
