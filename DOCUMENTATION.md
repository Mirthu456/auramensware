# AURA MENSWEAR — WordPress & WooCommerce E-Commerce Documentation

> **Theme Name**: AURA Menswear  
> **Aesthetic**: Orange, Black & White Luxury Streetwear  
> **Core Product Categories**: Polo T-Shirts, Hoodies, Round Neck T-Shirts, Drop Shoulder T-Shirts  
> **Version**: 1.0.0  
> **Author**: Antigravity DeepMind Engineering  

---

## 1. Overview & Architectural Design

**AURA MENSWEAR** is a modern, high-converting men's fashion e-commerce platform built to provide an ultra-clean, dynamic shopping experience. The design system leverages high-contrast **Electric Orange (`#FF5B00`)**, **Obsidian Deep Black (`#0B0C10`)**, and **Crisp White (`#FFFFFF`)**, paired with modern sans-serif typography (*Plus Jakarta Sans* and *Syne*).

### Deliverable Structure
```
mens-fashion-ecommerce/
├── index.html                   # Complete Standalone Interactive E-Commerce Application Shell
├── css/
│   └── style.css                # Master CSS Design System (Variables, Glassmorphism, Responsive Grid)
├── js/
│   ├── products.js              # Product Catalog Data Layer, Attributes, Sizes, Colors, Coupons
│   └── app.js                   # SPA Engine, Cart, Swatches, Filters, Checkout & Order Generator
├── assets/
│   └── images/                  # High-Resolution Fashion Photography & Category Banners
│       ├── hero-banner.jpg
│       ├── cat-polo.jpg
│       ├── cat-hoodie.jpg
│       ├── cat-roundneck.jpg
│       ├── cat-dropshoulder.jpg
│       └── prod-polo-zip.jpg
├── wordpress-theme/
│   └── aura-menswear/           # Ready-to-Install WordPress Theme Directory
│       ├── style.css            # WordPress Theme Header & WooCommerce Styles
│       ├── functions.php        # Theme Support, Custom Image Sizes & Script Enqueuing
│       ├── header.php           # Dynamic Header with Cart Counter
│       ├── footer.php           # Dynamic Footer with Sizing Matrix Modal
│       ├── index.php            # Main Fallback Template
│       ├── woocommerce.php      # Dedicated WooCommerce Integration Wrapper
│       └── assets/
│           ├── css/style.css
│           └── js/
│               ├── products.js
│               └── app.js
└── DOCUMENTATION.md             # This Comprehensive Setup & Architecture Guide
```

---

## 2. WordPress & WooCommerce Setup Guide

### Step 1: Installing the Theme
1. Navigate to your WordPress root directory: `/wp-content/themes/`.
2. Copy the `aura-menswear/` folder directly into `/wp-content/themes/` (or zip the folder and upload via **WordPress Admin → Appearance → Themes → Add New → Upload Theme**).
3. Activate the **AURA Menswear** theme in your WordPress dashboard.

### Step 2: Recommended & Required Plugins
To achieve full WooCommerce variable product functionality with color swatches, fast checkout, and filters, install the following plugins from the WordPress repository:

1. **WooCommerce** *(Required)*: Core e-commerce engine for products, cart, tax, and orders.
2. **Variation Swatches for WooCommerce** *(Recommended)*: Enables visual color circles and size pills instead of default dropdowns.
3. **WooCommerce Stripe Payment Gateway** *(Recommended)*: Seamless credit card, Apple Pay, and Google Pay support.
4. **WPC Fly Cart for WooCommerce** *(Recommended)*: Slide-out dynamic cart drawer with free shipping progress bar.
5. **Advanced AJAX Product Filters for WooCommerce**: Instant sidebar filtering by price slider, size, and category without page reloads.
6. **WP Mail SMTP**: Guaranteed delivery of order confirmation receipts and tracking emails.

---

## 3. Product Catalog & Taxonomy Configuration

The store is pre-architected around 4 core menswear categories:

| Category | Typical Fabric & Weight | Key Attributes / Variations |
| :--- | :--- | :--- |
| **Polo T-Shirts** | 230–240 GSM Combed Pique / Modal | Sizes: S, M, L, XL, XXL <br> Colors: Jet Black, Blaze Orange, Pure White, Slate |
| **Hoodies** | 480 GSM French Terry Fleece | Sizes: S, M, L, XL, XXL <br> Colors: Blaze Orange, Jet Black, Bone White |
| **Round Neck T-Shirts** | 240 GSM 100% Supima Cotton | Sizes: S, M, L, XL, XXL <br> Colors: Jet Black, Pure White, Blaze Orange, Olive |
| **Drop Shoulder T-Shirts** | 260 GSM Japanese Compact Cotton | Sizes: S, M, L, XL, XXL <br> Colors: Blaze Orange, Jet Black, Crisp White |

### Creating Variable Products in WooCommerce:
1. Go to **Products → Attributes** and create two global attributes:
   - **Size**: `S`, `M`, `L`, `XL`, `XXL`
   - **Color**: `Jet Black (#111111)`, `Blaze Orange (#FF5B00)`, `Pure White (#FFFFFF)`, `Olive (#3B443B)`
2. Under **Products → Add New**, select **Variable Product** in Product Data.
3. In the **Attributes** tab, check *"Used for variations"* for both Size and Color.
4. In the **Variations** tab, click **"Generate Variations"** to create all permutations, then set standard prices and promotional sale prices.

---

## 4. E-Commerce Shopping Flow & Custom Features

1. **Category Navigation & Mega Menu**:
   - Quick filtering by specific categories (*Polo, Hoodies, Round Neck, Drop Shoulder*).
2. **Interactive Size Guide Matrix**:
   - Built-in modal with real-time toggle between **Inches** and **Centimeters**, including chest, length, shoulder, and sleeve measurements.
3. **Real-Time Slide-in Cart Drawer**:
   - Instant slide-out bag with dynamic free shipping progress bar calculated against the `$100.00` threshold.
4. **Coupon Discount Engine**:
   - Built-in promotional coupon codes:
     - `AURA20`: 20% off total cart.
     - `FIRST10`: 10% welcome discount.
     - `FREESHIP`: Unlocks free express delivery.
     - `DROP30`: 30% VIP discount on orders over $100.
5. **Streamlined 60-Second Checkout**:
   - Contact details, delivery address, shipping speed selector (*Standard, Express Air Priority*), and credit card form with live security badges.
6. **Order Confirmation / Thank You Receipt**:
   - Unique Order ID generator (`#AUR-XXXXXX`), estimated delivery date, itemized tax breakdown, and 1-click printable receipt.

---

## 5. Color Palette & Typography Tokens

```css
:root {
  /* Brand Accent Colors */
  --color-primary: #FF5B00;          /* Electric Blaze Orange */
  --color-primary-hover: #FF751A;
  --color-primary-glow: rgba(255, 91, 0, 0.35);

  /* Obsidian Dark Tones */
  --color-dark: #0B0C10;             /* Deep Obsidian Black */
  --color-dark-surface: #13151D;
  --color-dark-card: #1A1D27;

  /* Clean Whites & Neutrals */
  --color-light: #FFFFFF;            /* Pure Crisp White */
  --color-light-subtle: #F6F8FA;

  /* Typography */
  --font-primary: 'Plus Jakarta Sans', sans-serif;
  --font-display: 'Syne', sans-serif;
}
```

---

## 6. How to Run Locally

You can preview the interactive store immediately:
1. Open `index.html` in any modern web browser, or launch a local web server:
   ```bash
   # Using Python
   python -m http.server 8080
   # Or using Node
   npx serve .
   ```
2. Navigate to `http://localhost:8080` to experience the complete Men's Fashion store, filters, quick view, variation selectors, cart, and checkout flow.
