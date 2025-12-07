# Hero 主視覺區實作指引

> 此文件為 Section 1: Hero / Main Visual 的前端實作參考

## 📐 結構說明

Hero 區包含三層結構：
1. **Invitation 標題圖** - 頂部「INVITATION」字樣
2. **星球容器** - Premium_Keyvisual.png（相對定位）
3. **Logo 疊加層** - USPACE_LOGO + Premium_Badge（絕對定位）

---

## 🏗️ HTML 結構參考

```html
<section class="hero-section">
  <!-- 頂部標題圖 -->
  <div class="invitation-header">
    <img
      src="Website_Assets/Invitation.png"
      alt="INVITATION"
      class="invitation-image"
    >
  </div>

  <!-- 主視覺容器 -->
  <div class="keyvisual-container">
    <!-- 星球背景 -->
    <img
      src="Website_Assets/Premium_Keyvisual.png"
      alt="Premium Keyvisual"
      class="keyvisual-image"
    >

    <!-- Logo 疊加層 -->
    <div class="logo-overlay">
      <img
        src="Website_Assets/USPACE_LOGO.png"
        alt="USPACE"
        class="uspace-logo"
      >
      <img
        src="Website_Assets/Premium_Badge.png"
        alt="Premium"
        class="premium-badge"
      >
    </div>
  </div>
</section>
```

---

## 🎨 CSS 樣式參考

```css
/* Hero 區域容器 */
.hero-section {
  width: 100%;
  padding-top: 40px;
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
  z-index: 10;
}

/* Invitation 標題圖 */
.invitation-header {
  margin-bottom: 48px; /* spacing-xl */
}

.invitation-image {
  width: auto;
  height: auto;
  max-width: 90vw;
  display: block;
}

/* 主視覺容器（星球） */
.keyvisual-container {
  position: relative; /* 重要：作為 Logo 的定位基準 */
  display: flex;
  justify-content: center;
  align-items: center;
}

/* 星球圖片 */
.keyvisual-image {
  width: 600px;
  height: auto;
  object-fit: contain;
  filter: blur(2px);
  animation: pulse-glow 3s ease-in-out infinite;
}

/* Logo 疊加層容器 */
.logo-overlay {
  position: absolute; /* 絕對定位於星球容器 */
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px; /* spacing-sm: Logo 與 Badge 間距 */
  z-index: 20;
}

/* USPACE Logo */
.uspace-logo {
  width: 240px;
  height: auto;
  filter: drop-shadow(0 0 20px rgba(255, 255, 255, 0.6));
}

/* Premium Badge */
.premium-badge {
  width: 100px;
  height: auto;
  filter: drop-shadow(0 0 15px rgba(255, 215, 0, 0.5));
}

/* 呼吸動畫 */
@keyframes pulse-glow {
  0%, 100% {
    filter: blur(2px) brightness(1);
    transform: scale(1);
  }
  50% {
    filter: blur(2px) brightness(1.1);
    transform: scale(1.02);
  }
}

/* 響應式 - Tablet (768px - 1023px) */
@media (max-width: 1023px) {
  .hero-section {
    padding-top: 30px;
  }

  .invitation-header {
    margin-bottom: 40px;
  }

  .keyvisual-image {
    width: 480px;
    height: auto;
  }

  .uspace-logo {
    width: 200px;
  }

  .premium-badge {
    width: 80px;
  }
}

/* 響應式 - Mobile (<768px) */
@media (max-width: 767px) {
  .hero-section {
    padding-top: 20px;
  }

  .invitation-header {
    margin-bottom: 32px;
  }

  .keyvisual-image {
    width: 320px;
    height: auto;
  }

  .uspace-logo {
    width: 160px;
  }

  .premium-badge {
    width: 60px;
  }

  .logo-overlay {
    gap: 12px;
  }
}
```

---

## ⚠️ 實作重點

### 1. 定位層次
- `.keyvisual-container` 必須使用 `position: relative`
- `.logo-overlay` 使用 `position: absolute` + `transform: translate(-50%, -50%)` 精確置中
- z-index 設定：星球 10 / Logo 層 20

### 2. Logo 對齊
- 使用 Flexbox `flex-direction: column` 垂直排列
- `gap: 16px` 確保 Logo 與 Badge 間距一致
- `align-items: center` 確保水平置中

### 3. 圖片優化
- Invitation.png 和 Keyvisual.png 使用 `loading="eager"` 優先載入
- Logo 和 Badge 可使用 `loading="lazy"` 延遲載入
- 建議使用 WebP 格式減少檔案大小

### 4. 動畫效果
- 呼吸動畫使用 `animation` 搭配 `@keyframes`
- 建議添加 `will-change: transform, filter` 優化效能
- Mobile 版本可考慮移除動畫以提升效能

### 5. 無障礙設計
- 所有圖片必須包含 `alt` 屬性
- 裝飾性圖片可使用空字串 `alt=""`
- 主要 Logo 應提供有意義的替代文字

---

## 🔧 Vue 3 實作範例

```vue
<script setup>
import { ref, onMounted } from 'vue'

const isLoaded = ref(false)

onMounted(() => {
  // 圖片預載後顯示動畫
  const img = new Image()
  img.src = 'Website_Assets/Premium_Keyvisual.png'
  img.onload = () => {
    isLoaded.value = true
  }
})
</script>

<template>
  <section class="hero-section">
    <div class="invitation-header">
      <img
        src="Website_Assets/Invitation.png"
        alt="INVITATION"
        class="invitation-image"
        loading="eager"
      >
    </div>

    <div class="keyvisual-container" :class="{ loaded: isLoaded }">
      <img
        src="Website_Assets/Premium_Keyvisual.png"
        alt="Premium Keyvisual"
        class="keyvisual-image"
        loading="eager"
      >

      <div class="logo-overlay">
        <img
          src="Website_Assets/USPACE_LOGO.png"
          alt="USPACE"
          class="uspace-logo"
        >
        <img
          src="Website_Assets/Premium_Badge.png"
          alt="Premium"
          class="premium-badge"
        >
      </div>
    </div>
  </section>
</template>

<style scoped>
/* 樣式同上 CSS 參考 */

.keyvisual-container {
  opacity: 0;
  transition: opacity 0.6s ease-in;
}

.keyvisual-container.loaded {
  opacity: 1;
}
</style>
```

---

## 📋 檢查清單

- [ ] 星球容器使用 `position: relative`
- [ ] Logo 層使用 `position: absolute` + 置中
- [ ] Logo 與 Badge 間距為 16px
- [ ] 三種尺寸響應式圖片正確顯示
- [ ] 呼吸動畫流暢運作
- [ ] 圖片 alt 屬性完整
- [ ] 圖片載入優化（eager/lazy）
- [ ] z-index 層次正確

---

**版本:** v1.0
**更新日期:** 2025-10-30
**對應規格:** [layout.md](./layout.md) Section 1
