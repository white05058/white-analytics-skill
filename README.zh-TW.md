# White Analytics Skill

[English](README.md) | [简体中文](README.zh-CN.md)

這是一個用於運動數據分析、AI 學習與勝率系統維護的 Codex Skill。

本 Skill 適合維護以 Python、FastAPI、SQLite、前端 HTML/CSS/JavaScript、DeepSeek 學習、推薦安全閘與桌面版封裝組成的 MLB/NBA 勝率分析專案。

## 這個 Skill 能做什麼

- 修改前先讀取專案交接文件，避免重複踩坑。
- 協助檢查 MLB/NBA 預測邏輯、信心等級、Edge、EV 與投注等級規則。
- 保護開賽前分析快照，避免賽後資料覆蓋歷史推薦。
- 指引 DeepSeek 學習整合，但不讓 AI 直接覆蓋主模型。
- 記錄高信心與可投注推薦的安全閘規則。
- 提供後端、前端 JavaScript、DeepSeek 與服務健康狀態的驗證流程。
- 內建安全的專案健康檢查腳本，只檢查關鍵檔案與資料庫統計，不輸出機密。

## 主要能力

| 區域 | 能力 |
| --- | --- |
| 主模型 | 檢查勝率、信心、Edge、EV 與推薦邏輯 |
| 快照鎖定 | 保留最後一次開賽前分析快照 |
| 安全閘 | 降級高風險的高信心可投注推薦 |
| DeepSeek 學習 | 追蹤賽後歸因、偏差類型、模型用量與 Token 成本 |
| 智能引擎 | 以樣本數、穩定性與回滾規則限制本地校正 |
| 後台管理 | 維護最高權限控制、維護模式與 DeepSeek 設定 |
| 即時比分 | 將比分更新與預測重算分開處理 |
| 桌面版 | 網頁版穩定後同步桌面版行為 |
| 文件交接 | 保持交接檔、功能總覽與邏輯整理一致 |

## 安裝方式

把這個 repository clone 到你的 Codex skills 資料夾：

```powershell
git clone https://github.com/white05058/white-analytics-skill.git "$env:USERPROFILE\.codex\skills\white-analytics-skill"
```

預期結構：

```text
.codex
└─ skills
   └─ white-analytics-skill
      ├─ SKILL.md
      ├─ agents
      ├─ references
      └─ scripts
```

## 使用方式

請 Codex 使用這個 Skill：

```text
Use $white-analytics-skill to inspect my MLB/NBA win-rate analysis project and verify the model safety rules.
```

範例任務：

- 檢查高信心推薦為什麼表現變差。
- 檢查 DeepSeek 學習與 Token 紀錄邏輯。
- 確認賽後分析不會覆蓋開賽前快照。
- 安全地新增最高權限專用按鈕或設定。
- 部署前執行專案健康檢查。

## 內含檔案

```text
SKILL.md
agents/openai.yaml
references/deepseek-and-ai.md
references/model-and-snapshots.md
references/project-map.md
references/validation.md
scripts/project_health.py
```

## 健康檢查腳本

執行：

```powershell
python .\scripts\project_health.py "D:\專案\MLB"
```

腳本會輸出安全的專案快照：

- 重要檔案是否存在。
- SQLite journal mode。
- 指定資料表筆數。
- 建議驗證命令。

它不會輸出 API Key、密碼或使用者機密。

## 安全提醒

不要公開：

- `.env`
- API Key
- 管理員密碼
- SQLite 資料庫檔案
- `*.sqlite3-wal`
- `*.sqlite3-shm`
- logs
- 私人截圖
- build/dist 輸出

這個 Skill 是系統維護與模型安全輔助工具，不保證投注結果，也不應被視為財務建議。
