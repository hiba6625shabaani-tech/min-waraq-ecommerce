async function renderCheckout() {
  const host = document.getElementById("checkout-content");
  let cart;
  try { cart = await mwFetchCart(); } catch (error) { host.innerHTML = `<div class="commerce-card empty-state"><p>${error.message}</p></div>`; return; }
  if (!cart.length) {
    host.innerHTML = `<div class="commerce-card empty-state"><h2>لا توجد منتجات لإتمام الطلب</h2><p>أضف بعض المنتجات إلى سلتك أولاً.</p><a class="mw-primary-btn" href="shop.html">العودة للمتجر</a></div>`;
    return;
  }
  const total = cart.reduce((sum, item) => sum + Number(item.Price) * Number(item.Quantity), 0);
  host.innerHTML = `<div class="checkout-layout"><form id="checkout-form" class="commerce-card checkout-form-card" novalidate>
    <h2>بيانات التوصيل</h2><div class="form-grid">
      <div class="mw-field full"><label for="full-name">الاسم الكامل *</label><input id="full-name" name="fullName" autocomplete="name" required maxlength="300" placeholder="اكتب اسمك الكامل"></div>
      <div class="mw-field"><label for="phone">رقم الهاتف *</label><input id="phone" name="phone" type="tel" autocomplete="tel" required pattern="[0-9+\\s-]{8,20}" placeholder="09XXXXXXXX"></div>
      <div class="mw-field"><label for="city">المدينة *</label><input id="city" name="city" required maxlength="200" placeholder="مثلاً: طرابلس"></div>
      <div class="mw-field"><label for="district">المنطقة / الحي</label><input id="district" name="district" maxlength="200" placeholder="المنطقة"></div>
      <div class="mw-field"><label for="street">الشارع والعنوان *</label><input id="street" name="street" required maxlength="400" placeholder="اسم الشارع أو أقرب معلم"></div>
      <div class="mw-field full"><label for="details">تفاصيل إضافية</label><textarea id="details" name="details" maxlength="400" placeholder="رقم المبنى، الطابق، أو أي تفاصيل تساعد في التوصيل"></textarea></div>
    </div>
    <h2 style="margin-top:12px">طريقة الدفع</h2><div class="payment-options"><label class="payment-option"><input type="radio" name="payment" value="CashOnDelivery" checked> الدفع عند الاستلام</label><label class="payment-option"><input type="radio" name="payment" value="Wallet"> المحفظة (تتطلب تفعيل الحساب)</label></div>
    <p class="form-error" id="form-error" role="alert"></p><button class="mw-primary-btn" style="width:100%;margin-top:15px" type="submit">تأكيد الطلب</button>
  </form><aside class="commerce-card summary-card"><h2>ملخص طلبك</h2><div>${cart.map(item=>`<div class="checkout-product"><img src="${item.ImageURL?.startsWith("../") ? item.ImageURL : mwImageUrl(item.ImageURL)}" alt="${item.ProductName}" onerror="this.src='../assets/images/products/atomic-habits.jpg'"><div><strong>${item.ProductName}</strong><small>الكمية: ${item.Quantity}</small></div><b>${mwFormatPrice(item.Price*item.Quantity)}</b></div>`).join("")}</div><div class="summary-line"><span>المجموع الفرعي</span><span>${mwFormatPrice(total)}</span></div><div class="summary-line"><span>التوصيل</span><span>يحدد لاحقًا</span></div><div class="summary-line summary-total"><span>الإجمالي</span><span>${mwFormatPrice(total)}</span></div></aside></div>`;
  document.getElementById("checkout-form").addEventListener("submit", submitCheckout);
}

async function submitCheckout(event) {
  event.preventDefault();
  const form = event.currentTarget;
  const error = document.getElementById("form-error");
  error.textContent = "";
  if (!form.reportValidity()) return;
  const data = new FormData(form);
  const cart = await mwFetchCart();
  if (!cart.length) { error.textContent = "السلة فارغة."; return; }
  const orderPayload = {
    AddressID: null,
    PaymentMethod: data.get("payment"),
    ShippingFullName: String(data.get("fullName")).trim(),
    ShippingPhone: String(data.get("phone")).trim(),
    ShippingCity: String(data.get("city")).trim(),
    ShippingDistrict: String(data.get("district") || "").trim() || null,
    ShippingStreet: String(data.get("street")).trim(),
    ShippingDetails: String(data.get("details") || "").trim() || null,
    CustomerNotes: null
  };
  const button = form.querySelector('button[type="submit"]'); button.disabled = true; button.textContent = "جارٍ تأكيد الطلب...";
  try {
    if (MW_CONFIG.USE_AUTHENTICATED_API && mwGetToken()) {
      const order = await mwApi("/orders/", { method: "POST", body: JSON.stringify(orderPayload) });
      document.getElementById("success-message").textContent = `تم إرسال الطلب إلى الخادم. رقم الطلب: ${order.OrderNumber || order.OrderID || "تم الاستلام"}`;
    } else {
      const orders = JSON.parse(localStorage.getItem(MW_CONFIG.ORDERS_STORAGE_KEY) || "[]");
      const demoOrder = { ...orderPayload, OrderNumber: `MW-DEMO-${Date.now()}`, Items: cart, TotalAmount: cart.reduce((s,i)=>s+i.Price*i.Quantity,0), CreatedAt: new Date().toISOString() };
      orders.push(demoOrder); localStorage.setItem(MW_CONFIG.ORDERS_STORAGE_KEY, JSON.stringify(orders));
      document.getElementById("success-message").textContent = `رقم الطلب التجريبي: ${demoOrder.OrderNumber}. لم يتم إرسال الطلب إلى الخادم بعد.`;
    }
    if (!mwUseApiCart()) mwSaveCart([]);
    form.closest(".checkout-layout").style.display = "none"; document.getElementById("order-success").classList.add("show");
  } catch (err) {
    error.textContent = err.message || "حدث خطأ أثناء إرسال الطلب.";
    button.disabled = false; button.textContent = "تأكيد الطلب";
  }
}
document.addEventListener("DOMContentLoaded", renderCheckout);
