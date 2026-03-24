/* TÂM ĐẠO Y QUÁN — site.js v2.0 */
(function () {
  'use strict';

  /* ── Scroll reveal ── */
  if (window.IntersectionObserver) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (x) {
        if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); }
      });
    }, { threshold: .06, rootMargin: '0px 0px -36px 0px' });
    document.querySelectorAll('.sr').forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll('.sr').forEach(function (el) { el.classList.add('in'); });
  }

  /* ── Nav scroll ── */
  var navEl = document.getElementById('siteNav');
  if (navEl) {
    window.addEventListener('scroll', function () {
      navEl.classList.toggle('scrolled', window.scrollY > 60);
    }, { passive: true });
  }

  /* ── Mobile menu ── */
  var ham = document.getElementById('navHam');
  var mob = document.getElementById('navMobile');
  var navClose = document.getElementById('navClose');

  function openMob() {
    if (!mob) return;
    mob.classList.add('open');
    if (ham) ham.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';
  }
  function closeMob() {
    if (!mob) return;
    mob.classList.remove('open');
    if (ham) ham.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  }
  if (ham) ham.addEventListener('click', function () {
    mob && mob.classList.contains('open') ? closeMob() : openMob();
  });
  if (navClose) navClose.addEventListener('click', closeMob);
  if (mob) mob.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', closeMob); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMob(); });

  /* ── FAQ accordion ── */
  document.querySelectorAll('.faq-question').forEach(function (q) {
    q.addEventListener('click', function () {
      var ans = q.nextElementSibling;
      var open = q.classList.contains('open');
      // close all
      document.querySelectorAll('.faq-question.open').forEach(function (x) {
        x.classList.remove('open');
        var a = x.nextElementSibling;
        if (a) a.classList.remove('open');
      });
      // open this one if it was closed
      if (!open) {
        q.classList.add('open');
        if (ans) ans.classList.add('open');
      }
    });
  });

  /* ── Smooth scroll for anchor links ── */
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var href = a.getAttribute('href');
      if (href === '#') return;
      var target = document.querySelector(href);
      if (target) {
        e.preventDefault();
        window.scrollTo({ top: target.getBoundingClientRect().top + window.scrollY - 84, behavior: 'smooth' });
      }
    });
  });

})();
