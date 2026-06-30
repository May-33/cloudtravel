// ==================== 主逻辑（改造为使用后端API） ====================

// DOM加载完成后执行
document.addEventListener('DOMContentLoaded', function () {
  initHeader();
  initMobileMenu();
  initBackToTop();
  initPageLoader();
  initSubscribeForm();
  renderHotDestinations();
  renderHotGuides();
});

// 头部导航滚动效果
function initHeader() {
  const header = document.getElementById('header');
  if (!header) return;
  window.addEventListener('scroll', function () {
    if (window.scrollY > 50) {
      header.classList.add('scrolled');
    } else {
      header.classList.remove('scrolled');
    }
  });
}

// 移动端菜单
function initMobileMenu() {
  const menuBtn = document.getElementById('mobileMenuBtn');
  const mobileMenu = document.getElementById('mobileMenu');
  const overlay = document.getElementById('overlay');
  if (!menuBtn || !mobileMenu) return;

  menuBtn.addEventListener('click', function () {
    menuBtn.classList.toggle('active');
    mobileMenu.classList.toggle('active');
    if (overlay) overlay.classList.toggle('active');
    document.body.style.overflow = mobileMenu.classList.contains('active') ? 'hidden' : '';
  });

  if (overlay) {
    overlay.addEventListener('click', function () {
      menuBtn.classList.remove('active');
      mobileMenu.classList.remove('active');
      overlay.classList.remove('active');
      document.body.style.overflow = '';
    });
  }

  mobileMenu.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', function () {
      menuBtn.classList.remove('active');
      mobileMenu.classList.remove('active');
      if (overlay) overlay.classList.remove('active');
      document.body.style.overflow = '';
    });
  });
}

// 回到顶部
function initBackToTop() {
  const backToTop = document.getElementById('backToTop');
  if (!backToTop) return;
  window.addEventListener('scroll', function () {
    if (window.scrollY > 500) backToTop.classList.add('visible');
    else backToTop.classList.remove('visible');
  });
  backToTop.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}

// 页面加载进度条
function initPageLoader() {
  const loader = document.getElementById('pageLoader');
  if (!loader) return;
  loader.classList.add('active');
  window.addEventListener('load', function () {
    setTimeout(function () { loader.classList.remove('active'); }, 300);
  });
}

// 订阅表单（调用后端API）
function initSubscribeForm() {
  const form = document.getElementById('subscribeForm');
  if (!form) return;

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var emailInput = form.querySelector('input[type="email"]');
    if (!emailInput) return;
    var email = emailInput.value.trim();
    if (!email) { alert('请输入邮箱地址'); emailInput.focus(); return; }

    var btn = form.querySelector('button[type="submit"]');
    if (btn) { btn.disabled = true; btn.textContent = '订阅中...'; }

    // 调用后端订阅API
    API.subscribe(email).then(function (res) {
      if (res.success) {
        alert(res.message);
        form.reset();
      } else {
        alert(res.message || '订阅失败');
      }
      if (btn) { btn.disabled = false; btn.textContent = '立即订阅'; }
    });
  });
}

/**
 * 从后端API获取热门景点数据并渲染
 */
function renderHotDestinations() {
  var container = document.getElementById('hotDestinations');
  if (!container) return;

  // 调用后端API获取景点列表
  API.destinations.list(1, 6, 'all', '').then(function (res) {
    if (!res.success || !res.data) {
      container.innerHTML = '<p style="text-align:center;color:#666;">数据加载失败，请确保后端服务已启动</p>';
      return;
    }

    var destinations = res.data;
    container.innerHTML = destinations.map(function (dest) {
      return '' +
        '<div class="destination-card" onclick="window.location.href=\'destination-detail.html?id=' + dest.id + '\'">' +
        '<div class="destination-card-image">' +
        '<img src="' + dest.image + '" alt="' + dest.name + '" loading="lazy">' +
        '<span class="badge badge-primary destination-card-badge">' + dest.badge + '</span>' +
        '<div class="destination-card-rating">' +
        '<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" stroke="currentColor"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>' +
        dest.rating +
        '</div></div>' +
        '<div class="destination-card-body">' +
        '<div class="destination-card-meta">' +
        '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"></path><circle cx="12" cy="10" r="3"></circle></svg>' +
        dest.location +
        '</div>' +
        '<h3 class="destination-card-title">' + dest.name + '</h3>' +
        '<p class="destination-card-desc">' + dest.desc + '</p>' +
        '<div class="destination-card-footer">' +
        '<span class="destination-card-price">' + (dest.price > 0 ? '<strong>¥' + dest.price + '</strong> 起' : '<strong>免费</strong>') + '</span>' +
        '<span class="destination-card-btn">查看详情</span>' +
        '</div></div></div>';
    }).join('');
  });
}

/**
 * 从后端API获取热门攻略数据并渲染
 */
function renderHotGuides() {
  var container = document.getElementById('hotGuides');
  if (!container) return;

  API.guides.list(1, 3, 'all', '').then(function (res) {
    if (!res.success || !res.data) {
      container.innerHTML = '<p style="text-align:center;color:#666;">数据加载失败</p>';
      return;
    }

    var guides = res.data;
    container.innerHTML = guides.map(function (guide) {
      return '' +
        '<div class="guide-card" onclick="window.location.href=\'guide-detail.html?id=' + guide.id + '\'">' +
        '<div class="guide-card-image">' +
        '<img src="' + guide.image + '" alt="' + guide.title + '" loading="lazy">' +
        '</div>' +
        '<div class="guide-card-body">' +
        '<div class="guide-card-tags">' +
        guide.tags.map(function (tag) { return '<span class="badge badge-primary">' + tag + '</span>'; }).join('') +
        '</div>' +
        '<h3 class="guide-card-title">' + guide.title + '</h3>' +
        '<p class="guide-card-excerpt">' + guide.excerpt + '</p>' +
        '<div class="guide-card-footer">' +
        '<div class="guide-card-author">' +
        '<img src="' + guide.authorAvatar + '" alt="' + guide.author + '">' +
        '<span>' + guide.author + '</span></div>' +
        '<div class="guide-card-stats">' +
        '<span><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"></path><circle cx="12" cy="12" r="3"></circle></svg>' +
        formatNumber(guide.views) + '</span>' +
        '<span><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"></path></svg>' +
        formatNumber(guide.likes) + '</span></div></div></div></div>';
    }).join('');
  });
}

// 数字格式化
function formatNumber(num) {
  if (num >= 10000) return (num / 10000).toFixed(1) + '万';
  if (num >= 1000) return (num / 1000).toFixed(1) + 'k';
  return num.toString();
}

// 获取URL参数
function getUrlParam(name) {
  const params = new URLSearchParams(window.location.search);
  return params.get(name);
}
