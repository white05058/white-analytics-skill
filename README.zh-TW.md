# White Analytics Skill

[English](README.md) | [简体中文](README.zh-CN.md)

這是一個用於安全維護整個 `D:\專案` 工作區的 Codex Skill。

它不只服務 MLB。它涵蓋 MLB/NBA 勝率分析、LINE 服務、打卡、排班、派班、短網址、論壇、記帳桌面版、購物車、官網、問題回報、Node/Express/SQLite 網站、DeepSeek 學習、服務啟停腳本，以及可公開上傳 GitHub 的 Skill 文件。

## 這個 Skill 能做什麼

- 修改前先確認真正要處理的專案資料夾。
- 協助讀取交接檔、README、package.json、功能邏輯文件。
- 維護 Python/FastAPI 分析系統與 Node/Express/SQLite 網站。
- 保護 `.env`、API Key、管理員密碼、SQLite 資料內容、logs、私人截圖。
- 指引 DeepSeek 學習與模型安全，不讓 AI 未經樣本門檻直接覆蓋主模型。
- 支援服務啟動/關閉、Cloudflare tunnel、桌面版/Electron、UI 修正、GitHub Skill 發布。
- 內建安全健康檢查腳本，只輸出中繼資訊，不輸出機密。

## 涵蓋範圍

| 區域 | 範例 |
| --- | --- |
| 分析系統 | MLB/NBA 勝率、DeepSeek 學習、快照、安全閘 |
| 網站系統 | LINE、打卡、排班、派班、短網址、論壇、官網、購物車 |
| 桌面版 | 記帳 Electron、MLB 桌面版同步 |
| 資料庫 | SQLite 結構檢查、遷移、備份安全 |
| 維運 | 一鍵啟停、Cloudflare tunnel、port/process 檢查 |
| 發布 | 可公開的 Skill 文件與安全腳本 |

## 安裝方式

把 repository clone 到 Codex skills 資料夾：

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
Use $white-analytics-skill to inspect my D:\專案 workspace and safely update the target project.
```

範例任務：

- 檢查某個 Node/SQLite 網站為什麼變慢。
- 修正 UI 斷版，但不改動功能邏輯。
- 檢查 MLB/NBA 模型安全與 DeepSeek 學習門檻。
- 新增最高權限按鈕並驗證後端權限。
- 整理可公開上傳 GitHub 的 Skill 文件。
- 啟動或關閉服務，同時避免誤殺其他程式。

## 內含檔案

```text
SKILL.md
agents/openai.yaml
references/workspace-projects.md
references/web-node-sqlite.md
references/service-operations.md
references/deepseek-and-ai.md
references/model-and-snapshots.md
references/project-map.md
references/validation.md
scripts/project_health.py
```

## 健康檢查腳本

執行：

```powershell
python .\scripts\project_health.py "D:\專案"
```

腳本會輸出安全資訊：

- 專案資料夾。
- package 名稱與 scripts 名稱。
- `.env` 或資料庫檔案是否存在，但不輸出內容。
- 根目錄一鍵啟停腳本。
- 如果針對 `D:\專案\MLB` 執行，會輸出 MLB 專案關鍵檔案狀態。

## 安全提醒

不要公開：

- `.env`
- API Key
- 管理員密碼
- SQLite 資料庫檔案
- `*.db-wal`、`*.db-shm`、`*.sqlite3-wal`、`*.sqlite3-shm`
- logs
- 私人截圖
- build/dist 輸出

這個 Skill 是維運、開發、AI 輔助與交接工具，不保證預測或投注結果，也不是財務建議。
