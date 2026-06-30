/**
 * ==================== 用户认证模块 ====================
 * 改造为使用后端 Flask API 进行认证
 * 包含：注册、登录、退出、用户状态管理、令牌管理
 *
 * 后端API地址: /api/auth/
 * 认证方式: Bearer Token (存储在 localStorage)
 * 管理员账号: admin / admin123
 * 测试账号:   traveler / user123
 */

(function (window) {
  'use strict';

  // 令牌存储键名（与 api.js 一致）
  var TOKEN_KEY = 'cloudtravel_token';
  var USER_KEY = 'cloudtravel_current_user';

  /**
   * 获取当前登录用户信息（从缓存或API）
   * @returns {Object|null} 当前用户对象
   */
  function getCurrentUser() {
    // 先从缓存读取
    var cached = localStorage.getItem(USER_KEY);
    if (cached) {
      try { return JSON.parse(cached); } catch (e) { localStorage.removeItem(USER_KEY); }
    }
    return null;
  }

  /**
   * 缓存用户信息
   * @param {Object} user
   */
  function cacheUser(user) {
    if (user) {
      localStorage.setItem(USER_KEY, JSON.stringify(user));
    } else {
      localStorage.removeItem(USER_KEY);
    }
  }

  /**
   * 检查是否已登录
   * @returns {boolean}
   */
  function isLoggedIn() {
    return !!localStorage.getItem(TOKEN_KEY);
  }

  /**
   * 注册新用户（调用后端API）
   * @param {string} username
   * @param {string} email
   * @param {string} password
   * @returns {Promise} {success, message, token, user}
   */
  function register(username, email, password) {
    return API.auth.register(username, email, password).then(function (res) {
      if (res.success && res.token) {
        API.setToken(res.token);
        cacheUser(res.user);
      }
      return res;
    });
  }

  /**
   * 用户登录（调用后端API）
   * @param {string} account - 用户名或邮箱
   * @param {string} password
   * @returns {Promise} {success, message, token, user}
   */
  function login(account, password) {
    return API.auth.login(account, password).then(function (res) {
      if (res.success && res.user) {
        cacheUser(res.user);
      }
      return res;
    });
  }

  /**
   * 退出登录（调用后端API）
   * @returns {Promise}
   */
  function logout() {
    return API.auth.logout().then(function () {
      cacheUser(null);
    });
  }

  /**
   * 从后端刷新当前用户信息
   * @returns {Promise}
   */
  function refreshUser() {
    return API.auth.me().then(function (res) {
      if (res.success && res.user) {
        cacheUser(res.user);
        return res.user;
      } else {
        cacheUser(null);
        return null;
      }
    });
  }

  /**
   * HTML转义，防止XSS
   */
  function escapeHtml(text) {
    var div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
  }

  /**
   * 更新导航栏用户状态
   * 在每个页面头部导航中显示登录/用户信息
   */
  function updateNavUserState() {
    var headerSearch = document.querySelector('.header-search');
    if (!headerSearch) return;

    // 移除已有的用户区域
    var existing = headerSearch.parentNode.querySelector('.nav-user');
    if (existing) existing.remove();

    var user = getCurrentUser();
    var userDiv = document.createElement('div');
    userDiv.className = 'nav-user';

    if (user) {
      userDiv.classList.add('nav-user-logged-in');
      userDiv.innerHTML =
        '<a href="admin.html" class="nav-user-link">' +
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></svg>' +
        '<span>' + escapeHtml(user.username) + '</span>' +
        '</a>' +
        (user.role === 'admin' ? '<a href="admin.html" class="btn btn-outline btn-sm nav-admin-btn">管理</a>' : '') +
        '<button class="nav-logout-btn" id="navLogoutBtn">退出</button>';
      headerSearch.parentNode.insertBefore(userDiv, headerSearch.nextSibling);

      var logoutBtn = document.getElementById('navLogoutBtn');
      if (logoutBtn) {
        logoutBtn.addEventListener('click', function () {
          if (confirm('确定要退出登录吗？')) {
            logout().then(function () {
              window.location.reload();
            });
          }
        });
      }
    } else {
      userDiv.classList.add('nav-user-logged-out');
      userDiv.innerHTML =
        '<a href="login.html" class="btn btn-outline btn-sm">登录</a>' +
        '<a href="register.html" class="btn btn-primary btn-sm">注册</a>';
      headerSearch.parentNode.insertBefore(userDiv, headerSearch.nextSibling);
    }

    // 更新移动端菜单
    updateMobileMenuUserState();
  }

  /**
   * 更新移动端菜单中的用户状态链接
   */
  function updateMobileMenuUserState() {
    var mobileMenu = document.getElementById('mobileMenu');
    if (!mobileMenu) return;

    var existing = mobileMenu.querySelector('.mobile-user-link');
    if (existing) existing.remove();

    var user = getCurrentUser();
    var nav = mobileMenu.querySelector('nav');
    if (!nav) return;

    var userLink = document.createElement('a');
    userLink.className = 'nav-link mobile-user-link';

    if (user) {
      userLink.href = '#';
      userLink.innerHTML = escapeHtml(user.username) + '（退出）';
      userLink.addEventListener('click', function (e) {
        e.preventDefault();
        if (confirm('确定要退出登录吗？')) {
          logout().then(function () { window.location.reload(); });
        }
      });
    } else {
      userLink.href = 'login.html';
      userLink.textContent = '登录 / 注册';
    }
    nav.appendChild(userLink);
  }

  // 页面加载完成后更新导航栏
  document.addEventListener('DOMContentLoaded', function () {
    updateNavUserState();
  });

  // 暴露到全局
  window.Auth = {
    register: register,
    login: login,
    logout: logout,
    getCurrentUser: getCurrentUser,
    isLoggedIn: isLoggedIn,
    updateNavUserState: updateNavUserState,
    refreshUser: refreshUser,
    cacheUser: cacheUser
  };

})(window);
