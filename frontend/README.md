# MIN WARAQ | Frontend

**Arabic-First Literary E-Commerce Interface**

## 1. Overview

The MIN WARAQ frontend is the user-facing part of an academic e-commerce application focused on books, reading accessories, and literary gifts.

It provides an Arabic-first, right-to-left (RTL) browsing and shopping experience, with shared interface components and JavaScript-based interactions.

## 2. Technologies

- HTML5
- Tailwind CSS
- JavaScript
- Fetch API
- LocalStorage

## 3. Design Identity

The interface follows a warm, minimal editorial visual identity inspired by books and printed materials.

### Color Palette

| Color | HEX |
|---|---|
| Background | `#F8F5EF` |
| Beige | `#EDE6DA` |
| Olive Green | `#65745B` |
| Dark Brown | `#403A33` |
| Warm Clay | `#B78368` |
| White | `#FFFFFF` |

### Typography

- Arabic: Alexandria
- English headings: Cormorant Garamond

### Interface Direction

- Arabic-first content.
- Right-to-left page layout.
- Consistent navigation and footer.
- Warm neutral backgrounds and muted natural colors.
- Clear typography and restrained visual elements.

## 4. Project Structure

```text
frontend/
├── assets/
│   └── images/
│       ├── categories/
│       ├── MinWaraq_Images/
│       │   ├── Books/
│       │   ├── Gift_Boxes/
│       │   └── Reading_Accessories/
│       └── products/
├── components/
│   ├── navbar.html
│   └── footer.html
├── css/
│   ├── auth.css
│   ├── commerce-pages.css
│   ├── info-pages.css
│   ├── shop-page.css
│   └── style.css
├── js/
│   ├── auth/
│   │   ├── login.js
│   │   └── register.js
│   ├── about.js
│   ├── cart.js
│   ├── checkout.js
│   ├── commerce-common.js
│   ├── main.js
│   ├── product-details.js
│   └── shop.js
├── pages/
│   ├── about.html
│   ├── cart.html
│   ├── checkout.html
│   ├── contact.html
│   ├── login.html
│   ├── privacy.html
│   ├── product-details.html
│   ├── register.html
│   ├── shop.html
│   └── terms.html
├── index.html
└── README.md
```

## 5. Application Pages

| Page | Description |
|---|---|
| `index.html` | Homepage and main store introduction |
| `pages/shop.html` | Product browsing and filtering |
| `pages/product-details.html` | Product information |
| `pages/cart.html` | Shopping cart interface |
| `pages/checkout.html` | Checkout interface |
| `pages/login.html` | User login |
| `pages/register.html` | User registration |
| `pages/about.html` | About the project |
| `pages/contact.html` | Contact information |
| `pages/privacy.html` | Privacy policy |
| `pages/terms.html` | Terms and conditions |

## 6. Shared Components

The application uses reusable HTML components:

- `components/navbar.html`
- `components/footer.html`

These components are loaded dynamically through `commerce-common.js`.

This approach helps maintain a consistent navigation and footer across the application.

## 7. JavaScript Modules

| File | Responsibility |
|---|---|
| `main.js` | Homepage interactions |
| `about.js` | About page interactions |
| `commerce-common.js` | Shared commerce utilities, API configuration, and component loading |
| `shop.js` | Product listing and shop interactions |
| `product-details.js` | Product details interactions |
| `cart.js` | Shopping cart behavior |
| `checkout.js` | Checkout and demo-order behavior |
| `auth/login.js` | Login form and authentication |
| `auth/register.js` | Registration form |

## 8. Backend API Communication

The frontend communicates with the FastAPI backend through HTTP requests using the Fetch API.

The local development API base URL is:

`http://127.0.0.1:8000`

Authentication endpoints include:

- `POST /users/register`
- `POST /users/login`

After successful login, the returned JWT is stored in browser LocalStorage under:

`access_token`

The frontend currently uses LocalStorage for selected demonstration data, including:

- `minWaraqCart`
- `minWaraqDemoOrders`

## 9. Shopping Cart and Checkout Status

The shopping cart and checkout interfaces are implemented, but their current behavior should be distinguished from complete backend integration.

- The shopping cart currently uses local browser storage.
- Checkout can create a local demonstration order.
- Demo orders are stored locally under `minWaraqDemoOrders`.
- The checkout demonstration does not submit the order to the backend.

These limitations are documented to distinguish implemented interface behavior from completed server-side commerce operations.

## 10. Running the Frontend

From the project root, open a terminal and run:

```powershell
cd frontend
python -m http.server 5501
```

Open the application in a browser:

`http://127.0.0.1:5501`

For backend-connected functionality, the FastAPI server must also be running.

## 11. Development Notes

- Keep the Arabic RTL layout consistent across all pages.
- Reuse shared components whenever possible.
- Follow the approved color palette and typography.
- Keep JavaScript responsibilities organized by module.
- Avoid unnecessary duplication of shared functionality.
- Verify frontend behavior against the actual backend implementation before documenting new integrations.