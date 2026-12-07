# 真實校園實景重建案例研究與設計結論

核心結論：GLB 只是近景與互動發布格式，不能單獨產生實景。採混合架構：UAV／地面 photogrammetry 或 3DGS 作大範圍實景底座；清理後 GLB／BIM 作重要建築、完整室內、碰撞與互動；skinned GLB 作玩家與 NPC。

研究依據包括 FudanCampus、LSU Patrick F. Taylor Hall、UC Berkeley Campus Digital Twin、蘭州交通大學、BYU reality modeling、yunshang-campus 與數字綿城。共同方法是多來源採集、地理對位、逐區塊處理、LOD／串流、獨立碰撞、實景清理與人工驗收。

## 禁止的替代

- 將程序化方盒匯出 GLB 後稱為實景。
- 使用通用校園資產冒充特定真實校園。
- 用 photogrammetry／3DGS 高密 mesh 直接作角色碰撞與室內語意。
- 沒有照片、掃描、BIM、GCP 或測量資料仍宣稱真實校園。
