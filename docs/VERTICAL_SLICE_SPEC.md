# 實景校園代表性垂直切片規格

狀態：Data-blocked。尚未收到真實校園照片、掃描、GCP 或 BIM，因此不能開始正式視覺資產製作。

## 範圍

### 戶外
- 具可辨識真實材質與地理對位的校門及警衛室。
- 約 150–250 m 校園道路、人行道、路緣、斑馬線、排水、植栽、路燈、指標與停車。
- 道路以 UAV/ground capture reality base 為主，近景路緣、門檻、階梯及互動件使用 clean mesh。

### 代表建築
- 一棟由校方選定且可提供外觀及室內資料的真實建築。
- 完整 exterior shell、真實入口及 blending mask，不使用通用 facade。
- 一樓大廳、完整走廊、廁所／消防／標示、樓梯間。
- 二樓一段走廊及一間完整教室／專業空間。
- 門窗、牆厚、天花、地板、燈具、設備及家具依掃描、照片或 BIM 建立。

### 角色與活動
- 一名正式玩家角色及至少三種 NPC 外觀。
- 玩家 clips：Idle、Walk、Run、Turn、StairsUp/Down、DoorInteract。
- NPC：巡走、等待、短暫交談或排隊；使用 navmesh 與局部避讓。

## 必走流程

1. 校門生成並顯示資料版本與場景串流狀態。
2. 第三人稱控制角色沿實景道路前進。
3. 第一／第三人稱切換，相機不穿牆或地面。
4. 走近代表建築時串流高 LOD 與室內入口區。
5. 角色推開實體門，碰撞狀態同步改變。
6. 不換座標、不黑屏傳送，直接進入大廳及走廊。
7. 進入已完整布置的一樓房間並與導覽點互動。
8. 實際走樓梯至二樓；腳步、動畫、角色高度與碰撞一致。
9. 進入完整教室／專業空間，查看中英文資訊並播放同語言 TTS。
10. 原路返回戶外；串流卸載不影響碰撞或角色狀態。

## 空間連續性驗證

- 世界座標時間序列無瞬間大於 2 m 的未授權跳變。
- 入口前後使用相同 ENU world frame。
- photogrammetry/3DGS 與 GLB 銜接處位置誤差 ≤ 5 cm（垂直切片近景）；遠景可另訂。
- 樓層 finished floor、高程、樓梯起迄及門檻誤差符合測量報告。

## 資產交付

- Reality base：3D Tiles 或 Streamed SOG，含 source manifest、LOD/chunk metadata。
- Representative building：exterior GLB LOD0–2、interior GLB per zone、collision GLB、navmesh、semantic JSON。
- Character：skinned GLB LOD0–2、required clips、license record。
- PBR：KTX2/Basis textures、material report、texture source/license。
- QA：screenshots, walkthrough video, GCP residual report, glTF inspect report, browser performance trace。

## Go／No-Go

第二棟建築只有在此垂直切片同時通過視覺、空間、遊戲性、效能、授權及人工 walkthrough review 後才可啟動。
