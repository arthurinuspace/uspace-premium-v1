# 活動資訊與簽名區實作指引

> 此文件為 Section 3: Event Details 與 Section 4: Signature 的前端實作參考

## 📐 結構說明

### Section 3: Event Details
包含兩個子區塊：
- **DATE 區塊** - 日期、星期、時間
- **LOCATION 區塊** - 場地名稱、地址

### Section 4: Signature
包含三個元素：
- **職稱** - CEO 頭銜
- **簽名圖片** - 手寫簽名
- **姓名** - 宋捷仁 敬邀

---

## 🏗️ HTML 結構參考

### Section 3: Event Details

```html
<section class="event-details">
  <!-- DATE 區塊 -->
  <div class="date-block">
    <!-- 標題圖標 -->
    <img src="Website_Assets/Date.png" alt="" class="section-icon">

    <h3 class="section-title">DATE</h3>

    <div class="date-info">
      2025 / 12 / 30
      <img src="Website_Assets/二.png" alt="二" class="weekday-icon">
    </div>

    <div class="time-info">13:30 - 15:30</div>
  </div>

  <!-- LOCATION 區塊 -->
  <div class="location-block">
    <!-- 標題圖標 -->
    <img src="Website_Assets/Location.png" alt="" class="section-icon">

    <h3 class="section-title">LOCATION</h3>

    <div class="venue-name">臺北文創會所</div>
    <div class="venue-address">台北市信義區菸廠路 88 號 14F</div>
  </div>
</section>
```

### Section 4: Signature

```html
<section class="signature-section">
  <div class="signature-title">USPACE CEO 創辦人暨執行長</div>

  <img
    src="Website_Assets/Allen_Signature.png"
    alt="Allen 簽名"
    class="signature-image"
  >

  <div class="signature-name">宋捷仁 敬邀</div>
</section>
```

---

## 🎨 CSS 樣式參考

### Section 3: Event Details

```css
/* 活動資訊區域容器 */
.event-details {
  max-width: 720px;
  margin: 0 auto;
  padding: 0 20px;
  text-align: center;
  color: #FFFFFF;
}

/* DATE 和 LOCATION 區塊 */
.date-block,
.location-block {
  margin-bottom: 48px;  /* spacing-xl */
}

.location-block {
  margin-bottom: 96px;  /* spacing-3xl */
}

/* 區塊標題（DATE / LOCATION） */
.section-title {
  font-size: 14px;
  font-weight: 300;
  letter-spacing: 0.2em;
  color: #FFFFFF;
  margin: 0;
  margin-bottom: 16px;  /* spacing-sm */
  text-transform: uppercase;
}

/* 可選的小圖標 */
.section-icon {
  width: 6px;   /* 原始尺寸的 25% (24px → 6px) */
  height: 6px;  /* 原始尺寸的 25% (24px → 6px) */
  margin-bottom: 8px;
  opacity: 0.8;
}

/* 日期資訊 */
.date-info {
  font-size: 24px;
  font-weight: 300;
  letter-spacing: 0.05em;
  margin-bottom: 8px;  /* spacing-xs */
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

/* 星期圖標 */
.weekday-icon {
  height: 22px;
  width: auto;
  vertical-align: middle;
  display: inline-block;
  margin-left: 4px;
}

/* 時間資訊 */
.time-info {
  font-size: 18px;
  font-weight: 300;
  letter-spacing: 0.05em;
}

/* 地點名稱 */
.venue-name {
  font-size: 20px;
  font-weight: 400;
  margin-bottom: 8px;  /* spacing-xs */
}

/* 地址 */
.venue-address {
  font-size: 16px;
  font-weight: 300;
  opacity: 0.9;
  letter-spacing: 0.02em;
}

/* 響應式 - Mobile (<768px) */
@media (max-width: 767px) {
  .section-title {
    font-size: 12px;
  }

  .date-info {
    font-size: 20px;
  }

  .weekday-icon {
    height: 18px;
  }

  .time-info {
    font-size: 16px;
  }

  .venue-name {
    font-size: 18px;
  }

  .venue-address {
    font-size: 14px;
  }
}
```

### Section 4: Signature

```css
/* 簽名區域容器 */
.signature-section {
  max-width: 720px;
  margin: 0 auto 96px;  /* spacing-3xl 底部間距 */
  padding: 0 20px;
  text-align: center;
  color: #FFFFFF;
}

/* 職稱 */
.signature-title {
  font-size: 14px;
  font-weight: 300;
  letter-spacing: 0.05em;
  margin-bottom: 32px;  /* spacing-lg */
  opacity: 0.9;
}

/* 簽名圖片 */
.signature-image {
  width: 150px;
  height: auto;
  margin: 0 auto 24px;  /* spacing-md */
  display: block;
  filter: brightness(1.1);  /* 略微提亮 */
}

/* 姓名 */
.signature-name {
  font-size: 16px;
  font-weight: 400;
  letter-spacing: 0.1em;
}

/* 響應式 - Tablet (768px - 1023px) */
@media (max-width: 1023px) {
  .signature-image {
    width: 120px;
  }
}

/* 響應式 - Mobile (<768px) */
@media (max-width: 767px) {
  .signature-title {
    font-size: 12px;
    margin-bottom: 24px;
  }

  .signature-image {
    width: 100px;
    margin-bottom: 20px;
  }

  .signature-name {
    font-size: 14px;
  }
}
```

---

## ⚠️ 實作重點

### 1. 圖標使用（Date.png / Location.png）
- 圖標**必須使用**，已提供設計素材
- 建議尺寸：**6×6px**（原始尺寸的 25%）
- 位置：標題上方
- 透明度：建議 `opacity: 0.8`

**實作方式：**
```html
<!-- 圖標在標題上方 -->
<div class="date-block">
  <img src="Website_Assets/Date.png" alt="" class="section-icon">
  <h3 class="section-title">DATE</h3>
  ...
</div>
```

### 2. 星期圖標（二.png）
- **必須使用** `<img>` 標籤內嵌在日期文字中
- 使用 Flexbox 對齊最容易控制位置
- 高度與日期文字對齊（約 20-24px）
- `display: inline-block` 或 `vertical-align: middle`

**對齊技巧：**
```css
.date-info {
  display: flex;
  align-items: center;  /* 垂直置中 */
  justify-content: center;  /* 水平置中 */
  gap: 8px;  /* 文字與圖標間距 */
}
```

### 3. 文字樣式
- 所有文字使用 **白色** (`#FFFFFF`)
- 字重主要使用 **300 (Light)** 和 **400 (Regular)**
- 標題使用較大的字距 (`letter-spacing: 0.2em`)
- 地址部分略微降低透明度 (`opacity: 0.9`)

### 4. 簽名圖片處理
- 使用 `filter: brightness(1.1)` 提亮簽名
- 保持簽名的自然寬高比 (`height: auto`)
- 確保在深色背景下清晰可見
- 建議使用 PNG 格式保留透明背景

### 5. 間距控制
- DATE 與 LOCATION 之間：48px (spacing-xl)
- LOCATION 與 SIGNATURE 之間：96px (spacing-3xl)
- 各區塊內部使用較小間距（8px, 16px）
- 保持視覺節奏一致

---

## 🔧 Vue 3 實作範例

```vue
<script setup>
import { ref } from 'vue'

// 活動資訊（可從 props 或 API 取得）
const eventInfo = ref({
  date: '2025 / 12 / 30',  // 顯示格式
  dateISO: '2025-12-30',   // API 格式（ISO 8601）
  weekday: '二',
  time: '13:30 - 15:30',   // 顯示格式
  timeStart: '13:30:00',   // API 格式
  timeEnd: '15:30:00',     // API 格式
  venue: '臺北文創會所',
  address: '台北市信義區菸廠路 88 號 14F',
  ceo: {
    title: 'USPACE CEO 創辦人暨執行長',
    name: '宋捷仁 敬邀'
  }
})
</script>

<template>
  <section class="event-details">
    <!-- DATE 區塊 -->
    <div class="date-block">
      <img
        src="Website_Assets/Date.png"
        alt=""
        class="section-icon"
      >
      <h3 class="section-title">DATE</h3>
      <div class="date-info">
        {{ eventInfo.date }}
        <img
          :src="`Website_Assets/${eventInfo.weekday}.png`"
          :alt="eventInfo.weekday"
          class="weekday-icon"
        >
      </div>
      <div class="time-info">{{ eventInfo.time }}</div>
    </div>

    <!-- LOCATION 區塊 -->
    <div class="location-block">
      <img
        src="Website_Assets/Location.png"
        alt=""
        class="section-icon"
      >
      <h3 class="section-title">LOCATION</h3>
      <div class="venue-name">{{ eventInfo.venue }}</div>
      <div class="venue-address">{{ eventInfo.address }}</div>
    </div>
  </section>

  <section class="signature-section">
    <div class="signature-title">{{ eventInfo.ceo.title }}</div>
    <img
      src="Website_Assets/Allen_Signature.png"
      alt="Allen 簽名"
      class="signature-image"
      loading="lazy"
    >
    <div class="signature-name">{{ eventInfo.ceo.name }}</div>
  </section>
</template>

<style scoped>
/* 樣式同上 CSS 參考 */
</style>
```

---

## 🎨 進階效果選項

### 日期區塊動畫
```css
.date-info {
  animation: fade-in-up 0.6s ease-out;
}

@keyframes fade-in-up {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

### 簽名圖片動畫（手寫效果）
```css
.signature-image {
  animation: signature-draw 1.5s ease-out;
}

@keyframes signature-draw {
  from {
    opacity: 0;
    filter: brightness(1.1) blur(3px);
  }
  to {
    opacity: 1;
    filter: brightness(1.1) blur(0);
  }
}
```

---

## 📋 檢查清單

### Event Details
- [ ] DATE 與 LOCATION 標題使用大寫 + 字距
- [ ] 星期圖標正確對齊日期文字
- [ ] Date.png 和 Location.png 圖標正確顯示
- [ ] 時間格式統一（使用全形破折號或半形連字號）
- [ ] 日期格式區分顯示格式（2025 / 12 / 30）與 API 格式（2025-12-30）
- [ ] 地址透明度設定（opacity: 0.9）
- [ ] 區塊間距正確（48px / 96px）

### Signature
- [ ] 簽名圖片使用 brightness 濾鏡提亮
- [ ] 簽名圖片保持寬高比
- [ ] 三種尺寸響應式正確
- [ ] 職稱與姓名字距設定
- [ ] 底部間距 96px
- [ ] 圖片使用 lazy loading

---

**版本:** v1.0
**更新日期:** 2025-10-30
**對應規格:** [layout.md](./layout.md) Section 3 & 4
