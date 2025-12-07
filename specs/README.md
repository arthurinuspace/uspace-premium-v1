# USPACE Premium 邀請函網站 - Design Token 規範

## 📋 專案概述

**專案名稱**：USPACE Premium 邀請函網站
**設計主題**：星空科技風格
**主要功能**：USPACE Premium 全球首發暨 9 週年慶邀請函

---

## 🎨 設計風格定位

### 視覺基調
- **主題**：宇宙星空 + 高端科技感
- **色調**：深黑背景 + 白色/金色文字 + 光暈效果
- **氛圍**：神秘、高端、專業

### 核心視覺元素
1. **星空背景**：深黑漸層 + 星點散布
2. **光暈效果**：中央發光圓形（類日蝕效果）
3. **層次感**：光暈漸層 + 文字層疊
4. **品牌識別**：USPACE Premium Logo + 六大事業單位 Logo

---

## 📚 Design Token 文件結構

本規範文件已依照 [design_token_guide.md](../design_token_guide.md) 的要求，拆分為以下模組：

### 1. [colors.md](./colors.md) - 色彩系統
- 品牌色定義（Primary/Secondary）
- 中性色階系統（灰階）
- 語意色（Success/Warning/Error）
- 漸層與透明度

### 2. [typography.md](./typography.md) - 字型系統
- 字型家族（中英文）
- 字重層級
- 字型尺度（標題/內文/註解）
- 行高與字距

### 3. [spacing.md](./spacing.md) - 間距與佈局
- 間距尺度（基於 8px 系統）
- 響應式斷點
- 容器最大寬度
- 元件內外距規範

### 4. [effects.md](./effects.md) - 樣式與效果
- 光暈效果（Glow）
- 陰影層級（Shadow）
- 圓角規範
- 邊框樣式
- 模糊效果（Backdrop）

### 5. [assets.md](./assets.md) - 圖標與素材
- Logo 系統
- 圖標清單
- 背景素材
- 圖片使用規範

### 6. [content.md](./content.md) - 內容與文案
- 頁面內容結構
- 活動資訊（日期、地點）
- 表單欄位定義
- 驗證規則與錯誤訊息
- API 資料格式

---

## 🎯 設計需求解析

### 頁面結構
```
┌─────────────────────────────────┐
│         星空背景層              │
│  ┌───────────────────────────┐  │
│  │      光暈視覺主體         │  │
│  │   （Premium_Keyvisual）   │  │
│  └───────────────────────────┘  │
│                                 │
│      USPACE Premium Logo        │
│                                 │
│        邀請函主要文案           │
│    （多段落中文內容區塊）       │
│                                 │
│       日期時間資訊區            │
│       （Date 圖標）             │
│                                 │
│       地點資訊區                │
│       （Location 圖標）         │
│                                 │
│       CEO 簽名區                │
│    （Allen_Signature）          │
│                                 │
│     ┌─────────────────┐         │
│     │   RSVP 表單區   │         │
│     │  - 姓名          │         │
│     │  - 公司          │         │
│     │  - 職稱/頭銜    │         │
│     │  - 手機          │         │
│     │  - Email         │         │
│     │  - 停車位        │         │
│     │  - 出席意願及人數 (單選) │  │
│     └─────────────────┘         │
│                                 │
│    六大事業單位 Logo 列         │
│  （UCARE/UDRIVE/USPACE/UGO/...）│
└─────────────────────────────────┘
```

### 關鍵功能點
1. **視覺吸引**：光暈效果需支援動態或漸層
2. **資訊呈現**：多層次文字排版（標題/內文/註解）
3. **表單互動**：輸入框 + 勾選框 + 提交按鈕
4. **品牌露出**：Logo 系統需清晰展示

---

## 📝 設計師協作檢查清單

根據 [design_token_guide.md](../design_token_guide.md) 的要求，以下為與設計師溝通時的核心需求：

### ⚠️ 目前狀態
- [x] 提供了設計稿（PNG 格式）
- [x] 提供了素材資源（Website_Assets/）
- [ ] **待處理**：PNG 圖標轉換為 SVG（轉換工具已就緒於 converted_assets/）
- [ ] **待處理**：大圖壓縮為 WebP 格式（轉換工具已就緒於 converted_assets/）
- [ ] **建議補充：Figma/Sketch 檔案連結**
- [ ] **建議補充：完整的 Style Guide 頁面**
- [ ] **建議補充：定義好的 Color/Typography Styles**

### ✅ 建議設計師補充
1. **Figma 檔案**：建議使用 Figma 重建此設計，並分享可檢視連結
2. **色彩樣式**：在 Figma 中定義所有色彩為 Color Styles
3. **文字樣式**：在 Figma 中定義所有字型為 Text Styles
4. **元件化**：將表單輸入框、按鈕等建立為 Components
5. **向量 Logo**：複雜 Logo（如 UDRIVE、USPACE）建議提供原始 SVG 向量檔

---

## 🔗 相關文件

### 設計規範文件
- [design_token_guide.md](../design_token_guide.md) - Design Token 完整指南
- [design_spec.md](../design_spec.md) - 完整視覺與動畫設計規格書

### 素材資源
- [Website_Assets/](../Website_Assets/) - 原始設計素材（PNG 格式）
- [converted_assets/](../converted_assets/) - 優化後素材（SVG + WebP）
  - [svg/](../converted_assets/svg/) - SVG 格式圖標（11 個）
  - [webp/](../converted_assets/webp/) - WebP 格式圖片（5 個）
  - [README.md](../converted_assets/README.md) - 轉換說明與使用指南

### 設計稿
- [USPACE Premium Invitation Website.png](../USPACE%20Premium%20Invitation%20Website.png) - 原始設計稿

### 轉換工具
- [convert_assets.py](../convert_assets.py) - Python 素材轉換腳本
- [venv/](../venv/) - Python 虛擬環境

---

**文件版本**：v1.1
**最後更新**：2025-10-29
**維護者**：開發團隊
