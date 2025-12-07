# 內容文案區實作指引

> 此文件為 Section 2: Content / Copy 的前端實作參考

## 📐 結構說明

內容區包含 4 個段落，採用負 margin-top 製造與主視覺重疊效果：
1. **品牌定位** (2 行)
2. **里程碑宣告** (2 行)
3. **USPACE Premium 介紹** (4 行)
4. **邀請語** (2 行)

---

## 🏗️ HTML 結構參考

```html
<section class="content-section">
  <!-- 段落 1: 品牌定位 -->
  <p class="content-paragraph">
    USPACE 不只是一家停車公司，更以車主為核心，<br>
    打造完整的智慧出行與生活服務生態圈。
  </p>

  <!-- 段落 2: 里程碑宣告 -->
  <p class="content-paragraph">
    <span class="year-highlight">2025 年</span>，USPACE 迎來成立 9 週年<br>
    這一天，不僅是我們的生日，更是全新里程碑的啟程。
  </p>

  <!-- 段落 3: USPACE Premium 介紹 -->
  <p class="content-paragraph">
    <span class="year-highlight">2026 年</span>，我們將推出<span class="premium-text">「USPACE Premium」</span>全球首創出行訂閱制服務<br>
    ，串聯集團旗下「停車」、「洗車」、「機場接送」、「代駕」、「板金」，<br>
    並結合國際級「禮賓／秘書服務」，讓每一次出行，都是尊榮體驗，<br>
    開啟無限出行的新世代。
  </p>

  <!-- 段落 4: 邀請語 -->
  <p class="content-paragraph">
    誠摯邀請您一同見證<br>
    <span class="premium-text">USPACE Premium</span> 全球首發暨 9 週年慶，共同書寫智慧出行的新篇章。
  </p>
</section>
```

---

## 🎨 CSS 樣式參考

```css
/* 文案區域容器 */
.content-section {
  max-width: 720px;
  margin: 0 auto;
  margin-top: -80px;  /* 負值：讓文字蓋到主視覺底部 */
  padding: 0 20px;
  text-align: center;
  color: #FFFFFF;
  position: relative;
  z-index: 30; /* 高於主視覺層（z-index: 10） */
}

/* 段落樣式 */
.content-paragraph {
  font-size: 18px;
  line-height: 1.8;
  margin: 0;
  margin-bottom: 32px;  /* spacing-lg */
  text-shadow: 0 0 10px rgba(0, 0, 0, 0.8); /* 確保文字清晰 */
  letter-spacing: 0.02em;
}

.content-paragraph:last-child {
  margin-bottom: 96px;  /* spacing-3xl */
}

/* 年份強調（可選） */
.year-highlight {
  font-weight: 500;
  /* 可選：金色效果 */
  /* color: #FFD700; */
}

/* USPACE Premium 特殊樣式（可選） */
.premium-text {
  font-weight: 500;
  /* 可選：金色漸層效果 */
  /*
  color: transparent;
  background: linear-gradient(90deg, #FFD700, #FFF);
  -webkit-background-clip: text;
  background-clip: text;
  */
}

/* 響應式 - Tablet (768px - 1023px) */
@media (max-width: 1023px) {
  .content-section {
    max-width: 90vw;
    margin-top: -60px;
  }

  .content-paragraph {
    font-size: 17px;
    line-height: 1.9;
  }
}

/* 響應式 - Mobile (<768px) */
@media (max-width: 767px) {
  .content-section {
    max-width: 95vw;
    margin-top: -40px;
    padding: 0 15px;
  }

  .content-paragraph {
    font-size: 16px;
    line-height: 2.0;
    margin-bottom: 28px;
  }

  .content-paragraph:last-child {
    margin-bottom: 80px;
  }
}
```

---

## ⚠️ 實作重點

### 1. 文字重疊效果
- **關鍵技巧:** 使用負 `margin-top` 讓文字區向上移動
  - Desktop: `-80px`
  - Tablet: `-60px`
  - Mobile: `-40px`
- **必須設定** `z-index: 30` 確保文字在主視覺上方
- `position: relative` 讓 z-index 生效

### 2. 換行處理
- 使用 `<br>` 標籤精確控制換行位置
- **不要使用** CSS `word-break` 或自動換行
- 確保在不同螢幕尺寸下換行位置一致

### 3. 文字陰影
- **必須使用** `text-shadow` 確保文字在星空背景下清晰可讀
- 建議值：`0 0 10px rgba(0, 0, 0, 0.8)`
- 深色背景 + 白色文字 + 黑色陰影 = 最佳可讀性

### 4. 特殊樣式（可選實作）
- **年份強調** (2025、2026)：可加粗 `font-weight: 500` 或金色 `color: #FFD700`
- **USPACE Premium**：可使用金色漸層或簡單加粗
- **服務名稱引號**：保持原樣即可，無需特殊樣式

### 5. 行高與間距
- `line-height: 1.8~2.0` 確保閱讀舒適
- 段落間距使用 Design Token：`spacing-lg` (32px)
- 最後段落使用 `spacing-3xl` (96px)
- Mobile 版本行高可略微增加至 2.0

---

## 🔧 Vue 3 實作範例

```vue
<script setup>
import { ref, computed } from 'vue'

// 控制是否啟用金色效果
const useGoldEffect = ref(true)

const premiumClass = computed(() =>
  useGoldEffect.value ? 'premium-text gold-gradient' : 'premium-text'
)
</script>

<template>
  <section class="content-section">
    <p class="content-paragraph">
      USPACE 不只是一家停車公司，更以車主為核心，<br>
      打造完整的智慧出行與生活服務生態圈。
    </p>

    <p class="content-paragraph">
      <span class="year-highlight">2025 年</span>，USPACE 迎來成立 9 週年<br>
      這一天，不僅是我們的生日，更是全新里程碑的啟程。
    </p>

    <p class="content-paragraph">
      <span class="year-highlight">2026 年</span>，我們將推出<span :class="premiumClass">「USPACE Premium」</span>全球首創出行訂閱制服務<br>
      ，串聯集團旗下「停車」、「洗車」、「機場接送」、「代駕」、「板金」，<br>
      並結合國際級「禮賓／秘書服務」，讓每一次出行，都是尊榮體驗，<br>
      開啟無限出行的新世代。
    </p>

    <p class="content-paragraph">
      誠摯邀請您一同見證<br>
      <span :class="premiumClass">USPACE Premium</span> 全球首發暨 9 週年慶，共同書寫智慧出行的新篇章。
    </p>
  </section>
</template>

<style scoped>
/* 基礎樣式同上 CSS 參考 */

/* 金色漸層效果（可選） */
.premium-text.gold-gradient {
  color: transparent;
  background: linear-gradient(90deg, #FFD700 0%, #FFF 100%);
  -webkit-background-clip: text;
  background-clip: text;
  font-weight: 500;
}

/* 年份金色效果（可選） */
.year-highlight {
  color: #FFD700;
  font-weight: 500;
}
</style>
```

---

## 🎨 進階效果選項

### 選項 1: 簡潔版（推薦）
```css
.year-highlight,
.premium-text {
  font-weight: 500; /* 僅加粗 */
}
```

### 選項 2: 金色版
```css
.year-highlight,
.premium-text {
  color: #FFD700;
  font-weight: 500;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.3);
}
```

### 選項 3: 漸層版（最華麗）
```css
.premium-text {
  color: transparent;
  background: linear-gradient(90deg,
    #FFD700 0%,
    #FFF 50%,
    #FFD700 100%
  );
  -webkit-background-clip: text;
  background-clip: text;
  font-weight: 500;
  animation: shine 3s ease-in-out infinite;
}

@keyframes shine {
  0%, 100% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
}
```

---

## 📋 檢查清單

- [ ] 負 margin-top 正確設定（Desktop -80px / Tablet -60px / Mobile -40px）
- [ ] z-index: 30 確保文字在主視覺上方
- [ ] text-shadow 確保文字清晰可讀
- [ ] 換行位置使用 `<br>` 精確控制
- [ ] 段落間距符合 Design Token
- [ ] 響應式字體大小正確
- [ ] 行高設定適當（1.8~2.0）
- [ ] 特殊樣式（年份/Premium）效果適中

---

**版本:** v1.0
**更新日期:** 2025-10-30
**對應規格:** [layout.md](./layout.md) Section 2
