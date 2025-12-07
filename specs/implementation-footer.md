# Footer 頁尾區實作指引

> 此文件為 Section 6: Footer / Notice 的前端實作參考

## 📐 結構說明

Footer 區包含兩個主要部分：
1. **注意事項** - 限定邀請制說明、報名截止日期
2. **Logo 牆** - 六大事業單位 Logo（UCARE / UDRIVE / USPACE / UGO / UCHARGING / UWASH）

---

## 🏗️ HTML 結構參考

```html
<footer class="footer-section">
  <!-- 注意事項 -->
  <div class="notice-text">
    <p>本活動採限定邀請制，座位有限，僅邀請特選貴賓及合作夥伴參加，恕不對外公開報名</p>
    <p>請於 11 月 30 日前完成報名，以保留您的專屬席次。</p>
  </div>

  <!-- Logo 牆 -->
  <div class="brand-logos">
    <img src="Website_Assets/BU_UCARE.png" alt="UCARE" class="brand-logo">
    <img src="Website_Assets/BU_UDRIVE.png" alt="UDRIVE" class="brand-logo">
    <img src="Website_Assets/BU_USPACE.png" alt="USPACE" class="brand-logo">
    <img src="Website_Assets/BU_UGO.png" alt="UGO" class="brand-logo">
    <img src="Website_Assets/BU_UCHARGING.png" alt="UCHARGING" class="brand-logo">
    <img src="Website_Assets/BU_UWASH.png" alt="UWASH" class="brand-logo">
  </div>
</footer>
```

---

## 🎨 CSS 樣式參考

```css
/* Footer 區域 */
.footer-section {
  max-width: 1200px;
  margin: 0 auto;
  padding: 48px 20px 96px;  /* spacing-xl 上, spacing-3xl 下 */
  text-align: center;
  position: relative;
}

/* 添加背景圖（整個網頁最下方區塊） */
.footer-section::before {
  content: '';
  position: absolute;
  top: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 100vw;
  height: 100%;
  background-image: url('Website_Assets/BG.png');
  background-size: contain;
  background-position: bottom center;
  background-repeat: no-repeat;
  opacity: 0.3;
  z-index: -1;
  pointer-events: none;
}

/* 注意事項 */
.notice-text {
  max-width: 720px;
  margin: 0 auto 48px;  /* spacing-xl */
}

.notice-text p {
  font-size: 11px;
  line-height: 1.8;
  color: rgba(255, 255, 255, 0.6);
  letter-spacing: 0.02em;
  margin: 0;
  margin-bottom: 8px;
}

.notice-text p:last-child {
  margin-bottom: 0;
}

/* Logo 牆 */
.brand-logos {
  display: flex;
  justify-content: space-between;  /* 均分寬度，兩端對齊 */
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
  width: 100%;
  max-width: 1000px;  /* 限制最大寬度 */
  margin: 0 auto;     /* 水平置中 */
}

.brand-logo {
  flex: 1 1 0;        /* 均分可用空間 */
  min-width: 0;       /* 允許縮小 */
  height: auto;       /* 高度自動，保持比例 */
  max-height: 45px;   /* 限制最大高度 */
  width: 100%;        /* 寬度填滿容器 */
  object-fit: contain;  /* 保持長寬比例 */
  opacity: 0.8;
  transition: opacity 0.3s ease, transform 0.3s ease;
  filter: brightness(1.1);
  cursor: pointer;
}

.brand-logo:hover {
  opacity: 1;
  transform: scale(1.05);
}

/* 響應式 - Tablet (768px - 1023px) */
@media (max-width: 1023px) {
  .footer-section {
    padding: 40px 20px 80px;
  }

  .brand-logos {
    gap: 12px;
    max-width: 800px;
  }

  .brand-logo {
    max-height: 35px;
  }
}

/* 響應式 - Mobile (<768px) */
@media (max-width: 767px) {
  .footer-section {
    padding: 32px 15px 64px;
  }

  .notice-text {
    margin-bottom: 40px;
  }

  .notice-text p {
    font-size: 10px;
  }

  .brand-logos {
    gap: 8px;
    max-width: 100%;
    flex-direction: column;  /* 手機版改為垂直排列 */
  }

  .brand-logo {
    max-height: 40px;
    max-width: 200px;  /* 手機版限制單一 Logo 最大寬度 */
  }
}
```

---

## ⚠️ 實作重點

### 1. 背景處理（BG.png）
- Footer 區域可選擇性添加背景圖
- 使用 `::before` 偽元素避免影響內容
- 透明度建議 0.3-0.4，避免影響前景可讀性
- 可使用 `background-attachment: fixed` 製造視差效果

**視差效果（可選）:**
```css
.footer-section::before {
  background-attachment: fixed;
  background-size: cover;
  background-position: center;
}
```

### 2. 注意事項文字
- **極小字體** (11px Desktop / 10px Mobile)
- **低透明度** (rgba(255,255,255,0.6)) 降低視覺優先度
- **寬行高** (line-height: 1.8) 確保易讀性
- 分兩段或用項目符號分隔

### 3. Logo 牆排列
- **固定順序**：UCARE → UDRIVE → USPACE → UGO → UCHARGING → UWASH
- **Desktop**：1 行 6 個（單行水平排列）
- **Tablet/Mobile**：2 行 3 個
- 使用 `flex-wrap: wrap` 自動換行
- 所有 Logo 統一 `height`，`width: auto` 保持比例

### 4. Logo 視覺效果
- 預設 `opacity: 0.8` 降低視覺重量
- Hover 時 `opacity: 1` 完全顯示
- 可選：添加 `transform: scale(1.05)` 放大效果
- `filter: brightness(1.1)` 提亮 Logo
- `cursor: pointer` 表示可互動

### 5. 間距控制
- 注意事項與 Logo 牆間距：48px (spacing-xl)
- Logo 水平間距：24px (Desktop) / 16px (Mobile)
- Logo 垂直間距：24px
- 底部留白：96px (spacing-3xl)

---

## 🔧 Vue 3 實作範例

```vue
<script setup>
import { ref } from 'vue'

// Logo 資料（依順序）
const businessUnits = [
  { name: 'UCARE', file: 'BU_UCARE.png', url: '#' },
  { name: 'UDRIVE', file: 'BU_UDRIVE.png', url: '#' },
  { name: 'USPACE', file: 'BU_USPACE.png', url: '#' },
  { name: 'UGO', file: 'BU_UGO.png', url: '#' },
  { name: 'UCHARGING', file: 'BU_UCHARGING.png', url: '#' },
  { name: 'UWASH', file: 'BU_UWASH.png', url: '#' }
]

// 注意事項
const noticeLines = [
  '本活動採限定邀請制，座位有限，僅邀請特選貴賓及合作夥伴參加，恕不對外公開報名',
  '請於 11 月 30 日前完成報名，以保留您的專屬席次。'
]

// Logo 點擊事件
const handleLogoClick = (unit) => {
  if (unit.url && unit.url !== '#') {
    window.open(unit.url, '_blank')
  }
}
</script>

<template>
  <footer class="footer-section">
    <!-- 注意事項 -->
    <div class="notice-text">
      <p v-for="(line, index) in noticeLines" :key="index">
        {{ line }}
      </p>
    </div>

    <!-- Logo 牆 -->
    <div class="brand-logos">
      <img
        v-for="unit in businessUnits"
        :key="unit.name"
        :src="`Website_Assets/${unit.file}`"
        :alt="unit.name"
        class="brand-logo"
        @click="handleLogoClick(unit)"
        loading="lazy"
      >
    </div>
  </footer>
</template>

<style scoped>
/* 樣式同上 CSS 參考 */
</style>
```

---

## 🎨 進階效果選項

### 選項 1: Logo 灰階效果
```css
.brand-logo {
  filter: grayscale(1) brightness(1.2);
  opacity: 0.7;
}

.brand-logo:hover {
  filter: grayscale(0) brightness(1.1);
  opacity: 1;
}
```

### 選項 2: Logo 發光效果
```css
.brand-logo:hover {
  filter: brightness(1.1) drop-shadow(0 0 8px rgba(255, 255, 255, 0.4));
}
```

### 選項 3: 項目符號分隔注意事項
```html
<div class="notice-text">
  <p>
    本活動採限定邀請制，座位有限，僅邀請特選貴賓及合作夥伴參加，恕不對外公開報名 •
    請於 11 月 30 日前完成報名，以保留您的專屬席次。
  </p>
</div>
```

### 選項 4: Logo 牆淡入動畫
```css
.brand-logo {
  animation: fade-in-up 0.6s ease-out backwards;
}

.brand-logo:nth-child(1) { animation-delay: 0.1s; }
.brand-logo:nth-child(2) { animation-delay: 0.2s; }
.brand-logo:nth-child(3) { animation-delay: 0.3s; }
.brand-logo:nth-child(4) { animation-delay: 0.4s; }
.brand-logo:nth-child(5) { animation-delay: 0.5s; }
.brand-logo:nth-child(6) { animation-delay: 0.6s; }

@keyframes fade-in-up {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 0.8;
    transform: translateY(0);
  }
}
```

---

## 🔧 Logo 牆替代佈局

### 替代方案 1: Grid 佈局
```css
.brand-logos {
  display: grid;
  grid-template-columns: repeat(6, 1fr);
  gap: 24px;
  max-width: 900px;
  margin: 0 auto;
}

@media (max-width: 1023px) {
  .brand-logos {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 767px) {
  .brand-logos {
    grid-template-columns: repeat(2, 1fr);
  }
}
```

### 替代方案 2: 可連結的 Logo（使用 <a> 標籤）
```html
<div class="brand-logos">
  <a
    v-for="unit in businessUnits"
    :key="unit.name"
    :href="unit.url"
    target="_blank"
    rel="noopener noreferrer"
    class="brand-logo-link"
  >
    <img
      :src="`Website_Assets/${unit.file}`"
      :alt="unit.name"
      class="brand-logo"
      loading="lazy"
    >
  </a>
</div>
```

```css
.brand-logo-link {
  display: inline-block;
  text-decoration: none;
}
```

---

## 📋 檢查清單

### 注意事項
- [ ] 字體大小正確（11px Desktop / 10px Mobile）
- [ ] 文字透明度為 0.6
- [ ] 行高設定為 1.8
- [ ] 兩段文字間距適當
- [ ] max-width 為 720px

### Logo 牆
- [ ] Logo 順序正確（UCARE → UDRIVE → USPACE → UGO → UCHARGING → UWASH）
- [ ] Desktop：1 行 6 個
- [ ] Tablet/Mobile：2 行 3 個
- [ ] Logo 高度統一（45px / 35px / 30px）
- [ ] 預設 opacity 為 0.8
- [ ] Hover 效果流暢
- [ ] 間距設定正確（24px / 16px）
- [ ] 圖片使用 lazy loading

### 整體
- [ ] 背景圖（可選）透明度適當
- [ ] 底部留白 96px
- [ ] 響應式在各尺寸正確顯示
- [ ] 無障礙設計（alt 屬性完整）

---

## 🌐 無障礙設計補充

### Alt 文字建議
```html
<!-- 描述性 alt -->
<img src="Website_Assets/BU_UCARE.png" alt="UCARE 板金服務" class="brand-logo">
<img src="Website_Assets/BU_UDRIVE.png" alt="UDRIVE 代駕服務" class="brand-logo">

<!-- 或簡潔版 -->
<img src="Website_Assets/BU_USPACE.png" alt="USPACE" class="brand-logo">
```

### 鍵盤導航支援
```css
.brand-logo:focus {
  outline: 2px solid rgba(255, 255, 255, 0.8);
  outline-offset: 4px;
}
```

---

**版本:** v1.0
**更新日期:** 2025-10-30
**對應規格:** [layout.md](./layout.md) Section 6
