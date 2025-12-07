## USPACE Premium 邀請函：視覺與動畫設計規格書

**TO:** 前端工程師
**FROM:** 專案設計
**SUBJECT:** 一頁式網站動態視覺設計

---

### 📐 頁面佈局結構 (Page Layout)

```
┌────────────────────────────────────────────────────────────┐
│                                                            │  ↑
│                      [ INVITATION ]                        │  │ spacing-md (24px)
│                   (金屬光澤標題文字)                         │  │
│                                                            │  ↓
│                                                            │  ↑
│                    ╭─────────────╮                         │  │
│                    │             │                         │  │
│               ┌────┤  USPACE     │────┐                    │  │
│               │    │   Logo      │    │                    │  │
│               │    ╰─────────────╯    │                    │  │ spacing-3xl (96px)
│               │    ╭─────────────╮    │                    │  │ Hero 區域
│          光暈  │    │  Premium    │    │  光暈              │  │
│               │    │   Badge     │    │                    │  │
│               │    ╰─────────────╯    │                    │  │
│               │                       │                    │  │
│               │    ◉  黑色星球圖      │                    │  │
│               │   (帶呼吸光暈效果)     │                    │  │
│               │                       │                    │  │
│               └───────────────────────┘                    │  │
│                                                            │  ↓
│                                                            │  ↑
│                                                            │  │ spacing-3xl (96px)
│                                                            │  ↓
│  USPACE 不只是一家停車公司，更以車主為核心，               │  ↑
│  打造完整的智慧出行與生活服務生態圈．                      │  │ 段落1
│                                                            │  ↓
│                                                            │  ↑ spacing-lg (32px)
│  2025 年，USPACE 迎來成立 9 週年                           │  ↓ ↑
│  這一天，不僅是我們的生日，更是全新里程碑的啟程．          │  │ 段落2
│                                                            │  ↓
│                                                            │  ↑ spacing-lg (32px)
│  2026 年，我們將推出「USPACE Premium」全球首創出行訂閱制   │  ↓ ↑
│  服務，串聯集團旗下「停車」、「洗車」、「機場接送」、       │  │
│  「代駕」、「板金」，並結合國際級「禮賓/秘書服務」，        │  │ 段落3
│  讓每一次出行，都是尊榮體驗，開啟無限出行的新世代．        │  │
│                                                            │  ↓
│                                                            │  ↑ spacing-lg (32px)
│  誠摯邀請您一同見證                                        │  ↓ ↑
│  USPACE Premium 全球首發暨 9 週年慶，共同書寫智慧出行的    │  │ 段落4
│  新篇章．                                                  │  │
│                                                            │  ↓
│                                                            │  ↑
│                                                            │  │ spacing-3xl (96px)
│                          DATE                              │  │
│                      2025/12/30 二                         │  │
│                      13:30 ~ 15:30                         │  ↓
│                                                            │  ↑
│                      ───────────                           │  │ spacing-md (24px)
│                                                            │  ↓
│                        LOCATION                            │  ↑
│                       台北文創會所                          │  │ spacing-lg (32px)
│               台北市信義區菸廠路 88 號 14F                  │  ↓
│                                                            │  ↑
│                                                            │  │ spacing-3xl (96px)
│                                                            │  ↓
│                USPACE CEO 創辦人暨執行長                    │  ↑
│                    [CEO 簽名圖檔]                          │  │ spacing-xl (48px)
│                      宋捷仁 敬邀                            │  │ 簽名區
│                                                            │  ↓
│                                                            │  ↑
│                                                            │  │ spacing-3xl (96px)
│                          RSVP                              │  │
│                        敬啟 回函                            │  ↓
│                                                            │  ↑ spacing-lg (32px)
│   ┌──────────────────────────────────────────────┐        │  ↓ ↑
│   │ 姓名                                         │        │  │
│   │ ____________________________________________ │        │  │ spacing-md (24px)
│   └──────────────────────────────────────────────┘        │  ↓
│   ┌──────────────────────────────────────────────┐        │  ↑
│   │ 公司/單位                                     │        │  │
│   │ ____________________________________________ │        │  │ spacing-md (24px)
│   └──────────────────────────────────────────────┘        │  ↓
│   ┌──────────────────────────────────────────────┐        │  ↑
│   │ 職稱/頭銜                                     │        │  │
│   │ ____________________________________________ │        │  │ spacing-md (24px)
│   └──────────────────────────────────────────────┘        │  ↓
│   ┌──────────────────────────────────────────────┐        │  ↑
│   │ 手機                                         │        │  │
│   │ ____________________________________________ │        │  │ spacing-md (24px)
│   └──────────────────────────────────────────────┘        │  ↓
│   ┌──────────────────────────────────────────────┐        │  ↑
│   │ Email                                        │        │  │
│   │ ____________________________________________ │        │  │ spacing-md (24px)
│   └──────────────────────────────────────────────┘        │  ↓
│   ┌──────────────────────────────────────────────┐        │  ↑
│   │ 停車位                                       │        │  │
│   │ ____________________________________________ │        │  │ spacing-md (24px)
│   └──────────────────────────────────────────────┘        │  ↓
│                                                            │  ↑ spacing-lg (32px)
│   出席意願及人數                                           │  ↓ ↑
│   ◯ 1位出席   ◯ 2位出席   ◯ 3位出席                       │  │
│   ◯ 4位以上出席   ◯ 不克前來                              │  │ spacing-lg (32px)
│                                                            │  ↓
│   ┌──────────────────────────────────────────────┐        │  ↑
│   │              [ 確認送出 ]                    │        │  │ spacing-lg (32px)
│   └──────────────────────────────────────────────┘        │  ↓
│                                                            │  ↑
│                                                            │  │ spacing-3xl (96px)
│                    [星空背景圖 BG.png]                      │  │
│                                                            │  ↓
│  ★ 本活動採限定邀請制，座位有限，僅邀請特選貴賓及合作       │  ↑
│    夥伴參加，恕不對外公開報名                               │  │ spacing-lg (32px)
│  ★ 請於 11 月 30 日前完成報名，以保留您的專屬席次．         │  ↓
│                                                            │  ↑
│                                                            │  │ spacing-xl (48px)
│  ┌────┐  ┌────┐  ┌────┐  ┌────┐  ┌────┐  ┌────┐         │  │
│  │UCAR│  │UDRV│  │USPC│  │ UGO│  │UCHR│  │UWSH│         │  │
│  │ E  │  │ E  │  │ E  │  │    │  │GING│  │    │         │  │
│  └────┘  └────┘  └────┘  └────┘  └────┘  └────┘         │  ↓
│                                                            │  ↑ spacing-lg (32px)
│                                                            │  ↓
└────────────────────────────────────────────────────────────┘

間距說明 (Spacing Reference):
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
spacing-3xl: 96px  | 主要區塊分隔 (Hero → Content, Content → Form, etc.)
spacing-2xl: 64px  | 次要區塊分隔
spacing-xl:  48px  | 小區塊分隔
spacing-lg:  32px  | 段落間距、欄位組間距
spacing-md:  24px  | 表單欄位間距
spacing-sm:  16px  | 行內元素間距
spacing-xs:  8px   | 微小間距
```

### 🎨 總體設計原則 (Overview)

* **調性：** 高級 (Premium)、神秘、科技、精緻。
* **色調：** 以深邃的黑色為基底，搭配高質感的亮銀色/白色作為對比，光暈效果是關鍵。
* **動畫哲學：** 追求「**流暢 (Smooth)**」與「**優雅 (Elegant)**」。所有動態都應是漸進式的 (ease-in-out)，避免任何突兀或彈跳 (bouncy) 的效果。

---

### 🎯 技術規格明細 (Technical Specifications)

#### 色彩系統 (Color System)
```css
--color-bg-primary: #000000;           /* 主背景黑 */
--color-bg-secondary: #0a0a0a;         /* 次背景灰黑 */
--color-text-primary: #ffffff;         /* 主文字白 */
--color-text-secondary: #c0c0c0;       /* 次文字銀灰 */
--color-accent-glow: #ffffff;          /* 光暈白 */
--color-accent-shimmer: #e8e8e8;       /* 金屬光澤 */
--color-input-border: #333333;         /* 輸入框邊框 */
--color-input-focus: #ffffff;          /* 輸入框焦點 */
--color-button-bg: rgba(255,255,255,0.1); /* 按鈕背景 */
--color-button-hover: rgba(255,255,255,0.2); /* 按鈕懸停 */
--color-error: #ff6b6b;                /* 錯誤紅 */
--color-success: #51cf66;              /* 成功綠 */
```

#### 字體系統 (Typography)
```css
/* 字型家族 */
--font-primary: 'Noto Sans TC', -apple-system, BlinkMacSystemFont, sans-serif;
--font-accent: 'Inter', 'Helvetica Neue', sans-serif;

/* 字級 (Desktop) - 基於實際視覺量測 */
--font-size-hero: 24px;          /* INVITATION 標題 */
--font-size-logo: 52px;          /* USPACE 主 Logo 文字 */
--font-size-badge: 16px;         /* Premium Badge 文字 */
--font-size-h1: 20px;            /* DATE/LOCATION 標題 */
--font-size-h2: 18px;            /* RSVP 標題 */
--font-size-body: 15px;          /* 主要內文 */
--font-size-body-emphasis: 16px; /* 強調內文（如地點名稱）*/
--font-size-datetime: 22px;      /* 日期時間數字 */
--font-size-signature: 14px;     /* CEO 標題文字 */
--font-size-name: 16px;          /* 簽名者姓名 */
--font-size-form-label: 13px;    /* 表單欄位標籤 */
--font-size-caption: 11px;       /* 底部注意事項 */

/* 行高 - 根據實際排版 */
--line-height-tight: 1.3;        /* 標題使用 */
--line-height-normal: 1.75;      /* 內文使用 */
--line-height-relaxed: 1.9;      /* 段落間使用 */

/* 字重 */
--font-weight-light: 300;
--font-weight-regular: 400;
--font-weight-medium: 500;
--font-weight-semibold: 600;
--font-weight-bold: 700;

/* 字距 (Letter Spacing) */
--letter-spacing-tight: -0.02em;  /* Logo 使用 */
--letter-spacing-normal: 0;       /* 一般文字 */
--letter-spacing-wide: 0.05em;    /* INVITATION 標題 */
--letter-spacing-wider: 0.1em;    /* DATE/LOCATION 標題 */
```

#### 間距系統 (Spacing Scale)
```css
--spacing-xs: 8px;
--spacing-sm: 16px;
--spacing-md: 24px;
--spacing-lg: 32px;
--spacing-xl: 48px;
--spacing-2xl: 64px;
--spacing-3xl: 96px;
```

#### 動畫參數 (Animation Parameters)
```css
/* Easing Functions */
--ease-in-out: cubic-bezier(0.4, 0.0, 0.2, 1);
--ease-out: cubic-bezier(0.0, 0.0, 0.2, 1);
--ease-in: cubic-bezier(0.4, 0.0, 1, 1);

/* Duration */
--duration-fast: 200ms;
--duration-normal: 400ms;
--duration-slow: 600ms;
--duration-very-slow: 1000ms;

/* 特殊效果參數 */
--glow-pulse-duration: 3s;       /* 星球呼吸週期 */
--glow-pulse-opacity: 0.7, 1.0;  /* 透明度範圍 */
--shimmer-duration: 1.5s;        /* 金屬光澤掃描時間 */
--shimmer-interval: 6s;          /* 光澤循環間隔 */
--stagger-delay: 80ms;           /* 文字瀑布延遲 */
```

#### 響應式斷點 (Breakpoints)
```css
--breakpoint-mobile: 640px;
--breakpoint-tablet: 768px;
--breakpoint-desktop: 1024px;
--breakpoint-wide: 1280px;
```

---

### 📱 響應式設計規範 (Responsive Design)

#### Desktop (≥1024px)
* **容器寬度：** 最大 1200px，置中
* **星球尺寸：** 600px × 600px
* **區塊間距：** `spacing-3xl` (96px)
* **表單寬度：** 500px
* **所有動畫：** 完整執行

#### Tablet (768px - 1023px)
* **容器寬度：** 90% 視窗寬度
* **星球尺寸：** 400px × 400px
* **區塊間距：** `spacing-2xl` (64px)
* **表單寬度：** 400px
* **字級調整：** （約縮小 10-15%）
  * `--font-size-hero: 20px` (INVITATION 標題)
  * `--font-size-logo: 46px` (USPACE 主 Logo)
  * `--font-size-badge: 14px` (Premium Badge)
  * `--font-size-h1: 18px` (DATE/LOCATION 標題)
  * `--font-size-h2: 16px` (RSVP 標題)
  * `--font-size-body: 14px` (主要內文)
  * `--font-size-body-emphasis: 15px` (強調內文)
  * `--font-size-datetime: 20px` (日期時間)
  * `--font-size-signature: 13px` (CEO 標題)
  * `--font-size-name: 15px` (簽名者姓名)
  * `--font-size-form-label: 12px` (表單標籤)
  * `--font-size-caption: 10px` (注意事項)
* **動畫：** 完整執行，但 duration 減半

#### Mobile (<768px)
* **容器寬度：** 95% 視窗寬度，左右留白 `spacing-sm`
* **星球尺寸：** 280px × 280px
* **區塊間距：** `spacing-xl` (48px)
* **表單寬度：** 100%
* **字級調整：**
  * `--font-size-hero: 18px` (INVITATION 標題)
  * `--font-size-logo: 38px` (USPACE 主 Logo)
  * `--font-size-badge: 13px` (Premium Badge)
  * `--font-size-h1: 16px` (DATE/LOCATION 標題)
  * `--font-size-h2: 15px` (RSVP 標題)
  * `--font-size-body: 14px` (主要內文)
  * `--font-size-body-emphasis: 15px` (強調內文)
  * `--font-size-datetime: 18px` (日期時間)
  * `--font-size-signature: 12px` (CEO 標題)
  * `--font-size-name: 14px` (簽名者姓名)
  * `--font-size-form-label: 12px` (表單標籤)
  * `--font-size-caption: 10px` (注意事項)
* **動畫調整：**
  * 取消 Shimmer 效果
  * 保留 Fade-in + Slide-up 效果
  * Stagger 延遲縮短為 40ms
* **Logo 牆：** 改為 3×2 排列（原 6×1）

#### 直向/橫向適配
* **手機橫向：** 套用 Tablet 規格
* **平板直向：** 套用 Mobile 規格

---

### ✅ 使用者體驗補充 (UX Enhancements)

#### 表單驗證規則 (Validation Rules)
| 欄位 | 必填 | 格式要求 | 錯誤訊息 |
|------|------|----------|----------|
| 姓名 | ✓ | 2-20字，中英文皆可 | "請輸入有效姓名" |
| 公司/單位 | ✗ | 任意文字 | - |
| 職稱/頭銜 | ✗ | 任意文字 | - |
| 手機 | ✓ | 09XXXXXXXX (10碼) | "請輸入有效手機號碼" |
| Email | ✓ | 符合 RFC 5322 標準 | "請輸入有效 Email" |
| 停車位 | ✗ | 英文、數字、"-" 組合，5-8字元 | "車號格式不正確" |
| 出席意願及人數 | ✓ | 五選一 | "請選擇出席人數" |

#### 表單狀態設計 (Form States)

**1. 輸入框狀態**
```css
/* Default */
border-bottom: 1px solid var(--color-input-border);

/* Focus */
border-bottom: 2px solid var(--color-input-focus);
box-shadow: 0 2px 8px rgba(255,255,255,0.1);

/* Error */
border-bottom: 2px solid var(--color-error);
/* 顯示錯誤訊息於欄位下方，14px，紅色 */

/* Disabled (送出中) */
opacity: 0.5;
pointer-events: none;
```

**2. 單選按鈕狀態（出席意願及人數）**
```css
/* 選項：「1位出席」「2位出席」「3位出席」「4位以上出席」「不克前來」 */

/* Unchecked */
border: 2px solid var(--color-input-border);
background: transparent;

/* Checked */
border: 2px solid var(--color-input-focus);
background: radial-gradient(circle, var(--color-input-focus) 40%, transparent 40%);
```

**3. 停車位輸入框**
```css
/* Placeholder */
placeholder: "請提供車號，若無可不填寫"

/* 驗證規則 */
pattern: ^[A-Za-z0-9\-]{5,8}$
```

**4. 送出按鈕狀態**
```css
/* Default */
background: var(--color-button-bg);
border: 1px solid var(--color-input-border);
transition: all var(--duration-fast) var(--ease-out);

/* Hover */
background: var(--color-button-hover);
border-color: var(--color-input-focus);
box-shadow: 0 0 20px rgba(255,255,255,0.2);

/* Loading */
background: var(--color-button-bg);
cursor: wait;
/* 顯示 Spinner：旋轉的圓圈動畫 */

/* Disabled */
opacity: 0.3;
cursor: not-allowed;
```

#### 互動回饋流程 (Interaction Flow)

**送出成功：**
1. 按鈕顯示 Loading 動畫 (0.5s)
2. 表單整體 Fade-out (400ms)
3. 成功訊息 Fade-in (600ms)：
   ```
   ✓ 感謝您的回覆
   我們期待 2025/12/30 與您相見
   ```
4. 3 秒後訊息自動 Fade-out

**送出失敗：**
1. 按鈕停止 Loading
2. 表單上方顯示錯誤提示 (Slide-down)：
   ```
   ✗ 送出失敗，請稍後再試
   或聯繫客服：service@uspace.com.tw
   ```
3. 欄位恢復可編輯狀態

**即時驗證：**
* 手機 / Email / 停車位欄位：失去焦點 (blur) 時驗證
* 其他欄位：送出時才驗證
* 顯示錯誤時，自動捲動至第一個錯誤欄位

---

### 📏 元件尺寸規格明細 (Component Dimensions)

#### Hero 區域 (Header & Hero Section)

**整體配置**
* **容器高度：** 100vh (全螢幕高度)
* **最小高度：** 800px (Desktop) / 700px (Tablet) / 600px (Mobile)
* **內容垂直置中**

**INVITATION 標題**
* **字體大小：** 24px (Desktop) / 20px (Tablet) / 18px (Mobile)
* **字重：** 300 (Light)
* **字距：** 0.05em
* **上方留白：** 24px (--spacing-md)

**星球視覺容器**
* **容器尺寸：**
  * Desktop: 600px × 600px
  * Tablet: 400px × 400px
  * Mobile: 280px × 280px
* **光暈範圍：** 星球直徑的 110%（超出 10%）
* **圖層順序：**
  1. 光暈效果（最底層）
  2. 星球底圖
  3. USPACE Logo（置中）
  4. Premium Badge（Logo 下方 16px）

**USPACE Logo**
* **尺寸：** 360px × 100px (Desktop) / 280px × 78px (Tablet) / 240px × 67px (Mobile)
* **距離星球頂部：** 40%（視覺置中偏上）
* **發光效果：** text-shadow: 0 0 20px rgba(255,255,255,0.5)

**Premium Badge**
* **尺寸：** 180px × 50px (Desktop) / 140px × 39px (Tablet) / 120px × 33px (Mobile)
* **距離 Logo 底部：** 16px (--spacing-sm)

---

#### 內文區域 (Content Section)

**容器規格**
* **最大寬度：** 720px (Desktop) / 90% (Tablet) / 95% (Mobile)
* **水平置中**
* **段落間距：** 32px (--spacing-lg)

**段落文字**
* **字體大小：** 15px (Desktop) / 14px (Mobile)
* **行高：** 1.75 (--line-height-normal)
* **字重：** 400 (Regular)
* **顏色：** #ffffff (主文字白)
* **字間距：** 0（正常）

---

#### 活動資訊區 (Event Details)

**DATE 區塊**
* **標題字體：** 20px (Desktop) / 16px (Mobile)
* **字距：** 0.1em
* **日期字體：** 22px (Desktop) / 18px (Mobile)
* **時間字體：** 22px (Desktop) / 18px (Mobile)
* **行間距：** 8px (--spacing-xs)

**分隔線**
* **長度：** 120px
* **粗細：** 1px
* **顏色：** #333333
* **上下留白：** 24px (--spacing-md)

**LOCATION 區塊**
* **標題字體：** 20px (Desktop) / 16px (Mobile)
* **地點名稱：** 16px (Desktop) / 15px (Mobile)
* **地址字體：** 15px (Desktop) / 14px (Mobile)
* **行間距：** 8px (--spacing-xs)

---

#### 簽名區 (Signature Section)

**整體配置**
* **容器寬度：** 與內文區相同
* **垂直間距：** 96px (--spacing-3xl) 上下

**CEO 標題**
* **字體大小：** 14px (Desktop) / 12px (Mobile)
* **字重：** 400 (Regular)
* **下方間距：** 24px (--spacing-md)

**簽名圖片**
* **尺寸：** 160px × 60px (Desktop) / 120px × 45px (Mobile)
* **格式：** PNG 透明背景
* **下方間距：** 16px (--spacing-sm)

**簽名者姓名**
* **字體大小：** 16px (Desktop) / 14px (Mobile)
* **字重：** 500 (Medium)

---

#### 表單區域 (RSVP Form)

**整體配置**
* **容器寬度：** 500px (Desktop) / 400px (Tablet) / 100% (Mobile)
* **水平置中**

**RSVP 標題**
* **字體大小：** 18px (Desktop) / 15px (Mobile)
* **下方文字：** 18px (Desktop) / 15px (Mobile)
* **間距：** 32px (--spacing-lg)

**輸入欄位**
* **高度：** 48px
* **內距：** 12px 0 (上下)
* **邊框：** 底部 1px solid #333333
* **字體大小：** 15px (Desktop) / 14px (Mobile)
* **標籤字體：** 13px (Desktop) / 12px (Mobile)
* **欄位間距：** 24px (--spacing-md)

**單選按鈕組**
* **選項高度：** 40px
* **選項間距：** 16px (水平) / 12px (垂直，手機版)
* **圓圈直徑：** 20px
* **邊框粗細：** 2px
* **字體大小：** 14px (Desktop) / 13px (Mobile)

**送出按鈕**
* **寬度：** 100%
* **高度：** 52px
* **字體大小：** 16px (Desktop) / 15px (Mobile)
* **字重：** 500 (Medium)
* **上方間距：** 32px (--spacing-lg)
* **圓角：** 4px
* **邊框：** 1px solid #333333

---

#### 頁尾區域 (Footer Section)

**背景圖**
* **尺寸：** 1920px × 1080px
* **顯示方式：** background-size: cover
* **定位：** background-position: center
* **覆蓋：** 黑色漸層遮罩 rgba(0,0,0,0.6)

**注意事項**
* **字體大小：** 11px (Desktop) / 10px (Mobile)
* **行高：** 1.6
* **最大寬度：** 720px
* **間距：** 每條間隔 8px (--spacing-xs)

**Logo 牆容器**
* **上方留白：** 48px (--spacing-xl)
* **配置：**
  * Desktop: 1 行 6 列
  * Tablet: 2 行 3 列
  * Mobile: 2 行 3 列
* **Logo 間距：** 16px (--spacing-sm) 水平 / 24px (--spacing-md) 垂直

**單一 Logo**
* **尺寸：** 110px × 45px (Desktop) / 90px × 37px (Tablet) / 75px × 31px (Mobile)
* **濾鏡：** grayscale(1) opacity(0.7)
* **Hover 狀態：** grayscale(0) opacity(1)

---

### 🧩 各別元件動畫說明 (Component Breakdown)

我已將頁面拆分為 6 個主要元件，以下是各區塊的具體動態描述：

#### 1. 頁首 & 主視覺區 (Header & Hero)

此區塊為「**載入時 (On-Load)**」的動畫，是訪客的第一印象。

* **初始狀態：** 頁面完全為黑色。
* **動畫順序：**
    1.  **[0.0s - 1.5s] 黑色星球 (底圖)：**
        * **視覺：** 從 `opacity: 0` 開始。
        * **動畫：** 透過四周的「**光暈**」動態顯現。光暈應有輕微的「**呼吸感**」(Glow Pulse)，像是緩慢地、有生命力地明暗變化。
    2.  **[0.5s - 2.0s] INVITATION (標題)：**
        * **視覺：** 應為帶有金屬質感的字樣（或純白）。
        * **動畫 (A)：** `Fade-in`（淡入）顯現。
        * **動畫 (B)：** 顯現後，應有「**金屬光芒閃動**」(Sheen / Shimmer) 效果。**描述：**一道細長的光澤（斜角）從文字的左側掃描至右側，然後消失。此效果可每隔 5-7 秒循環一次，以保持低調的動態感。
    3.  **[0.7s - 2.5s] USPACE Logo & Premium 銘牌 (圖檔)：**
        * **視覺：** 兩個圖檔疊加於黑色球體上方。
        * **動畫：** 在星球和標題開始顯現後，先以 `Fade-in`（淡入）浮現 **USPACE Logo**，接著 **Premium 銘牌**延遲 0.3-0.5s 後才淡入，作為本次活動的視覺重點。它們應該是最後完成的視覺焦點。

#### 2. 活動文案區 (Main Content)

此區塊為「**滾動觸發 (Scroll-Triggered)**」動畫，目的是創造「滾動敘事」(Scroll-Telling) 體驗。

* **觸發：** 當使用者「開始向下滾動」時。
* **動畫效果 (通用)：**
    * **初始狀態：** 所有文字區塊 `opacity: 0`，且位置略微下移 (例如 `translateY: 20px`)。
    * **觸發動畫：** 當區塊進入可視範圍 (Viewport) 時，流暢地同時 `Fade-in`（淡入）並 `Slide-up`（輕微上移）至 `opacity: 1` 且 `translateY: 0` 的最終位置。
* **動畫順序：**
    * 「*USPACE 不只是一家停車公司...*」第一段文案，作為一個區塊浮現。
    * 「*2025 年...*」與「*2026 年...*」這兩行文案，作為第二個區塊浮現。
    * 「*誠摯邀請您...*」作為第三個區塊浮現。
    * **建議：** 為了讓浮現效果更細緻，可以為每個區塊中的「每一行文字」設置微小的延遲 (Stagger) 效果（例如每行延遲 80ms），讓它們像瀑布一樣依序浮現。

#### 3. 活動資訊區 (Event Details)

* **觸發：** 滾動觸發。
* **動畫：**
    * **DATE / LOCATION 區塊：** 採用與文案區相同的 `Fade-in` + `Slide-up` 效果。
    * **分隔線 (Horizontal Rule)：** 可使用「**繪製**」 (Draw) 動畫，讓線條的 `width` 從 0% 動畫到 100%。

#### 4. 邀請人簽核 (Host Signature)

* **觸發：** 滾動觸發。
* **動畫：** 此區塊代表正式與莊重，建議使用純粹的 `Fade-in`（淡入）即可，不需要位移。

#### 5. 回函表單區 (RSVP Form)

此區塊包含「**滾動觸發**」與「**使用者互動**」兩種視覺回饋。

* **滾動觸發：** "RSVP" 標題與下方的所有表單欄位，作為一個「**完整群組**」，在滾動到時一同 `Fade-in` + `Slide-up`。
* **互動視覺 (重要)：**
    1.  **輸入欄位 (Input Fields)：**
        * **Focus (焦點) 狀態：** 當使用者點擊任一欄位（如「姓名」）準備輸入時，該欄位的底線或外框應**變色**（例如變為高亮的白色/銀色），提供清晰的視覺回饋。
    2.  **單選按鈕 (Radio Buttons)：**
        * **Checked (選中) 狀態：** 必須有清楚的選中樣式（例如內圈實心填滿）。
    3.  **送出按鈕 (Submit Button) - [需新增此按鈕]：**
        * **視覺：** 應有一個風格一致的「確認送出」按鈕。
        * **Hover (懸停) 狀態：** 滑鼠移上時，按鈕應有反饋（例如：背景填滿、發出微光）。
        * **Success (成功) 狀態：** 按下送出後，表單區塊應 `Fade-out`（淡出），並 `Fade-in`（淡入）一段**成功訊息**（例如：「感謝您的回覆，我們期待您的蒞臨」）。

#### 6. 頁尾 (Footer)

* **觸發：** 滾動觸發。
* **背景圖：** 使用 `BG.png` 作為整個頁尾區塊的底圖，營造星空氛圍。
* **動畫：**
    * **注意事項 (Disclaimer)：** 滾動到底部時，此段文字 `Fade-in`。
    * **事業群 Logo 牆 (Logo Wall)：**
        * **動畫：** 滾動到時 `Fade-in`。
        * **建議：** 為了增加精緻感，建議採用「**交錯浮現 (Stagger Fade-in)**」效果，讓 6 個 Logo 從左至右，每個間隔 0.1s 依序浮現。

---

### 🔌 資料整合規範 (Data Integration)

#### API 端點 (Endpoints)

**送出邀請回函**
```
POST /api/rsvp
Content-Type: application/json
```

**請求格式 (Request Body)**
```json
{
  "name": "王小明",
  "company": "ABC 科技股份有限公司",
  "title": "技術總監",
  "phone": "0912345678",
  "email": "wang@example.com",
  "parking": "ABC-1234",
  "attendance": "2"
}
```

**出席意願及人數代碼**
| 值 | 含義 |
|----|------|
| `1` | 1位出席 |
| `2` | 2位出席 |
| `3` | 3位出席 |
| `4+` | 4位以上出席 |
| `not_attending` | 不克前來 |

**成功回應 (200 OK)**
```json
{
  "success": true,
  "message": "感謝您的回覆，我們期待您的蒞臨",
  "data": {
    "id": "rsvp_1234567890",
    "submittedAt": "2025-10-29T14:30:00Z"
  }
}
```

**失敗回應 (400 Bad Request)**
```json
{
  "success": false,
  "message": "驗證失敗",
  "errors": {
    "email": ["請輸入有效 Email"],
    "phone": ["請輸入有效手機號碼"],
    "parking": ["車號格式不正確"],
    "attendance": ["請選擇出席人數"]
  }
}
```

**失敗回應 (500 Server Error)**
```json
{
  "success": false,
  "message": "伺服器錯誤，請稍後再試"
}
```

#### Mock API 實作建議

**開發階段使用 Mock Service Worker (MSW)**
```javascript
// handlers.js
import { http, HttpResponse, delay } from 'msw'

export const handlers = [
  http.post('/api/rsvp', async ({ request }) => {
    const data = await request.json()

    // 模擬網路延遲
    await delay(1000)

    // 模擬驗證錯誤 (10% 機率)
    if (Math.random() < 0.1) {
      return HttpResponse.json(
        {
          success: false,
          message: "驗證失敗",
          errors: {
            email: ["Email 格式不正確"]
          }
        },
        { status: 400 }
      )
    }

    // 成功回應
    return HttpResponse.json({
      success: true,
      message: "感謝您的回覆，我們期待您的蒞臨",
      data: {
        id: `rsvp_${Date.now()}`,
        submittedAt: new Date().toISOString()
      }
    })
  })
]
```

**或使用簡易 setTimeout 模擬**
```javascript
// api.js
export const submitRSVP = (formData) => {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      // 90% 成功率
      if (Math.random() > 0.1) {
        resolve({
          success: true,
          message: "感謝您的回覆，我們期待您的蒞臨",
          data: {
            id: `rsvp_${Date.now()}`,
            submittedAt: new Date().toISOString()
          }
        })
      } else {
        reject({
          success: false,
          message: "送出失敗，請稍後再試"
        })
      }
    }, 1000)
  })
}
```

---

### ⚙️ 技術細節 (Technical Details)

#### 瀏覽器支援 (Browser Support)
* **Chrome/Edge：** 最新版本 - 2 (Chromium 120+)
* **Firefox：** 最新版本 - 2 (Firefox 121+)
* **Safari：** 最新版本 - 1 (Safari 17+)
* **iOS Safari：** iOS 16+
* **Android Chrome：** Android 10+

**不支援：** Internet Explorer

#### 圖片資源規格 (Image Assets)

**星球底圖 (Premium_Keyvisual.png)**
* **桌面尺寸：** 600px × 600px
* **平板尺寸：** 400px × 400px
* **手機尺寸：** 280px × 280px
* **格式：** PNG (保留透明度) 或 WebP
* **大小：** < 300KB
* **命名：** `Premium_Keyvisual.png`, `Premium_Keyvisual@2x.png`, `Premium_Keyvisual.webp`
* **視覺特性：** 黑色星球主體，周圍帶有白色光暈效果

**USPACE Logo (USPACE LOGO.png)**
* **桌面尺寸：** 360px × 100px（寬高比 3.6:1）
* **平板尺寸：** 280px × 78px
* **手機尺寸：** 240px × 67px
* **格式：** PNG 或 SVG (優先)
* **大小：** < 50KB
* **視覺特性：** 白色或銀色文字，需支援發光效果

**Premium 銘牌 (Premium Badge.png)**
* **桌面尺寸：** 180px × 50px（寬高比 3.6:1）
* **平板尺寸：** 140px × 39px
* **手機尺寸：** 120px × 33px
* **格式：** PNG 或 SVG (優先)
* **大小：** < 30KB
* **視覺特性：** 帶有邊框的徽章樣式

**CEO 簽名圖 (Signature.png)**
* **桌面尺寸：** 160px × 60px
* **平板尺寸：** 140px × 53px
* **手機尺寸：** 120px × 45px
* **格式：** PNG (保留透明度)
* **大小：** < 40KB
* **視覺特性：** 手寫簽名，白色或銀色

**事業群 Logo (6 個)**
* **桌面尺寸：** 每個 110px × 45px
* **平板尺寸：** 每個 90px × 37px
* **手機尺寸：** 每個 75px × 31px
* **格式：** PNG 或 SVG (優先)
* **大小：** 每個 < 20KB
* **命名：** `BU_UCARE.png`, `BU_UDRIVE.png`, `BU_USPACE.png`, `BU_UGO.png`, `BU_UCHARGING.png`, `BU_UWASH.png`
* **顯示順序：** 依上述命名順序由左至右排列
* **間距：** Logo 之間間隔 16px (--spacing-sm)

**頁尾背景 (BG.png)**
* **尺寸：** 1920px × 1080px (Full HD)
* **格式：** PNG 或 WebP
* **大小：** < 500KB
* **用途：** 作為頁尾區塊的星空背景，營造深邃神秘的氛圍
* **視覺特性：** 深色星空，帶有星點效果

**Retina 支援**
* Desktop/Tablet：提供 @2x 版本
* Mobile：使用標準版本即可

**圖片優化建議**
* 使用 `<picture>` 元素進行格式回退：
  ```html
  <picture>
    <source srcset="Premium_Keyvisual.webp" type="image/webp">
    <img src="Premium_Keyvisual.png" alt="USPACE Premium">
  </picture>
  ```
* 預載關鍵圖片：
  ```html
  <link rel="preload" as="image" href="Premium_Keyvisual.webp">
  ```

---

### 📋 開發檢查清單 (Development Checklist)

#### 視覺還原度
- [ ] 色彩系統完全符合規格
- [ ] 字體大小與行高正確（使用瀏覽器開發工具驗證）
- [ ] 字距 (letter-spacing) 符合規格
- [ ] 間距系統一致（檢查所有 section 間距）
- [ ] 圖片尺寸符合各裝置規格
- [ ] 星球呼吸光暈效果正確
- [ ] INVITATION 金屬光澤效果流暢
- [ ] Logo 與 Badge 相對位置正確
- [ ] 表單欄位高度與內距一致

#### 動畫完整性
- [ ] 載入時動畫順序正確
- [ ] 滾動觸發動畫流暢
- [ ] 文字瀑布效果細緻
- [ ] Logo 交錯浮現
- [ ] 所有動畫使用正確 easing

#### 響應式適配
- [ ] Desktop 顯示完整
- [ ] Tablet 縮放正確
- [ ] Mobile 佈局適配
- [ ] 橫向/直向切換正常
- [ ] 所有斷點測試通過

#### 表單功能
- [ ] 所有欄位驗證正確
- [ ] 錯誤訊息顯示清楚
- [ ] Focus 狀態視覺回饋
- [ ] 送出按鈕各狀態正常
- [ ] 成功/失敗流程完整

#### 跨瀏覽器測試
- [ ] Chrome 測試通過
- [ ] Safari 測試通過
- [ ] Firefox 測試通過
- [ ] iOS Safari 測試通過
- [ ] Android Chrome 測試通過

---

**文件版本：** v1.0
**最後更新：** 2025-10-29