# 常見實作錯誤與修正指南

> 本文件整理實作過程中容易犯的錯誤，以及正確的解決方案

## ❌ 表單輸入框樣式錯誤

### 問題描述
表單輸入框在深色背景上顯示為**黑色**，無法清楚看見輸入框的存在。

### 錯誤實作
```css
.form-input {
  background-color: rgba(255, 255, 255, 0.08);  /* ❌ 8% 不透明度的白色 */
  color: rgb(255, 255, 255);                    /* ❌ 白色文字 */
  border: 2px solid rgb(30, 30, 30);            /* ❌ 深色邊框 */
}
```

**為什麼會顯示為黑色？**
1. `rgba(255, 255, 255, 0.08)` 是 8% 不透明度的白色
2. 在深色背景（如 `#000000`）上，8% 白色 + 92% 黑色 = 深灰色/黑色
3. 計算結果：`rgb(20, 20, 20)` 視覺上非常接近黑色

### 正確實作
```css
.form-input {
  background-color: #FFFFFF;      /* ✓ 100% 不透明的白色 */
  color: #000000;                 /* ✓ 黑色文字（在白底上清晰可讀） */
  border: none;                   /* ✓ 無邊框 */
  border-radius: 8px;
}
```

### 規格書位置
- `specs/implementation-form.md:242`
- `specs/implementation-form.md:390-402`

---

## ❌ 半透明背景的誤用

### 常見錯誤場景

| 錯誤用法 | 實際效果 | 正確用法 |
|---------|---------|---------|
| `rgba(255, 255, 255, 0.08)` 在黑色背景 | 深灰/黑色 | `#FFFFFF` 純白 |
| `rgba(0, 0, 0, 0.5)` 在白色背景 | 中灰色 | `#000000` 純黑或 `rgba(0, 0, 0, 0.7)` 深灰 |
| `rgba(255, 255, 255, 0.1)` 作為卡片背景 | 幾乎不可見 | `rgba(255, 255, 255, 0.9)` 或 `#FFFFFF` |

### 何時使用半透明背景？

**適合使用半透明**：
```css
/* 毛玻璃效果的背景層 */
.overlay {
  background-color: rgba(0, 0, 0, 0.7);
  backdrop-filter: blur(10px);
}

/* Hover 狀態的遮罩 */
.button:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

/* 送出按鈕的透明邊框樣式 */
.submit-button {
  background-color: transparent;
  border: 1px solid #FFFFFF;
}
```

**不適合使用半透明**：
```css
/* ❌ 表單輸入框 - 需要清晰可見 */
.form-input {
  background-color: #FFFFFF;  /* 不使用 rgba */
}

/* ❌ 文字內容區 - 需要高對比度 */
.content-text {
  color: #000000;  /* 不使用 rgba(0, 0, 0, 0.6) */
}
```

---

## ❌ 顏色對比度不足

### 錯誤示例
```css
/* ❌ 白色文字在淺灰背景上 - 對比度不足 */
.bad-contrast {
  background-color: #CCCCCC;
  color: #FFFFFF;
}
```

**對比度計算**：1.95:1（WCAG AA 要求 4.5:1）

### 正確示例
```css
/* ✓ 白色文字在深色背景上 */
.good-contrast {
  background-color: #1A1A1A;
  color: #FFFFFF;
}
```

**對比度計算**：15.8:1（符合 WCAG AAA）

### 檢查工具
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)
- Chrome DevTools Accessibility Panel

---

## ❌ 文字顏色錯誤

### 問題：輸入框內文字顏色
```css
/* ❌ 白色背景配白色文字 - 看不見 */
.form-input {
  background-color: #FFFFFF;
  color: #FFFFFF;  /* ❌ 錯誤 */
}

/* ✓ 白色背景配黑色文字 */
.form-input {
  background-color: #FFFFFF;
  color: #000000;  /* ✓ 正確 */
}
```

### 配色原則

| 背景顏色 | 文字顏色 | 對比度 | 用途 |
|---------|---------|-------|------|
| `#FFFFFF` 白色 | `#000000` 黑色 | 21:1 | 表單輸入框、內容區 |
| `#000000` 黑色 | `#FFFFFF` 白色 | 21:1 | 主背景、Hero 區 |
| `#FFFFFF` 白色 | `#666666` 深灰 | 5.7:1 | 次要文字 |
| `#000000` 黑色 | `rgba(255,255,255,0.6)` | 7.9:1 | 輔助說明文字 |

---

## ❌ 邊框樣式誤用

### 問題：輸入框不需要深色邊框
```css
/* ❌ 白色輸入框配深色邊框 - 視覺上變黑 */
.form-input {
  background-color: #FFFFFF;
  border: 2px solid rgb(30, 30, 30);  /* ❌ 不需要 */
}

/* ✓ 無邊框，使用 Focus 狀態外框 */
.form-input {
  background-color: #FFFFFF;
  border: none;  /* ✓ 無邊框 */
  outline: none;
}

.form-input:focus {
  box-shadow: 0 0 0 2px rgba(255, 255, 255, 0.5);  /* ✓ Focus 時才顯示 */
}
```

### 送出按鈕的邊框
```css
/* ✓ 透明背景需要邊框才能看見 */
.submit-button {
  background-color: transparent;
  border: 1px solid #FFFFFF;  /* ✓ 正確 */
}
```

---

## ❌ 響應式斷點錯誤

### 常見錯誤
```css
/* ❌ 使用錯誤的斷點值 */
@media (max-width: 768px) {  /* ❌ 應該是 767px */
  /* ... */
}
```

### 正確斷點
```css
/* ✓ 標準斷點定義 */
/* Mobile: ≤767px */
@media (max-width: 767px) {
  /* 手機版樣式 */
}

/* Tablet: 768px - 1023px */
@media (max-width: 1023px) {
  /* 平板版樣式 */
}

/* Desktop: ≥1024px */
@media (min-width: 1024px) {
  /* 桌面版樣式 */
}
```

**參考**：`specs/spacing.md:295-332`

---

## ❌ z-index 層級錯誤

### 問題：Logo 被背景覆蓋
```css
/* ❌ z-index 設定錯誤 */
.background-layer {
  z-index: 100;  /* ❌ 背景不應該在最上層 */
}

.logo-overlay {
  z-index: 10;   /* ❌ Logo 應該在背景之上 */
}

/* ✓ 正確的層級設定 */
.background-layer {
  z-index: 0;    /* ✓ 背景在最下層 */
}

.hero-section {
  z-index: 10;   /* ✓ 內容層 */
}

.logo-overlay {
  z-index: 20;   /* ✓ Logo 在最上層 */
}
```

**參考**：`specs/implementation-hero.md:66,109`

---

## ❌ 圖片長寬比例問題

### 錯誤：固定寬高導致變形
```css
/* ❌ 固定寬高會變形 */
.keyvisual-image {
  width: 600px;
  height: 600px;  /* ❌ 如果原圖不是正方形會變形 */
}

/* ✓ 只固定寬度，高度自動 */
.keyvisual-image {
  width: 600px;
  height: auto;   /* ✓ 保持原始比例 */
}
```

### Logo 等比例縮放
```css
/* ✓ 使用 object-fit 保持比例 */
.brand-logo {
  width: 100%;
  height: auto;
  max-height: 45px;
  object-fit: contain;  /* ✓ 保持比例 */
}
```

**參考**：`specs/implementation-hero.md:92`, `specs/implementation-footer.md:104`

---

## ✅ 實作檢查清單

在提交程式碼前，請確認：

### 表單樣式
- [ ] 輸入框背景為 `#FFFFFF`（非半透明）
- [ ] 輸入框文字為 `#000000`（非白色）
- [ ] 輸入框無邊框（`border: none`）
- [ ] Focus 狀態有白色外框
- [ ] Placeholder 顏色為 `#999999`

### 顏色與對比度
- [ ] 所有文字與背景對比度 ≥ 4.5:1
- [ ] 沒有使用過低透明度的顏色（如 `rgba(255,255,255,0.08)`）
- [ ] 深色背景配白色文字，白色背景配黑色文字

### 響應式設計
- [ ] 斷點設定正確（767px, 1023px）
- [ ] 三種尺寸都有測試（Desktop, Tablet, Mobile）
- [ ] 間距符合規格（使用 spacing 變數）

### 圖片處理
- [ ] 所有圖片使用 `height: auto` 保持比例
- [ ] 使用 `object-fit: contain` 避免變形
- [ ] 提供適當的 `alt` 屬性

### z-index 層級
- [ ] 背景層 z-index: 0
- [ ] 內容層 z-index: 10
- [ ] 疊加層 z-index: 20

---

## 🔧 快速修正指令

### 檢查顏色對比度
```bash
# 使用 axe-core 檢查無障礙問題
npm install -g @axe-core/cli
axe https://your-site.com
```

### 檢查 CSS 語法
```bash
# 使用 stylelint
npm install -g stylelint stylelint-config-standard
stylelint "**/*.css"
```

### 視覺回歸測試
```bash
# 使用 Percy 或 Chromatic 進行視覺測試
npm install -g @percy/cli
percy snapshot ./dist
```

---

## 📚 相關規範文件

- [implementation-form.md](./implementation-form.md) - 表單實作規範
- [colors.md](./colors.md) - 顏色系統
- [spacing.md](./spacing.md) - 間距與響應式
- [implementation-hero.md](./implementation-hero.md) - Hero 區實作

---

**最後更新**：2025-10-30
**維護者**：開發團隊
