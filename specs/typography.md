# 字型系統 (Typography)

## 📝 字型哲學

USPACE Premium 的字型系統強調**清晰可讀**與**科技美感**，以無襯線字體為主，搭配適度的字距與行高，營造專業且現代的閱讀體驗。

---

## 🔤 字型家族 (Font Family)

### 1. 主要字型 (Primary Font)

#### 英文字型
```css
--font-primary-en: 'Inter', 'Helvetica Neue', Arial, sans-serif;
```

**選擇理由**：
- Inter 是專為螢幕顯示優化的無襯線字體
- 具備優秀的易讀性與現代感
- 支援多種字重，適合階層化設計

**替代方案**：
- **Outfit**：圓潤幾何感，適合科技品牌
- **Space Grotesk**：帶有太空感的無襯線字體
- **Sora**：現代簡潔，適合 UI 介面

#### 中文字型
```css
--font-primary-zh: 'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
```

**選擇理由**：
- Noto Sans TC 是 Google 開發的開源字型
- 筆畫清晰，易於閱讀
- 與 Inter 搭配協調

**替代方案**：
- **思源黑體 (Source Han Sans)**：Adobe 開發，筆畫更細緻
- **台北黑體 (Taipei Sans)**：台灣設計，現代簡約

### 2. 等寬字型 (Monospace Font)
用於顯示程式碼、數字等需要對齊的內容。

```css
--font-monospace: 'JetBrains Mono', 'Fira Code', 'Consolas', monospace;
```

**使用場景**：
- 日期時間顯示（2025.12.30 / 13:30-15:30）
- Email 地址
- 電話號碼
- 特殊代碼

---

## ⚖️ 字重系統 (Font Weights)

定義清晰的字重階層，避免使用過多字重。

```css
--font-weight-light: 300;        /* 輕盈 - 裝飾性文字 */
--font-weight-regular: 400;      /* 標準 - 內文主體 */
--font-weight-medium: 500;       /* 中等 - 次標題 */
--font-weight-semibold: 600;     /* 半粗 - 強調文字 */
--font-weight-bold: 700;         /* 粗體 - 主標題 */
--font-weight-extrabold: 800;    /* 超粗 - Logo */
```

### 字重使用指南

| 字重 | 用途 | 範例 |
|------|------|------|
| **800 Extra Bold** | Logo、品牌名稱 | "USPACE" |
| **700 Bold** | 主標題、區段標題 | "邀請函 INVITATION" |
| **600 Semi Bold** | 次標題、強調資訊 | 日期時間標題 |
| **500 Medium** | 表單標籤、按鈕文字 | "姓名"、"公司名" |
| **400 Regular** | 內文段落、說明文字 | 邀請函正文 |
| **300 Light** | 註解、輔助說明 | 頁尾說明文字 |

---

## 📐 字型尺度 (Font Scale)

基於 **1.250 (Major Third)** 比例系統，確保視覺層次協調。

### 桌面版 (Desktop) - 基準 16px

```css
/* 標題層級 */
--font-size-h1: 48px;      /* 3.000rem - 主 Logo */
--font-size-h2: 36px;      /* 2.250rem - 大標題 */
--font-size-h3: 28px;      /* 1.750rem - 區段標題 */
--font-size-h4: 24px;      /* 1.500rem - 次標題 */
--font-size-h5: 20px;      /* 1.250rem - 小標題 */

/* 內文層級 */
--font-size-body-xl: 18px;  /* 1.125rem - 重要內文 */
--font-size-body-lg: 16px;  /* 1.000rem - 標準內文 */
--font-size-body-md: 15px;  /* 0.938rem - 表單輸入、地點名稱 */
--font-size-body-base: 14px; /* 0.875rem - 次要內文 */
--font-size-body-sm: 12px;   /* 0.750rem - 輔助說明 */

/* 特殊用途 */
--font-size-caption: 12px;   /* 0.750rem - 註解 */
--font-size-overline: 10px;  /* 0.625rem - 上標文字 */
```

### 平板版 (Tablet) - 基準 14px

```css
--font-size-h1: 40px;      /* 2.857rem */
--font-size-h2: 32px;      /* 2.286rem */
--font-size-h3: 24px;      /* 1.714rem */
--font-size-h4: 20px;      /* 1.429rem */
--font-size-body-lg: 14px; /* 1.000rem */
--font-size-body-base: 13px; /* 0.929rem */
```

### 手機版 (Mobile) - 基準 14px

```css
--font-size-h1: 32px;      /* 2.286rem */
--font-size-h2: 28px;      /* 2.000rem */
--font-size-h3: 20px;      /* 1.429rem */
--font-size-h4: 18px;      /* 1.286rem */
--font-size-h5: 16px;      /* 1.143rem */
--font-size-body-lg: 14px; /* 1.000rem */
--font-size-body-md: 14px; /* 1.000rem */
--font-size-body-base: 13px; /* 0.929rem */
```

---

## 📏 行高系統 (Line Heights)

根據字型大小選擇適當的行高，確保閱讀舒適度。

```css
/* 緊密行高 - 用於標題 */
--line-height-tight: 1.2;     /* 標題、Logo */
--line-height-snug: 1.375;    /* 次標題 */

/* 標準行高 - 用於內文 */
--line-height-normal: 1.5;    /* 標準內文 */
--line-height-relaxed: 1.625; /* 舒適閱讀 */

/* 寬鬆行高 - 用於長文 */
--line-height-loose: 1.75;    /* 大段落文字 */
--line-height-extra-loose: 2; /* 特殊排版 */
```

### 行高使用建議

| 字型尺寸 | 建議行高 | 計算值 | 用途 |
|---------|---------|--------|------|
| **48px (h1)** | 1.2 | 58px | USPACE Logo |
| **36px (h2)** | 1.3 | 47px | 主標題 |
| **28px (h3)** | 1.4 | 39px | 區段標題 |
| **18px (body-xl)** | 1.5 | 27px | 重要內文 |
| **16px (body-lg)** | 1.5 | 24px | 標準內文 |
| **14px (body-base)** | 1.6 | 22px | 表單標籤 |
| **12px (caption)** | 1.5 | 18px | 註解說明 |

---

## 🔤 字距設定 (Letter Spacing)

適度的字距可提升可讀性與質感。

```css
/* 緊縮字距 */
--letter-spacing-tighter: -0.05em;  /* Logo、大標題 */
--letter-spacing-tight: -0.025em;   /* 次標題 */

/* 標準字距 */
--letter-spacing-normal: 0;         /* 內文預設 */

/* 放寬字距 */
--letter-spacing-wide: 0.025em;     /* 強調文字 */
--letter-spacing-wider: 0.05em;     /* 小字放大易讀 */
--letter-spacing-widest: 0.1em;     /* 裝飾性標題 */
```

### 字距使用原則

- **大字緊縮**：48px 以上標題使用 `-0.05em`，避免鬆散
- **小字放寬**：12px 以下文字使用 `0.05em`，提升易讀性
- **全大寫放寬**：大寫英文標題使用 `0.1em`
- **中文標準**：中文內文維持 `0` (不調整)

---

## 📋 字型樣式定義 (Typography Styles)

### 1. 標題樣式 (Headings)

#### H1 - 主 Logo
```css
.typography-h1 {
  font-family: var(--font-primary-en);
  font-size: var(--font-size-h1);      /* 48px */
  font-weight: var(--font-weight-extrabold); /* 800 */
  line-height: var(--line-height-tight);     /* 1.2 */
  letter-spacing: var(--letter-spacing-tighter); /* -0.05em */
  color: var(--color-white);
}
```

**使用場景**：
- "USPACE" Logo 主標
- Premium Badge 文字

#### H2 - 大標題
```css
.typography-h2 {
  font-family: var(--font-primary-zh);
  font-size: var(--font-size-h2);      /* 36px */
  font-weight: var(--font-weight-bold); /* 700 */
  line-height: var(--line-height-snug); /* 1.3 */
  letter-spacing: var(--letter-spacing-tight); /* -0.025em */
  color: var(--color-white);
}
```

**使用場景**：
- "邀請函 INVITATION" 標題
- 區段主標題

#### H3 - 區段標題
```css
.typography-h3 {
  font-family: var(--font-primary-zh);
  font-size: var(--font-size-h3);      /* 28px */
  font-weight: var(--font-weight-semibold); /* 600 */
  line-height: var(--line-height-snug); /* 1.375 */
  letter-spacing: 0;
  color: var(--color-white);
}
```

**使用場景**：
- "2025 年 USPACE 世界發展會議"

#### H4 - 次標題
```css
.typography-h4 {
  font-family: var(--font-primary-zh);
  font-size: var(--font-size-h4);      /* 24px */
  font-weight: var(--font-weight-semibold); /* 600 */
  line-height: var(--line-height-normal); /* 1.5 */
  letter-spacing: 0;
  color: var(--color-white-90);
}
```

**使用場景**：
- 日期時間標題
- 地點標題

### 2. 內文樣式 (Body Text)

#### Body XL - 重要內文
```css
.typography-body-xl {
  font-family: var(--font-primary-zh);
  font-size: var(--font-size-body-xl);  /* 18px */
  font-weight: var(--font-weight-regular); /* 400 */
  line-height: var(--line-height-relaxed); /* 1.625 */
  letter-spacing: 0;
  color: var(--color-white-70);
}
```

**使用場景**：
- 邀請函主要段落文字
- 重要說明事項

#### Body Large - 標準內文
```css
.typography-body-lg {
  font-family: var(--font-primary-zh);
  font-size: var(--font-size-body-lg);  /* 16px */
  font-weight: var(--font-weight-regular); /* 400 */
  line-height: var(--line-height-normal); /* 1.5 */
  letter-spacing: 0;
  color: var(--color-white-70);
}
```

**使用場景**：
- 一般段落文字
- 說明文案

#### Body Medium - 表單內文
```css
.typography-body-md {
  font-family: var(--font-primary-zh);
  font-size: var(--font-size-body-md);  /* 15px */
  font-weight: var(--font-weight-regular); /* 400 */
  line-height: var(--line-height-normal); /* 1.5 */
  letter-spacing: 0;
  color: var(--color-black);  /* 表單輸入使用黑色 */
}
```

**使用場景**：
- 表單輸入文字（白色背景）
- 地點名稱

#### Body Base - 次要內文
```css
.typography-body-base {
  font-family: var(--font-primary-zh);
  font-size: var(--font-size-body-base); /* 14px */
  font-weight: var(--font-weight-regular); /* 400 */
  line-height: var(--line-height-normal); /* 1.5 */
  letter-spacing: 0;
  color: var(--color-white-50);
}
```

**使用場景**：
- 表單標籤文字
- 輔助說明

### 3. 特殊樣式 (Special Styles)

#### Caption - 註解文字
```css
.typography-caption {
  font-family: var(--font-primary-zh);
  font-size: var(--font-size-caption);  /* 12px */
  font-weight: var(--font-weight-regular); /* 400 */
  line-height: var(--line-height-normal); /* 1.5 */
  letter-spacing: var(--letter-spacing-wider); /* 0.05em */
  color: var(--color-gray-300);
}
```

**使用場景**：
- 頁尾說明
- 法律聲明
- 表單輔助提示

#### Monospace - 等寬數字
```css
.typography-mono {
  font-family: var(--font-monospace);
  font-size: var(--font-size-body-lg);  /* 16px */
  font-weight: var(--font-weight-medium); /* 500 */
  line-height: var(--line-height-normal); /* 1.5 */
  letter-spacing: 0;
  color: var(--color-white);
  font-variant-numeric: tabular-nums;  /* 數字等寬 */
}
```

**使用場景**：
- 日期：2025 / 12 / 30
- 時間：13:30 - 15:30
- Email / 電話號碼

#### Link - 連結文字
```css
.typography-link {
  font-family: inherit;
  font-size: inherit;
  font-weight: var(--font-weight-medium); /* 500 */
  line-height: inherit;
  letter-spacing: inherit;
  color: var(--color-info);
  text-decoration: underline;
  text-underline-offset: 2px;
}

.typography-link:hover {
  color: var(--color-info-light);
  text-decoration: none;
}
```

---

## 🎯 字型使用情境對照

### 邀請函頁面元素對照表

| 元素 | 樣式類別 | 字型 | 大小 | 字重 | 顏色 |
|------|---------|------|------|------|------|
| USPACE Logo | `.typography-h1` | Inter | 48px | 800 | `--color-white` |
| "邀請函" 標題 | 圖片 (Invitation.png) | - | - | - | - |
| 會議名稱 | `.typography-h3` | Noto Sans TC | 28px | 600 | `--color-white` |
| DATE 標題 | 圖片 (Date.png) | - | - | - | - |
| LOCATION 標題 | 圖片 (Location.png) | - | - | - | - |
| 內文段落 | `.typography-body-xl` | Noto Sans TC | 18px | 400 | `--color-white-70` |
| 日期時間 | `.typography-mono` | JetBrains Mono | 16px | 500 | `--color-white` |
| 地點名稱 | `.typography-body-md` | Noto Sans TC | 15px | 400 | `--color-white-70` |
| 地點資訊 | `.typography-body-lg` | Noto Sans TC | 16px | 400 | `--color-white-70` |
| CEO 簽名說明 | `.typography-body-base` | Noto Sans TC | 14px | 400 | `--color-white-50` |
| 表單標籤 | `.typography-body-base` | Noto Sans TC | 14px | 400 | `--color-white` |
| 表單輸入文字 | `.typography-body-md` | Noto Sans TC | 15px | 400 | `--color-black` |
| 頁尾說明 | `.typography-caption` | Noto Sans TC | 12px | 400 | `--color-gray-300` |

---

## 🛠️ 實作範例

### CSS Variables 定義
```css
:root {
  /* Font Families */
  --font-primary-en: 'Inter', sans-serif;
  --font-primary-zh: 'Noto Sans TC', sans-serif;
  --font-monospace: 'JetBrains Mono', monospace;

  /* Font Weights */
  --font-weight-regular: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;
  --font-weight-bold: 700;
  --font-weight-extrabold: 800;

  /* Font Sizes */
  --font-size-h1: 48px;
  --font-size-h2: 36px;
  --font-size-h5: 20px;
  --font-size-body-xl: 18px;
  --font-size-body-lg: 16px;
  --font-size-body-md: 15px;

  /* Line Heights */
  --line-height-tight: 1.2;
  --line-height-normal: 1.5;
  --line-height-relaxed: 1.625;

  /* Letter Spacing */
  --letter-spacing-tighter: -0.05em;
  --letter-spacing-normal: 0;
  --letter-spacing-wider: 0.05em;
}
```

### Tailwind Config 定義
```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      fontFamily: {
        'sans': ['Inter', 'Noto Sans TC', 'sans-serif'],
        'mono': ['JetBrains Mono', 'monospace'],
      },
      fontSize: {
        'h1': ['48px', { lineHeight: '1.2', letterSpacing: '-0.05em' }],
        'h2': ['36px', { lineHeight: '1.3', letterSpacing: '-0.025em' }],
        'h5': ['20px', { lineHeight: '1.4', letterSpacing: '0.1em' }],
        'body-xl': ['18px', { lineHeight: '1.625' }],
        'body-lg': ['16px', { lineHeight: '1.5' }],
        'body-md': ['15px', { lineHeight: '1.5' }],
      },
      fontWeight: {
        'regular': 400,
        'medium': 500,
        'semibold': 600,
        'bold': 700,
        'extrabold': 800,
      },
    },
  },
}
```

### SCSS Mixins 定義
```scss
// _typography.scss
@mixin typography-h1 {
  font-family: var(--font-primary-en);
  font-size: var(--font-size-h1);
  font-weight: var(--font-weight-extrabold);
  line-height: var(--line-height-tight);
  letter-spacing: var(--letter-spacing-tighter);
  color: var(--color-white);
}

@mixin typography-body-xl {
  font-family: var(--font-primary-zh);
  font-size: var(--font-size-body-xl);
  font-weight: var(--font-weight-regular);
  line-height: var(--line-height-relaxed);
  color: var(--color-white-70);
}
```

---

## 📱 響應式字型策略

### 使用 clamp() 實現流體字型
```css
/* 自適應字型大小 */
.typography-h1 {
  font-size: clamp(32px, 5vw, 48px);  /* 最小 32px, 最大 48px */
}

.typography-h2 {
  font-size: clamp(28px, 4vw, 36px);
}

.typography-body-xl {
  font-size: clamp(16px, 2vw, 18px);
}
```

### 媒體查詢斷點
```css
/* 平板 (≤1024px) */
@media (max-width: 1024px) {
  :root {
    --font-size-h1: 40px;
    --font-size-h2: 32px;
    --font-size-body-xl: 16px;
  }
}

/* 手機 (≤640px) */
@media (max-width: 640px) {
  :root {
    --font-size-h1: 32px;
    --font-size-h2: 28px;
    --font-size-body-xl: 14px;
  }
}
```

---

## ✅ 設計檢查清單

與設計師確認時，請檢查：

- [ ] 所有字型樣式已在 Figma 中定義為 Text Styles
- [ ] 字型家族已明確指定（英文/中文/等寬）
- [ ] 字重層級至少包含 Regular/Medium/Bold
- [ ] 字型尺度系統完整（h1~h5 + body 層級）
- [ ] 行高數值已明確定義（不使用 auto）
- [ ] 字距調整有明確標示（特別是標題）
- [ ] 響應式斷點的字型變化已定義
- [ ] 特殊情境（如等寬數字）有獨立樣式

---

**相關文件**：
- [README.md](./README.md) - 規範概覽
- [colors.md](./colors.md) - 色彩系統
- [spacing.md](./spacing.md) - 間距系統

**最後更新**：2025-10-29
