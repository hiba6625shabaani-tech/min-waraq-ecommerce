const MW_DEMO_PRODUCTS = [
  { ProductID: 1, ProductName: "العادات الذرية", Description: "كتاب يساعدك على فهم قوة العادات الصغيرة وكيف يمكن للتغييرات البسيطة والمتواصلة أن تصنع فرقًا كبيرًا في حياتك اليومية.", Price: 45, ProductType: "Book", StockQuantity: 12, ImageURL: "../assets/images/products/atomic-habits.jpg", Author: "جيمس كلير" },
  { ProductID: 2, ProductName: "ثلاثية غرناطة", Description: "رواية أدبية تأخذ القارئ إلى أجواء غرناطة وتحكي تفاصيل إنسانية وتاريخية عميقة.", Price: 38, ProductType: "Novel", StockQuantity: 7, ImageURL: "../assets/images/products/granada-trilogy.jpg", Author: "رضوى عاشور" },
  { ProductID: 3, ProductName: "دفتر للخواطر", Description: "دفتر أنيق لتدوين الأفكار والملاحظات واللحظات التي تستحق أن تبقى.", Price: 18, ProductType: "Notebook", StockQuantity: 15, ImageURL: "../assets/images/products/notebook.jpg", Author: "من ورق" },
  { ProductID: 4, ProductName: "فواصل القراءة", Description: "فواصل عملية وأنيقة ترافق قراءتك وتحافظ على موضعك بين الصفحات.", Price: 8, ProductType: "Bookmark", StockQuantity: 20, ImageURL: "../assets/images/products/bookmarks.jpg", Author: "من ورق" }
];

function getProductId() { return new URLSearchParams(location.search).get("id"); }
async function loadProductDetails() {
  const container = document.getElementById("product-detail");
  const id = getProductId();
  let product = null;
  if (id) {
    try { product = await mwApi(`/products/${encodeURIComponent(id)}`); }
    catch (error) { console.info("Using demo product data:", error.message); }
  }
  if (!product) product = MW_DEMO_PRODUCTS.find(item => String(item.ProductID) === String(id)) || MW_DEMO_PRODUCTS[0];
  renderProduct(product, container);
}
function renderProduct(product, container) {
  const stock = Number(product.StockQuantity ?? 0);
  const image = product.ImageURL?.startsWith("../") ? product.ImageURL : mwImageUrl(product.ImageURL);
  container.innerHTML = `
    <div class="product-detail-image"><img src="${image}" alt="${product.ProductName}" onerror="this.src='../assets/images/products/atomic-habits.jpg'"></div>
    <div class="product-detail-info">
      <span class="product-type">${product.ProductType === "Novel" ? "رواية" : product.ProductType === "Notebook" ? "دفتر ومفكرة" : "كتاب مختار"}</span>
      <h1>${product.ProductName}</h1><p class="product-author">${product.Author || "اختير بعناية من من ورق"}</p>
      <p class="product-description">${product.Description || "تفاصيل هذا المنتج ستجدها هنا."}</p>
      <div class="product-price-large">${mwFormatPrice(product.Price)}</div>
      <span class="stock-state ${stock < 1 ? "out" : ""}">${stock > 0 ? `متوفر · ${stock} قطعة` : "غير متوفر حاليًا"}</span>
      <div class="commerce-actions">
        <div class="quantity-control"><button type="button" id="qty-minus" aria-label="تقليل الكمية">−</button><input id="product-qty" type="number" min="1" max="${Math.max(stock,1)}" value="1" aria-label="الكمية"><button type="button" id="qty-plus" aria-label="زيادة الكمية">+</button></div>
        <button class="mw-primary-btn" id="add-to-cart" ${stock < 1 ? "disabled" : ""}>أضف إلى السلة</button>
        <a class="mw-secondary-btn" href="cart.html">عرض السلة</a>
      </div>
    </div>`;
  const qty = document.getElementById("product-qty");
  document.getElementById("qty-minus").addEventListener("click", () => qty.value = Math.max(1, Number(qty.value)-1));
  document.getElementById("qty-plus").addEventListener("click", () => qty.value = Math.min(stock, Number(qty.value)+1));
  document.getElementById("add-to-cart").addEventListener("click", async () => {
    const quantity = Math.max(1, Math.min(stock, Number(qty.value) || 1));
    const button = document.getElementById("add-to-cart");
    button.disabled = true;
    try {
      await mwAddCartItem(product, quantity);
      const notice = document.getElementById("product-notice");
      notice.textContent = "تمت إضافة المنتج إلى سلتك بنجاح."; notice.classList.add("show");
    } catch (error) {
      const notice = document.getElementById("product-notice");
      notice.textContent = error.message; notice.classList.add("show");
    } finally { button.disabled = stock < 1; }
  });
}
document.addEventListener("DOMContentLoaded", loadProductDetails);
