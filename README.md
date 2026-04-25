# 🌸 Shobhan — Upcycled Fashion Platform

> *Dusty Rose × Warm Beige | Sustainable Fashion | Made with Django*

## Features

### Customer Panel
- 🛍️ Shop upcycled products (pay with ₹ INR or Credits)
- ♻️ Sell old clothes → earn credits
- 🎨 AI Design Studio (visualize product ideas)
- 📦 Track orders
- ⭐ Review completed orders
- 🎨 Apply to become a creator/artisan

### Creator Panel
- 🎯 View assigned tasks with deadlines
- 📸 Submit completed work (upload image)
- 🛍️ Upload products for sale
- 💰 Track earnings

### Admin Panel
- 📊 Dashboard with live stats (users, orders, revenue)
- 📦 Manage all orders + update status pipeline
  - pending → confirmed → cleaning → assigned → completed
- 🧵 Quality Check — review cloth donations, approve/reject, assign credits
- 🎨 Creator Management — approve creators, view portfolios, assign tasks
- 🛍️ Product Management — add/edit/hide products

## Quick Start

```bash
cd shobhan
bash run.sh
```

Then open: **http://127.0.0.1:8000**

## Default Login Accounts

| Role     | Username  | Password |
|----------|-----------|----------|
| Admin    | admin     | admin123 |
| Customer | customer1 | pass123  |
| Creator  | creator1  | pass123  |

## Razorpay Setup

1. Get your keys from [razorpay.com](https://razorpay.com)
2. Edit `shobhan_project/settings.py`:
```python
RAZORPAY_KEY_ID = 'rzp_test_YourRealKey'
RAZORPAY_KEY_SECRET = 'YourRealSecret'
```
3. Also update the key in `templates/customer/payment.html`

## Project Structure

```
shobhan/
├── apps/
│   ├── accounts/     # Custom User model (customer/creator/admin)
│   ├── orders/       # Orders + customer dashboard
│   ├── products/     # Products + cloth donations
│   ├── creators/     # Creator profiles + tasks
│   └── credits/      # Admin panel views
├── templates/
│   ├── auth/         # Login, Register
│   ├── customer/     # Dashboard, Shop, AI Studio, etc.
│   ├── creator/      # Creator dashboard + upload
│   └── admin_panel/  # Admin dashboard + management
├── static/
│   ├── css/main.css  # Full theme (dusty rose + warm beige)
│   └── js/main.js    # Interactions + Razorpay
├── shobhan_project/  # Django settings + URLs
├── run.sh            # One-command setup & start
└── requirements.txt
```

## Tech Stack

- **Backend**: Django 4.2 (Python)
- **Database**: SQLite (zero config)
- **Frontend**: Plain HTML + CSS + Vanilla JS (no frameworks)
- **Payments**: Razorpay (just add your API keys)
- **Images**: Django's built-in file handling with Pillow

## Theme

- **Primary**: Dusty Rose `#C9737A`
- **Background**: Warm Beige `#F2EAD3` / Cream `#FBF7F0`
- **Accent**: Deep Brown `#6B4F3A`
- **Fonts**: Playfair Display + Cormorant Garamond + DM Sans
