import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { motion, AnimatePresence } from 'framer-motion';
import { Sparkles, ArrowRight, Zap, ChevronDown } from 'lucide-react';
import type { Product, CartItem, Category } from './types';
import BentoCard from './components/ui/BentoCard';
import CartDrawer from './components/Cart/CartDrawer';
import Layout from './components/ui/Layout';
import LoginModal from './components/ui/LoginModal';
import CheckoutModal from './components/ui/CheckoutModal';
import OrderSuccessModal from './components/ui/OrderSuccessModal';
import { useAuth } from './context/AuthContext';

const API_BASE = import.meta.env.VITE_API_BASE || "http://localhost:8000";

const App: React.FC = () => {
  const { login, logout, token, user } = useAuth();
  const isAuthenticated = !!token;
  const [loginOpen, setLoginOpen] = useState(false);
  const [checkoutOpen, setCheckoutOpen] = useState(false);
  const [successOpen, setSuccessOpen] = useState(false);
  const [lastOrderId, setLastOrderId] = useState<string>("");

  const handleLoginOpen = () => setLoginOpen(true);
  const handleLoginClose = () => setLoginOpen(false);

  const handleLogout = async () => {
    await logout();
  };

  const [products, setProducts] = useState<Product[]>([]);
  const [cart, setCart] = useState<(CartItem & { product: Product })[]>(() => {
    const saved = localStorage.getItem('freshopia_cart');
    return saved ? JSON.parse(saved) : [];
  });
  const [isCartOpen, setIsCartOpen] = useState(false);
  const [selectedCategory, setSelectedCategory] = useState<Category | "All">("All");

  const handleCheckoutRequest = () => {
    if (!isAuthenticated) {
      setLoginOpen(true);
      setIsCartOpen(false);
    } else {
      setCheckoutOpen(true);
      setIsCartOpen(false);
    }
  };

  const handleOrderSuccess = (orderId: string) => {
    setLastOrderId(orderId);
    setCart([]);
    setCheckoutOpen(false);
    setSuccessOpen(true);
  };


  useEffect(() => {
    localStorage.setItem('freshopia_cart', JSON.stringify(cart));
  }, [cart]);

  useEffect(() => {
    const fetchProducts = async () => {
      try {
        const url = selectedCategory === "All" 
          ? `${API_BASE}/products` 
          : `${API_BASE}/products?category=${encodeURIComponent(selectedCategory)}`;
        const res = await axios.get(url);
        setProducts(res.data);
      } catch (err) {
        console.error("Failed to fetch products", err);
      }
    };
    fetchProducts();
  }, [selectedCategory]);

  const addToCart = (product: Product) => {
    setCart(prev => {
      const existing = prev.find(item => item.product_id === product.id);
      if (existing) {
        return prev.map(item => 
          item.product_id === product.id ? { ...item, quantity: item.quantity + 1 } : item
        );
      }
      return [...prev, { product_id: product.id, quantity: 1, product }];
    });
    // Optional: Open cart drawer automatically
    // setIsCartOpen(true);
  };

  const updateQuantity = (id: string, delta: number) => {
    setCart(prev => prev.map(item => {
      if (item.product_id === id) {
        const newQty = Math.max(0, item.quantity + delta);
        return { ...item, quantity: newQty };
      }
      return item;
    }).filter(item => item.quantity > 0));
  };

  const removeFromCart = (id: string) => {
    setCart(prev => prev.filter(item => item.product_id !== id));
  };

  const cartCount = cart.reduce((acc, item) => acc + item.quantity, 0);

  return (
    <Layout 
      selectedCategory={selectedCategory} 
      onSelectCategory={setSelectedCategory}
      cartCount={cartCount}
      onOpenCart={() => setIsCartOpen(true)}
      onLoginOpen={handleLoginOpen}
      onLogout={handleLogout}
      isAuthenticated={isAuthenticated}
      user={user || undefined}
    >
      {/* Banner */}
      <section className="mb-12">
        <motion.div 
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          className="relative rounded-[3rem] bg-gradient-to-br from-slate-900 to-slate-800 p-12 overflow-hidden shadow-2xl"
        >
          <div className="relative z-10 max-w-lg">
            <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-fresh-mint/10 border border-fresh-mint/20 text-fresh-mint text-xs font-black uppercase tracking-widest mb-6">
              <Sparkles size={14} /> New Season Arrivals
            </div>
            <h2 className="text-5xl font-black text-white mb-6 leading-tight">
              Premium <span className="text-fresh-mint">Alphonso</span> Mangoes are here.
            </h2>
            <p className="text-slate-400 text-lg font-medium mb-8">
              Sourced directly from Ratnagiri farms. 100% Organic & Chemical-free.
            </p>
            <button className="bg-fresh-mint text-white px-8 py-4 rounded-[1.5rem] font-black text-lg flex items-center gap-3 hover:scale-105 transition-transform shadow-xl shadow-fresh-mint/20">
              Shop Now <ArrowRight size={20} />
            </button>
          </div>

          {/* Decorative Elements */}
          <div className="absolute top-1/2 right-12 -translate-y-1/2 w-80 h-80 bg-fresh-mint/20 rounded-full blur-[100px]" />
          <div className="absolute -bottom-10 right-0 opacity-10">
            <Zap size={300} className="text-fresh-mint" />
          </div>
        </motion.div>
      </section>

      {/* Product Section Header */}
      <div className="flex items-center justify-between mb-8">
        <div>
          <h3 className="text-3xl font-black text-slate-900">{selectedCategory === 'All' ? 'Our Catalog' : selectedCategory}</h3>
          <p className="text-slate-400 font-bold text-sm mt-1">{products.length} Items found for you</p>
        </div>
        <div className="flex items-center gap-2">
          <span className="text-xs font-bold text-slate-400 uppercase tracking-widest">Sort By:</span>
          <button className="flex items-center gap-2 text-sm font-black bg-white px-4 py-2 rounded-xl border border-slate-100">
            Popularity <ChevronDown size={14} />
          </button>
        </div>
      </div>

      {/* Grid */}
      <AnimatePresence mode="popLayout">
        <motion.div 
          layout
          className="bento-grid"
        >
          {products.map(product => (
            <BentoCard 
              key={product.id} 
              product={product} 
              onAddToCart={addToCart} 
            />
          ))}
        </motion.div>
      </AnimatePresence>

      <CartDrawer 
        isOpen={isCartOpen}
        onClose={() => setIsCartOpen(false)}
        cart={cart}
        onRemove={removeFromCart}
        onUpdateQuantity={updateQuantity}
        onCheckout={handleCheckoutRequest}
      />

      <LoginModal 
        isOpen={loginOpen} 
        onClose={handleLoginClose} 
      />

      <CheckoutModal 
        isOpen={checkoutOpen}
        onClose={() => setCheckoutOpen(false)}
        cart={cart}
        onSuccess={handleOrderSuccess}
      />

      <OrderSuccessModal 
        isOpen={successOpen}
        onClose={() => setSuccessOpen(false)}
        orderId={lastOrderId}
      />
    </Layout>
  );
};

export default App;
