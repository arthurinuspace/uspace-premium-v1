# 樣式與效果 (Styles & Effects)

## ✨ 效果哲學

USPACE Premium 的視覺效果強調**光暈、層次、深度**，以細膩的陰影、模糊與發光效果，營造宇宙星空的神秘感與科技高端質感。

---

## 🌟 光暈效果 (Glow Effects)

### 1. 主視覺光暈 (Hero Glow)

中央發光圓形效果，為頁面的核心視覺元素。

```css
.hero-glow {
  position: relative;
  width: 600px;
  height: 600px;
  border-radius: 50%;

  /* 徑向漸層 */
  background: radial-gradient(
    circle at center,
    rgba(255, 255, 255, 1) 0%,       /* 中心：純白 */
    rgba(255, 255, 255, 0.95) 10%,   /* 內圈 */
    rgba(255, 229, 180, 0.7) 25%,    /* 淡金圈 */
    rgba(255, 229, 180, 0.5) 40%,    /* 金色圈 */
    rgba(212, 165, 116, 0.3) 60%,    /* 深金圈 */
    rgba(255, 255, 255, 0.15) 75%,   /* 外圈 */
    rgba(255, 255, 255, 0.05) 90%,   /* 邊緣 */
    transparent 100%                  /* 完全透明 */
  );

  /* 外層光暈 */
  box-shadow:
    0 0 100px 40px rgba(255, 255, 255, 0.3),    /* 內層光暈 */
    0 0 200px 80px rgba(255, 229, 180, 0.2),    /* 中層金色光暈 */
    0 0 300px 120px rgba(255, 255, 255, 0.1);   /* 外層擴散光暈 */

  /* 模糊邊緣 */
  filter: blur(1px);
}

/* 響應式尺寸 */
@media (max-width: 1023px) {
  .hero-glow {
    width: 480px;
    height: 480px;
  }
}

@media (max-width: 767px) {
  .hero-glow {
    width: 320px;
    height: 320px;
  }
}
```

### 2. Logo 光暈 (Logo Glow)

為 USPACE Logo 添加微妙的發光效果。

```css
.logo-glow {
  filter: drop-shadow(0 0 20px rgba(255, 255, 255, 0.6))
          drop-shadow(0 0 40px rgba(255, 255, 255, 0.3));
}

.logo-glow:hover {
  filter: drop-shadow(0 0 30px rgba(255, 255, 255, 0.8))
          drop-shadow(0 0 60px rgba(255, 255, 255, 0.4));
  transition: filter 0.3s ease;
}
```

### 3. 文字光暈 (Text Glow)

特殊標題的發光效果。

```css
.text-glow {
  text-shadow:
    0 0 10px rgba(255, 255, 255, 0.8),    /* 內層光暈 */
    0 0 20px rgba(255, 255, 255, 0.5),    /* 中層光暈 */
    0 0 30px rgba(255, 255, 255, 0.3);    /* 外層光暈 */
}

/* 高亮文字光暈 */
.text-glow-highlight {
  text-shadow:
    0 0 15px rgba(255, 229, 180, 0.9),    /* 金色內層 */
    0 0 30px rgba(255, 229, 180, 0.6),    /* 金色中層 */
    0 0 45px rgba(212, 165, 116, 0.4);    /* 深金外層 */
}
```

### 4. 按鈕光暈 (Button Glow)

互動元素的 hover 光暈效果。

```css
.button-glow {
  position: relative;
  background: var(--color-white);
  color: var(--color-black);
  border: none;
  transition: all 0.3s ease;
}

.button-glow:hover {
  box-shadow:
    0 0 20px rgba(255, 255, 255, 0.6),
    0 0 40px rgba(255, 255, 255, 0.4),
    0 0 60px rgba(255, 255, 255, 0.2);
  transform: translateY(-2px);
}

.button-glow:active {
  transform: translateY(0);
  box-shadow:
    0 0 10px rgba(255, 255, 255, 0.4);
}
```

---

## 🎭 陰影系統 (Shadow / Elevation)

建立清晰的層次與深度感。

### 陰影層級定義

```css
/* Shadow Level 0 - 無陰影 */
--shadow-none: none;

/* Shadow Level 1 - 微陰影（hover 提示） */
--shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.3),
             0 1px 4px rgba(0, 0, 0, 0.15);

/* Shadow Level 2 - 小陰影（卡片、輸入框） */
--shadow-md: 0 2px 4px rgba(0, 0, 0, 0.4),
             0 4px 8px rgba(0, 0, 0, 0.2);

/* Shadow Level 3 - 中陰影（浮動元件） */
--shadow-lg: 0 4px 8px rgba(0, 0, 0, 0.5),
             0 8px 16px rgba(0, 0, 0, 0.3);

/* Shadow Level 4 - 大陰影（對話框） */
--shadow-xl: 0 8px 16px rgba(0, 0, 0, 0.6),
             0 16px 32px rgba(0, 0, 0, 0.4);

/* Shadow Level 5 - 超大陰影（Modal） */
--shadow-2xl: 0 16px 32px rgba(0, 0, 0, 0.7),
              0 32px 64px rgba(0, 0, 0, 0.5);
```

### 陰影使用場景

| 層級 | 變數 | 用途 | 範例 |
|------|------|------|------|
| **Level 1** | `--shadow-sm` | 微互動反饋 | 按鈕 hover |
| **Level 2** | `--shadow-md` | 卡片、輸入框 | RSVP 表單輸入框 |
| **Level 3** | `--shadow-lg` | 浮動按鈕 | 提交按鈕 |
| **Level 4** | `--shadow-xl` | 對話框 | 成功提示彈窗 |
| **Level 5** | `--shadow-2xl` | Modal 遮罩 | 全屏 Loading |

### 內陰影 (Inner Shadow)

用於輸入框內凹效果。

```css
--shadow-inner: inset 0 2px 4px rgba(0, 0, 0, 0.4);
--shadow-inner-deep: inset 0 4px 8px rgba(0, 0, 0, 0.5);
```

---

## 🔲 圓角系統 (Border Radius)

### 圓角尺度

```css
/* 無圓角 */
--radius-none: 0;

/* 微圓角 */
--radius-xs: 2px;      /* 微小裝飾 */
--radius-sm: 4px;      /* 小元件（標籤、徽章） */

/* 標準圓角 */
--radius-md: 8px;      /* 標準元件（輸入框、按鈕） */
--radius-lg: 12px;     /* 卡片 */
--radius-xl: 16px;     /* 大卡片、容器 */

/* 大圓角 */
--radius-2xl: 24px;    /* 特殊容器 */
--radius-3xl: 32px;    /* 大型區塊 */

/* 圓形 */
--radius-full: 9999px; /* 圓形按鈕、頭像 */
--radius-circle: 50%;  /* 完美圓形 */
```

### 圓角使用指南

| 元件類型 | 圓角值 | 範例 |
|---------|--------|------|
| 輸入框 (Input) | `--radius-md` (8px) | RSVP 表單輸入框 |
| 按鈕 (Button) | `--radius-md` (8px) | 提交按鈕 |
| 卡片 (Card) | `--radius-lg` (12px) | 表單容器 |
| 勾選框 (Checkbox) | `--radius-sm` (4px) | 飲食偏好勾選框 |
| 圖片 (Image) | `--radius-xl` (16px) | CEO 簽名背景 |
| Logo | `--radius-md` (8px) | 事業單位 Logo 容器 |
| 徽章 (Badge) | `--radius-full` | Premium Badge |

---

## 🎨 邊框系統 (Border Styles)

### 邊框寬度

```css
--border-0: 0;         /* 無邊框 */
--border-1: 1px;       /* 標準邊框 */
--border-2: 2px;       /* 強調邊框 */
--border-4: 4px;       /* 粗邊框 */
--border-8: 8px;       /* 裝飾邊框 */
```

### 邊框樣式定義

#### 輸入框邊框 (Input Border)
```css
.input-border {
  border: var(--border-1) solid var(--color-white-30);  /* 30% 白色邊框 */
  border-radius: var(--radius-md);
  transition: border-color 0.3s ease;
}

.input-border:focus {
  border-color: var(--color-white);                     /* 聚焦：純白邊框 */
  outline: none;
  box-shadow: 0 0 0 3px rgba(255, 255, 255, 0.1);       /* 外框光暈 */
}

.input-border:hover {
  border-color: var(--color-white-50);                  /* hover：50% 白色 */
}

.input-border.error {
  border-color: var(--color-error);                     /* 錯誤：紅色邊框 */
}

.input-border.success {
  border-color: var(--color-success);                   /* 成功：綠色邊框 */
}
```

#### 分隔線 (Divider)
```css
.divider {
  border: none;
  border-top: var(--border-1) solid var(--color-white-10);  /* 10% 白色線 */
  margin-block: var(--space-8);                              /* 上下間距 32px */
}

.divider-thick {
  border-top-width: var(--border-2);
}
```

#### 裝飾邊框 (Decorative Border)
```css
.border-glow {
  border: var(--border-2) solid transparent;
  background:
    linear-gradient(var(--color-black), var(--color-black)) padding-box,
    linear-gradient(
      135deg,
      rgba(255, 255, 255, 0.3) 0%,
      rgba(255, 229, 180, 0.5) 50%,
      rgba(255, 255, 255, 0.3) 100%
    ) border-box;
  border-radius: var(--radius-lg);
}
```

---

## 🌫️ 模糊與毛玻璃效果 (Blur & Backdrop)

### 背景模糊 (Backdrop Filter)

用於半透明容器的毛玻璃效果。

```css
/* 毛玻璃等級 */
--backdrop-blur-sm: blur(4px);    /* 輕微模糊 */
--backdrop-blur-md: blur(8px);    /* 標準毛玻璃 */
--backdrop-blur-lg: blur(16px);   /* 深度毛玻璃 */
--backdrop-blur-xl: blur(24px);   /* 強烈模糊 */
```

#### RSVP 表單毛玻璃容器
```css
.form-container-glass {
  background: rgba(18, 18, 18, 0.7);          /* 70% 深灰背景 */
  backdrop-filter: var(--backdrop-blur-md);   /* 8px 模糊 */
  border: var(--border-1) solid rgba(255, 255, 255, 0.1);  /* 10% 白色邊框 */
  border-radius: var(--radius-lg);
  padding: var(--space-8);
  box-shadow: var(--shadow-lg);
}
```

#### Modal 背景遮罩
```css
.modal-backdrop {
  background: rgba(0, 0, 0, 0.8);             /* 80% 黑色遮罩 */
  backdrop-filter: var(--backdrop-blur-sm);   /* 4px 模糊 */
}
```

### 元素模糊 (Filter Blur)

```css
/* 模糊等級 */
--blur-sm: blur(2px);
--blur-md: blur(4px);
--blur-lg: blur(8px);

/* 使用範例：背景圖片模糊 */
.background-blur {
  filter: var(--blur-lg);
  opacity: 0.3;
}
```

---

## 🌌 星空效果 (Starfield Effect)

### 星點效果

使用 CSS 實現星空背景。

```css
/* 星點容器 */
.starfield {
  position: absolute;
  inset: 0;
  overflow: hidden;
  pointer-events: none;
}

/* 小星點 */
.star-small {
  position: absolute;
  width: 2px;
  height: 2px;
  background: rgba(255, 255, 255, 0.8);
  border-radius: 50%;
  box-shadow: 0 0 4px rgba(255, 255, 255, 0.6);
  animation: twinkle 3s ease-in-out infinite;
}

/* 中星點 */
.star-medium {
  width: 3px;
  height: 3px;
  background: rgba(255, 255, 255, 0.9);
  box-shadow: 0 0 6px rgba(255, 255, 255, 0.7);
  animation: twinkle 4s ease-in-out infinite;
}

/* 大星點 */
.star-large {
  width: 4px;
  height: 4px;
  background: rgba(255, 255, 255, 1);
  box-shadow: 0 0 8px rgba(255, 255, 255, 0.8);
  animation: twinkle 5s ease-in-out infinite;
}

/* 閃爍動畫 */
@keyframes twinkle {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.3; }
}
```

### 背景星空圖實作

```css
.background-stars {
  position: absolute;
  inset: 0;
  background-image: url('../Website_Assets/BG.png');
  background-size: cover;
  background-position: center;
  opacity: 0.4;                    /* 40% 不透明度 */
  filter: blur(1px);               /* 輕微模糊 */
  z-index: 0;
}
```

---

## 🎬 動畫與過渡 (Transitions & Animations)

### 過渡時間 (Transition Duration)

```css
--duration-instant: 0ms;     /* 即時 */
--duration-fast: 150ms;      /* 快速（微互動） */
--duration-normal: 300ms;    /* 標準（一般互動） */
--duration-slow: 500ms;      /* 緩慢（重要變化） */
--duration-slower: 800ms;    /* 更慢（進場動畫） */
```

### 緩動函數 (Easing Functions)

```css
--ease-linear: linear;
--ease-in: cubic-bezier(0.4, 0, 1, 1);
--ease-out: cubic-bezier(0, 0, 0.2, 1);
--ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);
--ease-bounce: cubic-bezier(0.68, -0.55, 0.265, 1.55);
```

### 常用過渡效果

#### Hover 過渡
```css
.transition-hover {
  transition:
    transform var(--duration-normal) var(--ease-out),
    box-shadow var(--duration-normal) var(--ease-out),
    background-color var(--duration-normal) var(--ease-out);
}

.transition-hover:hover {
  transform: translateY(-4px);
}
```

#### 淡入淡出
```css
.fade-in {
  animation: fadeIn var(--duration-slow) var(--ease-out);
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.fade-out {
  animation: fadeOut var(--duration-normal) var(--ease-in);
}

@keyframes fadeOut {
  from { opacity: 1; }
  to { opacity: 0; }
}
```

#### 滑入效果
```css
.slide-up {
  animation: slideUp var(--duration-slower) var(--ease-out);
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(40px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

#### 脈衝光暈
```css
.pulse-glow {
  animation: pulseGlow 2s ease-in-out infinite;
}

@keyframes pulseGlow {
  0%, 100% {
    box-shadow: 0 0 20px rgba(255, 255, 255, 0.4);
  }
  50% {
    box-shadow: 0 0 40px rgba(255, 255, 255, 0.8);
  }
}
```

---

## 🛠️ 實作範例

### CSS Variables 定義
```css
:root {
  /* Shadows */
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.3);
  --shadow-md: 0 2px 4px rgba(0, 0, 0, 0.4);
  --shadow-lg: 0 4px 8px rgba(0, 0, 0, 0.5);

  /* Border Radius */
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-full: 9999px;

  /* Borders */
  --border-1: 1px;
  --border-2: 2px;

  /* Backdrop Blur */
  --backdrop-blur-md: blur(8px);
  --backdrop-blur-lg: blur(16px);

  /* Transitions */
  --duration-fast: 150ms;
  --duration-normal: 300ms;
  --ease-out: cubic-bezier(0, 0, 0.2, 1);
}
```

### Tailwind Config 定義
```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      boxShadow: {
        'sm': '0 1px 2px rgba(0, 0, 0, 0.3)',
        'md': '0 2px 4px rgba(0, 0, 0, 0.4)',
        'lg': '0 4px 8px rgba(0, 0, 0, 0.5)',
        'glow': '0 0 20px rgba(255, 255, 255, 0.6)',
      },
      borderRadius: {
        'sm': '4px',
        'md': '8px',
        'lg': '12px',
        'full': '9999px',
      },
      backdropBlur: {
        'md': '8px',
        'lg': '16px',
      },
      transitionDuration: {
        'fast': '150ms',
        'normal': '300ms',
      },
    },
  },
}
```

---

## ✅ 設計檢查清單

與設計師確認時，請檢查：

- [ ] 光暈效果有完整的漸層定義（色階、透明度）
- [ ] 陰影系統至少包含 3-5 個層級
- [ ] 圓角尺度已定義（至少包含 sm/md/lg/full）
- [ ] 邊框樣式有明確的狀態變化（normal/hover/focus/error）
- [ ] 毛玻璃效果的模糊程度已確定
- [ ] 動畫的時間與緩動函數已定義
- [ ] 特殊效果（如星空、光暈）有實作細節
- [ ] 在 Figma 中使用 Effect Styles 定義所有效果

---

**相關文件**：
- [README.md](./README.md) - 規範概覽
- [colors.md](./colors.md) - 光暈色彩定義
- [spacing.md](./spacing.md) - 陰影間距關係

**最後更新**：2025-10-29
