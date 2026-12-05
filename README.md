# 靜默連結閱讀

[繁體中文](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/README.md) | [English](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/README.en.md)

![靜默連結閱讀：讀懂連結，接上話題](https://raw.githubusercontent.com/xiangerwu/astrbot_plugin_link_context/main/assets/intro.png)

讓 AstrBot 在背景讀取群組分享的連結，把正文與圖片資訊留給後續對話。你可以在同一個頻道接著詢問內容，不必另外貼上整篇文章。

插件不自動轉發全文、摘要、配圖或完成通知，也不因讀到連結就喚醒聊天。主要使用情境為 **Discord 文字頻道與討論串**。

## 功能

- **背景閱讀**：讀取網頁正文，保存為近期會話記錄。
- **圖片理解**：透過 AstrBot 已配置的 OpenAI 圖片模型讀圖；每張圖片會產生模型費用。
- **GIF 抽樣**：支援直接圖片網址，GIF 最多取 8 幀並合併為一次讀圖請求。
- **Discord 訊息連結**：讀取同頻道原訊息的圖片附件。
- **接續對話**：直接 @ Bot 或回覆 Bot 並附上網址時，本輪回答前最多等待 15 秒。
- **會話隔離**：記錄預設保留 24 小時，已完成的記錄在重啟後仍保留。

自然接話沿用 AstrBot 的主動回覆機率，不必每條連結都回覆；讀取範圍由插件與會話啟用設定控制。詳見[讀取開關與回覆機率](docs/usage.md#讀取開關與回覆機率)。

## 安裝

需要 **AstrBot 4.29.4 以上**、**Python 3.12 以上**，以及已配置且支援圖片輸入的模型。

1. 在 AstrBot WebUI 使用以下倉庫網址安裝，或將專案放到 `data/plugins/astrbot_plugin_link_context`：

   ```text
   https://github.com/xiangerwu/astrbot_plugin_link_context
   ```

2. 在執行 AstrBot 的同一個 Python 環境與帳號下安裝依賴，以及 Threads 使用的 Chromium：

   ```bash
   cd /path/to/AstrBot/data/plugins/astrbot_plugin_link_context
   python -m pip install -r requirements.txt
   python -m playwright install chromium
   ```

3. 在插件設定中選擇圖片模型。
4. 為 Discord 啟用 Message Content Intent，並依[Discord 設定](docs/discord.md)核對其他 intents 與頻道權限。
5. 重載插件，在啟用的頻道貼出連結。

Linux 系統依賴、Docker 與 Cookie 配置見[安裝與配置](docs/installation.md)。部署前請告知成員連結與圖片的處理方式，詳見[資料使用與管理](docs/discord.md#資料使用與管理)。

## 使用方式

### 分享連結後接著聊

在群組貼出網址，插件會靜默排隊讀取。背景完成後，在同一會話喚醒 Bot 詢問或繼續討論即可，不會另外收到完成通知。

若同一則訊息直接 @ Bot，或回覆 Bot 並附上完整網址，插件會在本輪回答前最多等待 15 秒。一般貼連結不等待；超時後背景工作仍會繼續，但不自動補發回覆。

### 重新讀取連結

在原頻道輸入：

```text
/link_reread 完整網址
```

適用於重讀舊 GIF 或重試已完成的連結。指令只回覆一次排隊狀態，之後靜默處理；重新讀圖會再次產生模型費用。詳見[手動重新讀取](docs/usage.md#手動重新讀取)。

## 支援內容

支援 PTT、X、Threads、Bilibili、Instagram、Facebook、Bluesky、Misskey.io、TikTok、巴哈姆特、Plurk、Pixiv、Steam Workshop、PChome 24h、E-Hentai／ExHentai、nhentai 與一般 HTML 網頁。各站可讀範圍與公開預覽限制見[平台支援](docs/usage.md#平台支援)。

直接圖片網址支援 JPG、PNG、WebP 與 GIF，包含 Discord 圖片連結。Discord 訊息網址則僅讀取同頻道來源，不讀取其他 Bot 的訊息。

Threads 分享網址會先解析轉址，優先讀取可核對的靜態貼文或公開預覽；已有文字時不必啟動 Chromium。

## 限制與資料保存

- **不讀取影片畫面、語音或字幕**。影片標題、簡介與封面不代表 Bot 已觀看影片。
- GIF 最多抽取 8 幀，可能漏掉短暫動作，圖片用量也會增加。
- Threads 可能只有公開預覽，Bilibili 可能被風控拒絕；並非每個網址都能完整讀取。
- 記錄狀態 `ready` 代表流程完成，仍可能含有未讀圖片或截斷內容。
- 私訊、歷史訊息批次回溯、訊息編輯／刪除同步與永久知識庫不在目前範圍。
- 其他插件的轉發行為與 Discord 自己的連結預覽，需分別設定。

記錄依會話隔離，保存期限可配置。資料位置、管理與刪除方式見[Discord 設定與資料管理](docs/discord.md)。

## 文件導覽

| 文件 | 內容 |
| --- | --- |
| [安裝與配置](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/installation.md) | Linux、Docker、圖片模型、Cookie、更新與重載 |
| [Bilibili Cookie 教學](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/bilibili-cookie.md) | 取得請求 Cookie、填寫欄位、驗收、失效與 412 排錯 |
| [Threads Cookie 教學](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/threads-cookie.md) | 取得 Cookie、Chromium、公開預覽限制與更新方式 |
| [使用方式與限制](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/usage.md) | 各平台支援、背景流程、記錄保存、分頁與重試 |
| [Discord 設定與資料管理](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/discord.md) | Intents、頻道／討論串權限、會話隔離、隱私與刪除 |
| [常見問題與排錯](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/troubleshooting.md) | 無記錄、圖片失敗、Threads、Bilibili 412、網路與資料庫 |
| [開發與驗證](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/development.md) | 目錄結構、測試命令、驗證範圍與實機驗收 |
| [插件市場發布](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/publishing.md) | 必要檔案、打包與上架流程 |
| [開源參考](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/references.md) | 查閱專案、官方介面與採用／未採用的設計 |
| [美術來源](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/artwork.md) | 介紹圖、圖示、角色來源與完整生成提示詞 |


## 授權與致謝

程式碼採 [MIT License](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/LICENSE)。參考 [Ermiana](https://github.com/canaria3406/ermiana) 的解析與輸出分離、PTT 擷取思路，以及 [web_access](https://github.com/Dashu-Li/astrbot_plugin_web_access)、[video_context](https://github.com/ZAKOsiesta/astrbot_plugin_video_context)、[media_parser](https://github.com/drdon1234/astrbot_plugin_media_parser) 等專案；完整來源與取捨見[開源參考](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/references.md)。

介紹圖與圖示為非官方 AI 衍生美術，MIT 不重新授權原角色／品牌，也不代表 AstrBot 官方背書；詳見[美術來源](https://github.com/xiangerwu/astrbot_plugin_link_context/blob/main/docs/artwork.md)。問題回報請使用 [GitHub Issues](https://github.com/xiangerwu/astrbot_plugin_link_context/issues)，不要附上 Cookie、Token、私密網址或資料庫。

## 版本更新

### 0.2.1

- 支援從同頻道 Discord 訊息連結讀取圖片附件，拒絕跨頻道來源。
- 回覆 Bot 並附網址時，等待當前連結結果；調整工具等待與舊預覽刷新。
- 補上請求歷史圖片隔離等檢查，避免舊圖片影響本輪內容。
- 此版已通過 34 項 unittest 與 Ruff E4/E7/E9/F 基礎規則檢查；自動化測試不等於真實站台、模型辨識或 Discord 端到端驗收。詳見[開發與驗證](docs/development.md)。

### 0.2.0

- 加快 Threads 分享網址的轉址與靜態預覽讀取，保留 Chromium 備援。
- 擴充平台解析與公開預覽來源，參考 Ermiana 的資料擷取方式；維持只保存內容、不轉發卡片的行為。

較早的變更請見 [Git 提交紀錄](https://github.com/xiangerwu/astrbot_plugin_link_context/commits/main/)。
