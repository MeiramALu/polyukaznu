document.addEventListener('DOMContentLoaded', function () {
    // Плавный скролл
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });

    // Инициализация AOS (анимации при скролле)
    AOS.init({
        duration: 800,
        once: true,
        offset: 50,
    });

    // Слайдер для новостей
    new Swiper('.news-slider', {
        loop: false,
        slidesPerView: 1,
        spaceBetween: 24,
        pagination: {
            el: '.swiper-pagination',
            clickable: true,
        },
        breakpoints: {
            640: { slidesPerView: 2 },
            1024: { slidesPerView: 4 },
        }
    });

    // Слайдер для партнеров
    new Swiper('.partners-slider', {
        loop: true,
        slidesPerView: 2,
        spaceBetween: 24,
         pagination: {
            el: '.swiper-pagination',
            clickable: true,
        },
        autoplay: {
            delay: 4000,
            disableOnInteraction: false,
        },
        breakpoints: {
            640: { slidesPerView: 3 },
            768: { slidesPerView: 4 },
            1024: { slidesPerView: 5 },
        }
    });

    // Анимированный счетчик
    const counters = document.querySelectorAll('.counter');
    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const counter = entry.target;
                const target = +counter.getAttribute('data-target');
                let count = 0;
                const speed = 100;
                const inc = target / speed;

                const updateCount = () => {
                    if (count < target) {
                        count += inc;
                        counter.innerText = Math.ceil(count).toLocaleString('ru-RU');
                        setTimeout(updateCount, 15);
                    } else {
                        counter.innerText = target.toLocaleString('ru-RU');
                    }
                };
                updateCount();
                observer.unobserve(counter);
            }
        });
    }, { threshold: 0.5 });
    counters.forEach(counter => observer.observe(counter));

    // Инициализация Галереи
    const gallery = document.getElementById('lightgallery');
    if (gallery) {
        lightGallery(gallery, {
            plugins: [lgThumbnail],
            selector: '.gallery-item',
            speed: 500,
            download: false,
        });
    }
});

