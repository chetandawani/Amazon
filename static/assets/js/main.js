/**
* Template Name: Tempo
* Template URL: https://bootstrapmade.com/tempo-free-onepage-bootstrap-theme/
* Updated: Aug 07 2024 with Bootstrap v5.3.3
* Author: BootstrapMade.com
* License: https://bootstrapmade.com/license/
*/

(function() {
  "use strict";

  /**
   * Apply .scrolled class to the body as the page is scrolled down
   */
  function toggleScrolled() {
    let selectBody = document.querySelector('body');
    let selectHeader = document.querySelector('#header');
    if (!selectHeader.classList.contains('scroll-up-sticky') && !selectHeader.classList.contains('sticky-top') && !selectHeader.classList.contains('fixed-top')) return;
    window.scrollY > 100 ? selectBody.classList.add('scrolled') : selectBody.classList.remove('scrolled');
  }

  document.addEventListener('scroll', toggleScrolled);
  window.addEventListener('load', toggleScrolled);

  /**
   * Mobile nav toggle
   */
  let mobileNavToggleBtn = document.querySelector('.mobile-nav-toggle');

  function mobileNavToogle() {
    document.querySelector('body').classList.toggle('mobile-nav-active');
    mobileNavToggleBtn.classList.toggle('bi-list');
    mobileNavToggleBtn.classList.toggle('bi-x');
  }
  // mobileNavToggleBtn.addEventListener('click', mobileNavToogle);

  /**
   * Hide mobile nav on same-page/hash links
   */
  document.querySelectorAll('#navmenu a').forEach(navmenu => {
    navmenu.addEventListener('click', () => {
      if (document.querySelector('.mobile-nav-active')) {
        mobileNavToogle();
      }
    });

  });

  /**
   * Toggle mobile nav dropdowns
   */
  document.querySelectorAll('.navmenu .toggle-dropdown').forEach(navmenu => {
    navmenu.addEventListener('click', function(e) {
      e.preventDefault();
      this.parentNode.classList.toggle('active');
      this.parentNode.nextElementSibling.classList.toggle('dropdown-active');
      e.stopImmediatePropagation();
    });
  });

  /**
   * Preloader
   */
  let preloader = document.querySelector('#preloader');
  if (preloader) {
    window.addEventListener('load', () => {
      preloader.remove();
    });
  }

  /**
   * Scroll top button
   */
  // let scrollTop = document.querySelector('.scroll-top');

  // function toggleScrollTop() {
  //   if (scrollTop) {
  //     window.scrollY > 100 ? scrollTop.classList.add('active') : scrollTop.classList.remove('active');
  //   }
  // }
  // scrollTop.addEventListener('click', (e) => {
  //   e.preventDefault();
  //   window.scrollTo({
  //     top: 0,
  //     behavior: 'smooth'
  //   });
  // });

  // window.addEventListener('load', toggleScrollTop);
  // document.addEventListener('scroll', toggleScrollTop);

  /**
   * Animation on scroll function and init
   */
  function aosInit() {
    AOS.init({
      duration: 600,
      easing: 'ease-in-out',
      once: true,
      mirror: false
    });
  }
  window.addEventListener('load', aosInit);

  /**
   * Initiate glightbox
   */
  let glightbox = GLightbox({
    selector: '.glightbox'
  });

  /**
   * Init isotope layout and filters
   */
  document.querySelectorAll('.isotope-layout').forEach(function(isotopeItem) {
    let layout = isotopeItem.getAttribute('data-layout') ?? 'masonry';
    let filter = isotopeItem.getAttribute('data-default-filter') ?? '*';
    let sort = isotopeItem.getAttribute('data-sort') ?? 'original-order';

    let initIsotope;
    imagesLoaded(isotopeItem.querySelector('.isotope-container'), function() {
      initIsotope = new Isotope(isotopeItem.querySelector('.isotope-container'), {
        itemSelector: '.isotope-item',
        layoutMode: layout,
        filter: filter,
        sortBy: sort
      });
    });

    isotopeItem.querySelectorAll('.Shead li').forEach(function(filters) {
      filters.addEventListener('click', function() {
        isotopeItem.querySelector('.Shead .filter-active').classList.remove('filter-active');
        this.classList.add('filter-active');
        initIsotope.arrange({
          filter: this.getAttribute('data-filter')
        });
        if (typeof aosInit === 'function') {
          aosInit();
        }
      }, false);
    });

  });

  /**
   * Frequently Asked Questions Toggle
   */
  document.querySelectorAll('.faq-item h3, .faq-item .faq-toggle').forEach((faqItem) => {
    faqItem.addEventListener('click', () => {
      faqItem.parentNode.classList.toggle('faq-active');
    });
  });

  /**
   * Init swiper sliders
   */
  function initSwiper() {
    document.querySelectorAll(".init-swiper").forEach(function(swiperElement) {
      let config = JSON.parse(
        swiperElement.querySelector(".swiper-config").innerHTML.trim()
      );

      if (swiperElement.classList.contains("swiper-tab")) {
        initSwiperWithCustomPagination(swiperElement, config);
      } else {
        new Swiper(swiperElement, config);
      }
    });
  }

  window.addEventListener("load", initSwiper);

  /**
   * Correct scrolling position upon page load for URLs containing hash links.
   */
  window.addEventListener('load', function(e) {
    if (window.location.hash) {
      if (document.querySelector(window.location.hash)) {
        setTimeout(() => {
          let section = document.querySelector(window.location.hash);
          let scrollMarginTop = getComputedStyle(section).scrollMarginTop;
          window.scrollTo({
            top: section.offsetTop - parseInt(scrollMarginTop),
            behavior: 'smooth'
          });
        }, 100);
      }
    }
  });

  /**
   * Navmenu Scrollspy
   */
  let navmenulinks = document.querySelectorAll('.navmenu a');

  function navmenuScrollspy() {
    navmenulinks.forEach(navmenulink => {
      if (!navmenulink.hash) return;
      let section = document.querySelector(navmenulink.hash);
      if (!section) return;
      let position = window.scrollY + 200;
      if (position >= section.offsetTop && position <= (section.offsetTop + section.offsetHeight)) {
        document.querySelectorAll('.navmenu a.active').forEach(link => link.classList.remove('active'));
        navmenulink.classList.add('active');
      } else {
        navmenulink.classList.remove('active');
      }
    })
  }
  window.addEventListener('load', navmenuScrollspy);
  document.addEventListener('scroll', navmenuScrollspy);

})();
// /////////////////////////////////////////////////Products //////////////////////////////////////////

// *********************************************CART FUNCTIONALITY******************************


// if(localStorage.getItem('cart')== null ){
//   var cart = {};
// } else{
//   cart = JSON.parse(localStorageB.getItem('cart'));
//   updateCart();
// }
// //add or Increment code

// $('.divpr').on('click','button.cart',function() {
//   var idstr=this.id.toString();
//   console.log(idstr)  //doubt ;
  
//   if(cart[idstr]!= undefined){
//     qty=cart[idstr][0];
//   }else {
//     qty = 1;
//     name = document.getElementById('name' + idstr).innerHTML;
//     price = document.getElementById('price' + idstr).innerHTML;
//     cart[idstr] = [qty, name, price];

//   }
//   updateCart(cart);

//   localStorage.setItem('cart',JSON.stringify(cart));
//   document.getElementById('cart').innerHTML = Object.keys(cart).length;
//   console.log(Object.keys(cart).length)
//   document.getElementById("popcart").click();
// });
// // Add pop over to cart 

// $('#popcart').popover();

// updatePopover(cart);
// function updatePopover(cart) {
// console.log('we are inside the updatePopover fn');
// var popStr="";
// popStr = popStr + "<h5> cart for your item in my shopping cart </h5>  <div class='mx-2 my-2'";
// var i = 1;
// for (var item in cart) {
//   popStr = popStr + "<b>" + i +  "</b>";
//   popStr = popStr + getElementById('name' + item).innerHTML.slice(0,20) + "...." + "<b>" +cart[item][0] + "</b>"+ "Qty" + '<br>';
//   i = i + 1;
// }
// popStr = popStr + "</div> <a href='/check-out'><button class='btn btn-success' id='clearCart'>ClearCart</button>"
// document.getElementById('popcart').setAttribute('data-content' ,popStr);
// }

// function clearCart() {
// cart = JSON.parse(localStorage.getItem('cart'));
// for(var item in cart){
//   document.getElementById('div' + item).innerHTML = '<button>'
//     + '"class="btn btn-success cart">Add to Cart</button>'
// }
// localStorage.clear();
// cart = {};
// updateCart(cart);

// let clear= document.getElementById("popcart").click();
// document.getElementById("popcart").click();

// }

// function updateCart(cart) {
// var sum = 0;
// for (var item in cart){
//   sum = sum + cart[item][0];
//   document.getElementById('div' + item).innerHTML = "<button id='minus" + item + "' class='btn btn-success minus'> - </button>  <span id='val"  
//   + item + "''>" + cart[item][0] + "</span <button id='plus" + item + "' class='btn btn-success plus'> + </button>";
// }
// localStorage.setItem('cart', JSON.stringify(cart));
// document.getElementById('cart').innerHTML = sum;
// console.log(cart);
// updatePopover(cart);
// document.getElementById("popcart").click();
// }

// // if plus or minus button is clicked changes the cart as well as 
// $('.divpr').on("click", "button.minus" , function() {
// a = this.id.slice(7,);
// cart['pr' + a][0] = cart['pr' + a][0] - 1;
// cart['pr' + a][0] = Math.max(0, cart['pr' + a][0]);
// document.getElementById('valpr' + a).innerHTML = cart['pr' + a][0];
// updateCart(cart);

// })
// $('.divpr').on("click", "button.plus" , function() {
// a = this.id.slice(6,);
// cart['pr' + a][0] = cart['pr' + a][0] + 1;

// document.getElementById('valpr' + a).innerHTML = cart['pr' + a][0];
// })
