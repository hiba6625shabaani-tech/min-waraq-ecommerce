document.addEventListener("DOMContentLoaded", () => {

    const registerForm = document.getElementById("registerForm");
    const fullNameInput = document.getElementById("fullName");
    const emailInput = document.getElementById("email");
    const phoneInput = document.getElementById("phone");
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

    // Registration
    registerForm.addEventListener("submit", async (event) => {

        event.preventDefault();

        authMessage.textContent = "";
        authMessage.className = "auth-message";

        const fullName = fullNameInput.value.trim();
        const email = emailInput.value.trim();
        const phone = phoneInput.value.trim();
        const password = passwordInput.value;

        // Validate Full Name
        if (!fullName || fullName.length > 150) {
            showError("يرجى إدخال الاسم الكامل بشكل صحيح.");
            return;
        }

        // Validate Email
        const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        if (!emailPattern.test(email) || email.length > 254) {
            showError("يرجى إدخال بريد إلكتروني صحيح.");
            return;
        }

        // Validate Phone
        if (phone.length > 25) {
            showError("رقم الهاتف أطول من الحد المسموح.");
            return;
        }

        // Validate Password
        if (password.length < 8) {
            showError("يجب أن تتكون كلمة المرور من 8 أحرف على الأقل.");
            return;
        }

        const submitButton = registerForm.querySelector(
            'button[type="submit"]'
        );

        submitButton.disabled = true;
        submitButton.textContent = "جارٍ إنشاء الحساب...";

        try {

            const response = await fetch(
                `${API_BASE_URL}/users/register`,
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify({
                        FullName: fullName,
                        Email: email,
                        Phone: phone || null,
                        Password: password
                    })
                }
            );

            const data = await response.json();

            if (!response.ok) {

                if (response.status === 409) {
                    throw new Error(
                        "هذا البريد الإلكتروني مسجل بالفعل. جرّبي تسجيل الدخول."
                    );
                }

                let errorMessage = "تعذر إنشاء الحساب. حاولي مرة أخرى.";

                if (typeof data.detail === "string") {
                    errorMessage = data.detail;
                } else if (Array.isArray(data.detail)) {
                    errorMessage = data.detail
                        .map(error => error.msg)
                        .join("، ");
                }

                throw new Error(errorMessage);
            }

            authMessage.textContent =
                "تم إنشاء حسابك بنجاح! يمكنك الآن تسجيل الدخول.";

            authMessage.className = "auth-message success";

            submitButton.textContent = "تم إنشاء الحساب";
            submitButton.disabled = true;

        } catch (error) {

            authMessage.textContent =
                error.message === "Failed to fetch"
                    ? "تعذر الاتصال بالخادم. تأكدي من تشغيل Backend."
                    : error.message;

            authMessage.classList.add("error");

            submitButton.disabled = false;
            submitButton.textContent = "إنشاء الحساب";
        }

    });

    // Display Error Message
    function showError(message) {
        authMessage.textContent = message;
        authMessage.className = "auth-message error";
    }

});
