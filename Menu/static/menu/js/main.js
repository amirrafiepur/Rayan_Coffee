document.addEventListener("DOMContentLoaded", () => {
    // Navbar shrink on scroll
    const navbar = document.getElementById("navbar");
    window.addEventListener("scroll", () => {
        navbar.classList.toggle("scrolled", window.scrollY > 40);
    });

    // Mobile nav toggle
    const toggle = document.getElementById("navToggle");
    const links = document.querySelector(".navbar-links");
    if (toggle && links) {
        toggle.addEventListener("click", () => {
            links.classList.toggle("open");
        });
    }

    // Scroll-reveal for menu category cards
    const items = document.querySelectorAll(".menu-category");
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = 1;
                entry.target.style.transform = "translateY(0)";
            }
        });
    }, { threshold: 0.15 });

    items.forEach(item => {
        item.style.opacity = 0;
        item.style.transform = "translateY(20px)";
        item.style.transition = "opacity .6s ease, transform .6s ease";
        observer.observe(item);
    });
});
