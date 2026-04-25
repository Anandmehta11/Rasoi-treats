/**
 * Rasoi Treats — main.js
 * Handles: menu API, testimonials API, tabs, form submission,
 *          sticky navbar scroll, hamburger, reveal animations
 */

/* ─── CONFIG ─── */
const WA_LINK = "https://wa.me/918976211701?text=Hello%20I%20want%20to%20order%20from%20Rasoi%20Treats";

/* ═══════════════════════════════════════════════════════
   1. NAVBAR — shrink on scroll + hamburger toggle
═══════════════════════════════════════════════════════ */
const navbar     = document.getElementById("navbar");
const hamburger  = document.getElementById("hamburger");
const navLinks   = document.getElementById("nav-links");

window.addEventListener("scroll", () => {
  navbar.style.boxShadow = window.scrollY > 20
    ? "0 4px 24px rgba(61,43,31,.15)"
    : "0 2px 12px rgba(61,43,31,.08)";
});

hamburger.addEventListener("click", () => {
  navLinks.classList.toggle("open");
  hamburger.textContent = navLinks.classList.contains("open") ? "✕" : "☰";
});

// Close mobile menu on link click
navLinks.querySelectorAll("a").forEach(a =>
  a.addEventListener("click", () => {
    navLinks.classList.remove("open");
    hamburger.textContent = "☰";
  })
);

/* ═══════════════════════════════════════════════════════
   2. SCROLL REVEAL — Intersection Observer
═══════════════════════════════════════════════════════ */
const revealObserver = new IntersectionObserver(
  (entries) => entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add("visible"); } }),
  { threshold: 0.1 }
);

document.querySelectorAll("section").forEach(sec => {
  sec.classList.add("reveal");
  revealObserver.observe(sec);
});

/* ═══════════════════════════════════════════════════════
   3. MENU — fetch from Flask API, tab filtering
═══════════════════════════════════════════════════════ */
let allMenu = {};        // { "Snacks": [...], "Lunch/Dinner": [...], ... }
let activeTab = "Snacks";

async function loadMenu() {
  const container = document.getElementById("menu-container");
  try {
    const res  = await fetch("/api/menu");
    allMenu    = await res.json();
    renderMenu(activeTab);
  } catch (err) {
    container.innerHTML = "<p class='menu-loading'>Could not load menu. Please refresh.</p>";
  }
}

function renderMenu(category) {
  const container = document.getElementById("menu-container");
  const items     = allMenu[category] || [];
  if (!items.length) {
    container.innerHTML = "<p class='menu-loading'>No items found.</p>";
    return;
  }
  container.innerHTML = items.map((item, i) => buildMenuCard(item, i)).join("");
}

function buildMenuCard(item, index) {
  const delay = `animation-delay:${index * 0.05}s`;

  // Snacks have 500g / 1kg pricing
  if (item.price_500g) {
    return `
      <div class="menu-card" style="${delay}">
        <div class="menu-card-info">
          <div class="menu-card-name">${item.name}</div>
          <div class="menu-card-unit">${item.unit || ""}</div>
        </div>
        <div class="price-table">
          <div class="price-row">500g — <strong>${item.price_500g}</strong></div>
          <div class="price-row">1 kg — <strong>${item.price_1kg}</strong></div>
        </div>
      </div>`;
  }

  // Regular items
  const unitLabel = item.unit ? `<div class="menu-card-unit">${item.unit}</div>` : "";
  return `
    <div class="menu-card" style="${delay}">
      <div class="menu-card-info">
        <div class="menu-card-name">${item.name}</div>
        ${unitLabel}
      </div>
      <div class="menu-card-price">
        <span class="price-tag">${item.price}</span>
      </div>
    </div>`;
}

// Tab switching
document.querySelectorAll(".tab-btn").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    activeTab = btn.dataset.tab;
    renderMenu(activeTab);
  });
});

/* ═══════════════════════════════════════════════════════
   4. TESTIMONIALS — fetch from Flask API
═══════════════════════════════════════════════════════ */
async function loadTestimonials() {
  const container = document.getElementById("testimonials-container");
  try {
    const res   = await fetch("/api/testimonials");
    const items = await res.json();
    container.innerHTML = items.map((t, i) => `
      <div class="testimonial-card" style="animation-delay:${i * 0.1}s">
        <div class="testimonial-stars">${"★".repeat(t.rating)}${"☆".repeat(5 - t.rating)}</div>
        <p class="testimonial-text">${t.review}</p>
        <div class="testimonial-author">
          <strong>${t.customer_name}</strong>
          <span>${t.location}</span>
        </div>
      </div>`).join("");
  } catch (err) {
    container.innerHTML = "<p class='menu-loading'>Could not load reviews.</p>";
  }
}

/* ═══════════════════════════════════════════════════════
   5. ENQUIRY FORM — POST to Flask /api/enquiry
═══════════════════════════════════════════════════════ */
const enquiryForm = document.getElementById("enquiry-form");
const formResponse = document.getElementById("form-response");
const submitBtn    = document.getElementById("submit-btn");

enquiryForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  submitBtn.disabled    = true;
  submitBtn.textContent = "Sending…";
  formResponse.textContent = "";
  formResponse.className   = "form-response";

  const payload = {
    name:    document.getElementById("name").value.trim(),
    phone:   document.getElementById("phone").value.trim(),
    message: document.getElementById("message").value.trim(),
  };

  try {
    const res  = await fetch("/api/enquiry", {
      method:  "POST",
      headers: { "Content-Type": "application/json" },
      body:    JSON.stringify(payload),
    });
    const data = await res.json();

    if (data.success) {
      formResponse.textContent = "✅ " + data.message;
      formResponse.classList.add("success");
      enquiryForm.reset();
    } else {
      formResponse.textContent = "❌ " + (data.error || "Something went wrong.");
      formResponse.classList.add("error");
    }
  } catch {
    formResponse.textContent = "❌ Network error. Please try again.";
    formResponse.classList.add("error");
  } finally {
    submitBtn.disabled    = false;
    submitBtn.textContent = "Send Enquiry";
  }
});

/* ═══════════════════════════════════════════════════════
   6. INIT
═══════════════════════════════════════════════════════ */
document.addEventListener("DOMContentLoaded", () => {
  loadMenu();
  loadTestimonials();
});
