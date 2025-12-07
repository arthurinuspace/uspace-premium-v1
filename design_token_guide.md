### 🚀 核心要求：停止使用 Illustrator/Photoshop，轉用 UI 設計工具

這是最根本的要求。Illustrator (AI) 或 Photoshop (PS) 是為平面印刷或影像處理而生的，不是為 UI 介面設計。

**我需要的工具：** **Figma** (首選), Sketch, 或 Adobe XD。

**為什麼？**
* **可檢視性 (Inspectable):** 我可以直接點擊任何元素，查到它的 CSS 屬性（大小、顏色、字型、間距）。
* **可導出性 (Exportable):** 我可以一鍵導出我需要的任何圖標 (SVG) 或圖片。
* **協同合作 (Collaborative):** 我們可以在上面直接溝通、標注。
* **樣式定義 (Styles):** 這是 Design Token 的基礎。設計師可以在工具中定義「顏色樣式」和「文字樣式」，我才能將其轉換為 Token。

---

### 📋 我需要的完整 Design Token 清單

當設計師使用上述工具時，我會要求他們在檔案中建立一個專門的 **"Style Guide" (樣式指南) 或 "Design System"** 頁面，裡面必須系統性地定義以下所有元素。

這就是我用來建立 `tokens.json` 或 `_variables.scss` 的來源。

#### 1. 🎨 色彩 (Colors)
我不要「一個紅色」，我要知道這個紅色的「用途」。

* **品牌色 (Brand Colors):**
    * `Primary` (主色): 網站的主題色。
    * `Secondary` (輔色): 用於次要按鈕、點綴。
* **中性色 (Neutral Colors):** 這是最重要的！
    * 一個完整的灰階 (Grayscale)，例如從 `gray-100` (最亮) 到 `gray-900` (最暗)。
    * 用途：`Text Color` (主要內文), `Sub-text Color` (次要文字), `Border Color` (邊框), `Background Color` (背景), `Disabled Color` (禁用狀態)。
* **語意色 (Semantic Colors):**
    * `Success` (成功，如：綠色)
    * `Warning` (警告，如：橘色)
    * `Error` (錯誤，如：紅色)
    * `Info` (資訊，如：藍色)
* **不透明度 (Opacity):**
    * 例如，用於遮罩 (Modal) 背景的黑色 `rgba(0, 0, 0, 0.4)`。

#### 2. 🖋️ 字型 (Typography)
我需要一個完整的「字型排版系統」，而不只是「16px」。

* **字型家族 (Font Family):**
    * `Primary Font`: (例如：`'Inter'`, `sans-serif`)
    * `Monospace Font`: (用於顯示程式碼)
* **字重 (Font Weights):**
    * `Regular` (400), `Medium` (500), `Bold` (700) 等，需要明確定義。
* **字型尺度 (Font Scale):** 這是關鍵！
    * 一個定義好的尺度，例如：
        * `h1`: 36px, Bold
        * `h2`: 30px, Bold
        * `h3`: 24px, Medium
        * `body-large`: 18px, Regular
        * `body-base`: 16px, Regular
        * `caption`: 14px, Regular
* **行高 (Line Heights):**
    * 對應上述每個字型尺度的行高（例如 `1.5` 或 `24px`）。
* **字距 (Letter Spacing):**
    * 如果特定標題有調整字距，需要標明。

#### 3. 📏 間距與佈局 (Spacing & Layout)
這是保持頁面呼吸感的關鍵。

* **間距尺度 (Spacing Scale):**
    * 一個基於 4px 或 8px 的倍數系統。
    * 例如：`space-1: 4px`, `space-2: 8px`, `space-3: 12px`, `space-4: 16px`...
    * 所有元件的 `padding` 和 `margin` 都應使用這個尺度。
* **網格系統 (Grid System):**
    * `Breakpoints` (斷點): 標明 RWD 的斷點（例如 `sm: 640px`, `md: 768px`, `lg: 1024px`）。
    * `Columns` (欄數): 每個斷點的欄數（例如：12 欄）。
    * `Gutter` (間距): 欄位之間的距離。
* **最大寬度 (Max Width):**
    * 內容區域的最大寬度（例如 `1280px`）。

#### 4. 🧊 樣式與效果 (Styles & Effects)
這些是元件的「皮膚」。

* **圓角 (Border Radius):**
    * `radius-sm`: (例如 4px, 用於小元件)
    * `radius-md`: (例如 8px, 用於卡片)
    * `radius-full`: (用於圓形按鈕)
* **邊框寬度 (Border Widths):**
    * `border-1`: 1px
    * `border-2`: 2px
* **陰影 (Shadows / Elevation):**
    * 我需要「一組」陰影，而不只是一個。
    * `shadow-sm`: (用於 hover 效果)
    * `shadow-md`: (用於卡片)
    * `shadow-lg`: (用於彈窗 Modal)
    * 請提供完整的 CSS `box-shadow` 數值。

#### 5. ✨ 圖標與素材 (Icons & Assets)

* **圖標 (Icons):**
    * **我需要 SVG 格式！** (不要 PNG 或 JPG)
    * 所有圖標必須放在一個可導出的集合中。
    * 命名要清晰（例如 `icon-user`, `icon-search`）。
    * 尺寸要一致（例如全部在 24x24 的框內）。
* **圖片 (Images):**
    * 提供高解析度的原始檔，並說明在網頁上的壓縮或裁切規範。

---

###  summary 總結：我理想的交付物

與其給我一個 `.png`，請給我：

1.  **一個 Figma (或 Sketch) 的檔案連結。**
2.  檔案中必須包含一個 **"Design System" 或 "Style Guide"** 的頁面。
3.  該頁面必須**視覺化**地列出上述所有的 **Colors, Typography, Spacing, Shadows**。
4.  設計師必須使用 Figma 的 **"Styles"** 功能（顏色樣式、文字樣式）來定義這些 Token。
5.  所有圖標 (Icons) 必須是 **SVG**，並整理成一個集合 (collection)。
