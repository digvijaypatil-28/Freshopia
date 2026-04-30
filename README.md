# 🌿 Freshopia — Premium Indian Grocery Quick-Commerce

Freshopia is a state-of-the-art, full-stack Quick-Commerce platform designed for the modern Indian consumer. Combining a high-performance **FastAPI** backend with a visually stunning **React** frontend, Freshopia delivers a premium shopping experience featuring bento-style layouts, glassmorphic UI elements, and seamless checkout flows.

---

## ✨ Key Features

### 🛍️ Smart Shopping Experience
- **Bento-Grid Catalog**: A clean, modern product display optimized for visual discovery.
- **Dynamic Cart Drawer**: Real-time billing calculation with automatic free delivery thresholds.
- **AI-Powered Upselling**: Smart suggestions based on your cart contents (e.g., suggesting Rice when you buy Masalas).
- **Freshness Badges**: Real-time farm-to-table metadata for organic produce.

### 🔐 Secure Authentication & Orders
- **Full Auth Flow**: Secure Login and Registration system with session persistence.
- **Premium Checkout**: A glassmorphic checkout experience with multiple payment options (UPI, Card, COD).
- **Order Tracking**: Celebratory order confirmation with estimated delivery time tracking.

### 🎨 Visual Excellence
- **Fresh Aesthetics**: A curated palette of "Fresh Mint" and "Warm Saffron" for a premium organic feel.
- **Smooth Animations**: Powered by Framer Motion for micro-interactions and layout transitions.
- **Fully Responsive**: Optimized for high-end mobile and desktop experiences.

---

## 🛠️ Technical Stack

### **Frontend**
- **Framework**: React 19 + TypeScript
- **Styling**: Tailwind CSS 4 (Vanilla CSS philosophy)
- **Animations**: Framer Motion
- **Icons**: Lucide React
- **State Management**: React Context API (Auth) + LocalStorage Persistence

### **Backend**
- **Framework**: FastAPI (Python 3.10+)
- **Validation**: Pydantic v2
- **Server**: Uvicorn
- **Authentication**: Token-based mock authentication (Base64)

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10 or higher
- Node.js 18 or higher

### 2. Backend Setup
```bash
cd backend
pip install fastapi uvicorn pydantic
python main.py
```
*The API will run at `http://localhost:8000`*

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
*The App will run at `http://localhost:5173`*

---

## 🗺️ API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/products` | Fetch product catalog with category filtering |
| `POST` | `/auth/register` | Register a new user |
| `POST` | `/auth/login` | Authenticate and receive a token |
| `POST` | `/billing` | Calculate GST, delivery, and handling fees |
| `POST` | `/upsell` | Get smart product suggestions based on cart |
| `POST` | `/orders` | Place a new order (Requires token) |
| `GET` | `/orders` | Fetch user order history (Requires token) |

---

## 🎨 Design System

- **Fresh Mint**: `#00b894` — Used for primary actions and freshness indicators.
- **Warm Saffron**: `#e67e22` — Used for highlights and traditional accents.
- **Canvas**: `#f9f9f9` — Clean, soft background for optimal readability.
- **Glass Panel**: `rgba(255, 255, 255, 0.7)` with `backdrop-blur-md`.

---

## 📂 Project Structure

```text
Freshopia/
├── backend/
│   ├── main.py        # API routes and logic
│   ├── schemas.py     # Pydantic models
│   └── data.py        # Mock database & products
└── frontend/
    ├── src/
    │   ├── components/ # Modular UI & Cart components
    │   ├── context/    # Auth & State management
    │   ├── types/      # TypeScript definitions
    │   └── App.tsx     # Main application core
    └── tailwind.config.js
```

---


