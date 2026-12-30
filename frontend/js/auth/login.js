document.addEventListener("DOMContentLoaded", () => {

    const loginForm = document.getElementById("loginForm");
    const emailInput = document.getElementById("email");
    const passwordInput = document.getElementById("password");
    const togglePassword = document.getElementById("togglePassword");
    const authMessage = document.getElementById("authMessage");

    const API_BASE_URL = "http://127.0.0.1:8000";

    // Show / Hide Password
    togglePassword.addEventListener("click", () => {

        const isPassword = passwordInput.type === "password";

        passwordInput.type = isPassword ? "text" : "password";

        togglePassword.textContent = isPassword ? "إخفاء" : "إظهار";

        togglePassword.setAttribute(
            "aria-label",
            isPassword ? "إخفاء كلمة المرور" : "إظهار كلمة المرور"
        );
    });

    // Login
    loginForm.addEventListener("submit", async (event) => {

        event.preventDefault();

        authMessage.textContent = "";
        authMessage.className = "auth-message";

        const email = emailInput.value.trim();
        const password = passwordInput.value;

        const submitButton = loginForm.querySelector(
            'button[type="submit"]'
        );

        submitButton.disabled = true;
        submitButton.textContent = "جارٍ تسجيل الدخول...";

        try {

            const response = await fetch(
                `${API_BASE_URL}/users/login`,
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify({
                        Email: email,
                        Password: password
                    })
                }
            );

            const data = await response.json();

            if (!response.ok) {

                if (response.status === 401) {
                    throw new Error("البريد الإلكتروني أو كلمة المرور غير صحيحة.");
                }

                if (response.status === 403) {
                    throw new Error("هذا الحساب غير نشط حاليًا.");
                }

                throw new Error(
                    data.detail || "تعذر تسجيل الدخول. حاول مرة أخرى."
                );
            }

            if (!data.access_token) {
                throw new Error("لم يستلم المتجر رمز المصادقة من الخادم.");
            }

            // Save Authentication Token
            localStorage.setItem(
                "access_token",
                data.access_token
            );

            // Sync Local Cart with Account Cart
            await mwSyncLocalCartToAccount();

            // Redirect to Store
            window.location.href = "../index.html";

        } catch (error) {

            authMessage.textContent =
                error.message === "Failed to fetch"
                    ? "تعذر الاتصال بالخادم. تأكدي من تشغيل Backend."
                    : error.message;

            authMessage.classList.add("error");

        } finally {

            submitButton.disabled = false;
            submitButton.textContent = "تسجيل الدخول";
        }

    });

});
