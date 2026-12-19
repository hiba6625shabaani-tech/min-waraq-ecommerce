/* =========================================
   MIN WARAQ - ABOUT PAGE INTERACTIONS
========================================= */

document.addEventListener("DOMContentLoaded", () => {

    const reduceMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;

    /* =====================================
       1. SCROLL REVEAL
    ===================================== */

    const revealElements = document.querySelectorAll("[data-reveal]");

    if (!("IntersectionObserver" in window) || reduceMotion) {

        revealElements.forEach(element => {
            element.classList.add("is-visible");
        });

    } else {

        const revealObserver = new IntersectionObserver(
            (entries, observer) => {

                entries.forEach(entry => {

                    if (entry.isIntersecting) {

                        entry.target.classList.add("is-visible");
                        observer.unobserve(entry.target);

                    }

                });

            },
            {
                threshold: 0.12,
                rootMargin: "0px 0px -50px 0px"
            }
        );

        revealElements.forEach(element => {
            revealObserver.observe(element);
        });

    }

    document.documentElement.classList.add("reveal-ready");


    /* =====================================
       2. INTERACTIVE CARD MOVEMENT
    ===================================== */

    if (!reduceMotion && window.matchMedia(
        "(hover: hover) and (pointer: fine)"
    ).matches) {

        const interactiveCards = document.querySelectorAll(
            ".belief-item, .world-category"
        );

        interactiveCards.forEach(card => {

            card.addEventListener("pointermove", event => {

                const rect = card.getBoundingClientRect();

                const x = event.clientX - rect.left;
                const y = event.clientY - rect.top;

                const centerX = rect.width / 2;
                const centerY = rect.height / 2;

                const rotateY = ((x - centerX) / centerX) * 4;
                const rotateX = ((centerY - y) / centerY) * 4;

                card.style.setProperty("--pointer-x", `${x}px`);
                card.style.setProperty("--pointer-y", `${y}px`);

                card.style.setProperty("--rotate-x", `${rotateX}deg`);
                card.style.setProperty("--rotate-y", `${rotateY}deg`);

            });

            card.addEventListener("pointerleave", () => {

                card.style.setProperty("--rotate-x", "0deg");
                card.style.setProperty("--rotate-y", "0deg");

                card.style.setProperty("--pointer-x", "50%");
                card.style.setProperty("--pointer-y", "50%");

            });

        });

    }


    /* =====================================
       3. SCROLL PARALLAX
    ===================================== */

    if (!reduceMotion) {

        const parallaxElements = [

            {
                element: document.querySelector(".story-background-number"),
                speed: 0.12
            },

            {
                element: document.querySelector(".story-ornament"),
                speed: -0.08
            },

            {
                element: document.querySelector(".closing-ornament"),
                speed: 0.10
            }

        ].filter(item => item.element);

        let ticking = false;

        function updateParallax() {

            const viewportHeight = window.innerHeight;

            parallaxElements.forEach(item => {

                const rect = item.element.getBoundingClientRect();

                const distance =
                    rect.top + rect.height / 2 - viewportHeight / 2;

                const movement = distance * item.speed * -1;

                item.element.style.setProperty(
                    "--parallax-y",
                    `${movement}px`
                );

            });

            ticking = false;

        }

        window.addEventListener("scroll", () => {

            if (!ticking) {

                window.requestAnimationFrame(updateParallax);
                ticking = true;

            }

        }, { passive: true });

        updateParallax();

    }

});