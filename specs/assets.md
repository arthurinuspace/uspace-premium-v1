# 圖標與素材 (Icons & Assets)

## 🎨 素材管理原則

USPACE Premium 的圖標與素材需遵循**統一尺寸**、**清晰命名**、**格式標準化**原則，確保在各種解析度與設備上都能完美呈現。

---

## 📁 素材資料夾結構

```
Website_Assets/
├── BG.png                      # 背景星空圖
├── Premium_Keyvisual.png       # 主視覺光暈圖
├── USPACE LOGO.png             # 主 Logo (原始，含空格)
├── USPACE_LOGO.png             # 主 Logo (無空格版本) ✓ 建議使用
├── Premium  Badge.png          # Premium 徽章 (原始，含雙空格)
├── Premium_Badge.png           # Premium 徽章 (無空格版本) ✓ 建議使用
├── Allen_Signature.png         # CEO 簽名
├── Invitation.png              # 邀請函圖標
├── Date.png                    # 日期圖標
├── Location.png                # 地點圖標
├── RSVP.png                    # RSVP 圖標
├── 二.png                      # 中文數字圖標
├── BU_UDRIVE.png               # 事業單位：UDRIVE
├── BU_USPACE.png               # 事業單位：USPACE
├── BU_UGO.png                  # 事業單位：UGO
├── BU_UCARE.png                # 事業單位：UCARE
├── BU_UCHARGING.png            # 事業單位：UCHARGING
└── BU_UWASH.png                # 事業單位：UWASH
```

---

## 🖼️ 主要素材清單

### 1. 背景素材

#### BG.png - 星空背景
- **檔案**：`Website_Assets/BG.png`
- **尺寸**：348160 bytes (~340KB)
- **用途**：全頁面背景星空圖
- **實作建議**：
  ```css
  .background-layer {
    background-image: url('../Website_Assets/BG.png');
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    opacity: 0.4;              /* 40% 不透明度 */
    filter: blur(1px);         /* 輕微模糊 */
  }
  ```
- **優化建議**：
  - 壓縮為 WebP 格式減少檔案大小
  - 提供多種解析度版本（1x, 2x, 3x）
  - 使用 `loading="lazy"` 延遲載入

---

### 2. 主視覺素材

#### Premium_Keyvisual.png - 光暈主視覺
- **檔案**：`Website_Assets/Premium_Keyvisual.png`
- **尺寸**：3580824 bytes (~3.4MB)
- **用途**：頁面頂部中央發光圓形效果
- **建議尺寸**：
  - 桌面版：600×600px
  - 平板版：480×480px
  - 手機版：320×320px
- **實作建議**：
  ```html
  <div class="hero-section">
    <img
      src="../Website_Assets/Premium_Keyvisual.png"
      alt="USPACE Premium"
      class="keyvisual"
      loading="eager"
    >
  </div>
  ```
  ```css
  .keyvisual {
    width: 600px;
    height: auto;
    filter: blur(2px);  /* 柔化邊緣 */
    animation: pulse-glow 4s ease-in-out infinite;
  }
  ```
- **優化建議**：
  - 轉換為 WebP 格式
  - 使用 `<picture>` 標籤提供響應式圖片
  - 添加 CSS 漸層加強效果

---

### 3. Logo 系統

#### USPACE LOGO.png - 主 Logo
- **檔案**：`Website_Assets/USPACE LOGO.png` (原始) / `Website_Assets/USPACE_LOGO.png` (建議使用)
- **尺寸**：13659 bytes (~13KB)
- **用途**：網站主標識
- **建議尺寸**：
  - 桌面版：240px 寬
  - 平板版：200px 寬
  - 手機版：160px 寬
- **實作建議**：
  ```html
  <img
    src="../Website_Assets/USPACE_LOGO.png"
    alt="USPACE"
    class="logo-main"
    width="240"
    height="auto"
  >
  ```
  ```css
  .logo-main {
    filter: drop-shadow(0 0 20px rgba(255, 255, 255, 0.6));
  }
  ```
- **⚠️ 建議改進**：
  - **轉換為 SVG 格式**，確保在所有解析度下清晰
  - 提供白色與彩色兩種版本
  - 添加 Favicon 版本（32×32, 16×16）

#### Premium Badge.png - Premium 徽章
- **檔案**：`Website_Assets/Premium  Badge.png` (原始，含雙空格) / `Website_Assets/Premium_Badge.png` (建議使用)
- **尺寸**：99684 bytes (~97KB)
- **用途**：Premium 標識、裝飾元素
- **建議尺寸**：100px (Desktop) / 80px (Tablet) / 60px (Mobile)
- **實作建議**：
  ```html
  <img
    src="../Website_Assets/Premium_Badge.png"
    alt="Premium"
    class="badge-premium"
  >
  ```
  ```css
  .badge-premium {
    width: 100px;
    height: auto;
    filter: drop-shadow(0 0 10px rgba(255, 229, 180, 0.8));
  }
  ```

---

### 4. 圖標素材 (Icons)

所有圖標建議統一尺寸為 **6×6px**（原始尺寸的 25%）。

#### Invitation.png - 邀請函圖標
- **檔案**：`Website_Assets/Invitation.png`
- **尺寸**：18111 bytes (~18KB)
- **用途**：標題裝飾圖標
- **建議尺寸**：32×32px
- **使用場景**："邀請函 INVITATION" 標題旁

#### Date.png - 日期圖標
- **檔案**：`Website_Assets/Date.png`
- **尺寸**：6058 bytes (~6KB)
- **用途**：日期時間資訊圖標
- **建議尺寸**：**6×6px**（原始尺寸的 25%）
- **使用場景**：日期時間資訊區塊前
- **實作建議**：
  ```html
  <div class="info-item">
    <img src="../Website_Assets/Date.png" alt="日期" class="icon">
    <span>2025.12.30  13:30 - 15:30</span>
  </div>
  ```

#### Location.png - 地點圖標
- **檔案**：`Website_Assets/Location.png`
- **尺寸**：13359 bytes (~13KB)
- **用途**：地點資訊圖標
- **建議尺寸**：**6×6px**（原始尺寸的 25%）
- **使用場景**：地點資訊區塊前

#### RSVP.png - RSVP 圖標
- **檔案**：`Website_Assets/RSVP.png`
- **尺寸**：6491 bytes (~6KB)
- **用途**：RSVP 區段標題圖標
- **建議尺寸**：**6×6px**（原始尺寸的 25%）
- **使用場景**：RSVP 表單標題

#### 二.png - 星期圖標
- **檔案**：`Website_Assets/二.png`
- **尺寸**：1453 bytes (~1KB)
- **用途**：日期顯示的星期圖標（替代文字「二」）
- **建議尺寸**：與日期文字等高（約 20-24px）
- **使用場景**：日期區塊「2025/12/30 二」中的「二」字

#### ⚠️ 圖標改進建議

**目前狀態**：所有圖標均為 PNG 格式
**建議改進**：
1. **轉換為 SVG 格式**：
   - 優點：無損縮放、檔案更小、可用 CSS 控制顏色
   - 工具：使用 Adobe Illustrator 或線上工具（如 vectorizer.io）
2. **建立 Icon Font**：
   - 將所有圖標整合為 Icon Font（如使用 IcoMoon）
   - 方便統一管理與樣式控制
3. **統一命名規範**：
   - `icon-invitation.svg`
   - `icon-date.svg`
   - `icon-location.svg`
   - `icon-rsvp.svg`

---

### 5. 事業單位 Logo

六大事業單位 Logo，用於頁尾展示。

| Logo | 檔案 | 尺寸 | 建議寬度 |
|------|------|------|----------|
| **UCARE** | `BU_UCARE.png` | 8658 bytes | 80px |
| **UDRIVE** | `BU_UDRIVE.png` | 3459 bytes | 80px |
| **USPACE** | `BU_USPACE.png` | 4498 bytes | 80px |
| **UGO** | `BU_UGO.png` | 3816 bytes | 80px |
| **UCHARGING** | `BU_UCHARGING.png` | 8634 bytes | 80px |
| **UWASH** | `BU_UWASH.png` | 6584 bytes | 80px |

#### 實作建議
```html
<div class="brand-logos">
  <img src="../Website_Assets/BU_UCARE.png" alt="UCARE" class="brand-logo">
  <img src="../Website_Assets/BU_UDRIVE.png" alt="UDRIVE" class="brand-logo">
  <img src="../Website_Assets/BU_USPACE.png" alt="USPACE" class="brand-logo">
  <img src="../Website_Assets/BU_UGO.png" alt="UGO" class="brand-logo">
  <img src="../Website_Assets/BU_UCHARGING.png" alt="UCHARGING" class="brand-logo">
  <img src="../Website_Assets/BU_UWASH.png" alt="UWASH" class="brand-logo">
</div>
```

```css
.brand-logos {
  display: flex;
  justify-content: center;
  gap: var(--space-6);        /* 24px 間距 */
  flex-wrap: wrap;            /* 響應式換行 */
  padding: var(--space-8) 0;
}

.brand-logo {
  width: 80px;
  height: auto;
  filter: grayscale(0);
  opacity: 0.8;
  transition: opacity var(--duration-normal) ease;
}

.brand-logo:hover {
  opacity: 1;
  filter: drop-shadow(0 0 8px rgba(255, 255, 255, 0.4));
}
```

#### ⚠️ 建議改進
- **轉換為 SVG**：確保高解析度螢幕清晰
- **統一尺寸**：所有 Logo 統一為 80×80px 或 100×100px 的框架內
- **提供 2x/3x 版本**：若維持 PNG 格式，需提供 Retina 版本

---

### 6. 簽名素材

#### Allen_Signature.png - CEO 簽名
- **檔案**：`Website_Assets/Allen_Signature.png`
- **尺寸**：13295 bytes (~13KB)
- **用途**：CEO 簽名區
- **建議尺寸**：150px (Desktop) / 120px (Tablet) / 100px (Mobile)
- **實作建議**：
  ```html
  <div class="signature-section">
    <img
      src="../Website_Assets/Allen_Signature.png"
      alt="Allen 簽名"
      class="signature"
    >
    <p class="signature-name">USPACE CEO 創辦人暨執行長</p>
    <p class="signature-title">宋捷仁 敬邀</p>
  </div>
  ```
  ```css
  .signature {
    width: 120px;
    height: auto;
    filter: invert(0) brightness(1.2);  /* 調整亮度 */
  }
  ```

---

## 📐 圖片使用規範

### 尺寸建議

| 素材類型 | 桌面版 | 平板版 | 手機版 |
|---------|--------|--------|--------|
| 主視覺 (Keyvisual) | 600×600px | 480×480px | 320×320px |
| 主 Logo | 240px 寬 | 200px 寬 | 160px 寬 |
| Premium Badge | 100px | 80px | 60px |
| 圖標 (Icons) | 32×32px | 24×24px | 24×24px |
| 事業單位 Logo | 80px 寬 | 60px 寬 | 50px 寬 |
| CEO 簽名 | 150px 寬 | 120px 寬 | 100px 寬 |

### 格式建議

| 素材類型 | 現狀 | 建議格式 | 優點 |
|---------|------|---------|------|
| 背景圖 | PNG (3.4MB) | **WebP** | 檔案大小減少 70-80% |
| Logo | PNG | **SVG** | 無損縮放、檔案更小 |
| 圖標 | PNG | **SVG** | 可用 CSS 控制顏色 |
| 事業單位 Logo | PNG | **SVG** | 高解析度清晰 |
| 簽名 | PNG | **SVG 或 WebP** | 清晰度更好 |

### 響應式圖片

使用 `<picture>` 標籤提供多種解析度版本：

```html
<picture>
  <source
    media="(min-width: 1024px)"
    srcset="../Website_Assets/Premium_Keyvisual-large.webp"
  >
  <source
    media="(min-width: 640px)"
    srcset="../Website_Assets/Premium_Keyvisual-medium.webp"
  >
  <img
    src="../Website_Assets/Premium_Keyvisual-small.webp"
    alt="USPACE Premium"
    loading="eager"
  >
</picture>
```

### 效能優化

```html
<!-- 關鍵圖片（立即載入） -->
<img src="..." alt="..." loading="eager">

<!-- 非關鍵圖片（延遲載入） -->
<img src="..." alt="..." loading="lazy">

<!-- 使用 srcset 提供高解析度版本 -->
<img
  src="USPACE-LOGO.png"
  srcset="USPACE-LOGO@2x.png 2x, USPACE-LOGO@3x.png 3x"
  alt="USPACE"
>
```

---

## 🎯 素材使用情境對照

### 頁面區段對應素材表

| 頁面區段 | 使用素材 | 數量 | 說明 |
|---------|---------|------|------|
| **背景層** | `BG.png` | 1 | 全頁背景 |
| **主視覺區** | `Premium_Keyvisual.png` | 1 | 光暈效果 |
| **Header** | `USPACE_LOGO.png`, `Premium_Badge.png` | 2 | Logo 與徽章 |
| **標題區** | `Invitation.png` | 1 | 標題裝飾圖標 |
| **日期時間區** | `Date.png` | 1 | 日期圖標 |
| **地點區** | `Location.png` | 1 | 地點圖標 |
| **簽名區** | `Allen_Signature.png` | 1 | CEO 簽名 |
| **RSVP 區** | `RSVP.png` | 1 | 表單標題圖標 |
| **Footer** | 6 個 `BU_*.png` | 6 | 事業單位 Logo |

**總計素材數量**：16 個檔案

---

## 🛠️ 實作建議

### CSS Sprites（可選）

若維持 PNG 格式，可將小圖標整合為 Sprite：

```css
.icon {
  background-image: url('../images/icons-sprite.png');
  background-repeat: no-repeat;
  display: inline-block;
}

.icon-date {
  background-position: 0 0;
  width: 24px;
  height: 24px;
}

.icon-location {
  background-position: -24px 0;
  width: 24px;
  height: 24px;
}
```

### 圖片預載入

關鍵素材可預載入，提升載入速度：

```html
<head>
  <link rel="preload" as="image" href="../Website_Assets/Premium_Keyvisual.png">
  <link rel="preload" as="image" href="../Website_Assets/USPACE_LOGO.png">
  <link rel="preload" as="image" href="../Website_Assets/BG.png">
</head>
```

### WebP 轉換範例

使用 `cwebp` 工具轉換：

```bash
# 轉換單一檔案
cwebp -q 80 BG.png -o BG.webp

# 批次轉換
for file in *.png; do
  cwebp -q 80 "$file" -o "${file%.png}.webp"
done
```

---

## 📋 設計師交付檢查清單

### ✅ 必備項目

- [ ] 所有圖標轉換為 **SVG 格式**
- [ ] 提供 Logo 的 **SVG 向量檔**
- [ ] 背景圖壓縮為 **WebP 格式**
- [ ] 所有圖標統一為 **24×24px 或 32×32px**
- [ ] 提供 **2x、3x 高解析度版本**（若維持點陣圖）
- [ ] 圖片命名遵循 **kebab-case 規範**
- [ ] 提供 **Favicon** 版本（32×32, 16×16, apple-touch-icon）
- [ ] 在 Figma 中整理為 **Components 或 Assets**

### 🎨 進階優化

- [ ] 提供 **Icon Font** 版本（整合所有圖標）
- [ ] 建立 **圖標使用文件**（每個圖標的用途說明）
- [ ] 提供 **Logo 的變體版本**（白色、彩色、單色）
- [ ] 建立 **品牌指南**（Logo 使用規範、禁止事項）
- [ ] 提供 **動畫版本**（如 Lottie JSON 格式的動態圖標）

---

## ⚠️ 當前素材問題與改進建議

### 主要問題

1. **格式問題**：
   - ✗ 所有素材均為 PNG 格式
   - ✓ **建議**：Logo 與圖標轉換為 SVG
   - ✓ **建議**：背景與照片轉換為 WebP

2. **檔案大小**：
   - ✗ `BG.png` 與 `Premium_Keyvisual.png` 各 3.4MB
   - ✓ **建議**：壓縮至 500KB 以下（WebP 格式）

3. **解析度**：
   - ✗ 未提供 2x/3x 高解析度版本
   - ✓ **建議**：提供 Retina 版本，或轉為 SVG

4. **命名規範**：
   - ✗ 原始檔案有空格（`Premium  Badge.png`、`USPACE LOGO.png`）
   - ✓ **已提供**：無空格版本（`Premium_Badge.png`、`USPACE_LOGO.png`）
   - ✓ **建議使用**：無空格版本以避免路徑問題

5. **缺少素材**：
   - ✗ 缺少 Favicon
   - ✗ 缺少 Open Graph 圖片（社群分享預覽）
   - ✓ **建議**：補充上述素材

---

## 📚 相關資源

### 工具推薦

- **SVG 轉換**：[vectorizer.io](https://vectorizer.io), Adobe Illustrator
- **圖片壓縮**：[TinyPNG](https://tinypng.com), [Squoosh](https://squoosh.app)
- **WebP 轉換**：[cwebp](https://developers.google.com/speed/webp/docs/cwebp)
- **Icon Font 生成**：[IcoMoon](https://icomoon.io), [Fontello](https://fontello.com)

### 參考文件

- [MDN - Responsive Images](https://developer.mozilla.org/en-US/docs/Learn/HTML/Multimedia_and_embedding/Responsive_images)
- [Web.dev - Image Optimization](https://web.dev/fast/#optimize-your-images)
- [Google - WebP Format](https://developers.google.com/speed/webp)

---

**相關文件**：
- [README.md](./README.md) - 規範概覽
- [colors.md](./colors.md) - 圖片色彩處理
- [effects.md](./effects.md) - 圖片效果應用

**最後更新**：2025-10-29
