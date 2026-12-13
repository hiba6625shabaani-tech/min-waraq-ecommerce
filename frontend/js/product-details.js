const MW_DEMO_PRODUCTS = [
  {
    ProductID: 1,
    ProductName: "العادات الذرية",
    Description:
      "كتاب يساعدك على فهم قوة العادات الصغيرة وكيف يمكن للتغييرات البسيطة والمتواصلة أن تصنع فرقًا كبيرًا في حياتك اليومية.",
    Price: 45,
    ProductType: "Book",
    StockQuantity: 12,
    ImageURL: "../assets/images/products/atomic-habits.jpg",
    Author: "جيمس كلير",
  },
  {
    ProductID: 2,
    ProductName: "ثلاثية غرناطة",
    Description:
      "رواية أدبية تأخذ القارئ إلى أجواء غرناطة وتحكي تفاصيل إنسانية وتاريخية عميقة.",
    Price: 38,
    ProductType: "Novel",
    StockQuantity: 7,
    ImageURL: "../assets/images/products/granada-trilogy.jpg",
    Author: "رضوى عاشور",
  },
  {
    ProductID: 3,
    ProductName: "دفتر للخواطر",
    Description:
      "دفتر أنيق لتدوين الأفكار والملاحظات واللحظات التي تستحق أن تبقى.",
    Price: 18,
    ProductType: "Notebook",
    StockQuantity: 15,
    ImageURL: "../assets/images/products/notebook.jpg",
    Author: "من ورق",
  },
  {
    ProductID: 4,
    ProductName: "فواصل القراءة",
    Description:
      "فواصل عملية وأنيقة ترافق قراءتك وتحافظ على موضعك بين الصفحات.",
    Price: 8,
    ProductType: "Bookmark",
    StockQuantity: 20,
    ImageURL: "../assets/images/products/bookmarks.jpg",
    Author: "من ورق",
  },
];

function getProductId() {
  return new URLSearchParams(location.search).get("id");
}
async function loadProductDetails() {
  const container = document.getElementById("product-detail");
  const id = getProductId();
  let product = null;
  if (id) {
    try {
      product = await mwApi(`/products/${encodeURIComponent(id)}`);
    } catch (error) {
      console.info("Using demo product data:", error.message);
    }
  }
  if (!product)
    product =
      MW_DEMO_PRODUCTS.find((item) => String(item.ProductID) === String(id)) ||
      MW_DEMO_PRODUCTS[0];
  await renderProduct(product, container);
}
async function renderProduct(product, container) {
  const stock = Number(product.StockQuantity ?? 0);
  const image = product.ImageURL?.startsWith("../")
    ? product.ImageURL
    : mwImageUrl(product.ImageURL);

  let cart = [];

  try {
    cart = await mwFetchCart();
  } catch (error) {
    console.error("Could not load cart:", error);
  }

  let cartItem = cart.find(
    (item) => Number(item.ProductID) === Number(product.ProductID),
  );

  let cartQuantity = Number(cartItem?.Quantity || 0);
  let availableToAdd = Math.max(0, stock - cartQuantity);

  container.innerHTML = `
        <div class="product-detail-image">
            <img src="${image}" alt="${product.ProductName}"
                onerror="this.src='../assets/images/products/atomic-habits.jpg'">
        </div>

        <div class="product-detail-info">
            <span class="product-type">
                ${
                  product.ProductType === "Novel"
                    ? "رواية"
                    : product.ProductType === "Notebook"
                      ? "دفتر ومفكرة"
                      : "كتاب مختار"
                }
            </span>

            <h1>${product.ProductName}</h1>
            <p class="product-author">${product.Author || "اختير بعناية من من ورق"}</p>
            <p class="product-description">${product.Description || "تفاصيل هذا المنتج ستجدها هنا."}</p>

            <div class="product-price-large">${mwFormatPrice(product.Price)}</div>

            <span class="stock-state" id="stock-info"></span>

            <div class="commerce-actions">
                <div class="quantity-control">
                    <button type="button" id="qty-minus">−</button>
                    <input id="product-qty" type="number" min="1" value="1">
                    <button type="button" id="qty-plus">+</button>
                </div>

                <button class="mw-primary-btn" id="add-to-cart">
                    أضف إلى السلة
                </button>

                <a class="mw-secondary-btn" href="cart.html">عرض السلة</a>
            </div>
        </div>
    `;

  const qty = document.getElementById("product-qty");
  const minus = document.getElementById("qty-minus");
  const plus = document.getElementById("qty-plus");
  const button = document.getElementById("add-to-cart");
  const stockInfo = document.getElementById("stock-info");

  function updateStockInfo() {
    availableToAdd = Math.max(0, stock - cartQuantity);

    stockInfo.textContent =
      stock < 1
        ? "غير متوفر حاليًا"
        : `المخزون: ${stock} · في سلتك: ${cartQuantity} · يمكنك إضافة: ${availableToAdd}`;

    stockInfo.classList.toggle("out", availableToAdd < 1);
    qty.max = availableToAdd;
    qty.value =
      availableToAdd > 0 ? Math.min(Number(qty.value) || 1, availableToAdd) : 1;

    button.disabled = availableToAdd < 1;
    plus.disabled = availableToAdd < 1 || Number(qty.value) >= availableToAdd;
  }

  minus.addEventListener("click", () => {
    qty.value = Math.max(1, Number(qty.value) - 1);
    updateStockInfo();
  });

  plus.addEventListener("click", () => {
    qty.value = Math.min(availableToAdd, Number(qty.value) + 1);
    updateStockInfo();
  });

  qty.addEventListener("change", updateStockInfo);

  button.addEventListener("click", async () => {
    const quantity = Math.min(
      availableToAdd,
      Math.max(1, Number(qty.value) || 1),
    );

    if (quantity < 1) return;

    button.disabled = true;

    try {
      await mwAddCartItem(product, quantity);

      cartQuantity += quantity;

      const notice = document.getElementById("product-notice");
      notice.textContent = "تمت إضافة المنتج إلى سلتك بنجاح.";
      notice.classList.add("show");

      qty.value = 1;
      updateStockInfo();
    } catch (error) {
      const notice = document.getElementById("product-notice");
      notice.textContent = error.message;
      notice.classList.add("show");
    } finally {
      updateStockInfo();
    }
  });

  updateStockInfo();
}
document.addEventListener("DOMContentLoaded", loadProductDetails);
