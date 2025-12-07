# 頁面佈局結構 (Page Layout)

## 📐 整體佈局概述

USPACE Premium 邀請函是一個單頁式 (One-Page) 垂直滾動網站,採用中央對齊、響應式設計。整體採用深色背景 + 白色/金色文字的星空主題風格。

---

## 🎨 頁面結構

### 基本架構
```
Background Layer (BG.png, opacity 0.4)
  └─ Content Container (max-width: 1280px, center aligned)
      ├─ SECTION 1: Hero / Main Visual
      ├─ SECTION 2: Content / Copy
      ├─ SECTION 3: Event Details
      ├─ SECTION 4: Signature
      ├─ SECTION 5: RSVP Form
      └─ SECTION 6: Footer / Notice
```

### Section 1: Hero / Main Visual
**組成元素:**
- Invitation.png (頂部標題圖片)
- Premium_Keyvisual.png (光暈主視覺 - 黑色星球)
  - USPACE_LOGO.png (疊加於星球上方,absolute 定位)
  - Premium_Badge.png (疊加於 Logo 下方,absolute 定位)

**視覺層次:**
- 星球容器: `position: relative` (z-index: 10)
- Logo/Badge: `position: absolute` (z-index: 20)
- 星球效果: 輕微模糊 + 呼吸動畫

**間距:**
- Section padding-top: 80px (Desktop)
- Invitation.png → Keyvisual: spacing-xl (48px)
- Logo → Badge: spacing-sm (16px)

### Section 2: Content / Copy
**特性:**
- max-width: 720px (Desktop/Tablet) / 95vw (Mobile)
- text-align: center
- color: #FFFFFF
- font-size: 18px (Desktop) / 16px (Mobile)
- line-height: 1.8~2.0
- **重要:** margin-top 使用負值,讓文字區域蓋到主視覺底部
- z-index: 30 (高於主視覺層)

**段落結構:**
1. **品牌定位** (2 行) → spacing-lg
2. **里程碑宣告** (2 行) → spacing-lg
3. **USPACE Premium 介紹** (4 行) → spacing-lg
4. **邀請語** (2 行) → spacing-3xl

**文字樣式建議:**
- 年份 (2025, 2026): 可加粗或金色強調
- "USPACE Premium": 可使用金色或漸層效果
- 必須使用 text-shadow 確保清晰度

### Section 3: Event Details
**DATE 區塊:**
- 標題圖片: Date.png（保持原始比例）
- 日期: "2025 / 12 / 30" + 二.png (24px Desktop / 20px Mobile)
- 時間: "13:30 - 15:30" (18px Desktop / 16px Mobile)
- 區塊間距: spacing-xl (48px)

**LOCATION 區塊:**
- 標題圖片: Location.png（保持原始比例）
- 場地名稱: "臺北文創會所" (20px Desktop / 18px Mobile)
- 地址: "台北市信義區菸廠路 88 號 14F" (16px Desktop / 14px Mobile, opacity: 0.9)
- 區塊間距: spacing-3xl (96px)

### Section 4: Signature
**組成:**
- 職稱: "USPACE CEO 創辦人暨執行長" (14px Desktop / 12px Mobile)
- 簽名圖片: Allen_Signature.png (150px Desktop / 120px Tablet / 100px Mobile)
  - filter: brightness(1.1)
- 姓名: "宋捷仁 敬邀" (16px Desktop / 14px Mobile)
- 底部間距: spacing-3xl (96px)

### Section 5: RSVP Form
**容器:**
- max-width: 500px (Desktop/Tablet) / 95vw (Mobile)
- text-align: center (標題)

**表單欄位:**
- 文字輸入框（6 個）
  1. 姓名 * (必填)
  2. 公司
  3. 職稱/頭銜
  4. 手機 * (必填)
  5. Email * (必填)
  6. 停車位 (placeholder: "請提供車號，若無可不填寫")
- 單選組（1 組）
  7. 出席意願及人數 * (必填)
     - 第一行: 1位出席 / 2位出席 / 3位出席
     - 第二行: 4位以上出席 / 不克前來

**樣式規範:**
- Label: 白色, 14px, 上方對齊
- Input: 白底, 圓角 8px, 高度 48px, 黑色文字 15px
- Placeholder: #999999
- Radio: 白底黑圈 (20px), 選中時內圈填充黑色
- 送出按鈕: 透明背景, 白色邊框 1px, 圓角 8px, 高度 52px
  - Hover: background rgba(255,255,255,0.1)

### Section 6: Footer / Notice
**注意事項:**
- max-width: 720px
- font-size: 11px (Desktop) / 10px (Mobile)
- line-height: 1.8
- color: rgba(255,255,255,0.6)
- 兩段文字，段落間距 8px
- 與 Logo 牆間距: spacing-xl (48px)

**Logo 牆 (六大事業單位):**
- 順序: UCARE → UDRIVE → USPACE → UGO → UCHARGING → UWASH
- 尺寸: height 45px (Desktop) / 35px (Tablet) / 30px (Mobile)
- 排列: Desktop 1 行 6 個 / Tablet 2 行 3 個 / Mobile 2 行 3 個
- 間距: 水平 24px (Desktop) / 16px (Mobile), 垂直 24px
- 視覺: opacity 0.8, hover 1.0
- 底部留白: spacing-3xl (96px)

---

## 📦 使用素材清單

### 背景素材
| 檔案 | 用途 | 尺寸 | 備註 |
|------|------|------|------|
| `BG.png` | 全頁背景 | 原尺寸 | background-size: cover; opacity: 0.4 |

### 主視覺素材
| 檔案 | 用途 | 尺寸 | 備註 |
|------|------|------|------|
| `Premium_Keyvisual.png` | 光暈主視覺 | 600×600px (D)<br>480×480px (T)<br>320×320px (M) | filter: blur(2px)<br>可加動畫效果 |

### Logo 系統
| 檔案 | 用途 | 尺寸 | 備註 |
|------|------|------|------|
| `USPACE_LOGO.png` | 主 Logo | 240px (D) / 200px (T) / 160px (M) | **使用無空格版本** ✓<br>drop-shadow 光暈 |
| `Premium_Badge.png` | Premium 徽章 | 100px (D) / 80px (T) / 60px (M) | **使用無空格版本** ✓<br>金色光暈 |

### 圖標素材
| 檔案 | 用途 | 建議尺寸 | 位置 |
|------|------|----------|------|
| `Invitation.png` | 頂部標題圖片 | 保持原始比例 | 頁面最頂部 |
| `Date.png` | 日期圖標 (可選) | 24×24px | DATE 標題前 |
| `Location.png` | 地點圖標 (可選) | 24×24px | LOCATION 標題前 |
| `RSVP.png` | RSVP 圖標 | 32×32px | RSVP 標題前 |
| `二.png` | 星期圖標 | 20-24px | 日期中的「二」字 |

### 簽名素材
| 檔案 | 用途 | 尺寸 | 備註 |
|------|------|------|------|
| `Allen_Signature.png` | CEO 簽名 | 150px (D) / 120px (T) / 100px (M) | filter: brightness(1.2) |

### 事業單位 Logo
| 檔案 | 品牌 | 排列順序 |
|------|------|----------|
| `BU_UCARE.png` | UCARE | 1 |
| `BU_UDRIVE.png` | UDRIVE | 2 |
| `BU_USPACE.png` | USPACE | 3 |
| `BU_UGO.png` | UGO | 4 |
| `BU_UCHARGING.png` | UCHARGING | 5 |
| `BU_UWASH.png` | UWASH | 6 |

**檔案位置:** 所有素材位於 `Website_Assets/` 目錄

---

## 📐 響應式斷點與佈局變化

### Desktop (≥1024px)
- **頁面容器 (Page Container)**: max-width 1280px, padding 0 80px (僅左右)
- **內容區塊 (Section)**: padding 80px 48px (上下80px, 左右48px)
- Hero 主視覺: 600×600px
- Text 文字區: 720px max-width
- Form 表單: 500px width
- Logo 牆: 1 行 6 個

### Tablet (768px - 1023px)
- **頁面容器 (Page Container)**: max-width 90vw, padding 0 40px (僅左右)
- **內容區塊 (Section)**: padding 64px 32px (上下64px, 左右32px)
- Hero 主視覺: 480×480px
- Text 文字區: 90% width
- Form 表單: 500px width
- Logo 牆: 2 行 3 個

### Mobile (<768px)
- **頁面容器 (Page Container)**: width 95vw, padding 0 20px (僅左右)
- **內容區塊 (Section)**: padding 40px 16px (上下40px, 左右16px)
- Hero 主視覺: 320×320px
- Text 文字區: 100%
- Form 表單: 95vw
- Logo 牆: 2 行 3 個

---

## 🎯 Z-Index 層級管理

| 層級 | 元素 | z-index | 說明 |
|------|------|---------|------|
| 背景層 | BG.png | 0 | 星空背景 |
| 主視覺層 | Premium_Keyvisual.png | 10 | 黑色星球容器 (position: relative) |
| Logo 疊加層 | USPACE_LOGO.png<br>Premium_Badge.png | 20 | Logo 和徽章 (position: absolute) |
| 內容層 | 文字、表單、圖標 | 30 | 所有內容元素 |
| Loading 層 | Loading 動畫 | 90 | 載入遮罩 |
| Modal 層 | 彈出訊息 | 100 | 成功/錯誤訊息 |

---

## ⚠️ 重要實作注意事項

### 1. 文字重疊效果
- Section 2 (文字區) 使用負 margin-top 向上移動
- 建議值: Desktop -80px / Tablet -60px / Mobile -40px
- 必須設定 z-index: 30 確保文字在上層

### 2. 星球與 Logo 疊加
- 星球容器使用 `position: relative`
- Logo/Badge 使用 `position: absolute` 置中對齊
- Logo 在上, Badge 在下, 間距 spacing-sm (16px)

### 3. 檔案命名
- ✅ 使用: `USPACE_LOGO.png`, `Premium_Badge.png` (無空格)
- ❌ 避免: `USPACE LOGO.png`, `Premium  Badge.png` (含空格)

### 4. 文字可讀性
- 所有白色文字必須使用 text-shadow 確保清晰
- 建議值: `text-shadow: 0 0 10px rgba(0,0,0,0.8)`

### 5. 表單驗證
- 必填欄位: 姓名、手機、Email、出席意願
- 驗證時機: 失去焦點時即時驗證
- 錯誤提示: 紅色邊框 + 下方錯誤文字

---

## 📋 實作檢查清單

### 素材檢查
- [ ] 所有 PNG 檔案路徑正確
- [ ] 使用無空格版本檔案名稱
- [ ] 圖片尺寸符合響應式需求
- [ ] 圖片載入順序優化 (loading="eager" vs "lazy")

### 佈局檢查
- [ ] 中央對齊 (margin: 0 auto)
- [ ] 最大寬度限制正確
- [ ] 響應式斷點設定正確
- [ ] 間距使用 Design Token 變數

### 視覺效果檢查
- [ ] 光暈動畫效果
- [ ] Logo 光暈 drop-shadow
- [ ] 事業單位 Logo 的 hover 效果
- [ ] 背景模糊與透明度

### 功能檢查
- [ ] 表單欄位完整 (6 個輸入框 + 1 個單選組)
- [ ] 必填欄位標記 (*)
- [ ] 送出按鈕狀態管理
- [ ] 錯誤訊息顯示位置

---

## 🔗 相關文件

### 設計規範文件
- [README.md](./README.md) - Design Token 規範概覽
- [content.md](./content.md) - 詳細內容與文案規範
- [assets.md](./assets.md) - 素材使用規範與優化建議
- [spacing.md](./spacing.md) - 間距系統定義
- [colors.md](./colors.md) - 色彩系統定義
- [typography.md](./typography.md) - 字型系統定義
- [effects.md](./effects.md) - 視覺效果與動畫

### 實作指引文件
- [implementation-hero.md](./implementation-hero.md) - Hero 主視覺區實作（Section 1）
- [implementation-content.md](./implementation-content.md) - 內容文案區實作（Section 2）
- [implementation-events.md](./implementation-events.md) - 活動資訊與簽名區實作（Section 3 & 4）
- [implementation-form.md](./implementation-form.md) - RSVP 表單實作（Section 5）
- [implementation-footer.md](./implementation-footer.md) - Footer 頁尾區實作（Section 6）

---

**文件版本:** v2.0
**最後更新:** 2025-10-30
**變更說明:** 移除所有 HTML/CSS 實作程式碼範例,專注於設計規格與視覺標準,讓前端工程師依據規格自行實現
