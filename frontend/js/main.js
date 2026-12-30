// Load shared HTML components
async function loadComponent(elementId, filePath) {
    const element = document.getElementById(elementId);

    if (!element) return;

    try {
        const response = await fetch(filePath);

        if (!response.ok) {
            throw new Error(`Failed to load: ${filePath}`);
        }

        element.innerHTML = await response.text();

        // Update cart count after loading the navbar
        if (elementId === "navbar-placeholder") {
            try {
                const cart = JSON.parse(
                    localStorage.getItem("minWaraqCart") || "[]"
                );

                const count = cart.reduce(
                    (sum, item) => sum + Number(item.Quantity ?? item.qty ?? 0),
                    0
                );

                element.querySelectorAll(".cart-count").forEach(counter => {
                    counter.textContent = count;
                });
            } catch (error) {
                console.error("Failed to update home cart count:", error);
            }
        }

        // Highlight the current navigation page
        const currentPath = window.location.pathname;
        const navLinks = element.querySelectorAll(".nav-links a");

        navLinks.forEach(link => {
            link.classList.remove("active");
        });

        const activeLink = Array.from(navLinks).find(
            link => new URL(link.href).pathname === currentPath
        );

        if (activeLink) {
            activeLink.classList.add("active");
        }

    } catch (error) {
        console.error(error);
    }
}


// Initialize shared components
document.addEventListener("DOMContentLoaded", () => {

    const mainScript = document.querySelector('script[src*="main.js"]');

    const frontendBase = new URL("../", mainScript.src);

    const navbarPath = new URL("components/navbar.html", frontendBase).href;
    const footerPath = new URL("components/footer.html", frontendBase).href;

    loadComponent("navbar-placeholder", navbarPath);
    loadComponent("footer-placeholder", footerPath);

    loadFeaturedProducts();

});


// Load featured products from API
async function loadFeaturedProducts() {

    const container = document.getElementById("featured-products-grid");

    if (!container) return;

    try {

        const response = await fetch("http://127.0.0.1:8000/products/");

        if (!response.ok) {
            throw new Error("Failed to load products");
        }

        const products = await response.json();

        const featuredProducts = products
            .filter(product => product.IsActive)
            .slice(0, 4);

        container.innerHTML = "";

        featuredProducts.forEach(product => {

            const card = document.createElement("article");
            card.className = "product-card";

            const imageUrl = product.ImageURL
                ? `http://127.0.0.1:8000${product.ImageURL.startsWith("/")
                    ? product.ImageURL
                    : "/" + product.ImageURL}`
                : null;

            const imageArea = imageUrl
                ? `<img src="${imageUrl}" alt="${product.ProductName}">`
                : `<div class="product-image-placeholder">
                        <span>من ورق</span>
                   </div>`;

            card.innerHTML = `
                <div class="product-image">
                    ${imageArea}
                </div>

                <div class="product-info">
                    <h3>${product.ProductName}</h3>
                    <p>${product.Description}</p>
                    <span class="product-price">
                        ${Number(product.Price).toFixed(3)} \u062F.\u0644
                    </span>
                </div>
            `;

            container.appendChild(card);

        });

    } catch (error) {

        console.error("Featured products error:", error);

        container.innerHTML = "<p>تعذر تحميل المنتجات حاليًا.</p>";

    }
}
