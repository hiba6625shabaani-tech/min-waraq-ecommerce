
const DETAILS_API_BASE_URL = "http://127.0.0.1:8001";

function getProductId() {
  return new URLSearchParams(window.location.search).get("id");
}

function getProductImage(imageURL) {
  if (!imageURL) return "";

  if (imageURL.startsWith("http")) {
    return imageURL;
  }

  return DETAILS_API_BASE_URL +
    (imageURL.startsWith("/") ? "" : "/") +
    imageURL;
}

async function getProductFromAPI(id) {
  const response = await fetch(
    `${DETAILS_API_BASE_URL}/products/${encodeURIComponent(id)}`
  );

  if (response.status === 404) {
    return null;
  }

  if (!response.ok) {
    throw new Error(`Product API error: ${response.status}`);
  }

  const product = await response.json();

  if (!product || String(product.ProductID) !== String(id)) {
    return null;
  }

  return {
    id: String(product.ProductID),
    title: product.ProductName || "",
    description: product.Description || "",
    price: Number(product.Price) || 0,
    image: getProductImage(product.ImageURL),
    category: product.ProductType || "",
    stockQuantity: Number(product.StockQuantity) || 0
  };
}

function renderProduct(product, container) {
  const price = typeof mwFormatPrice === "function"
    ? mwFormatPrice(product.price)
    : `${product.price.toFixed(3)} د.ل`;

  container.innerHTML = `
    <div class="product-detail-image">
      <img
        src="${product.image}"
        alt="${product.title}"
        onerror="this.style.display='none'"
      >
    </div>

    <div class="product-detail-info">
      <span class="product-type">
        ${product.category}
      </span>

      <h1>${product.title}</h1>

      <p class="product-description">
        ${product.description}
      </p>

      <div class="product-price-large">
        ${price}
      </div>

      <p class="product-stock">
        ${product.stockQuantity > 0
          ? `الكمية المتوفرة: ${product.stockQuantity}`
          : "غير متوفر حاليًا"}
      </p>

      <div class="commerce-actions">
        <button
          id="add-to-cart-btn"
          class="mw-primary-btn"
          ${product.stockQuantity <= 0 ? "disabled" : ""}
        >
          أضف إلى السلة
        </button>

        <a class="mw-secondary-btn" href="shop.html">
          العودة إلى المتجر
        </a>
      </div>

      <p id="cart-message" aria-live="polite"></p>
    </div>
  `;

  const addButton = document.getElementById("add-to-cart-btn");
  const cartMessage = document.getElementById("cart-message");

  addButton.addEventListener("click", async () => {
    addButton.disabled = true;
    cartMessage.textContent = "جارٍ إضافة المنتج...";

    try {
      await mwAddCartItem(product, 1);

      cartMessage.textContent = "تمت إضافة المنتج إلى السلة.";

      if (typeof mwUpdateCartCount === "function") {
        await mwUpdateCartCount();
      }
    } catch (error) {
      console.error("Failed to add product to cart:", error);
      cartMessage.textContent = "تعذرت إضافة المنتج. حاولي مجددًا.";
    } finally {
      addButton.disabled = product.stockQuantity <= 0;
    }
  });
}

async function loadProductDetails() {
  const container = document.getElementById("product-detail");

  if (!container) return;

  const id = getProductId();

  if (!id) {
    showProductError(container, "لم يتم تحديد المنتج.");
    return;
  }

  container.innerHTML = "<p>جارٍ تحميل تفاصيل المنتج...</p>";

  try {
    const product = await getProductFromAPI(id);

    if (!product) {
      showProductError(container, "المنتج غير موجود.");
      return;
    }

    renderProduct(product, container);

  } catch (error) {
    console.error("Failed to load product details:", error);

    showProductError(
      container,
      "تعذر تحميل تفاصيل المنتج. تأكدي من تشغيل الخادم وحاولي مجددًا."
    );
  }
}

function showProductError(container, message) {
  container.innerHTML = `
    <div class="product-not-found">
      <h2>${message}</h2>
      <a href="shop.html">العودة إلى المتجر</a>
    </div>
  `;
}

document.addEventListener("DOMContentLoaded", loadProductDetails);


