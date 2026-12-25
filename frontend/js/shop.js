(function () {
  "use strict";

  /* =================================
       PRODUCTS DATA
  ================================= */

  let PRODUCTS = [
    // BOOKS AND NOVELS

    {
      id: "book-daa-wa-dawaa",
      title: "الداء والدواء",
      author: "ابن قيم الجوزية",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "heritage",
      subCategoryLabel: "التراث والفكر الإسلامي",
      price: 36,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-001.png",
      fallback: "../assets/images/categories/books.jpg",
      description:
        "كتاب تراثي يجمع بين التزكية والبيان حول إصلاح القلب وتهذيب النفس.",
    },

    {
      id: "book-sayd-al-khatir",
      title: "صيد الخاطر",
      author: "ابن الجوزي",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "heritage",
      subCategoryLabel: "التراث والفكر الإسلامي",
      price: 34,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-002.png",
      fallback: "../assets/images/categories/books.jpg",
      description:
        "خواطر وتأملات فكرية وأدبية قصيرة تلامس تفاصيل الحياة اليومية.",
    },

    {
      id: "book-muqaddimah-ibn-khaldun",
      title: "مقدمة ابن خلدون",
      author: "ابن خلدون",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "heritage",
      subCategoryLabel: "التراث والفكر الإسلامي",
      price: 48,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-003.png",
      fallback: "../assets/images/categories/books.jpg",
      description:
        "عمل تأسيسي في العمران البشري والاجتماع وقراءة التاريخ بعمق.",
    },

    {
      id: "book-hayy-ibn-yaqdhan",
      title: "حي بن يقظان",
      author: "ابن طفيل",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "heritage",
      subCategoryLabel: "التراث والفكر الإسلامي",
      price: 28,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-004.png",
      fallback: "../assets/images/categories/books.jpg",
      description:
        "قصة فلسفية رمزية تتأمل العقل والطبيعة والمعرفة بأسلوب رصين.",
    },

    {
      id: "book-crime-and-punishment",
      title: "الجريمة والعقاب",
      author: "فيودور دوستويفسكي",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "world-novels",
      subCategoryLabel: "الروايات العالمية",
      price: 44,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-005.png",
      fallback: "../assets/images/categories/novels.jpg",
      description:
        "رواية نفسية كبرى تغوص في الضمير الإنساني وصراع القرار والندم.",
    },

    {
      id: "book-brothers-karamazov",
      title: "الإخوة كارامازوف",
      author: "فيودور دوستويفسكي",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "world-novels",
      subCategoryLabel: "الروايات العالمية",
      price: 52,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-006.png",
      fallback: "../assets/images/categories/novels.jpg",
      description:
        "ملحمة سردية تبحث في الأسئلة الوجودية والإيمان والروابط العائلية.",
    },

    {
      id: "book-the-idiot",
      title: "الأبله",
      author: "فيودور دوستويفسكي",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "world-novels",
      subCategoryLabel: "الروايات العالمية",
      price: 42,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-007.png",
      fallback: "../assets/images/categories/novels.jpg",
      description:
        "رواية إنسانية تتناول نقاء السريرة في مواجهة تعقيدات المجتمع.",
    },

    {
      id: "book-les-miserables",
      title: "البؤساء",
      author: "فيكتور هوغو",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "world-novels",
      subCategoryLabel: "الروايات العالمية",
      price: 46,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-008.png",
      fallback: "../assets/images/categories/novels.jpg",
      description:
        "رواية إنسانية خالدة تبرز الرحمة والعدالة والكرامة وسط التحولات.",
    },

    {
      id: "book-granada-trilogy-ar",
      title: "ثلاثية غرناطة",
      author: "رضوى عاشور",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "arabic-literature",
      subCategoryLabel: "الأدب العربي",
      price: 45,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-009.png",
      fallback: "../assets/images/categories/books.jpg",
      description:
        "عمل روائي عربي بارز يوثق الذاكرة والهوية والبيوت والناس في غرناطة.",
    },

    {
      id: "book-men-in-the-sun",
      title: "رجال في الشمس",
      author: "غسان كنفاني",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "arabic-literature",
      subCategoryLabel: "الأدب العربي",
      price: 26,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-010.png",
      fallback: "../assets/images/categories/books.jpg",
      description:
        "رواية عربية مكثفة ومؤثرة تتسم بالرمز العميق والصدق السردي.",
    },

    {
      id: "book-season-of-migration",
      title: "موسم الهجرة إلى الشمال",
      author: "الطيب صالح",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "arabic-literature",
      subCategoryLabel: "الأدب العربي",
      price: 30,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-011.png",
      fallback: "../assets/images/categories/books.jpg",
      description:
        "رواية عربية رائدة تتناول الهوية والاغتراب وحوار الشرق والغرب.",
    },

    {
      id: "book-returning-to-haifa",
      title: "عائد إلى حيفا",
      author: "غسان كنفاني",
      category: "books",
      categoryLabel: "الكتب والروايات",
      subCategory: "arabic-literature",
      subCategoryLabel: "الأدب العربي",
      price: 27,
      image: "../assets/images/MinWaraq_Images/Books/BOOK-012.png",
      fallback: "../assets/images/categories/books.jpg",
      description:
        "نص أدبي مؤثر يطرح أسئلة الذاكرة والانتماء ومعنى الوطن الحقيقي.",
    },

    // READING ACCESSORIES

    {
      id: "acc-daily-journal",
      title: "دفتر تدوين يومي",
      category: "accessories",
      categoryLabel: "مستلزمات القراءة",
      subCategory: "all",
      price: 22,
      image: "../assets/images/MinWaraq_Images/Reading_Accessories/ACC-001.png",
      fallback: "../assets/images/categories/notebooks.jpg",
      description:
        "دفتر يومي بورق كريمي ناعم لتسجيل تفاصيل اليوم وأفكارك الهادئة.",
    },

    {
      id: "acc-weekly-planner",
      title: "مفكرة أسبوعية",
      category: "accessories",
      categoryLabel: "مستلزمات القراءة",
      subCategory: "all",
      price: 25,
      image: "../assets/images/MinWaraq_Images/Reading_Accessories/ACC-002.png",
      fallback: "../assets/images/categories/notebooks.jpg",
      description:
        "مفكرة منظمة للأسبوع توازن بين المهام الدراسية والوقت الشخصي.",
    },

    {
      id: "acc-quotes-notebook",
      title: "دفتر اقتباسات",
      category: "accessories",
      categoryLabel: "مستلزمات القراءة",
      subCategory: "all",
      price: 20,
      image: "../assets/images/MinWaraq_Images/Reading_Accessories/ACC-003.png",
      fallback: "../assets/images/categories/notebooks.jpg",
      description:
        "دفتر مخصص لجمع الجمل والفقرات الملهمة أثناء القراءة.",
    },

    {
      id: "acc-magnetic-bookmark",
      title: "فاصل كتاب مغناطيسي",
      category: "accessories",
      categoryLabel: "مستلزمات القراءة",
      subCategory: "all",
      price: 12,
      image: "../assets/images/MinWaraq_Images/Reading_Accessories/ACC-004.png",
      fallback: "../assets/images/categories/bookmarks.jpg",
      description:
        "فاصل مغناطيسي يثبت على الصفحة بلطف دون أن ينزلق أو يتلف الورق.",
    },

    {
      id: "acc-metal-bookmark",
      title: "فاصل كتاب معدني",
      category: "accessories",
      categoryLabel: "مستلزمات القراءة",
      subCategory: "all",
      price: 15,
      image: "../assets/images/MinWaraq_Images/Reading_Accessories/ACC-005.png",
      fallback: "../assets/images/categories/bookmarks.jpg",
      description:
        "فاصل معدني رفيع بتصميم بسيط يرافق كتبك لفترات طويلة.",
    },

    {
      id: "acc-writing-pens-set",
      title: "مجموعة أقلام كتابة",
      category: "accessories",
      categoryLabel: "مستلزمات القراءة",
      subCategory: "all",
      price: 18,
      image: "../assets/images/MinWaraq_Images/Reading_Accessories/ACC-006.png",
      fallback: "../assets/images/categories/notebooks.jpg",
      description:
        "مجموعة أقلام كتابة سلسة ومريحة للدفاتر والملاحظات اليومية.",
    },

    {
      id: "acc-sticky-notes",
      title: "ملاحظات لاصقة للكتب",
      category: "accessories",
      categoryLabel: "مستلزمات القراءة",
      subCategory: "all",
      price: 13,
      image: "../assets/images/MinWaraq_Images/Reading_Accessories/ACC-007.png",
      fallback: "../assets/images/categories/notebooks.jpg",
      description:
        "أوراق لاصقة صغيرة لتظليل الأفكار وتدوين التعليقات دون كتابة على الكتاب.",
    },

    {
      id: "acc-reading-stickers",
      title: "ملصقات لتنظيم القراءة",
      category: "accessories",
      categoryLabel: "مستلزمات القراءة",
      subCategory: "all",
      price: 11,
      image: "../assets/images/MinWaraq_Images/Reading_Accessories/ACC-008.png",
      fallback: "../assets/images/categories/notebooks.jpg",
      description:
        "ملصقات هادئة لتنظيم قوائم الكتب وتتبع التقدم في القراءة.",
    },

    {
      id: "acc-tote-bag",
      title: "حقيبة قماشية لحمل الكتب",
      category: "accessories",
      categoryLabel: "مستلزمات القراءة",
      subCategory: "all",
      price: 35,
      image: "../assets/images/MinWaraq_Images/Reading_Accessories/ACC-009.png",
      fallback: "../assets/images/categories/notebooks.jpg",
      description:
        "حقيبة قماشية متينة وعملية لحمل الكتب والدفاتر أثناء التنقل.",
    },

    {
      id: "acc-reading-lamp",
      title: "مصباح قراءة صغير",
      category: "accessories",
      categoryLabel: "مستلزمات القراءة",
      subCategory: "all",
      price: 29,
      image: "../assets/images/MinWaraq_Images/Reading_Accessories/ACC-010.png",
      fallback: "../assets/images/categories/notebooks.jpg",
      description:
        "مصباح قراءة مدمج بإضاءة دافئة ومريحة للعين للقراءة المسائية.",
    },

    // LITERARY GIFTS

    {
      id: "gift-novel-lovers",
      title: "صندوق هدية لمحبي الروايات",
      category: "gifts",
      categoryLabel: "الهدايا الأدبية",
      subCategory: "all",
      price: 75,
      image: "../assets/images/MinWaraq_Images/Gift_Boxes/GIFT-001.png",
      fallback: "../assets/images/categories/gift-boxes.jpg",
      description:
        "هدية منسقة لعشاق الروايات تجمع بين القراءة والدفتر والفاصل.",
    },

    {
      id: "gift-book-and-notebook",
      title: "صندوق قراءة يحتوي على كتاب ودفتر",
      category: "gifts",
      categoryLabel: "الهدايا الأدبية",
      subCategory: "all",
      price: 82,
      image: "../assets/images/MinWaraq_Images/Gift_Boxes/GIFT-002.png",
      fallback: "../assets/images/categories/gift-boxes.jpg",
      description:
        "صندوق يجمع كتابًا مختارًا ودفترًا أنيقًا لتجربة قراءة وتدوين متكاملة.",
    },

    {
      id: "gift-graduation-box",
      title: "صندوق هدية للتخرج",
      category: "gifts",
      categoryLabel: "الهدايا الأدبية",
      subCategory: "all",
      price: 90,
      image: "../assets/images/MinWaraq_Images/Gift_Boxes/GIFT-003.png",
      fallback: "../assets/images/categories/gift-boxes.jpg",
      description:
        "هدية تذكارية راقية للخريجين لبداية مرحلة جديدة مليئة بالمعرفة.",
    },

    {
      id: "gift-writing-lovers",
      title: "صندوق هدية لمحبي الكتابة",
      category: "gifts",
      categoryLabel: "الهدايا الأدبية",
      subCategory: "all",
      price: 68,
      image: "../assets/images/MinWaraq_Images/Gift_Boxes/GIFT-004.png",
      fallback: "../assets/images/categories/gift-boxes.jpg",
      description:
        "مجموعة مختارة من الدفاتر والأقلام والبطاقات لمن يجد راحته في الكتابة.",
    },

    {
      id: "gift-complete-literary",
      title: "صندوق هدية أدبي متكامل",
      category: "gifts",
      categoryLabel: "الهدايا الأدبية",
      subCategory: "all",
      price: 105,
      image: "../assets/images/MinWaraq_Images/Gift_Boxes/GIFT-005.png",
      fallback: "../assets/images/categories/gift-boxes.jpg",
      description:
        "صندوق متكامل يجمع الكتب ومستلزمات القراءة والكتابة بلمسة ورقية مميزة.",
    },
  ];

  const FALLBACK_PRODUCTS = PRODUCTS;
  const API_BASE_URL = "http://127.0.0.1:8000";

  /* =================================
       LOAD PRODUCTS FROM API
  ================================= */
async function loadProductsFromAPI() {
  try {
    const response = await fetch(API_BASE_URL + "/products/");

    if (!response.ok) {
      throw new Error(
        "Products API request failed: " + response.status
      );
    }

    const data = await response.json();

    if (!Array.isArray(data)) {
      throw new Error("Invalid products response.");
    }

    const typeMap = {
      book: "books",
      novel: "books",
      notebook: "accessories",
      bookmark: "accessories",
      giftcard: "gifts",
      giftbox: "gifts",
    };

    // Book subcategories
    function getBookSubcategory(productName) {
      const name = normalizeText(productName);

      const subcategories = {
        heritage: [
          "الداء والدواء",
          "صيد الخاطر",
          "مقدمة ابن خلدون",
          "حي بن يقظان",
          "لأنك الله",
          "فاتتني الصلاة",
          "كليلة ودمنة",
          "قصص الأنبياء للأطفال",
        ],

        "world-novels": [
          "الجريمة والعقاب",
          "الإخوة كارامازوف",
          "البؤساء",
          "الحفرة",
          "حيوانات المزرعة",
          "هاري بوتر",
          "الخيميائي",
        ],

        "arabic-literature": [
          "ثلاثية غرناطة",
          "رجال في الشمس",
          "موسم الهجرة إلى الشمال",
        ],
      };

      for (const [category, titles] of Object.entries(subcategories)) {
        if (
          titles.some((title) =>
            name.includes(normalizeText(title))
          )
        ) {
          return category;
        }
      }

      return "all";
    }

    const subcategoryLabels = {
      heritage: "التراث والفكر الإسلامي",
      "world-novels": "الروايات العالمية",
      "arabic-literature": "الأدب العربي",
    };

    const productsFromAPI = data
      .filter((item) => item.IsActive !== false)
      .map((item) => {
        const category =
          typeMap[String(item.ProductType || "").toLowerCase()];

        if (!category) return null;

        const fallbackProduct = FALLBACK_PRODUCTS.find(
          (product) => product.category === category
        );

        const imageValue = item.ImageURL || "";

        const imageURL = imageValue
          ? imageValue.startsWith("http")
            ? imageValue
            : API_BASE_URL +
              (imageValue.startsWith("/") ? "" : "/") +
              imageValue
          : fallbackProduct
            ? fallbackProduct.image
            : "";

        const subCategory =
          category === "books"
            ? getBookSubcategory(item.ProductName || "")
            : "all";

        return {
          id: String(item.ProductID),
          title: item.ProductName || "",
          author: "",
          category,
          categoryLabel: fallbackProduct
            ? fallbackProduct.categoryLabel
            : "",
          subCategory,
          subCategoryLabel:
            subcategoryLabels[subCategory] || "",
          price: Number(item.Price) || 0,
          image: imageURL,
          fallback: fallbackProduct
            ? fallbackProduct.fallback
            : "",
          description: item.Description || "",
          stockQuantity: Number(item.StockQuantity) || 0,
        };
      })
      .filter(Boolean);

    if (productsFromAPI.length === 0) {
      throw new Error("No usable products returned.");
    }

    PRODUCTS = productsFromAPI;
    window.MW_PRODUCTS = PRODUCTS;

    console.info(
      "Min Waraq: API products loaded.",
      PRODUCTS.length
    );

  } catch (error) {
    console.warn(
      "Min Waraq: using fallback products.",
      error
    );

    PRODUCTS = FALLBACK_PRODUCTS;
    window.MW_PRODUCTS = PRODUCTS;
  }
}

  /* =================================
       PAGE STATE
  ================================= */

  const state = {
    search: "",
    category: "all",
    subCategory: "all",
    sort: "default",
  };

  /* =================================
       HTML ELEMENTS
  ================================= */

  const elements = {
    grid: document.getElementById("shopProductsGrid"),
    searchInput: document.getElementById("shopSearchInput"),
    tabs: document.getElementById("shopCategoryTabs"),
    subCategorySelect: document.getElementById(
      "bookSubcategorySelect"
    ),
    sortSelect: document.getElementById("shopSortSelect"),
    resetBtn: document.getElementById("shopResetBtn"),
    countLabel: document.getElementById("shopCountLabel"),
    activeLabel: document.getElementById("shopActiveFilterLabel"),
    toast: document.getElementById("shopToast"),
  };

  /* =================================
       TEXT NORMALIZATION
  ================================= */

  function normalizeText(text) {
    return String(text || "")
      .toLowerCase()
      .replace(/[\u064B-\u065F\u0670]/g, "")
      .replace(/\u0640/g, "")
      .replace(/[أإآ]/g, "ا")
      .replace(/ى/g, "ي")
      .trim();
  }

  /* =================================
       CART FUNCTIONS
  ================================= */

  function readCart() {
    try {
      const savedCart = JSON.parse(
        localStorage.getItem("minWaraqCart") || "[]"
      );

      return Array.isArray(savedCart) ? savedCart : [];

    } catch (error) {
      console.error("Cart reading error:", error);
      return [];
    }
  }

  async function refreshCartCount() {
    try {
      let cart;

      // Prefer the shared cart function.
      // It returns the active cart: API or local storage.
      if (typeof mwFetchCart === "function") {
        cart = await mwFetchCart();
      } else {
        cart = readCart();
      }

      const total = Array.isArray(cart)
        ? cart.reduce((sum, item) => {
            return sum + (
              Number(item.Quantity ?? item.qty) || 0
            );
          }, 0)
        : 0;

      document.querySelectorAll(".cart-count").forEach((badge) => {
        badge.textContent = total;
      });

    } catch (error) {
      console.error("Cart count update error:", error);

      // Local cart fallback if the shared request fails.
      const cart = readCart();

      const total = cart.reduce((sum, item) => {
        return sum + (
          Number(item.Quantity ?? item.qty) || 0
        );
      }, 0);

      document.querySelectorAll(".cart-count").forEach((badge) => {
        badge.textContent = total;
      });
    }
  }

  window.refreshShopCartCount = refreshCartCount;

  function showToast(message) {
    if (!elements.toast) return;

    elements.toast.textContent = message;
    elements.toast.classList.add("show");

    clearTimeout(elements.toast.timer);

    elements.toast.timer = setTimeout(() => {
      elements.toast.classList.remove("show");
    }, 2200);
  }

  async function addToCart(productId) {
    const product = PRODUCTS.find(
      (item) => String(item.id) === String(productId)
    );

    if (!product) return;

    // Check product availability when stock is known.
    if (
      product.stockQuantity !== undefined &&
      Number(product.stockQuantity) <= 0
    ) {
      showToast("هذا المنتج غير متوفر حاليًا.");
      return;
    }

    const isNumericID = /^\d+$/.test(String(product.id));

    try {
      // Database products must have numeric IDs.
      if (isNumericID) {
        if (typeof mwAddCartItem !== "function") {
          throw new Error(
            "Shared cart function mwAddCartItem is unavailable."
          );
        }

        await mwAddCartItem(product, 1);

        await refreshCartCount();

        showToast(
          `تمت إضافة "${product.title}" إلى السلة`
        );

        return;
      }

      // Fallback products have text IDs.
      // Do not send them to the database cart.
      if (
        typeof mwUseApiCart === "function" &&
        mwUseApiCart()
      ) {
        showToast(
          "هذا المنتج الاحتياطي غير متاح في السلة المرتبطة بالخادم."
        );
        return;
      }

      // Preserve local storage support for fallback products.
      const cart = readCart().map((item) => ({
        ProductID: String(item.ProductID ?? item.id),
        ProductName: item.ProductName ?? item.title ?? "",
        Description:
          item.Description ?? item.description ?? "",
        Price: Number(item.Price ?? item.price ?? 0),
        ImageURL: item.ImageURL ?? item.image ?? "",
        StockQuantity: Number(
          item.StockQuantity ?? item.stockQuantity ?? 10
        ),
        Quantity: Number(item.Quantity ?? item.qty ?? 1),
      }));

      const existingProduct = cart.find(
        (item) => item.ProductID === String(product.id)
      );

      if (existingProduct) {
        existingProduct.Quantity += 1;

      } else {
        cart.push({
          ProductID: String(product.id),
          ProductName: product.title,
          Description: product.description ?? "",
          Price: Number(product.price),
          ImageURL: product.image ?? "",
          StockQuantity: Number(product.stockQuantity ?? 10),
          Quantity: 1,
        });
      }

      localStorage.setItem(
        "minWaraqCart",
        JSON.stringify(cart)
      );

      await refreshCartCount();

      showToast(
        `تمت إضافة "${product.title}" إلى السلة`
      );

    } catch (error) {
      console.error("Cart addition error:", error);
      showToast("تعذّرت إضافة المنتج إلى السلة.");
    }
  }

  /* =================================
       FILTERS AND SORTING
  ================================= */

  function syncActiveTab() {
    if (!elements.tabs) return;

    elements.tabs
      .querySelectorAll(".shop-tab-btn")
      .forEach((button) => {
        const active =
          button.dataset.category === state.category;

        button.classList.toggle("active", active);
        button.setAttribute("aria-pressed", String(active));
      });
  }

  function syncSubcategory() {
    if (!elements.subCategorySelect) return;

    const showSubcategory = state.category === "books";

    elements.subCategorySelect.hidden = !showSubcategory;

    if (!showSubcategory) {
      state.subCategory = "all";
      elements.subCategorySelect.value = "all";
    }
  }

  function getFilteredProducts() {
    const searchTerm = normalizeText(state.search);

    let filteredProducts = PRODUCTS.filter((product) => {
      const matchesCategory =
        state.category === "all" ||
        product.category === state.category;

      const matchesSubcategory =
        state.category !== "books" ||
        state.subCategory === "all" ||
        product.subCategory === state.subCategory;

      const searchableContent = normalizeText(
        [
          product.title,
          product.author,
          product.description,
          product.categoryLabel,
          product.subCategoryLabel,
        ].join(" ")
      );

      const matchesSearch =
        !searchTerm ||
        searchableContent.includes(searchTerm);

      return (
        matchesCategory &&
        matchesSubcategory &&
        matchesSearch
      );
    });

    if (state.sort === "price-asc") {
      filteredProducts.sort(
        (a, b) => a.price - b.price
      );

    } else if (state.sort === "price-desc") {
      filteredProducts.sort(
        (a, b) => b.price - a.price
      );

    } else if (state.sort === "name-asc") {
      filteredProducts.sort(
        (a, b) => a.title.localeCompare(b.title, "ar")
      );
    }

    return filteredProducts;
  }

  /* =================================
       PRODUCT CARD
  ================================= */

  function createProductCard(product) {
    const detailsLink =
      `product-details.html?id=${encodeURIComponent(product.id)}`;

    const imageClass =
      product.category === "books"
        ? "product-thumb--book"
        : "";

    const authorHTML =
      product.category === "books" && product.author
        ? `<div class="product-author">تأليف: ${product.author}</div>`
        : "";

    const subcategoryHTML =
      product.category === "books" && product.subCategoryLabel
        ? `<span class="product-badge-sub">${product.subCategoryLabel}</span>`
        : "";

    const isOutOfStock =
      product.stockQuantity !== undefined &&
      Number(product.stockQuantity) <= 0;

    return `
      <article class="shop-product-card">

        <a
          href="${detailsLink}"
          class="product-thumb ${imageClass}"
          aria-label="عرض تفاصيل ${product.title}"
        >
          <img
            src="${product.image}"
            alt="${product.title}"
            loading="lazy"
            onerror="this.onerror=null; this.src='${product.fallback}';"
          >
        </a>

        <div class="product-content">

          <div class="product-badges">
            <span class="product-badge-cat">
              ${product.categoryLabel}
            </span>

            ${subcategoryHTML}
          </div>

          <h2 class="product-title">
            <a href="${detailsLink}">
              ${product.title}
            </a>
          </h2>

          ${authorHTML}

          <p class="product-desc">
            ${product.description}
          </p>

          <div class="product-footer">

            <span class="product-price">
              ${product.price} د.ل
            </span>

            <div class="product-actions">

              <a
                href="${detailsLink}"
                class="btn-details"
              >
                التفاصيل
              </a>

              <button
                type="button"
                class="btn-add-cart"
                data-add-id="${product.id}"
                ${isOutOfStock ? "disabled" : ""}
              >
                ${isOutOfStock ? "غير متوفر" : "أضف إلى السلة"}
              </button>

            </div>
          </div>
        </div>
      </article>
    `;
  }

  /* =================================
       RENDER PRODUCTS
  ================================= */

  function renderProducts() {
    if (!elements.grid) return;

    const products = getFilteredProducts();

    if (elements.countLabel) {
      elements.countLabel.textContent =
        `عرض ${products.length} من أصل ${PRODUCTS.length} منتجًا`;
    }

    if (elements.activeLabel) {
      const categoryNames = {
        all: "كل المنتجات",
        books: "الكتب والروايات",
        accessories: "مستلزمات القراءة",
        gifts: "الهدايا الأدبية",
      };

      let label =
        `الفئة: ${categoryNames[state.category]}`;

      if (
        state.category === "books" &&
        state.subCategory !== "all"
      ) {
        label +=
          ` • ${elements.subCategorySelect.selectedOptions[0].textContent}`;
      }

      if (state.search.trim()) {
        label += ` • البحث: "${state.search.trim()}"`;
      }

      elements.activeLabel.textContent = label;
    }

    if (products.length === 0) {
      elements.grid.innerHTML = `
        <div class="shop-empty-state">
          <p>
            لا توجد منتجات مطابقة لبحثك أو للفلاتر المختارة.
          </p>

          <button type="button" data-clear-filters>
            عرض كل المنتجات
          </button>
        </div>
      `;

      return;
    }

    elements.grid.innerHTML =
      products.map(createProductCard).join("");
  }

  /* =================================
       URL PARAMETERS
  ================================= */

  function readURLParameters() {
    const params = new URLSearchParams(
      window.location.search
    );

    state.search =
      params.get("q") || params.get("search") || "";

    if (elements.searchInput) {
      elements.searchInput.value = state.search;
    }

    const category = (
      params.get("category") ||
      params.get("cat") ||
      ""
    ).toLowerCase();

    const categoryMap = {
      books: "books",
      book: "books",
      novels: "books",

      accessories: "accessories",
      accessory: "accessories",
      notebooks: "accessories",
      bookmarks: "accessories",

      gifts: "gifts",
      gift: "gifts",

      all: "all",
    };

    if (categoryMap[category]) {
      state.category = categoryMap[category];
    }

    if (elements.subCategorySelect) {
      elements.subCategorySelect.value = "all";
    }
  }

  /* =================================
       UPDATE URL
  ================================= */

  function updateCategoryURL() {
    const url = new URL(window.location.href);

    url.searchParams.delete("cat");

    if (state.category === "all") {
      url.searchParams.delete("category");

    } else {
      url.searchParams.set(
        "category",
        state.category
      );
    }

    window.history.replaceState(
      {},
      "",
      url.pathname + url.search + url.hash
    );
  }

  /* =================================
       SCROLL TO PRODUCTS
  ================================= */

  function scrollToProducts() {
    if (!elements.grid) return;

    elements.grid.scrollIntoView({
      behavior: "smooth",
      block: "start",
    });
  }

  /* =================================
       RESET FILTERS
  ================================= */

  function resetFilters() {
    state.search = "";
    state.category = "all";
    state.subCategory = "all";
    state.sort = "default";

    if (elements.searchInput) {
      elements.searchInput.value = "";
    }

    if (elements.subCategorySelect) {
      elements.subCategorySelect.value = "all";
    }

    if (elements.sortSelect) {
      elements.sortSelect.value = "default";
    }

    const url = new URL(window.location.href);

    url.searchParams.delete("category");
    url.searchParams.delete("cat");
    url.searchParams.delete("q");
    url.searchParams.delete("search");

    window.history.replaceState(
      {},
      "",
      url.pathname
    );

    updatePage();
  }

  /* =================================
       UPDATE PAGE
  ================================= */

  function updatePage() {
    syncActiveTab();
    syncSubcategory();
    renderProducts();
  }

  /* =================================
       EVENTS
  ================================= */

  function bindEvents() {
    // Live search

    if (elements.searchInput) {
      elements.searchInput.addEventListener(
        "input",
        (event) => {
          state.search = event.target.value.trim();
          updatePage();
        }
      );
    }

    // Main categories

    if (elements.tabs) {
      elements.tabs.addEventListener(
        "click",
        function (event) {
          const button =
            event.target.closest(".shop-tab-btn");

          if (!button) return;

          state.category =
            button.dataset.category || "all";

          state.subCategory = "all";

          updateCategoryURL();
          updatePage();

          setTimeout(scrollToProducts, 100);
        }
      );
    }

    // Book subcategories

    if (elements.subCategorySelect) {
      elements.subCategorySelect.addEventListener(
        "change",
        function () {
          state.subCategory = this.value || "all";

          updatePage();

          setTimeout(scrollToProducts, 100);
        }
      );
    }

    // Sorting

    if (elements.sortSelect) {
      elements.sortSelect.addEventListener(
        "change",
        function () {
          state.sort = this.value || "default";
          updatePage();
        }
      );
    }

    // Reset filters

    if (elements.resetBtn) {
      elements.resetBtn.addEventListener(
        "click",
        resetFilters
      );
    }

    // Product buttons

    if (elements.grid) {
      elements.grid.addEventListener(
        "click",
        function (event) {
          const addButton =
            event.target.closest("[data-add-id]");

          if (addButton) {
            addToCart(addButton.dataset.addId);
            return;
          }

          const clearButton =
            event.target.closest("[data-clear-filters]");

          if (clearButton) {
            resetFilters();
          }
        }
      );
    }
  }

   /* =================================
       INITIALIZE
  ================================= */

  async function initializeShop() {
    readURLParameters();

    bindEvents();

    // Load products from the database API.
    await loadProductsFromAPI();

    // Display products after loading.
    updatePage();

    // Update cart count.
    await refreshCartCount();

    // Automatically show products when arriving
    // from a category link in the navbar.

    const params = new URLSearchParams(
      window.location.search
    );

    if (
      params.has("category") ||
      params.has("cat") ||
      params.has("q") ||
      params.has("search")
    ) {
      setTimeout(scrollToProducts, 250);
    }
  }

  // Make products available globally.
  window.MW_PRODUCTS = PRODUCTS;

  // Initialize only on pages containing the shop grid.
  if (elements.grid) {
    if (document.readyState === "loading") {
      document.addEventListener(
        "DOMContentLoaded",
        initializeShop
      );
    } else {
      initializeShop();
    }
  }

})();