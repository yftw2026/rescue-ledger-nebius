# RescueLedger — 證據鏈災情分診 Agent

**Nebius AI Builder Hackathon 作品（US$50,000 獎金池）**

一句話：民眾上傳災情照片／影片與位置後，Agent 以多模態模型判讀損壞、即時查證官方警報、產出可稽核的證據鏈報告，並在人類核准後寫入協作工具——讓社區在颱風／淹水後 10 分鐘內完成原本要數小時的人工分診。

## 為什麼會贏（對齊評審與夥伴獎）
- **Best apps using Nebius**：真實公共利益場景（台灣颱風、淹水、道路中斷），視覺化地圖 demo 一眼看懂。
- **NVIDIA Nemotron 3.5 Super VL**：照片／截圖／文件多模態判讀（水位、路障、招牌、車牌遮蔽、損壞等級）。
- **Tavily**：即時查證中央氣象署／地方政府／道路封閉官方資訊，每個結論附來源 URL 與時間戳，拒絕幻覺警報。
- **Composio**：核准後寫入 Google Sheets／Drive、建立 GitHub Issue、寄送 Gmail 摘要——Agent 真的完成工作，不只聊天。
- **Open Intelligence**：公開評測集與 rubric（損壞分類、證據引用正確率、成本／延遲），任何人可重跑。
- **Nebius runtime 差異化**：批次影像推論跑在 Nebius AI Cloud **preemptible（spot）GPU VM**，以 checkpoint／冪等任務佇列承受 SIGTERM 中斷並自動續跑——把「便宜但會被回收」變成展示的工程亮點。

## 架構
```
上傳照片+位置 ─▶ API (FastAPI) ─▶ 任務佇列 (冪等 key=影像 hash)
                                   │
              ┌────────────────────┼─────────────────────┐
              ▼                    ▼                     ▼
   Token Factory          Tavily Search         Nebius AI Cloud
   Nemotron 3.5 VL        官方警報查證           preemptible GPU VM
   損壞判讀+信心分數       來源引用               批次推論+checkpoint
              └────────────────────┼─────────────────────┘
                                   ▼
                     證據鏈報告 (JSON + 地圖 UI)
                     人類核准 ─▶ Composio ─▶ Sheets/Drive/GitHub/Gmail
```

## 免費額度與零付款策略（已查證，2026-12-26）
- Builder Program 免費加入；會員含 **US$25 AI Cloud + US$25 Token Factory + US$25 Tavily**（另有 Toloka US$50 等夥伴優惠）。
- Hackathon 報名表說明：核准的 Builder 會員將在報名後 **兩個工作天內**收到額度 email。
- Nebius 官方文件：AI Cloud promo code **≥ US$25 時可不加信用卡**；< US$25 才需加卡並扣 US$5。因此本專案**不綁卡、不付款**，只用 promo 額度。
- 預算護欄：Token Factory 設模型白名單與每任務 token 上限；GPU VM 只用 preemptible、任務完成即釋放；成本儀表板顯示每份報告成本，超額自動降級為純 Token Factory 模式。
- 注意：promo 額度用罄後資源會被回收／無法建立新資源，demo 影片需預先錄製備援。

## Demo 劇本（3 分鐘）
1. 上傳 5 張淹水／路樹倒塌照片（公開授權或合成素材）+ 位置。
2. 地圖即時標記損壞等級、信心分數、影像證據框。
3. Tavily 查證面板顯示官方警報來源與時間，衝突資訊被標記待人工確認。
4. 模擬 spot VM 被回收：任務 checkpoint 續跑，進度不遺失（成本／延遲面板同步更新）。
5. 人類核准後 Composio 寫入 Sheets 並建立 GitHub Issue，現場打開驗證。

## 評測
- 30–50 張標註影像（損壞等級 0–3、類別、是否需封路）。
- 指標：分類準確率、證據引用正確率、人工覆核率、每報告成本、p95 延遲、spot 中斷恢復時間。
- 對照組：純文字模型 vs Nemotron VL；有／無 Tavily 查證的錯誤警報率。

## 里程碑（截止 2027-03-12 04:00 GMT+8）
- [x] Devpost 報名、Builder Program 申請、repo 建立
- [ ] 收到額度 email 後啟用 AI Cloud（promo，不綁卡）與 Token Factory API key
- [ ] MVP：上傳→Nemotron VL 判讀→證據鏈 JSON→地圖 UI
- [ ] Tavily 查證 + Composio 寫入（人類核准閘門）
- [ ] preemptible GPU 批次推論 + checkpoint 續跑 + 成本儀表板
- [ ] 評測集、demo 影片、Devpost 提交頁

## 本機前置
見 `demo/index.html`（靜態證據鏈 UI 原型）、`app/main.py`（FastAPI 骨架）、`.env.example`。
Token Factory 為 OpenAI 相容 API：`base_url=https://api.tokenfactory.nebius.com/v1/`，金鑰放 `NEBIUS_API_KEY`（勿 commit）。

## 安全與倫理
- 人臉／車牌自動遮蔽；不做個人身分辨識；緊急狀況一律提示撥打 119/110，不取代官方救援。
- 所有對外寫入需人類核准；報告保留模型、來源、時間與信心分數以供稽核。
