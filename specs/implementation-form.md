# RSVP 表單區實作指引

> 此文件為 Section 5: RSVP Form 的前端實作參考

## 📐 結構說明

RSVP 表單包含：
- **標題** - RSVP 圖標或文字
- **6 個文字輸入欄位** - 姓名、公司、職稱、手機、Email、停車位
- **1 個單選組** - 出席意願及人數（5 個選項）
- **送出按鈕** - 透明邊框按鈕

---

## 🏗️ HTML 結構參考

```html
<section class="rsvp-section">
  <!-- RSVP 標題 -->
  <div class="rsvp-header">
    <!-- 使用圖檔或文字 -->
    <img src="Website_Assets/RSVP.png" alt="RSVP" class="rsvp-icon">
    <!-- 或使用文字 -->
    <!-- <h2 class="rsvp-title">RSVP</h2> -->
  </div>

  <!-- 表單容器 -->
  <form class="rsvp-form" @submit.prevent="handleSubmit">
    <!-- 姓名 -->
    <div class="form-group">
      <label for="name" class="form-label">姓名 *</label>
      <input
        type="text"
        id="name"
        name="name"
        class="form-input"
        v-model="formData.name"
        required
      >
    </div>

    <!-- 公司 -->
    <div class="form-group">
      <label for="company" class="form-label">公司</label>
      <input
        type="text"
        id="company"
        name="company"
        class="form-input"
        v-model="formData.company"
      >
    </div>

    <!-- 職稱/頭銜 -->
    <div class="form-group">
      <label for="title" class="form-label">職稱/頭銜</label>
      <input
        type="text"
        id="title"
        name="title"
        class="form-input"
        v-model="formData.title"
      >
    </div>

    <!-- 手機 -->
    <div class="form-group">
      <label for="phone" class="form-label">手機 *</label>
      <input
        type="tel"
        id="phone"
        name="phone"
        class="form-input"
        v-model="formData.phone"
        required
      >
    </div>

    <!-- Email -->
    <div class="form-group">
      <label for="email" class="form-label">Email *</label>
      <input
        type="email"
        id="email"
        name="email"
        class="form-input"
        v-model="formData.email"
        required
      >
    </div>

    <!-- 停車位 -->
    <div class="form-group">
      <label for="parking" class="form-label">停車位</label>
      <input
        type="text"
        id="parking"
        name="parking"
        class="form-input"
        placeholder="請提供車號，若無可不填寫"
        v-model="formData.parking"
      >
    </div>

    <!-- 出席意願及人數 -->
    <div class="form-group attendance-group">
      <label class="form-label">出席意願及人數 *</label>
      <div class="radio-group">
        <!-- 第一行 -->
        <div class="radio-row">
          <label class="radio-label">
            <input
              type="radio"
              name="attendance"
              value="1"
              v-model="formData.attendance"
              required
            >
            <span class="radio-text">1位出席</span>
          </label>
          <label class="radio-label">
            <input
              type="radio"
              name="attendance"
              value="2"
              v-model="formData.attendance"
              required
            >
            <span class="radio-text">2位出席</span>
          </label>
          <label class="radio-label">
            <input
              type="radio"
              name="attendance"
              value="3"
              v-model="formData.attendance"
              required
            >
            <span class="radio-text">3位出席</span>
          </label>
        </div>
        <!-- 第二行 -->
        <div class="radio-row">
          <label class="radio-label">
            <input
              type="radio"
              name="attendance"
              value="4+"
              v-model="formData.attendance"
              required
            >
            <span class="radio-text">4位以上出席</span>
          </label>
          <label class="radio-label">
            <input
              type="radio"
              name="attendance"
              value="not_attending"
              v-model="formData.attendance"
              required
            >
            <span class="radio-text">不克前來</span>
          </label>
        </div>
      </div>
    </div>

    <!-- 送出按鈕 -->
    <button type="submit" class="submit-button">確認送出</button>
  </form>
</section>
```

---

## 🎨 CSS 樣式參考

```css
/* RSVP 區域容器 */
.rsvp-section {
  max-width: 500px;
  margin: 0 auto 48px;  /* spacing-xl */
  padding: 0 20px;
  text-align: center;
}

/* RSVP 標題 */
.rsvp-header {
  margin-bottom: 32px;  /* spacing-lg */
}

.rsvp-icon {
  width: auto;
  height: 6px;   /* 原始尺寸的 25% (24px → 6px) */
  opacity: 0.9;
}

.rsvp-title {
  font-size: 18px;
  font-weight: 300;
  letter-spacing: 0.2em;
  color: #FFFFFF;
  text-transform: uppercase;
  margin: 0;
}

@media (max-width: 767px) {
  .rsvp-title {
    font-size: 15px;
  }
}

/* 表單樣式 */
.rsvp-form {
  display: flex;
  flex-direction: column;
  gap: 24px;  /* spacing-md */
}

/* 表單組 */
.form-group {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  text-align: left;
}

/* 標籤 */
.form-label {
  font-size: 14px;
  font-weight: 400;
  color: #FFFFFF;
  margin-bottom: 8px;
  letter-spacing: 0.02em;
}

/* 輸入框 */
.form-input {
  width: 100%;
  height: 48px;
  padding: 12px 16px;
  background-color: #FFFFFF;
  border: none;
  border-radius: 8px;
  font-size: 15px;
  color: #000000;
  font-family: inherit;
  outline: none;
  transition: box-shadow 0.2s ease;
}

.form-input::placeholder {
  color: #999999;
  font-size: 14px;
}

.form-input:focus {
  box-shadow: 0 0 0 2px rgba(255, 255, 255, 0.5);
}

/* 輸入驗證錯誤樣式 */
.form-input:invalid:not(:placeholder-shown) {
  box-shadow: 0 0 0 2px rgba(255, 82, 82, 0.5);
}

/* 出席意願區塊 */
.attendance-group {
  align-items: center;  /* 垂直置中 */
  text-align: center;   /* 文字置中 */
}

.attendance-group .form-label {
  width: 100%;          /* 確保標籤全寬 */
  text-align: center;   /* 標籤文字置中 */
  margin-bottom: 16px;  /* spacing-sm */
}

/* Radio 按鈕組 */
.radio-group {
  display: flex;
  flex-direction: column;
  gap: 8px;  /* spacing-xs */
  width: 100%;
}

.radio-row {
  display: flex;
  justify-content: center;
  gap: 16px;
  flex-wrap: wrap;
}

.radio-label {
  display: flex;
  align-items: center;
  cursor: pointer;
  gap: 8px;
}

/* 自定義 Radio Button */
.radio-label input[type="radio"] {
  width: 20px;
  height: 20px;
  appearance: none;
  border: 2px solid #000000;
  border-radius: 50%;
  background-color: #FFFFFF;
  position: relative;
  cursor: pointer;
  transition: all 0.2s ease;
}

.radio-label input[type="radio"]:checked::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 10px;
  height: 10px;
  background-color: #000000;
  border-radius: 50%;
}

.radio-text {
  font-size: 14px;
  color: #000000;
  background-color: #FFFFFF;
  padding: 4px 12px;
  border-radius: 4px;
  user-select: none;
}

/* 送出按鈕 */
.submit-button {
  width: 100%;
  height: 52px;
  margin-top: 8px;
  background-color: transparent;
  border: 1px solid #FFFFFF;
  border-radius: 8px;
  color: #FFFFFF;
  font-size: 16px;
  font-weight: 400;
  cursor: pointer;
  transition: background-color 0.2s ease;
  font-family: inherit;
}

.submit-button:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

.submit-button:active {
  background-color: rgba(255, 255, 255, 0.15);
}

.submit-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* 響應式 - Mobile (<768px) */
@media (max-width: 767px) {
  .rsvp-section {
    max-width: 95vw;
  }

  .form-input {
    font-size: 14px;
  }

  .radio-row {
    flex-direction: column;
    align-items: center;
    gap: 12px;
  }

  .radio-label {
    width: 100%;
    max-width: 200px;
  }
}
```

---

## ⚠️ 實作重點

### 1. 表單輸入框
- **白色背景** (`background-color: #FFFFFF`)
  - ⚠️ **注意**：必須是 100% 不透明的白色，**不可使用** `rgba(255, 255, 255, 0.08)` 等半透明值
  - 錯誤示例：`rgba(255, 255, 255, 0.08)` 會在深色背景上顯示為黑色
  - 正確示例：`#FFFFFF` 或 `rgb(255, 255, 255)`
- **黑色文字** (`color: #000000`)
  - ⚠️ **注意**：文字顏色是黑色，**不是白色** (`rgb(255, 255, 255)`)
- **無邊框** (`border: none`)
  - ⚠️ **注意**：不需要邊框，**不可使用** `border: 2px solid rgb(30, 30, 30)` 等深色邊框
- **圓角 8px** 與送出按鈕一致
- **高度 48px** 確保易於點擊
- Focus 狀態使用白色外框 `box-shadow`
- Placeholder 使用淺灰色 (`#999999`)

### 2. Radio Button 樣式
- 使用原生 `<input type="radio">` 搭配 `appearance: none`
- **白底黑圈** (`background: #FFF; border: 2px solid #000`)
- 選中狀態：使用 `::before` 偽元素繪製內圈填充
- 文字標籤使用白色背景方塊包裹
- **分兩行排列**：Desktop 水平 / Mobile 垂直

### 3. 表單驗證
- **必填欄位**：姓名、手機、Email、出席意願
- **即時驗證**：使用 `:invalid` 偽類 + `:not(:placeholder-shown)`
- **錯誤提示**：紅色邊框 + 可選錯誤訊息
- **成功送出**：顯示確認訊息，3秒後淡出

### 4. 送出按鈕
- **透明背景** (`background: transparent`)
- **白色邊框** (`border: 1px solid #FFFFFF`)
- **圓角 8px** 與輸入框一致
- Hover 效果：半透明白色背景
- Disabled 狀態：降低透明度

### 5. 無障礙設計
- 所有輸入框必須有對應的 `<label>`
- 使用 `for` 屬性連結 label 和 input
- 必填欄位使用 `required` 屬性
- Radio button 分組使用相同 `name` 屬性

---

## 🔧 Vue 3 實作範例（完整）

```vue
<script setup>
import { ref, reactive } from 'vue'

// 表單資料
const formData = reactive({
  name: '',
  company: '',
  title: '',
  phone: '',
  email: '',
  parking: '',
  attendance: ''
})

// 表單狀態
const isSubmitting = ref(false)
const showSuccess = ref(false)

// 驗證規則
const validateEmail = (email) => {
  const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  return re.test(email)
}

const validatePhone = (phone) => {
  const re = /^09\d{8}$/
  return re.test(phone)
}

// 送出表單
const handleSubmit = async () => {
  // 驗證
  if (!formData.name || !formData.phone || !formData.email || !formData.attendance) {
    alert('請填寫所有必填欄位')
    return
  }

  if (!validateEmail(formData.email)) {
    alert('請輸入有效的 Email')
    return
  }

  if (!validatePhone(formData.phone)) {
    alert('請輸入有效的手機號碼（09 開頭，10 碼）')
    return
  }

  // 送出
  isSubmitting.value = true
  try {
    // 這裡呼叫 API
    // await api.submitRSVP(formData)

    // 模擬 API 呼叫
    await new Promise(resolve => setTimeout(resolve, 1000))

    // 成功
    showSuccess.value = true

    // 3 秒後隱藏成功訊息
    setTimeout(() => {
      showSuccess.value = false
      // 重置表單（可選）
      // Object.keys(formData).forEach(key => formData[key] = '')
    }, 3000)
  } catch (error) {
    alert('送出失敗，請稍後再試')
  } finally {
    isSubmitting.value = false
  }
}
</script>

<template>
  <section class="rsvp-section">
    <!-- RSVP 標題 -->
    <div class="rsvp-header">
      <img src="Website_Assets/RSVP.png" alt="RSVP" class="rsvp-icon">
    </div>

    <!-- 表單容器 -->
    <form class="rsvp-form" @submit.prevent="handleSubmit">
      <!-- 姓名 -->
      <div class="form-group">
        <label for="name" class="form-label">姓名 *</label>
        <input
          type="text"
          id="name"
          name="name"
          class="form-input"
          v-model="formData.name"
          required
        >
      </div>

      <!-- 公司 -->
      <div class="form-group">
        <label for="company" class="form-label">公司</label>
        <input
          type="text"
          id="company"
          name="company"
          class="form-input"
          v-model="formData.company"
        >
      </div>

      <!-- 職稱/頭銜 -->
      <div class="form-group">
        <label for="title" class="form-label">職稱/頭銜</label>
        <input
          type="text"
          id="title"
          name="title"
          class="form-input"
          v-model="formData.title"
        >
      </div>

      <!-- 手機 -->
      <div class="form-group">
        <label for="phone" class="form-label">手機 *</label>
        <input
          type="tel"
          id="phone"
          name="phone"
          class="form-input"
          v-model="formData.phone"
          pattern="09\d{8}"
          required
        >
      </div>

      <!-- Email -->
      <div class="form-group">
        <label for="email" class="form-label">Email *</label>
        <input
          type="email"
          id="email"
          name="email"
          class="form-input"
          v-model="formData.email"
          required
        >
      </div>

      <!-- 停車位 -->
      <div class="form-group">
        <label for="parking" class="form-label">停車位</label>
        <input
          type="text"
          id="parking"
          name="parking"
          class="form-input"
          placeholder="請提供車號，若無可不填寫"
          v-model="formData.parking"
        >
      </div>

      <!-- 出席意願及人數 -->
      <div class="form-group attendance-group">
        <label class="form-label">出席意願及人數 *</label>
        <div class="radio-group">
          <!-- 第一行 -->
          <div class="radio-row">
            <label class="radio-label">
              <input type="radio" name="attendance" value="1" v-model="formData.attendance" required>
              <span class="radio-text">1位出席</span>
            </label>
            <label class="radio-label">
              <input type="radio" name="attendance" value="2" v-model="formData.attendance" required>
              <span class="radio-text">2位出席</span>
            </label>
            <label class="radio-label">
              <input type="radio" name="attendance" value="3" v-model="formData.attendance" required>
              <span class="radio-text">3位出席</span>
            </label>
          </div>
          <!-- 第二行 -->
          <div class="radio-row">
            <label class="radio-label">
              <input type="radio" name="attendance" value="4+" v-model="formData.attendance" required>
              <span class="radio-text">4位以上出席</span>
            </label>
            <label class="radio-label">
              <input type="radio" name="attendance" value="not_attending" v-model="formData.attendance" required>
              <span class="radio-text">不克前來</span>
            </label>
          </div>
        </div>
      </div>

      <!-- 送出按鈕 -->
      <button
        type="submit"
        class="submit-button"
        :disabled="isSubmitting"
      >
        {{ isSubmitting ? '送出中...' : '確認送出' }}
      </button>
    </form>

    <!-- 成功訊息 -->
    <transition name="fade">
      <div v-if="showSuccess" class="success-message">
        ✓ 報名成功！感謝您的參與。
      </div>
    </transition>
  </section>
</template>

<style scoped>
/* 樣式同上 CSS 參考 */

/* 成功訊息 */
.success-message {
  position: fixed;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  background: rgba(76, 175, 80, 0.95);
  color: #FFFFFF;
  padding: 20px 40px;
  border-radius: 8px;
  font-size: 18px;
  font-weight: 500;
  z-index: 100;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
}

/* 過渡效果 */
.fade-enter-active, .fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from, .fade-leave-to {
  opacity: 0;
}
</style>
```

---

## 📋 檢查清單

- [ ] 所有輸入框使用白底黑字
- [ ] 圓角統一為 8px
- [ ] Radio button 自定義樣式正確
- [ ] 必填欄位標記 (*)
- [ ] Label 與 input 正確關聯
- [ ] Focus 狀態樣式清晰
- [ ] Placeholder 顏色為 #999999
- [ ] 送出按鈕透明背景 + 白邊框
- [ ] Hover 效果流暢
- [ ] 表單驗證功能完整
- [ ] 響應式在 Mobile 正確顯示
- [ ] 成功/錯誤訊息顯示正確

---

**版本:** v1.0
**更新日期:** 2025-10-30
**對應規格:** [layout.md](./layout.md) Section 5
