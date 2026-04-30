from schemas import Product, Category

MOCK_PRODUCTS = [
    Product(
        id="fv-1",
        name="Alphonso Mangoes",
        category=Category.FRUITS_VEGGIES,
        price=499.0,
        unit="1 Dozen",
        image="https://images.unsplash.com/photo-1553279768-865429fa0078?auto=format&fit=crop&q=80&w=400",
        freshness_metadata="Sourced 4 hours ago",
        description="King of Mangoes, direct from Ratnagiri farms."
    ),
    Product(
        id="fv-2",
        name="Fresh Palak (Spinach)",
        category=Category.FRUITS_VEGGIES,
        price=30.0,
        unit="250g",
        image="https://images.unsplash.com/photo-1576045057995-568f588f82fb?auto=format&fit=crop&q=80&w=400",
        freshness_metadata="Farm-to-Table",
        description="Organically grown, pesticide-free spinach."
    ),
    Product(
        id="dr-1",
        name="Amul Gold Milk",
        category=Category.DRINKS_COLD_BREW,
        price=33.0,
        unit="500ml",
        image="https://images.unsplash.com/photo-1550583724-1255818c053b?auto=format&fit=crop&q=80&w=400",
        description="Pasteurized full cream milk."
    ),
    Product(
        id="dr-2",
        name="Cold Brew Coffee",
        category=Category.DRINKS_COLD_BREW,
        price=180.0,
        unit="200ml",
        image="https://images.unsplash.com/photo-1517701604599-bb29b565090c?auto=format&fit=crop&q=80&w=400",
        description="18-hour slow steeped Arabica coffee."
    ),
    Product(
        id="fn-1",
        name="California Almonds",
        category=Category.FRUITS_NUTS,
        price=250.0,
        unit="200g",
        image="https://images.unsplash.com/photo-1508061253366-f7da158b6d96?auto=format&fit=crop&q=80&w=400",
        description="Premium quality, crunchy and nutritious."
    ),
    Product(
        id="sm-1",
        name="Everest Garam Masala",
        category=Category.SPICES_MASALAS,
        price=65.0,
        unit="100g",
        image="https://images.unsplash.com/photo-1596040033229-a9821ebd058d?auto=format&fit=crop&q=80&w=400",
        description="Perfect blend of spices for Indian curries."
    ),
    Product(
        id="rc-1",
        name="Maggi 2-Minute Noodles",
        category=Category.REGIONAL_CLASSICS,
        price=14.0,
        unit="70g",
        image="https://images.unsplash.com/photo-1612929633738-8fe44f7ec841?auto=format&fit=crop&q=80&w=400",
        description="The classic Indian comfort food."
    ),
    Product(
        id="pe-1",
        name="Sandalwood Agarbatti",
        category=Category.POOJA_ESSENTIALS,
        price=45.0,
        unit="Pack of 20",
        image="https://images.unsplash.com/photo-1602161100741-f67f651268b8?auto=format&fit=crop&q=80&w=400",
        description="Traditional incense sticks for daily prayers."
    ),
    # Upsell items
    Product(
        id="sm-2",
        name="Daawat Basmati Rice",
        category=Category.REGIONAL_CLASSICS,
        price=120.0,
        unit="1kg",
        image="https://images.unsplash.com/photo-1586201375761-83865001e31c?auto=format&fit=crop&q=80&w=400",
        description="Long grain premium Basmati rice."
    ),
    Product(
        id="sm-3",
        name="Fortune Sunflower Oil",
        category=Category.REGIONAL_CLASSICS,
        price=165.0,
        unit="1L",
        image="https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?auto=format&fit=crop&q=80&w=400",
        description="Refined sunflower oil for healthy cooking."
    )
]

# Simple in-memory user store for username/password authentication
USERS = {
    "admin": "admin123",
    "user": "pass123",
}

UPSELL_RULES = {
    "Spices & Masalas": ["sm-2", "sm-3"], # Suggest Rice or Oil
    "Fruits & Vegetables": ["pe-1"],
}
