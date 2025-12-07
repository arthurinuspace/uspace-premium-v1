# 色彩系統 (Colors)

## 🎨 色彩哲學

USPACE Premium 的色彩系統基於「宇宙星空」主題，以**深邃黑色**為基底，搭配**純淨白色**與**柔和光暈**，營造高端科技感與神秘氛圍。

---

## 📊 色彩架構

### 1. 品牌色 (Brand Colors)

#### Primary - 主色（白金色）
網站的主要識別色，用於 Logo、主要標題、強調元素。

```css
--color-primary: #FFFFFF;           /* 純白 - 主要文字、Logo */
--color-primary-glow: #F5F5F5;      /* 淺白 - 光暈效果 */
--color-primary-dim: rgba(255, 255, 255, 0.8);  /* 半透明白 - 次要文字 */
```

**使用場景**：
- USPACE Logo
- 主標題文字
- 重要資訊高亮
- 按鈕主色

#### Secondary - 輔色（光暈金）
用於點綴、光暈效果、hover 狀態。

```css
--color-secondary: #FFE5B4;         /* 淡金色 - 光暈邊緣 */
--color-secondary-light: #FFF8E7;   /* 淺金 - 微光效果 */
--color-secondary-dark: #D4A574;    /* 深金 - 邊框強調 */
```

**使用場景**：
- 光暈漸層輔助色
- Hover 狀態
- 圖標點綴
- Premium Badge 效果

---

### 2. 中性色 (Neutral Colors)

完整的黑白灰階系統，用於文字、背景、邊框等。

#### 黑色階 (Dark Scale)
```css
--color-black: #000000;             /* 純黑 - 主背景 */
--color-gray-950: #0A0A0A;          /* 深黑 - 卡片背景 */
--color-gray-900: #121212;          /* 暗灰 - 卡片/區塊背景 */
--color-gray-800: #1E1E1E;          /* 深灰 - 分隔線 */
--color-gray-700: #2A2A2A;          /* 中深灰 - 禁用背景 */
```

#### 灰色階 (Gray Scale)
```css
--color-gray-600: #4A4A4A;          /* 中灰 - 次要邊框 */
--color-gray-500: #6B6B6B;          /* 標準灰 - 占位文字 */
--color-gray-400: #8C8C8C;          /* 淺灰 - 禁用文字 */
--color-gray-300: #B8B8B8;          /* 亮灰 - 輔助文字 */
--color-gray-200: #D4D4D4;          /* 淡灰 - 邊框 */
--color-gray-100: #E8E8E8;          /* 極淺灰 - hover 背景 */
```

#### 白色階 (Light Scale)
```css
--color-white: #FFFFFF;             /* 純白 - 主要文字 */
--color-white-90: rgba(255, 255, 255, 0.9);   /* 90% 白 - 標題文字 */
--color-white-70: rgba(255, 255, 255, 0.7);   /* 70% 白 - 內文文字 */
--color-white-50: rgba(255, 255, 255, 0.5);   /* 50% 白 - 次要文字 */
--color-white-30: rgba(255, 255, 255, 0.3);   /* 30% 白 - 邊框 */
--color-white-10: rgba(255, 255, 255, 0.1);   /* 10% 白 - 分隔線 */
```

#### 使用場景對照表

| 元素類型 | 色彩變數 | 範例 |
|---------|---------|------|
| 主要標題 | `--color-white` | "USPACE Premium" |
| 內文段落 | `--color-white-70` | 邀請函內容文字 |
| 輔助說明 | `--color-white-50` | 日期時間說明 |
| 表單標籤 | `--color-gray-300` | "姓名"、"公司名" |
| 占位文字 | `--color-gray-500` | "請輸入您的姓名" |
| 輸入框邊框 | `--color-white-30` | 表單輸入框邊框 |
| 分隔線 | `--color-white-10` | 區段分隔 |
| 主背景 | `--color-black` | 整體頁面背景 |
| 輸入框背景 | `--color-white` | 表單輸入框 (白色背景) |
| 卡片背景 | `--color-gray-900` | 區塊/卡片元素 |

---

### 3. 語意色 (Semantic Colors)

用於表單驗證、狀態提示等互動反饋。

#### Success - 成功（綠）
```css
--color-success: #00D787;           /* 綠色 - 成功狀態 */
--color-success-light: #4FFFB0;     /* 淺綠 - hover */
--color-success-dark: #00A86B;      /* 深綠 - active */
--color-success-bg: rgba(0, 215, 135, 0.1);  /* 成功背景 */
```

**使用場景**：
- 表單驗證通過
- 提交成功提示
- 正確狀態圖標

#### Warning - 警告（橘）
```css
--color-warning: #FFB800;           /* 橘色 - 警告狀態 */
--color-warning-light: #FFD666;     /* 淺橘 - hover */
--color-warning-dark: #CC9300;      /* 深橘 - active */
--color-warning-bg: rgba(255, 184, 0, 0.1);  /* 警告背景 */
```

**使用場景**：
- 輸入格式警告
- 必填欄位提示
- 注意事項標記

#### Error - 錯誤（紅）
```css
--color-error: #FF4D4F;             /* 紅色 - 錯誤狀態 */
--color-error-light: #FF7875;       /* 淺紅 - hover */
--color-error-dark: #D32029;        /* 深紅 - active */
--color-error-bg: rgba(255, 77, 79, 0.1);    /* 錯誤背景 */
```

**使用場景**：
- 表單驗證失敗
- 錯誤訊息提示
- 刪除/取消操作

#### Info - 資訊（藍）
```css
--color-info: #40A9FF;              /* 藍色 - 資訊狀態 */
--color-info-light: #69C0FF;        /* 淺藍 - hover */
--color-info-dark: #1890FF;         /* 深藍 - active */
--color-info-bg: rgba(64, 169, 255, 0.1);    /* 資訊背景 */
```

**使用場景**：
- 提示說明
- 輔助資訊
- 連結文字

---

### 4. 特殊效果色 (Effect Colors)

#### 光暈漸層 (Glow Gradient)
中央發光圓形效果的色彩定義。

> 完整實作細節請參考 [effects.md](./effects.md#主視覺光暈-hero-glow)

```css
/* 徑向漸層 - 由內而外（8 層漸層） */
--glow-gradient: radial-gradient(
  circle at center,
  rgba(255, 255, 255, 1) 0%,       /* 中心：純白 100% */
  rgba(255, 255, 255, 0.95) 10%,   /* 內圈：白 95% */
  rgba(255, 229, 180, 0.7) 25%,    /* 淡金圈：70% */
  rgba(255, 229, 180, 0.5) 40%,    /* 金色圈：50% */
  rgba(212, 165, 116, 0.3) 60%,    /* 深金圈：30% */
  rgba(255, 255, 255, 0.15) 75%,   /* 外圈：白 15% */
  rgba(255, 255, 255, 0.05) 90%,   /* 邊緣：白 5% */
  transparent 100%                  /* 完全透明 */
);
```

#### 背景星空 (Starfield Overlay)
```css
/* 星點效果疊加 */
--starfield-overlay: rgba(255, 255, 255, 0.05);  /* 星點顏色 */
--starfield-glow: rgba(255, 255, 255, 0.8);      /* 星點光暈 */
```

#### 遮罩與蒙版 (Mask & Overlay)
```css
--overlay-dark: rgba(0, 0, 0, 0.6);       /* 深色遮罩 - Modal 背景 */
--overlay-light: rgba(255, 255, 255, 0.05); /* 淺色蒙版 - 卡片背景 */
--overlay-backdrop: rgba(18, 18, 18, 0.7);   /* 毛玻璃背景 */
```

---

## 🎯 色彩使用原則

### 1. 對比度要求
為確保可讀性，必須符合 WCAG 2.1 AA 標準：

| 用途 | 最低對比度 | 建議組合 |
|------|-----------|---------|
| 大標題（≥24px） | 3:1 | `--color-white` on `--color-black` ✓ |
| 內文文字（<24px） | 4.5:1 | `--color-white-70` on `--color-black` ✓ |
| 輸入框文字 | 4.5:1 | `--color-white` on `--color-gray-900` ✓ |
| 占位文字 | 3:1 | `--color-gray-500` on `--color-gray-900` ✓ |

### 2. 狀態變化
互動元素的色彩變化規則：

```css
/* 按鈕狀態範例 */
.button {
  background: var(--color-primary);
  color: var(--color-black);
}
.button:hover {
  background: var(--color-primary-glow);
  box-shadow: 0 0 20px var(--color-primary-glow);
}
.button:active {
  background: var(--color-primary-dim);
}
.button:disabled {
  background: var(--color-gray-700);
  color: var(--color-gray-500);
}
```

### 3. 漸層使用
僅在以下場景使用漸層：
- ✓ 光暈主視覺（Keyvisual）
- ✓ 按鈕 hover 光暈效果
- ✓ 背景層次區分
- ✗ 避免在文字上使用漸層
- ✗ 避免過度使用多色漸層

---

## 🛠️ 實作範例

### CSS Variables 定義
```css
:root {
  /* Brand Colors */
  --color-primary: #FFFFFF;
  --color-secondary: #FFE5B4;

  /* Neutral Colors */
  --color-black: #000000;
  --color-gray-900: #121212;
  --color-white: #FFFFFF;
  --color-white-70: rgba(255, 255, 255, 0.7);

  /* Semantic Colors */
  --color-success: #00D787;
  --color-error: #FF4D4F;

  /* Effect Colors */
  --glow-gradient: radial-gradient(
    circle at center,
    rgba(255, 255, 255, 1) 0%,
    rgba(255, 229, 180, 0.6) 35%,
    transparent 100%
  );
}
```

### Tailwind Config 定義
```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: '#FFFFFF',
        secondary: '#FFE5B4',
        black: '#000000',
        gray: {
          900: '#121212',
          500: '#6B6B6B',
          300: '#B8B8B8',
        },
        success: '#00D787',
        error: '#FF4D4F',
      },
    },
  },
}
```

### SCSS Variables 定義
```scss
// _colors.scss
$color-primary: #FFFFFF;
$color-secondary: #FFE5B4;
$color-black: #000000;
$color-gray-900: #121212;
$color-white-70: rgba(255, 255, 255, 0.7);

// 光暈漸層
@mixin glow-gradient {
  background: radial-gradient(
    circle at center,
    rgba(255, 255, 255, 1) 0%,
    rgba(255, 229, 180, 0.6) 35%,
    transparent 100%
  );
}
```

---

## 📱 響應式考量

### 暗色模式支援
本設計已是深色系，但若需切換至亮色模式：

```css
/* 亮色模式（未來擴充） */
[data-theme="light"] {
  --color-black: #FFFFFF;
  --color-white: #000000;
  --color-gray-900: #F5F5F5;
  /* 其他色彩反轉... */
}
```

### 高對比模式
```css
@media (prefers-contrast: high) {
  :root {
    --color-white-70: rgba(255, 255, 255, 1);  /* 提升至 100% */
    --color-white-50: rgba(255, 255, 255, 0.8); /* 提升對比 */
  }
}
```

---

## ✅ 設計檢查清單

與設計師確認時，請檢查：

- [ ] 所有色彩已在 Figma 中定義為 Color Styles
- [ ] 品牌色有明確的使用場景說明
- [ ] 灰階系統至少包含 7-9 個層級
- [ ] 語意色涵蓋 Success/Warning/Error/Info
- [ ] 漸層效果有完整的色階定義
- [ ] 透明度數值已明確標示（0.1 / 0.3 / 0.5 等）
- [ ] 所有色彩通過對比度檢測

---

**相關文件**：
- [README.md](./README.md) - 規範概覽
- [effects.md](./effects.md) - 光暈效果實作細節

**最後更新**：2025-10-29
