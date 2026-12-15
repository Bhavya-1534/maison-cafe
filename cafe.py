
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string(r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Maison Cafe | A Little Taste of Happiness</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet">

<style>

:root {
    --brown: #553522;
    --dark: #291b14;
    --caramel: #b47b50;
    --cream: #faf5ed;
    --light: #eee3d5;
    --white: #fffdf9;
    --muted: #8b7b6d;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: 'DM Sans', sans-serif;
    background: var(--cream);
    color: var(--dark);
    overflow-x: hidden;
}

button {
    font-family: inherit;
}

a {
    text-decoration: none;
    color: inherit;
}

/* NAVIGATION */

header {
    height: 82px;
    padding: 0 7%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: var(--white);
    position: sticky;
    top: 0;
    z-index: 100;
    box-shadow: 0 3px 20px #291b1409;
}

.logo {
    font-family: 'Playfair Display', serif;
    font-size: 27px;
    font-weight: 700;
    color: var(--brown);
    letter-spacing: 1px;
}

.logo span {
    color: var(--caramel);
}

nav {
    display: flex;
    align-items: center;
    gap: 34px;
}

nav a {
    font-size: 13px;
    font-weight: 600;
    color: #6d5949;
    transition: color .3s;
}

nav a:hover {
    color: var(--caramel);
}

.cart-button {
    border: none;
    border-radius: 30px;
    padding: 13px 21px;
    color: white;
    background: var(--brown);
    cursor: pointer;
    transition: .3s;
    font-weight: 600;
}

.cart-button:hover {
    background: var(--caramel);
    transform: translateY(-2px);
}

.cart-button.bump {
    animation: cartBump .4s ease;
}

@keyframes cartBump {
    0%, 100% { transform: scale(1); }
    35% { transform: scale(1.16) rotate(-5deg); }
    70% { transform: scale(.95) rotate(4deg); }
}

/* HERO SECTION */

.hero {
    margin: 25px 5%;
    min-height: 540px;
    border-radius: 25px;
    position: relative;
    overflow: hidden;
    isolation: isolate;

    background:
        linear-gradient(
            90deg,
            #24160feF 0%,
            #342015e6 43%,
            #34201545 100%
        ),
        url('https://images.unsplash.com/photo-1442512595331-e89e73853f31?w=1800')
        center/cover;

    display: flex;
    align-items: center;
    padding: 65px 7%;
    color: white;
}

.hero-content {
    max-width: 560px;
    position: relative;
    z-index: 5;
    animation: fadeUp 1s ease both;
}

.eyebrow {
    font-size: 11px;
    color: #dfb58f;
    letter-spacing: 4px;
    font-weight: 700;
    margin-bottom: 20px;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: clamp(45px, 6vw, 76px);
    line-height: 1.08;
    font-weight: 600;
}

.hero h1 span {
    color: #e6b98f;
    font-style: italic;
}

.hero p {
    color: #eaded3;
    font-size: 15px;
    line-height: 1.9;
    margin: 24px 0 30px;
    max-width: 430px;
}

.primary-btn {
    border: none;
    border-radius: 30px;
    padding: 15px 27px;
    background: #c28a5c;
    color: white;
    font-size: 13px;
    font-weight: 700;
    cursor: pointer;
    transition: .3s;
}

.primary-btn:hover {
    background: #e0ad7d;
    transform: translateY(-4px);
    box-shadow: 0 10px 25px #0004;
}

/* ANIMATED COFFEE CUP */

.coffee-art {
    position: absolute;
    right: 12%;
    bottom: 90px;
    width: 280px;
    height: 280px;
    display: flex;
    justify-content: center;
    align-items: end;
    z-index: 3;
    animation: cupFloat 4s ease-in-out infinite;
}

.cup {
    position: relative;
    z-index: 2;
    width: 175px;
    height: 130px;
    border: 7px solid #f8e9d8;
    border-radius: 15px 15px 55px 55px;
    background: linear-gradient(135deg, #fff4e4, #d4b49a);
    box-shadow: 0 22px 40px #0007;
}

.cup::before {
    content: "";
    position: absolute;
    right: -58px;
    top: 22px;
    width: 48px;
    height: 57px;
    border: 11px solid #ead5c0;
    border-radius: 50%;
}

.cup::after {
    content: "";
    position: absolute;
    top: 9px;
    left: 7px;
    width: 147px;
    height: 20px;
    border-radius: 50%;
    background: radial-gradient(circle, #9a6040, #57301e);
}

.cup-logo {
    position: absolute;
    top: 52px;
    width: 100%;
    text-align: center;
    font-family: 'Playfair Display', serif;
    color: #70452e;
    font-size: 18px;
    font-weight: bold;
    z-index: 3;
}

.saucer {
    position: absolute;
    bottom: -12px;
    width: 225px;
    height: 25px;
    border-radius: 50%;
    background: linear-gradient(#fff4e8, #d6bba0);
    box-shadow: 0 10px 25px #0005;
}

.steam {
    position: absolute;
    width: 110px;
    height: 145px;
    top: -10px;
    left: 85px;
    z-index: 4;
}

.steam span {
    position: absolute;
    bottom: 0;
    width: 18px;
    height: 90px;
    border-left: 4px solid #fff5e9;
    border-radius: 50%;
    opacity: 0;
    animation: steamMove 2.8s ease-in-out infinite;
}

.steam span:nth-child(1) {
    left: 10px;
}

.steam span:nth-child(2) {
    left: 42px;
    animation-delay: .9s;
}

.steam span:nth-child(3) {
    left: 74px;
    animation-delay: 1.8s;
}

@keyframes steamMove {
    0% {
        transform: translateY(20px) scaleX(1);
        opacity: 0;
    }
    35% {
        opacity: .85;
    }
    100% {
        transform: translateY(-95px) scaleX(1.8);
        opacity: 0;
    }
}

@keyframes cupFloat {
    0%, 100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-14px);
    }
}

/* FLOATING BEANS */

.bean {
    position: absolute;
    color: #d6a77d;
    font-size: 30px;
    opacity: .65;
    z-index: 2;
    animation: beanFloat 5s ease-in-out infinite;
}

.bean-one {
    right: 38%;
    top: 18%;
}

.bean-two {
    right: 8%;
    top: 30%;
    animation-delay: 1s;
}

.bean-three {
    right: 35%;
    bottom: 12%;
    animation-delay: 2s;
}

@keyframes beanFloat {
    0%, 100% {
        transform: translateY(0) rotate(0deg);
    }
    50% {
        transform: translateY(-18px) rotate(25deg);
    }
}

/* FEATURE STRIP */

.features {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 15px;
    padding: 15px 8% 35px;
}

.feature {
    text-align: center;
    padding: 18px;
}

.feature-icon {
    font-size: 25px;
    margin-bottom: 10px;
    display: inline-block;
    animation: iconFloat 3s ease-in-out infinite;
}

.feature:nth-child(2) .feature-icon {
    animation-delay: .5s;
}

.feature:nth-child(3) .feature-icon {
    animation-delay: 1s;
}

@keyframes iconFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-7px); }
}

.feature h3 {
    font-family: 'Playfair Display', serif;
    font-size: 17px;
    margin-bottom: 5px;
}

.feature p {
    font-size: 12px;
    color: var(--muted);
}

/* SECTION HEADINGS */

.section {
    padding: 65px 7%;
}

.section-heading {
    text-align: center;
    margin-bottom: 35px;
}

.section-heading .eyebrow {
    color: var(--caramel);
    margin-bottom: 12px;
}

.section-heading h2 {
    font-family: 'Playfair Display', serif;
    font-size: clamp(30px, 4vw, 43px);
    color: var(--brown);
}

.section-heading p {
    margin-top: 12px;
    font-size: 14px;
    color: var(--muted);
}

/* SEARCH */

.search-box {
    max-width: 400px;
    margin: 0 auto 28px;
}

.search-box input {
    width: 100%;
    border: 1px solid #e5d7c8;
    background: white;
    border-radius: 30px;
    padding: 14px 20px;
    font-family: inherit;
    outline: none;
    font-size: 14px;
}

.search-box input:focus {
    border-color: var(--caramel);
    box-shadow: 0 0 0 3px #b47b5018;
}

/* CATEGORY FILTERS */

.categories {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 35px;
}

.category {
    padding: 11px 22px;
    border: 1px solid #e2d4c5;
    background: white;
    color: #70533f;
    border-radius: 30px;
    cursor: pointer;
    transition: .3s;
    font-size: 13px;
    font-weight: 600;
}

.category:hover,
.category.active {
    background: var(--brown);
    color: white;
    border-color: var(--brown);
    transform: translateY(-3px);
}

/* FOOD CARDS */

.menu-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 23px;
}

.food-card {
    background: white;
    border-radius: 17px;
    overflow: hidden;
    box-shadow: 0 5px 25px #4328180b;
    transition: transform .35s, box-shadow .35s;
    animation: fadeUp .8s ease both;
}

.food-card:hover {
    transform: translateY(-9px);
    box-shadow: 0 18px 35px #43281820;
}

.food-image {
    position: relative;
    overflow: hidden;
    height: 205px;
}

.food-image img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform .6s;
}

.food-card:hover img {
    transform: scale(1.09);
}

.food-info {
    padding: 18px;
}

.food-info h3 {
    font-family: 'Playfair Display', serif;
    font-size: 19px;
    color: var(--brown);
}

.food-description {
    color: var(--muted);
    font-size: 12px;
    line-height: 1.6;
    margin: 9px 0 15px;
}

.food-bottom {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.price {
    font-size: 19px;
    color: var(--brown);
    font-weight: 700;
}

.add-btn {
    border: none;
    border-radius: 25px;
    background: var(--brown);
    color: white;
    padding: 10px 17px;
    cursor: pointer;
    transition: .25s;
    font-size: 12px;
    font-weight: 700;
}

.add-btn:hover {
    background: var(--caramel);
    transform: scale(1.06);
}

.add-btn:active {
    transform: scale(.91);
}

/* PROMOTION */

.promo {
    margin: 25px 7% 60px;
    border-radius: 20px;
    background: linear-gradient(120deg, #4b2e20, #8c6040);
    color: white;
    text-align: center;
    padding: 55px 20px;
    position: relative;
    overflow: hidden;
}

.promo::after {
    content: "☕";
    position: absolute;
    right: 7%;
    bottom: -20px;
    font-size: 110px;
    opacity: .13;
    animation: cupFloat 4s infinite;
}

.promo h2 {
    font-family: 'Playfair Display', serif;
    font-size: 32px;
    margin-bottom: 12px;
}

.promo p {
    color: #ead9c8;
    font-size: 14px;
    line-height: 1.8;
}

/* CART */

.cart-section {
    background: white;
    padding: 35px;
    margin: 30px 7% 65px;
    border-radius: 20px;
    box-shadow: 0 5px 25px #4328180d;
}

.cart-heading {
    font-family: 'Playfair Display', serif;
    font-size: 30px;
    color: var(--brown);
    margin-bottom: 20px;
}

.empty-cart {
    text-align: center;
    color: var(--muted);
    padding: 25px;
    line-height: 2;
}

.empty-cart span {
    display: block;
    font-size: 45px;
    animation: iconFloat 3s infinite;
}

.cart-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    padding: 17px 0;
    border-bottom: 1px solid #eee7df;
}

.cart-name {
    font-weight: 700;
    color: var(--brown);
}

.cart-price {
    color: var(--muted);
    font-size: 12px;
    margin-top: 5px;
}

.qty-controls {
    display: flex;
    align-items: center;
    gap: 12px;
}

.qty-controls button {
    width: 30px;
    height: 30px;
    border: none;
    border-radius: 50%;
    background: #f0e6dc;
    color: var(--brown);
    font-size: 17px;
    cursor: pointer;
}

.qty-controls button:hover {
    background: var(--brown);
    color: white;
}

.subtotal {
    font-weight: 700;
    color: var(--brown);
}

.total {
    text-align: right;
    color: var(--brown);
    font-size: 24px;
    font-weight: 700;
    margin: 25px 0;
}

.cart-actions {
    display: flex;
    justify-content: flex-end;
    gap: 12px;
}

.clear-btn {
    border: 1px solid #d9c7b6;
    color: var(--brown);
    background: white;
    padding: 12px 20px;
    border-radius: 25px;
    cursor: pointer;
}

/* FOOTER */

footer {
    background: #291b14;
    color: #f1e3d4;
    text-align: center;
    padding: 45px 20px;
    line-height: 2;
}

footer h2 {
    font-family: 'Playfair Display', serif;
    font-size: 28px;
}

footer p {
    color: #c8b4a1;
    font-size: 12px;
}

/* ENTRANCE ANIMATIONS */

@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(25px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* MOBILE DESIGN */

@media(max-width: 1000px) {
    .menu-grid {
        grid-template-columns: repeat(2, 1fr);
    }

    .coffee-art {
        right: 4%;
        transform: scale(.8);
    }
}

@media(max-width: 650px) {

    header {
        height: 70px;
        padding: 0 5%;
    }

    .logo {
        font-size: 21px;
    }

    nav {
        display: none;
    }

    .cart-button {
        padding: 11px 15px;
        font-size: 12px;
    }

    .hero {
        margin: 12px 3%;
        min-height: 610px;
        padding: 35px 25px;
        align-items: start;
        background-position: 60% center;
    }

    .hero h1 {
        font-size: 46px;
    }

    .hero p {
        font-size: 13px;
    }

    .coffee-art {
        right: 12%;
        bottom: 45px;
        transform: scale(.75);
        transform-origin: bottom right;
    }

    .features {
        padding: 20px 3%;
        gap: 4px;
    }

    .feature {
        padding: 10px 4px;
    }

    .feature h3 {
        font-size: 13px;
    }

    .feature p {
        font-size: 10px;
    }

    .section {
        padding: 45px 5%;
    }

    .menu-grid {
        grid-template-columns: 1fr;
    }

    .food-image {
        height: 235px;
    }

    .cart-section {
        margin: 20px 4%;
        padding: 22px 16px;
    }

    .cart-row {
        flex-wrap: wrap;
    }

    .promo {
        margin: 20px 4% 45px;
        padding: 40px 18px;
    }
}

/* RESPECT REDUCED MOTION */

@media(prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: .01ms !important;
        animation-iteration-count: 1 !important;
        scroll-behavior: auto !important;
        transition-duration: .01ms !important;
    }
}

</style>
</head>

<body>

<!-- NAVIGATION -->

<header>

    <a href="#" class="logo">
        MAISON<span>.</span> CAFE
    </a>

    <nav>
        <a href="#">Home</a>
        <a href="#menu">Our Menu</a>
        <a href="#offers">Special Offers</a>
        <a href="#cart">My Cart</a>
    </nav>

    <button class="cart-button" id="cartButton"
        onclick="document.getElementById('cart').scrollIntoView()">
        🛒 Cart (<span id="count">0</span>)
    </button>

</header>

<!-- HERO -->

<section class="hero">

    <div class="hero-content">

        <div class="eyebrow">
            YOUR LITTLE CORNER OF HAPPINESS
        </div>

        <h1>
            Sip Slowly.<br>
            Live <span>Beautifully.</span>
        </h1>

        <p>
            Freshly brewed coffee, handcrafted flavours
            and moments worth slowing down for.
            Welcome to your favourite little cafe.
        </p>

        <button class="primary-btn"
            onclick="document.getElementById('menu').scrollIntoView()">
            EXPLORE OUR MENU →
        </button>

    </div>

    <!-- FLOATING BEANS -->

    <div class="bean bean-one">✦</div>
    <div class="bean bean-two">✧</div>
    <div class="bean bean-three">✦</div>

    <!-- ANIMATED COFFEE -->

    <div class="coffee-art" aria-hidden="true">

        <div class="steam">
            <span></span>
            <span></span>
            <span></span>
        </div>

        <div class="cup">
            <div class="cup-logo">MAISON</div>
        </div>

        <div class="saucer"></div>

    </div>

</section>

<!-- FEATURES -->

<section class="features">

    <div class="feature">
        <div class="feature-icon">☕</div>
        <h3>Freshly Brewed</h3>
        <p>Made with love every day</p>
    </div>

    <div class="feature">
        <div class="feature-icon">🥐</div>
        <h3>Freshly Prepared</h3>
        <p>Quality in every bite</p>
    </div>

    <div class="feature">
        <div class="feature-icon">♡</div>
        <h3>Made With Love</h3>
        <p>Moments worth sharing</p>
    </div>

</section>

<!-- MENU -->

<section class="section" id="menu">

    <div class="section-heading">

        <div class="eyebrow">
            A LITTLE SOMETHING FOR EVERYONE
        </div>

        <h2>Discover Our Menu</h2>

        <p>
            Carefully crafted favourites, just for you.
        </p>

    </div>

    <!-- SEARCH -->

    <div class="search-box">
        <input type="text"
            id="searchInput"
            placeholder="🔍 Search your favourite food..."
            oninput="searchMenu()">
    </div>

    <!-- CATEGORIES -->

    <div class="categories">

        <button class="category active"
            onclick="filterMenu('All',this)">
            All Items
        </button>

        <button class="category"
            onclick="filterMenu('Coffee',this)">
            ☕ Coffee
        </button>

        <button class="category"
            onclick="filterMenu('Pizza',this)">
            🍕 Pizza
        </button>

        <button class="category"
            onclick="filterMenu('Burger',this)">
            🍔 Burgers
        </button>

        <button class="category"
            onclick="filterMenu('Dessert',this)">
            🍰 Desserts
        </button>

    </div>

    <!-- FOOD CARDS -->

    <div class="menu-grid" id="menuGrid">

        <div class="food-card"
            data-category="Coffee"
            data-name="Cold Coffee">

            <div class="food-image">
                <img src="https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=700"
                    alt="Cold Coffee">
            </div>

            <div class="food-info">
                <h3>Cold Coffee</h3>
                <p class="food-description">
                    Smooth, chilled and refreshing coffee.
                </p>

                <div class="food-bottom">
                    <span class="price">₹120</span>
                    <button class="add-btn"
                        onclick="addToCart('Cold Coffee',120)">
                        + ADD
                    </button>
                </div>
            </div>

        </div>

        <div class="food-card"
            data-category="Coffee"
            data-name="Cappuccino">

            <div class="food-image">
                <img src="https://images.unsplash.com/photo-1534778101976-62847782c213?w=700"
                    alt="Cappuccino">
            </div>

            <div class="food-info">
                <h3>Cappuccino</h3>
                <p class="food-description">
                    Rich espresso with silky milk foam.
                </p>

                <div class="food-bottom">
                    <span class="price">₹140</span>
                    <button class="add-btn"
                        onclick="addToCart('Cappuccino',140)">
                        + ADD
                    </button>
                </div>
            </div>

        </div>

        <div class="food-card"
            data-category="Pizza"
            data-name="Classic Pizza">

            <div class="food-image">
                <img src="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=700"
                    alt="Pizza">
            </div>

            <div class="food-info">
                <h3>Classic Pizza</h3>
                <p class="food-description">
                    A delicious combination of cheese and herbs.
                </p>

                <div class="food-bottom">
                    <span class="price">₹199</span>
                    <button class="add-btn"
                        onclick="addToCart('Classic Pizza',199)">
                        + ADD
                    </button>
                </div>
            </div>

        </div>

        <div class="food-card"
            data-category="Burger"
            data-name="Classic Burger">

            <div class="food-image">
                <img src="https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=700"
                    alt="Burger">
            </div>

            <div class="food-info">
                <h3>Classic Burger</h3>
                <p class="food-description">
                    Juicy, fresh and full of flavour.
                </p>

                <div class="food-bottom">
                    <span class="price">₹149</span>
                    <button class="add-btn"
                        onclick="addToCart('Classic Burger',149)">
                        + ADD
                    </button>
                </div>
            </div>

        </div>

        <div class="food-card"
            data-category="Dessert"
            data-name="Chocolate Cake">

            <div class="food-image">
                <img src="https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=700"
                    alt="Chocolate Cake">
            </div>

            <div class="food-info">
                <h3>Chocolate Cake</h3>
                <p class="food-description">
                    Rich chocolate in every delicious bite.
                </p>

                <div class="food-bottom">
                    <span class="price">₹99</span>
                    <button class="add-btn"
                        onclick="addToCart('Chocolate Cake',99)">
                        + ADD
                    </button>
                </div>
            </div>

        </div>

        <div class="food-card"
            data-category="Dessert"
            data-name="Donuts">

            <div class="food-image">
                <img src="https://images.unsplash.com/photo-1551024506-0bccd828d307?w=700"
                    alt="Donuts">
            </div>

            <div class="food-info">
                <h3>Chocolate Donuts</h3>
                <p class="food-description">
                    Soft, sweet and freshly glazed.
                </p>

                <div class="food-bottom">
                    <span class="price">₹79</span>
                    <button class="add-btn"
                        onclick="addToCart('Chocolate Donuts',79)">
                        + ADD
                    </button>
                </div>
            </div>

        </div>

    </div>

</section>

<!-- OFFER -->

<section class="promo" id="offers">

    <h2>A Little Treat for You ♡</h2>

    <p>
        Good coffee, good food and even better rewards.<br>
        Our special offers and loyalty rewards are coming soon.
    </p>

</section>

<!-- SHOPPING CART -->

<section class="cart-section" id="cart">

    <h2 class="cart-heading">
        Your Little Shopping Bag 🛍
    </h2>

    <div id="empty" class="empty-cart">
        <span>☕</span>
        Your cart is waiting for something delicious!
    </div>

    <div id="cartItems"></div>

    <div class="total" id="total">
        Total: ₹0
    </div>

    <div class="cart-actions">

        <button class="clear-btn" onclick="clearCart()">
            Clear Cart
        </button>

    </div>

</section>

<!-- FOOTER -->

<footer>

    <h2>MAISON CAFE.</h2>

    <p>
        Fresh Food | Fresh Coffee | Happy Moments
    </p>

    <p>
        Made with love, served with happiness.
    </p>

    <p>
        © 2026 Maison Cafe. All rights reserved.
    </p>

</footer>

<!-- JAVASCRIPT -->

<script>

let cart = {};

let selectedCategory = "All";

/* ADD ITEM */

function addToCart(name, price) {

    if (cart[name]) {
        cart[name].quantity++;
    } else {
        cart[name] = {
            price: price,
            quantity: 1
        };
    }

    updateCart();

    let button = document.getElementById("cartButton");

    button.classList.remove("bump");

    void button.offsetWidth;

    button.classList.add("bump");
}

/* CHANGE QUANTITY */

function changeQuantity(name, amount) {

    if (!cart[name]) return;

    cart[name].quantity += amount;

    if (cart[name].quantity <= 0) {
        delete cart[name];
    }

    updateCart();
}

/* CLEAR CART */

function clearCart() {

    cart = {};

    updateCart();
}

/* UPDATE CART */

function updateCart() {

    let html = "";
    let total = 0;
    let count = 0;

    for (let name in cart) {

        let item = cart[name];

        let subtotal = item.price * item.quantity;

        total += subtotal;
        count += item.quantity;

        html += `
        <div class="cart-row">

            <div>
                <div class="cart-name">${name}</div>
                <div class="cart-price">
                    ₹${item.price} each
                </div>
            </div>

            <div class="qty-controls">

                <button onclick="changeQuantity('${name}',-1)">
                    −
                </button>

                <strong>${item.quantity}</strong>

                <button onclick="changeQuantity('${name}',1)">
                    +
                </button>

            </div>

            <div class="subtotal">
                ₹${subtotal}
            </div>

        </div>
        `;
    }

    document.getElementById("cartItems").innerHTML = html;

    document.getElementById("total").innerText =
        "Total: ₹" + total;

    document.getElementById("count").innerText = count;

    document.getElementById("empty").style.display =
        count === 0 ? "block" : "none";
}

/* CATEGORY FILTER */

function filterMenu(category, button) {

    selectedCategory = category;

    document.querySelectorAll(".category").forEach(item => {
        item.classList.remove("active");
    });

    button.classList.add("active");

    searchMenu();
}

/* SEARCH */

function searchMenu() {

    let search = document
        .getElementById("searchInput")
        .value.toLowerCase();

    let cards = document.querySelectorAll(".food-card");

    cards.forEach(card => {

        let name = card.dataset.name.toLowerCase();

        let category = card.dataset.category;

        let matchesSearch = name.includes(search);

        let matchesCategory =
            selectedCategory === "All" ||
            category === selectedCategory;

        card.style.display =
            matchesSearch && matchesCategory ? "block" : "none";

    });
}

</script>

</body>
</html>
""")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
