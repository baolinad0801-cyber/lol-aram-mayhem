# 隨機單中：大混戰 (ARAM: Mayhem) 16.24 極速查表 — Google Antigravity 專案包

## 快速放進 Google Antigravity（3 步驟）

1. **解壓縮**此壓縮檔，得到 `lol-aram-mayhem` 資料夾（內含 `index.html`）。
2. **匯入 Antigravity**：
   - **Antigravity App（桌面版）**：點左側 `Projects` 旁的 `+`（Create New Project）→ `Add Folder` 選擇 `lol-aram-mayhem` → 按 `Create`。
   - **Antigravity IDE**：點 `File > Open Folder` 開啟 `lol-aram-mayhem`。
3. **預覽與修改**：在右側代理 (Agent) 對話框貼上以下任一句中文指令即可。

## 可直接貼給 Antigravity 代理 (Agent) 的常用指令

- **直接啟動預覽**：
  > 幫我啟動本機伺服器預覽 `index.html`，並用 `/browser` 打開確認畫面正常。
- **拆分資料方便日後改版更新**：
  > 請幫我把 `index.html` 裡面的 `DATA` 抽成獨立的 `data.json`，讓網頁用 `fetch('./data.json')` 載入，方便我之後更新版本數據。
- **部署成公開網址給朋友用**：
  > 幫我把這個靜態網站初始化為 Git 專案並整理成可直接部署到 GitHub Pages 或 Cloudflare Pages 的格式。
