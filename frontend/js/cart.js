
async function renderCart() {
  const host = document.getElementById("cart-content");

  let cart;

  try {
    cart = await mwFetchCart();
  } catch (error) {
    host.innerHTML = `
      <div class="commerce-card empty-state">
        <p>${error.message}</p>
      </div>
    `;
    return;
  }

  if (!cart.length) {
    host.innerHTML = `
      <div class="commerce-card empty-state">
        <div class="empty-icon">♡</div>
        <h2>سلتك ما زالت فارغة</h2>
        <p>ابدأ جولتك بين الكتب والتفاصيل التي اخترناها لك.</p>
        <a class="mw-primary-btn" href="shop.html">اكتشف المنتجات</a>
      </div>
    `;
    return;
  }

  const subtotal = cart.reduce(
    (sum, item) => sum + Number(item.Price) * Number(item.Quantity),
    0
  );

  host.innerHTML = `
    <div class="cart-layout">

      <section class="commerce-card cart-items">

        ${cart.map(item => `
          <article class="cart-row" data-id="${item.ProductID}">

            <img
              src="${item.ImageURL?.startsWith("../")
                ? item.ImageURL
                : mwImageUrl(item.ImageURL)}"
              alt="${item.ProductName}"
              onerror="this.src='../assets/images/products/atomic-habits.jpg'"
            >

            <div>
              <h3>${item.ProductName}</h3>
              <p>${mwFormatPrice(item.Price)} للقطعة</p>

              <div class="quantity-control">

                <button
                  type="button"
                  data-action="minus"
                  aria-label="تقليل الكمية"
                >−</button>

                <input
                  type="number"
                  min="1"
                  max="${item.StockQuantity || 99}"
                  value="${item.Quantity}"
                  aria-label="الكمية"
                  readonly
                >

                <button
                  type="button"
                  data-action="plus"
                  aria-label="زيادة الكمية"
                >+</button>

              </div>

              <button
                type="button"
                class="remove-item"
                data-action="remove"
              >
                حذف المنتج
              </button>

            </div>

            <strong class="line-price">
              ${mwFormatPrice(item.Price * item.Quantity)}
            </strong>

          </article>
        `).join("")}

      </section>

      <aside class="commerce-card summary-card">

        <h2>ملخص الطلب</h2>

        <div class="summary-line">
          <span>عدد القطع</span>
          <span>${cart.reduce((sum, item) => sum + Number(item.Quantity), 0)}</span>
        </div>

        <div class="summary-line">
          <span>المجموع الفرعي</span>
          <span>${mwFormatPrice(subtotal)}</span>
        </div>

        <div class="summary-line">
          <span>التوصيل</span>
          <span>يحدد لاحقًا</span>
        </div>

        <div class="summary-line summary-total">
          <span>الإجمالي الحالي</span>
          <span>${mwFormatPrice(subtotal)}</span>
        </div>

        <a class="mw-primary-btn" href="checkout.html">
          متابعة إلى إتمام الطلب
        </a>

        <a
          class="mw-secondary-btn"
          style="width:100%;margin-top:10px"
          href="shop.html"
        >
          مواصلة التسوق
        </a>

      </aside>

    </div>
  `;

  host.querySelectorAll(".cart-row").forEach(row => {

    const id = Number(row.dataset.id);

    row.querySelectorAll("[data-action]").forEach(button => {

      button.addEventListener("click", async () => {

        const action = button.dataset.action;

        if (mwUseApiCart()) {

          const item = cart.find(
            x => Number(x.ProductID) === id
          );

          if (!item) return;

          try {

            if (action === "remove") {

              await mwDeleteApiCartItem(item.CartItemID);

            } else if (action === "minus") {

              if (Number(item.Quantity) > 1) {
                await mwChangeApiCartItem(
                  item.CartItemID,
                  Number(item.Quantity) - 1
                );
              } else {
                await mwDeleteApiCartItem(item.CartItemID);
              }

            } else if (action === "plus") {

              await mwChangeApiCartItem(
                item.CartItemID,
                Number(item.Quantity) + 1
              );

            }

            await renderCart();

          } catch (error) {
            alert(error.message);
          }

        } else {

          let items = mwGetCart();

          const item = items.find(
            x => Number(x.ProductID) === id
          );

          if (!item) return;

          if (action === "plus") {

            item.Quantity = Math.min(
              Number(item.StockQuantity || 99),
              Number(item.Quantity) + 1
            );

          }

          if (action === "minus") {

            const currentQuantity = Number(item.Quantity);

            if (currentQuantity > 1) {

              item.Quantity = currentQuantity - 1;

            } else {

              items = items.filter(
                x => Number(x.ProductID) !== id
              );

            }

          }

          if (action === "remove") {

            items = items.filter(
              x => Number(x.ProductID) !== id
            );

          }

          mwSaveCart(items);

          await renderCart();

        }

      });

    });

  });

}

document.addEventListener("DOMContentLoaded", renderCart);
