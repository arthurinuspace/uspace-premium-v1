# 轉換後素材說明

此資料夾包含從原始 PNG 檔案轉換後的優化版本。

---

## 📁 資料夾結構

```
converted_assets/
├── svg/          # SVG 格式圖標（11 個檔案）
├── webp/         # WebP 格式圖片（5 個檔案）
└── README.md     # 本檔案
```

---

## 🎨 SVG 圖標（svg/）

### 已轉換的圖標

| 原始檔案 | 轉換檔案 | 轉換方式 | 說明 |
|---------|---------|---------|------|
| `Invitation.png` | `Invitation.svg` | 輪廓追蹤 | 邀請函圖標 |
| `Date.png` | `Date.svg` | 輪廓追蹤 | 日期圖標 |
| `Location.png` | `Location.svg` | 輪廓追蹤 | 地點圖標 |
| `RSVP.png` | `RSVP.svg` | 輪廓追蹤 | RSVP 圖標 |
| `二.png` | `二.svg` | PNG 嵌入 | 中文數字圖標 |
| `BU_UDRIVE.png` | `BU_UDRIVE.svg` | PNG 嵌入 | UDRIVE Logo |
| `BU_USPACE.png` | `BU_USPACE.svg` | PNG 嵌入 | USPACE Logo |
| `BU_UGO.png` | `BU_UGO.svg` | 輪廓追蹤 | UGO Logo |
| `BU_UCARE.png` | `BU_UCARE.svg` | 輪廓追蹤 | UCARE Logo |
| `BU_UCHARGING.png` | `BU_UCHARGING.svg` | 輪廓追蹤 | UCHARGING Logo |
| `BU_UWASH.png` | `BU_UWASH.svg` | 輪廓追蹤 | UWASH Logo |

### 使用方式

```html
<!-- 直接使用 SVG -->
<img src="converted_assets/svg/Date.svg" alt="日期" width="24" height="24">

<!-- 使用 CSS 控制顏色（僅適用輪廓追蹤版本） -->
<svg width="24" height="24">
  <use href="converted_assets/svg/Date.svg#icon"></use>
</svg>
```

### ⚠️ 注意事項

- **輪廓追蹤版本**：適合簡單圖標，可用 CSS 控制顏色
- **PNG 嵌入版本**：適合複雜圖標（如漸層），但無法改變顏色
- **建議**：複雜的 Logo（如 UDRIVE、USPACE）建議由設計師提供原始 SVG 向量檔

---

## 🖼️ WebP 圖片（webp/）

### 已轉換的圖片

| 原始檔案 | 轉換檔案 | 原始大小 | 壓縮後 | 壓縮率 |
|---------|---------|----------|--------|--------|
| `BG.png` | `BG.webp` | 339.53 KB | 84.54 KB | **75.1%** |
| `Premium_Keyvisual.png` | `Premium_Keyvisual.webp` | 3496.90 KB | 71.86 KB | **97.9%** |
| `USPACE LOGO.png` | `USPACE_LOGO.webp` | 13.34 KB | 7.80 KB | **41.5%** |
| `Premium Badge.png` | `Premium_Badge.webp` | 97.35 KB | 9.33 KB | **90.4%** |
| `Allen_Signature.png` | `Allen_Signature.webp` | 12.98 KB | 8.38 KB | **35.4%** |

**總節省空間**：3.77 MB → 181.91 KB（節省約 **3.60 MB**）

### 使用方式

#### 方法 1：直接使用 WebP（現代瀏覽器）

```html
<img src="converted_assets/webp/BG.webp" alt="背景">
```

#### 方法 2：使用 `<picture>` 提供後備方案

```html
<picture>
  <source srcset="converted_assets/webp/BG.webp" type="image/webp">
  <img src="Website_Assets/BG.png" alt="背景">
</picture>
```

#### 方法 3：CSS 背景圖

```css
.background {
  background-image: url('converted_assets/webp/BG.webp');
  background-size: cover;
}

/* 後備方案 */
@supports not (background-image: url('test.webp')) {
  .background {
    background-image: url('Website_Assets/BG.png');
  }
}
```

### 瀏覽器支援

WebP 格式支援情況：
- ✅ Chrome 23+
- ✅ Firefox 65+
- ✅ Edge 18+
- ✅ Safari 14+ (macOS Big Sur)
- ✅ Opera 12.1+

---

## 🚀 整合建議

### 1. 替換原始素材

在 HTML 中將原始 PNG 替換為優化版本：

```html
<!-- 原始 -->
<img src="Website_Assets/Date.png" alt="日期">

<!-- 優化後 -->
<img src="converted_assets/svg/Date.svg" alt="日期" width="24" height="24">
```

### 2. 響應式圖片

為不同解析度提供最佳版本：

```html
<picture>
  <!-- 桌面版：使用 WebP -->
  <source
    media="(min-width: 1024px)"
    srcset="converted_assets/webp/Premium_Keyvisual.webp"
    type="image/webp"
  >

  <!-- 平板版：使用壓縮 PNG -->
  <source
    media="(min-width: 640px)"
    srcset="Website_Assets/Premium_Keyvisual.png"
  >

  <!-- 手機版：使用縮小版 WebP -->
  <img
    src="converted_assets/webp/Premium_Keyvisual.webp"
    alt="USPACE Premium"
  >
</picture>
```

### 3. CSS 變數整合

在 CSS 中定義路徑：

```css
:root {
  --asset-path-svg: 'converted_assets/svg/';
  --asset-path-webp: 'converted_assets/webp/';
}

.icon-date {
  background-image: url('converted_assets/svg/Date.svg');
  width: 24px;
  height: 24px;
}
```

---

## 🛠️ 重新轉換

如果需要調整轉換設定或新增檔案，可執行：

```bash
# 啟動虛擬環境
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# 執行轉換腳本
python convert_assets.py

# 退出虛擬環境
deactivate
```

### 自訂轉換設定

編輯 `convert_assets.py` 中的參數：

```python
# WebP 品質（0-100）
quality = 85  # 數字越大品質越好，檔案越大

# SVG 簡化程度
epsilon = 0.01  # 數字越小細節越多，檔案越大
```

---

## ⚠️ 已知限制

### SVG 轉換限制

1. **漸層效果**：部分圖標包含漸層，輪廓追蹤法會遺失細節
   - 解決方案：使用 PNG 嵌入法，或由設計師提供原始 SVG

2. **複雜圖形**：Logo 等複雜圖形可能失真
   - 解決方案：建議使用原始 WebP 版本，或請設計師提供 SVG

3. **色彩控制**：PNG 嵌入版本無法用 CSS 改變顏色
   - 解決方案：請設計師提供單色 SVG 版本

### WebP 限制

1. **舊版瀏覽器**：不支援 IE 11 及更早版本
   - 解決方案：使用 `<picture>` 標籤提供 PNG 後備

2. **透明度**：部分工具可能不支援 WebP 的透明度
   - 解決方案：已在轉換時保留透明度，如有問題請使用原始 PNG

---

## 📊 效能提升

使用優化後的素材可獲得以下效能提升：

- **載入速度**：減少約 95% 的圖片大小
- **頻寬節省**：每次訪問節省約 3.6 MB 流量
- **SEO 優化**：更快的載入速度有助於搜尋引擎排名
- **使用者體驗**：更流暢的瀏覽體驗

---

## 🔗 相關文件

- [../specs/assets.md](../specs/assets.md) - 完整素材使用規範
- [../specs/README.md](../specs/README.md) - Design Token 概覽
- [convert_assets.py](../convert_assets.py) - 轉換腳本原始碼

---

**轉換日期**：2025-10-29
**Python 環境**：Python 3.13 + venv
**使用套件**：Pillow 12.0.0, OpenCV 4.12.0, svgwrite 1.4.3
