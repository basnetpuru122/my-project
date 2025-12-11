/**
 * Mobile & Tablet Responsive JavaScript
 * Handles mobile menu, touch interactions, and responsive features
 */

document.addEventListener('DOMContentLoaded', function() {
    
    // ========================================
    // MOBILE MENU TOGGLE
    // ========================================
    
    const mobileToggle = document.getElementById('mobileToggle');
    const navMenu = document.getElementById('navMenu');
    
    if (mobileToggle && navMenu) {
        mobileToggle.addEventListener('click', function() {
            navMenu.classList.toggle('active');
            mobileToggle.classList.toggle('active');
            document.body.classList.toggle('menu-open');
            
            // Change icon
            const icon = this.querySelector('i');
            if (icon) {
                if (navMenu.classList.contains('active')) {
                    icon.classList.remove('fa-bars');
                    icon.classList.add('fa-times');
                } else {
                    icon.classList.remove('fa-times');
                    icon.classList.add('fa-bars');
                }
            }
        });
        
        // Close menu when clicking outside
        document.addEventListener('click', function(event) {
            if (!navMenu.contains(event.target) && 
                !mobileToggle.contains(event.target) && 
                navMenu.classList.contains('active')) {
                navMenu.classList.remove('active');
                mobileToggle.classList.remove('active');
                document.body.classList.remove('menu-open');
                
                const icon = mobileToggle.querySelector('i');
                if (icon) {
                    icon.classList.remove('fa-times');
                    icon.classList.add('fa-bars');
                }
            }
        });
        
        // Close menu when clicking on a link
        const navLinks = navMenu.querySelectorAll('a');
        navLinks.forEach(link => {
            link.addEventListener('click', function() {
                if (window.innerWidth <= 992) {
                    navMenu.classList.remove('active');
                    mobileToggle.classList.remove('active');
                    document.body.classList.remove('menu-open');
                    
                    const icon = mobileToggle.querySelector('i');
                    if (icon) {
                        icon.classList.remove('fa-times');
                        icon.classList.add('fa-bars');
                    }
                }
            });
        });
    }
    
    // ========================================
    // TOUCH SWIPE DETECTION
    // ========================================
    
    let touchStartX = 0;
    let touchEndX = 0;
    
    function handleSwipe() {
        if (touchEndX < touchStartX - 50 && navMenu) {
            // Swipe left - close menu
            navMenu.classList.remove('active');
            mobileToggle.classList.remove('active');
            document.body.classList.remove('menu-open');
        }
        if (touchEndX > touchStartX + 50 && navMenu) {
            // Swipe right - open menu (only if near edge)
            if (touchStartX < 50) {
                navMenu.classList.add('active');
                mobileToggle.classList.add('active');
                document.body.classList.add('menu-open');
            }
        }
    }
    
    document.addEventListener('touchstart', e => {
        touchStartX = e.changedTouches[0].screenX;
    });
    
    document.addEventListener('touchend', e => {
        touchEndX = e.changedTouches[0].screenX;
        handleSwipe();
    });
    
    // ========================================
    // RESPONSIVE IMAGES (Lazy Loading)
    // ========================================
    
    if ('IntersectionObserver' in window) {
        const lazyImages = document.querySelectorAll('img[data-src]');
        
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.removeAttribute('data-src');
                    observer.unobserve(img);
                }
            });
        });
        
        lazyImages.forEach(img => imageObserver.observe(img));
    }
    
    // ========================================
    // SCROLL TO TOP BUTTON
    // ========================================
    
    const backToTop = document.getElementById('backToTop');
    
    if (backToTop) {
        window.addEventListener('scroll', function() {
            if (window.pageYOffset > 300) {
                backToTop.classList.add('show');
            } else {
                backToTop.classList.remove('show');
            }
        });
        
        backToTop.addEventListener('click', function() {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    }
    
    // ========================================
    // STICKY HEADER ON SCROLL (Mobile)
    // ========================================
    
    const header = document.querySelector('.header');
    let lastScrollTop = 0;
    
    window.addEventListener('scroll', function() {
        const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
        
        if (window.innerWidth <= 768) {
            if (scrollTop > lastScrollTop && scrollTop > 100) {
                // Scrolling down
                header.style.transform = 'translateY(-100%)';
            } else {
                // Scrolling up
                header.style.transform = 'translateY(0)';
            }
        }
        
        lastScrollTop = scrollTop;
    });
    
    // ========================================
    // TOUCH-FRIENDLY DROPDOWNS
    // ========================================
    
    const dropdowns = document.querySelectorAll('.dropdown');
    
    dropdowns.forEach(dropdown => {
        const dropbtn = dropdown.querySelector('.dropbtn');
        
        if (dropbtn && window.innerWidth <= 992) {
            dropbtn.addEventListener('click', function(e) {
                e.preventDefault();
                
                // Close other dropdowns
                dropdowns.forEach(otherDropdown => {
                    if (otherDropdown !== dropdown) {
                        otherDropdown.classList.remove('active');
                    }
                });
                
                // Toggle current dropdown
                dropdown.classList.toggle('active');
            });
        }
    });
    
    // ========================================
    // FORM INPUT ENHANCEMENTS FOR MOBILE
    // ========================================
    
    const inputs = document.querySelectorAll('input, textarea, select');
    
    inputs.forEach(input => {
        // Add focus class to parent for better styling
        input.addEventListener('focus', function() {
            this.parentElement.classList.add('input-focused');
        });
        
        input.addEventListener('blur', function() {
            this.parentElement.classList.remove('input-focused');
        });
        
        // Prevent zoom on iOS when focusing on input
        if (/iPhone|iPad|iPod/i.test(navigator.userAgent)) {
            input.addEventListener('focus', function() {
                if (parseFloat(window.getComputedStyle(this).fontSize) < 16) {
                    this.style.fontSize = '16px';
                }
            });
        }
    });
    
    // ========================================
    // RESPONSIVE TABLES
    // ========================================
    
    const tables = document.querySelectorAll('table');
    
    tables.forEach(table => {
        if (!table.classList.contains('no-responsive')) {
            // Wrap table in responsive container
            if (!table.parentElement.classList.contains('responsive-table')) {
                const wrapper = document.createElement('div');
                wrapper.className = 'responsive-table';
                table.parentNode.insertBefore(wrapper, table);
                wrapper.appendChild(table);
            }
            
            // Add data-label to cells for mobile view
            const headers = table.querySelectorAll('th');
            const rows = table.querySelectorAll('tbody tr');
            
            rows.forEach(row => {
                const cells = row.querySelectorAll('td');
                cells.forEach((cell, index) => {
                    if (headers[index]) {
                        cell.setAttribute('data-label', headers[index].textContent);
                    }
                });
            });
        }
    });
    
    // ========================================
    // VIEWPORT HEIGHT FIX FOR MOBILE
    // ========================================
    
    function setVHProperty() {
        const vh = window.innerHeight * 0.01;
        document.documentElement.style.setProperty('--vh', `${vh}px`);
    }
    
    setVHProperty();
    window.addEventListener('resize', setVHProperty);
    window.addEventListener('orientationchange', setVHProperty);
    
    // ========================================
    // PREVENT DOUBLE TAP ZOOM ON BUTTONS
    // ========================================
    
    const buttons = document.querySelectorAll('button, a.btn');
    
    buttons.forEach(button => {
        button.addEventListener('touchend', function(e) {
            e.preventDefault();
            this.click();
        });
    });
    
    // ========================================
    // IMAGE GALLERY SWIPE (If exists)
    // ========================================
    
    const galleries = document.querySelectorAll('.image-gallery, .product-images');
    
    galleries.forEach(gallery => {
        let startX = 0;
        let currentX = 0;
        let isDragging = false;
        
        gallery.addEventListener('touchstart', function(e) {
            startX = e.touches[0].clientX;
            isDragging = true;
        });
        
        gallery.addEventListener('touchmove', function(e) {
            if (!isDragging) return;
            currentX = e.touches[0].clientX;
        });
        
        gallery.addEventListener('touchend', function(e) {
            if (!isDragging) return;
            isDragging = false;
            
            const diff = startX - currentX;
            
            if (Math.abs(diff) > 50) {
                if (diff > 0) {
                    // Swipe left - next image
                    const nextBtn = gallery.querySelector('.next-btn');
                    if (nextBtn) nextBtn.click();
                } else {
                    // Swipe right - previous image
                    const prevBtn = gallery.querySelector('.prev-btn');
                    if (prevBtn) prevBtn.click();
                }
            }
        });
    });
    
    // ========================================
    // DETECT NETWORK CONNECTION
    // ========================================
    
    function updateOnlineStatus() {
        const status = navigator.onLine ? 'online' : 'offline';
        document.body.classList.toggle('offline', !navigator.onLine);
        
        if (!navigator.onLine) {
            showNotification('No internet connection', 'warning');
        }
    }
    
    window.addEventListener('online', updateOnlineStatus);
    window.addEventListener('offline', updateOnlineStatus);
    
    // ========================================
    // SHOW NOTIFICATION
    // ========================================
    
    function showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `mobile-notification ${type}`;
        notification.textContent = message;
        notification.style.cssText = `
            position: fixed;
            bottom: 20px;
            left: 50%;
            transform: translateX(-50%);
            background: ${type === 'warning' ? '#FFD700' : '#28a745'};
            color: ${type === 'warning' ? '#333' : 'white'};
            padding: 15px 25px;
            border-radius: 8px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
            z-index: 9999;
            animation: slideUp 0.3s ease;
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.style.animation = 'slideDown 0.3s ease';
            setTimeout(() => notification.remove(), 300);
        }, 3000);
    }
    
    // ========================================
    // ORIENTATION CHANGE HANDLER
    // ========================================
    
    window.addEventListener('orientationchange', function() {
        // Close mobile menu on orientation change
        if (navMenu) {
            navMenu.classList.remove('active');
            if (mobileToggle) mobileToggle.classList.remove('active');
            document.body.classList.remove('menu-open');
        }
        
        // Reload images if needed
        setTimeout(() => {
            window.dispatchEvent(new Event('resize'));
        }, 200);
    });
    
    // ========================================
    // PULL TO REFRESH (Experimental)
    // ========================================
    
    let pullStartY = 0;
    let pullMoveY = 0;
    const pullThreshold = 100;
    
    document.addEventListener('touchstart', function(e) {
        if (window.pageYOffset === 0) {
            pullStartY = e.touches[0].screenY;
        }
    });
    
    document.addEventListener('touchmove', function(e) {
        if (window.pageYOffset === 0 && pullStartY > 0) {
            pullMoveY = e.touches[0].screenY;
            
            if (pullMoveY - pullStartY > pullThreshold) {
                // Show pull to refresh indicator
                document.body.classList.add('pull-to-refresh');
            }
        }
    });
    
    document.addEventListener('touchend', function(e) {
        if (pullMoveY - pullStartY > pullThreshold) {
            location.reload();
        }
        
        document.body.classList.remove('pull-to-refresh');
        pullStartY = 0;
        pullMoveY = 0;
    });
    
    // ========================================
    // CONSOLE LOG FOR DEBUGGING
    // ========================================
    
    console.log('Mobile responsive features loaded successfully!');
    console.log('Screen width:', window.innerWidth);
    console.log('Device:', /iPhone|iPad|iPod/i.test(navigator.userAgent) ? 'iOS' : 
                          /Android/i.test(navigator.userAgent) ? 'Android' : 'Desktop');
});

// ========================================
// ANIMATIONS KEYFRAMES (Inject into DOM)
// ========================================

const style = document.createElement('style');
style.textContent = `
    @keyframes slideUp {
        from {
            transform: translateX(-50%) translateY(100%);
            opacity: 0;
        }
        to {
            transform: translateX(-50%) translateY(0);
            opacity: 1;
        }
    }
    
    @keyframes slideDown {
        from {
            transform: translateX(-50%) translateY(0);
            opacity: 1;
        }
        to {
            transform: translateX(-50%) translateY(100%);
            opacity: 0;
        }
    }
    
    .pull-to-refresh::before {
        content: '↓ Pull to refresh';
        position: fixed;
        top: 10px;
        left: 50%;
        transform: translateX(-50%);
        background: #28a745;
        color: white;
        padding: 10px 20px;
        border-radius: 20px;
        z-index: 9999;
        animation: bounce 0.5s infinite;
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateX(-50%) translateY(0); }
        50% { transform: translateX(-50%) translateY(10px); }
    }
`;

document.head.appendChild(style);
