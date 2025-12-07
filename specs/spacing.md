# 間距與佈局 (Spacing & Layout)

## 📐 間距哲學

USPACE Premium 的間距系統基於 **8px 基準單位 (Base Unit)**，確保所有元素的對齊與節奏感一致。適度的留白營造呼吸感，避免擁擠，提升閱讀體驗。

---

## 🔢 間距尺度系統 (Spacing Scale)

### 基準單位：8px

所有間距均為 8px 的倍數，確保像素完美 (Pixel Perfect) 對齊。

```css
/* 間距尺度 - 基於 8px */
--space-0: 0px;        /* 無間距 */
--space-1: 4px;        /* 0.5x - 微小間距 */
--space-2: 8px;        /* 1x - 基準單位 */
--space-3: 12px;       /* 1.5x - 緊湊間距 */
--space-4: 16px;       /* 2x - 標準間距 */
--space-5: 20px;       /* 2.5x - 舒適間距 */
--space-6: 24px;       /* 3x - 中等間距 */
--space-8: 32px;       /* 4x - 大間距 */
--space-10: 40px;      /* 5x - 區段間距 */
--space-12: 48px;      /* 6x - 大區段間距 */
--space-16: 64px;      /* 8x - 超大間距 */
--space-20: 80px;      /* 10x - 主要區塊間距 */
--space-24: 96px;      /* 12x - 頁面區段間距 */
--space-32: 128px;     /* 16x - 極大間距 */
```

### 語義化別名 (Semantic Aliases)

為了提高可讀性，我們同時提供語義化命名別名：

```css
/* 語義化間距別名 - 指向基礎間距變數 */
--spacing-xs: var(--space-2);    /* 8px - Extra Small */
--spacing-sm: var(--space-4);    /* 16px - Small */
--spacing-md: var(--space-6);    /* 24px - Medium */
--spacing-lg: var(--space-8);    /* 32px - Large */
--spacing-xl: var(--space-12);   /* 48px - Extra Large */
--spacing-2xl: var(--space-16);  /* 64px - 2X Large */
--spacing-3xl: var(--space-24);  /* 96px - 3X Large */
```

**命名規範說明**：
- **數字命名** (`space-1`, `space-2`...)：精確控制，適合組件開發
- **語義化命名** (`spacing-xs`, `spacing-lg`...)：直觀易懂，適合內容排版

兩種命名可以混用，根據情境選擇最合適的方式。

---

### 間距使用指南

| 數字命名 | 語義化別名 | 數值 | 用途 | 範例 |
|---------|-----------|------|------|------|
| `space-1` | - | 4px | 文字與圖標間距、圖標內邊距 | Icon padding |
| `space-2` | `spacing-xs` | 8px | 元素最小間距、緊密列表 | 勾選框與文字間距 |
| `space-3` | - | 12px | 小元件內邊距 | 按鈕內邊距（上下） |
| `space-4` | `spacing-sm` | 16px | 標準元件內邊距 | 輸入框內邊距 |
| `space-5` | - | 20px | 元件間距 | 表單欄位上下間距 |
| `space-6` | `spacing-md` | 24px | 卡片內邊距 | 表單容器內邊距 |
| `space-8` | `spacing-lg` | 32px | 段落間距 | 文字區塊間距 |
| `space-10` | - | 40px | 小區段間距 | 日期與地點區塊間距 |
| `space-12` | `spacing-xl` | 48px | 中區段間距 | Logo 與內文間距 |
| `space-16` | `spacing-2xl` | 64px | 大區段間距 | 主視覺與內容間距 |
| `space-20` | - | 80px | 主要區塊間距 | Header 與 Body 間距 |
| `space-24` | `spacing-3xl` | 96px | 頁面區段間距 | Body 與 Footer 間距 |

---

## 📦 容器系統 (Container System)

### 最大寬度 (Max Width)

```css
--container-xs: 480px;    /* 小型表單、對話框 */
--container-sm: 640px;    /* 手機橫向、小螢幕 */
--container-md: 768px;    /* 平板直向 */
--container-lg: 1024px;   /* 平板橫向、小筆電 */
--container-xl: 1280px;   /* 桌面標準 - 主內容區 */
--container-2xl: 1536px;  /* 大桌面 */
--container-full: 100%;   /* 全寬 */
```

### 容器內邊距 (Container Padding)

#### 頁面容器 (Page Container)
用於整個頁面的最外層容器,控制左右邊距。

```css
/* 桌面版 (≥1024px) */
--page-padding-x: 80px;   /* 頁面左右內邊距 */

/* 平板版 (768px - 1023px) */
--page-padding-x-md: 40px;

/* 手機版 (≤767px) */
--page-padding-x-sm: 20px;
```

#### 內容區塊內邊距 (Section Padding)
用於各個內容區塊 (Section) 的內部間距。

```css
/* 桌面版 (≥1024px) */
--section-padding-x: 48px;  /* 區塊左右內邊距 */
--section-padding-y: 80px;  /* 區塊上下內邊距 */

/* 平板版 (768px - 1023px) */
--section-padding-x-md: 32px;
--section-padding-y-md: 64px;

/* 手機版 (≤767px) */
--section-padding-x-sm: 16px;
--section-padding-y-sm: 40px;
```

### 容器應用

#### 頁面主容器 (用於整體佈局)
```css
.page-container {
  max-width: var(--container-xl);    /* 1280px */
  margin-inline: auto;                /* 水平置中 */
  padding-inline: var(--page-padding-x);   /* 左右內邊距: 80px */
  /* 無上下 padding */
}
```

#### 內容區塊容器 (用於 Section 內部)
```css
.section-container {
  padding-inline: var(--section-padding-x); /* 左右內邊距: 48px */
  padding-block: var(--section-padding-y);  /* 上下內邊距: 80px */
}
```

#### RSVP 表單容器
```css
.container-form {
  max-width: 500px;                  /* 500px */
  margin-inline: auto;
  padding: var(--space-6);           /* 24px */
  background: rgba(18, 18, 18, 0.7); /* 半透明背景 */
  backdrop-filter: blur(10px);       /* 毛玻璃效果 */
}
```

---

## 🎨 元件間距規範 (Component Spacing)

### 1. 標題與內文

```css
/* 標題下方間距 */
.heading-spacing {
  margin-bottom: var(--space-8);  /* 32px */
}

/* 段落間距 */
.paragraph-spacing {
  margin-bottom: var(--space-6);  /* 24px */
}

/* 最後一個段落 */
.paragraph-spacing:last-child {
  margin-bottom: 0;
}
```

### 2. 表單元件

#### 表單欄位組 (Form Group)
```css
.form-group {
  margin-bottom: var(--space-5);  /* 20px */
}

/* 表單標籤與輸入框間距 */
.form-label {
  margin-bottom: var(--space-2);  /* 8px */
}
```

#### 輸入框 (Input)
```css
.input {
  padding-inline: var(--space-4);  /* 左右 16px */
  padding-block: var(--space-3);   /* 上下 12px */
  height: 48px;                    /* 固定高度 */
}
```

#### 按鈕 (Button)
```css
.button {
  padding-inline: var(--space-8);  /* 左右 32px */
  padding-block: var(--space-3);   /* 上下 12px */
  min-height: 52px;                /* 最小點擊區域 */
}

/* 按鈕組間距 */
.button-group {
  gap: var(--space-4);  /* 16px */
}
```

#### 勾選框與選項 (Checkbox)
```css
.checkbox-wrapper {
  display: flex;
  align-items: center;
  gap: var(--space-2);              /* 勾選框與文字間距 8px */
  margin-bottom: var(--space-4);    /* 選項上下間距 16px */
}

.checkbox {
  width: 20px;
  height: 20px;
  flex-shrink: 0;                   /* 不縮小 */
}
```

### 3. Logo 與品牌區塊

```css
/* USPACE Logo 區塊 */
.logo-section {
  margin-bottom: var(--space-12);   /* 48px */
}

/* 六大事業單位 Logo 列 */
.brand-logos {
  display: flex;
  justify-content: center;
  gap: var(--space-6);              /* Logo 間距 24px */
  padding-block: var(--space-8);    /* 上下內邊距 32px */
}

.brand-logo {
  width: 80px;                      /* Logo 寬度 */
  height: auto;
}
```

### 4. 資訊區塊

```css
/* 日期/地點區塊 */
.info-block {
  margin-bottom: var(--space-10);   /* 40px */
}

/* 圖標與文字 */
.info-item {
  display: flex;
  align-items: center;
  gap: var(--space-3);              /* 12px */
  margin-bottom: var(--space-4);    /* 16px */
}

.info-icon {
  width: 24px;
  height: 24px;
  flex-shrink: 0;
}
```

### 5. CEO 簽名區
```css
.signature-section {
  margin-top: var(--space-12);      /* 48px */
  margin-bottom: var(--space-12);   /* 48px */
  text-align: center;
}

.signature-image {
  width: 120px;
  height: auto;
  margin-bottom: var(--space-3);    /* 12px */
}

.signature-name {
  margin-bottom: var(--space-1);    /* 4px */
}
```

---

## 🌐 響應式斷點 (Responsive Breakpoints)

### 斷點定義

```css
/* 斷點變數 */
--breakpoint-xs: 480px;   /* 小手機 */
--breakpoint-sm: 640px;   /* 手機 */
--breakpoint-md: 768px;   /* 平板直向 */
--breakpoint-lg: 1024px;  /* 平板橫向 */
--breakpoint-xl: 1280px;  /* 桌面 */
--breakpoint-2xl: 1536px; /* 大桌面 */
```

### 媒體查詢使用

```css
/* Mobile First 策略 */

/* 基準：手機版 (≤640px) */
.section {
  padding: var(--space-8);  /* 32px */
}

/* 平板版 (≥768px) */
@media (min-width: 768px) {
  .section {
    padding: var(--space-12);  /* 48px */
  }
}

/* 桌面版 (≥1024px) */
@media (min-width: 1024px) {
  .section {
    padding: var(--space-16);  /* 64px */
  }
}
```

### 響應式間距調整

| 元素 | 手機版 | 平板版 | 桌面版 |
|------|--------|--------|--------|
| 頁面內邊距 | 16px | 32px | 48px |
| 區段間距 | 40px | 64px | 80px |
| 標題下間距 | 24px | 32px | 32px |
| 段落間距 | 16px | 20px | 24px |
| 表單欄位間距 | 16px | 20px | 20px |
| Logo 列間距 | 16px | 20px | 24px |

---

## 📏 網格系統 (Grid System)

### 12 欄網格

```css
.grid-container {
  display: grid;
  grid-template-columns: repeat(12, 1fr);
  gap: var(--space-6);  /* 24px */
  max-width: var(--container-xl);
  margin-inline: auto;
}

/* 響應式網格 */
@media (max-width: 1023px) {
  .grid-container {
    grid-template-columns: repeat(8, 1fr);
    gap: var(--space-4);  /* 16px */
  }
}

@media (max-width: 767px) {
  .grid-container {
    grid-template-columns: repeat(4, 1fr);
    gap: var(--space-3);  /* 12px */
  }
}
```

### 欄位跨度

```css
/* 全寬 (12/12) */
.col-full {
  grid-column: span 12;
}

/* 半寬 (6/12) */
.col-half {
  grid-column: span 6;
}

/* 三分之一 (4/12) */
.col-third {
  grid-column: span 4;
}

/* 表單容器 (8/12 置中) */
.col-form {
  grid-column: 3 / 11;  /* 從第3欄到第11欄 */
}

@media (max-width: 1023px) {
  .col-form {
    grid-column: 2 / 8;   /* 平板：從第2欄到第8欄 */
  }
}

@media (max-width: 767px) {
  .col-form {
    grid-column: span 4;  /* 手機：全寬 */
  }
}
```

---

## 🎯 頁面佈局結構 (Page Layout)

### 邀請函頁面佈局

```css
/* 主容器 */
.page-container {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background: var(--color-black);
  position: relative;
  overflow-x: hidden;
}

/* 背景層 */
.background-layer {
  position: absolute;
  inset: 0;
  z-index: 0;
}

/* 內容層 */
.content-layer {
  position: relative;
  z-index: 1;
  display: flex;
  flex-direction: column;
  gap: var(--space-16);  /* 主要區塊間距 64px */
  padding-block: var(--space-20);  /* 上下 80px */
}
```

### 區段結構

```html
<!-- 區段間距範例 -->
<div class="page-container">
  <!-- 1. 主視覺區 -->
  <section class="hero-section">
    <!-- 光暈 Keyvisual -->
    <div class="keyvisual-wrapper" style="margin-bottom: var(--space-16);">
      <img src="Premium_Keyvisual.png" alt="USPACE Premium">
    </div>
  </section>

  <!-- 2. Logo 與標題區 -->
  <section class="header-section" style="margin-bottom: var(--space-12);">
    <img src="USPACE_LOGO.png" alt="USPACE" style="margin-bottom: var(--space-8);">
    <h1 class="typography-h1">Premium</h1>
  </section>

  <!-- 3. 邀請函內容區 -->
  <section class="invitation-section" style="margin-bottom: var(--space-16);">
    <!-- 文字段落，每段間距 var(--space-6) -->
  </section>

  <!-- 4. 日期時間區 -->
  <section class="datetime-section" style="margin-bottom: var(--space-10);">
    <!-- 資訊項目 -->
  </section>

  <!-- 5. 簽名區 -->
  <section class="signature-section" style="margin-bottom: var(--space-16);">
    <!-- CEO 簽名 -->
  </section>

  <!-- 6. RSVP 表單區 -->
  <section class="form-section" style="margin-bottom: var(--space-12);">
    <!-- 表單容器 -->
  </section>

  <!-- 7. 品牌 Logo 列 -->
  <section class="brand-logos-section">
    <!-- 六大事業單位 Logo -->
  </section>
</div>
```

---

## 🛠️ 實作範例

### CSS Variables 定義
```css
:root {
  /* Spacing Scale */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;
  --space-16: 64px;
  --space-20: 80px;
  --space-24: 96px;

  /* Semantic Spacing Aliases */
  --spacing-xs: var(--space-2);    /* 8px */
  --spacing-sm: var(--space-4);    /* 16px */
  --spacing-md: var(--space-6);    /* 24px */
  --spacing-lg: var(--space-8);    /* 32px */
  --spacing-xl: var(--space-12);   /* 48px */
  --spacing-2xl: var(--space-16);  /* 64px */
  --spacing-3xl: var(--space-24);  /* 96px */

  /* Container Widths */
  --container-sm: 640px;
  --container-md: 768px;
  --container-lg: 1024px;
  --container-xl: 1280px;

  /* Container Padding */
  --container-padding-x: 48px;
  --container-padding-y: 80px;

  /* Breakpoints */
  --breakpoint-sm: 640px;
  --breakpoint-md: 768px;
  --breakpoint-lg: 1024px;
  --breakpoint-xl: 1280px;
}
```

### Tailwind Config 定義
```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      spacing: {
        '1': '4px',
        '2': '8px',
        '3': '12px',
        '4': '16px',
        '5': '20px',
        '6': '24px',
        '8': '32px',
        '10': '40px',
        '12': '48px',
        '16': '64px',
        '20': '80px',
        '24': '96px',
        // Semantic aliases
        'xs': '8px',
        'sm': '16px',
        'md': '24px',
        'lg': '32px',
        'xl': '48px',
        '2xl': '64px',
        '3xl': '96px',
      },
      maxWidth: {
        'container-sm': '640px',
        'container-md': '768px',
        'container-lg': '1024px',
        'container-xl': '1280px',
      },
      screens: {
        'sm': '640px',
        'md': '768px',
        'lg': '1024px',
        'xl': '1280px',
        '2xl': '1536px',
      },
    },
  },
}
```

### SCSS Variables 定義
```scss
// _spacing.scss
$space-1: 4px;
$space-2: 8px;
$space-3: 12px;
$space-4: 16px;
$space-6: 24px;
$space-8: 32px;
$space-12: 48px;
$space-16: 64px;
$space-24: 96px;

// Semantic aliases
$spacing-xs: $space-2;    // 8px
$spacing-sm: $space-4;    // 16px
$spacing-md: $space-6;    // 24px
$spacing-lg: $space-8;    // 32px
$spacing-xl: $space-12;   // 48px
$spacing-2xl: $space-16;  // 64px
$spacing-3xl: $space-24;  // 96px

// Container
$container-xl: 1280px;
$container-padding-x: 48px;
$container-padding-y: 80px;

// Breakpoints
$breakpoint-sm: 640px;
$breakpoint-md: 768px;
$breakpoint-lg: 1024px;
$breakpoint-xl: 1280px;
```

---

## 📱 響應式間距策略

### Clamp 動態間距
```css
/* 自適應間距 */
.section-spacing {
  padding-block: clamp(40px, 8vw, 80px);  /* 最小 40px, 最大 80px */
}

.heading-spacing {
  margin-bottom: clamp(24px, 4vw, 32px);
}
```

### 容器查詢 (Container Queries)
```css
/* 基於容器寬度的間距調整 */
@container (min-width: 640px) {
  .form-group {
    margin-bottom: var(--space-6);  /* 從 20px 增加到 24px */
  }
}
```

---

## ✅ 設計檢查清單

與設計師確認時，請檢查：

- [ ] 所有間距均為 8px 的倍數（或 4px 用於微調）
- [ ] 間距系統有明確的命名規範（space-1, space-2...）
- [ ] 容器最大寬度已定義（至少包含 sm/md/lg/xl）
- [ ] 響應式斷點已明確標示
- [ ] 每個元件的內外邊距已定義
- [ ] 網格系統的欄數與間距已確定
- [ ] 主要區段間距有層次感（小/中/大）
- [ ] 在 Figma 中使用 Auto Layout 定義間距

---

**相關文件**：
- [README.md](./README.md) - 規範概覽
- [typography.md](./typography.md) - 字型系統
- [effects.md](./effects.md) - 樣式效果

**最後更新**：2025-10-29
