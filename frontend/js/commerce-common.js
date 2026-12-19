// MIN WARAQ shared helpers for product, cart and checkout pages.
// Demo mode stays enabled until the authentication work is integrated.
const MW_CONFIG = {
  API_BASE_URL: "http://127.0.0.1:8000",
  USE_AUTHENTICATED_API: false,
  CART_STORAGE_KEY: "minWaraqCart",
  ORDERS_STORAGE_KEY: "minWaraqDemoOrders",
  TOKEN_KEYS: ["access_token", "accessToken", "token"],
};

function mwGetToken() {
  for (const key of MW_CONFIG.TOKEN_KEYS) {
    const value = localStorage.getItem(key);
    if (value) return value;
  }
  return null;
}

function mwHeaders(json = true) {
  const headers = {};
  if (json) headers["Content-Type"] = "application/json";
  const token = mwGetToken();
  if (token) headers.Authorization = `Bearer ${token}`;
  return headers;
}

async function mwApi(path, options = {}) {
  const response = await fetch(`${MW_CONFIG.API_BASE_URL}${path}`, {
    ...options,
    headers: {
      ...mwHeaders(options.body !== undefined),
      ...(options.headers || {}),
    },
  });
  if (!response.ok) {
    let message = `تعذر تنفيذ الطلب (${response.status})`;
    try {
      const error = await response.json();
      message = error.detail || message;
    } catch (_) {}
    throw new Error(message);
  }
  if (response.status === 204) return null;
  return response.json();
}

function mwUseApiCart() {
  return MW_CONFIG.USE_AUTHENTICATED_API && Boolean(mwGetToken());
}

async function mwFetchCart() {
  if (!mwUseApiCart()) return mwGetCart();

  const response = await mwApi("/cart/");

  return (response.Items || []).map((row) => ({
    CartItemID: row.CartItemID,
    ProductID: row.Product.ProductID,
    ProductName: row.Product.ProductName,
    Price: Number(row.Product.Price),
    StockQuantity: Number(row.Product.StockQuantity),
    ImageURL: row.Product.ImageURL,
    Quantity: Number(row.Quantity),
    Subtotal: Number(row.Subtotal),
  }));
}
async function mwAddCartItem(product, quantity = 1) {
  if (mwUseApiCart()) {
    await mwApi("/cart/", {
      method: "POST",
      body: JSON.stringify({
        ProductID: Number(product.ProductID ?? product.id),
        Quantity: quantity,
      }),
    });
    mwUpdateCartCount();
    return;
  }
  mwAddToDemoCart(product, quantity);
}

async function mwChangeApiCartItem(cartItemId, quantity) {
  return mwApi(`/cart/${cartItemId}`, {
    method: "PATCH",
    body: JSON.stringify({ Quantity: quantity }),
  });
}

async function mwDeleteApiCartItem(cartItemId) {
  return mwApi(`/cart/${cartItemId}`, { method: "DELETE" });
}

function mwGetCart() {
  try {
    return JSON.parse(localStorage.getItem(MW_CONFIG.CART_STORAGE_KEY)) || [];
  } catch (_) {
    return [];
  }
}

function mwSaveCart(items) {
  localStorage.setItem(MW_CONFIG.CART_STORAGE_KEY, JSON.stringify(items));
  mwUpdateCartCount();
}

function mwAddToDemoCart(product, quantity = 1) {
  const cart = mwGetCart();
  const id = Number(product.ProductID ?? product.id);
  const existing = cart.find((item) => Number(item.ProductID) === id);
  if (existing) existing.Quantity += quantity;
  else
    cart.push({
      ProductID: id,
      ProductName: product.ProductName ?? product.name ?? product.title,
      Description: product.Description ?? product.description ?? "",
      Price: Number(product.Price ?? product.price),
      ImageURL: product.ImageURL ?? product.image ?? "",
      StockQuantity: Number(product.StockQuantity ?? product.stock ?? 10),
      Quantity: quantity,
    });
  mwSaveCart(cart);
}

function mwFormatPrice(value) {
  return `${Number(value || 0).toFixed(3)} د.ل`;
}

function mwImageUrl(path) {
  if (!path) return "../assets/images/products/atomic-habits.jpg";
  if (/^https?:\/\//i.test(path)) return path;
  return `${MW_CONFIG.API_BASE_URL}${path.startsWith("/") ? path : `/${path}`}`;
}

async function mwUpdateCartCount() {
  try {
    const cart = await mwFetchCart();

    const count = cart.reduce(
      (sum, item) => sum + Number(item.Quantity || 0),
      0,
    );

    document.querySelectorAll(".cart-count").forEach((el) => {
      el.textContent = count;
    });
  } catch (error) {
    console.error("Failed to update cart count:", error);
  }
}

async function mwLoadSharedComponents() {
  const navbar = document.getElementById("navbar-placeholder");
  const footer = document.getElementById("footer-placeholder");

  try {
    if (navbar) {
      const response = await fetch("../components/navbar.html");

      if (!response.ok) {
        throw new Error("Failed to load navbar");
      }

      navbar.innerHTML = await response.text();

      // Highlight the current navigation page
      const currentPath = window.location.pathname;
      const navLinks = navbar.querySelectorAll(".nav-links a");

      navLinks.forEach(link => {
        link.classList.remove("active");
      });

      const activeLink = Array.from(navLinks).find(
        link => new URL(link.href).pathname === currentPath
      );

      if (activeLink) {
        activeLink.classList.add("active");
      }
    }

    if (footer) {
      const response = await fetch("../components/footer.html");

      if (!response.ok) {
        throw new Error("Failed to load footer");
      }

      footer.innerHTML = await response.text();
    }

  } catch (error) {
    console.error("Shared components:", error);
  }

  mwUpdateCartCount();
}

document.addEventListener("DOMContentLoaded", mwLoadSharedComponents);
