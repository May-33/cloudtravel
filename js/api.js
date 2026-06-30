/**
 * ==================== API 客户端模块 ====================
 * 封装所有与后端 Flask API 的 AJAX 交互
 * 提供统一的请求方法、认证令牌管理、错误处理
 *
 * API 基础地址: http://localhost:5000/api/
 * 令牌存储位置: localStorage ('cloudtravel_token')
 */

(function (window) {
  'use strict';

  // ==================== 配置 ====================
  // 自动识别：本地开发用 localhost，线上环境自动使用当前域名
  var API_BASE = (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1')
    ? 'http://localhost:5000/api'
    : window.location.origin + '/api';
  var TOKEN_KEY = 'cloudtravel_token';

  // ==================== 令牌管理 ====================

  /**
   * 获取存储的认证令牌
   * @returns {string|null}
   */
  function getToken() {
    return localStorage.getItem(TOKEN_KEY) || null;
  }

  /**
   * 保存认证令牌
   * @param {string} token
   */
  function setToken(token) {
    localStorage.setItem(TOKEN_KEY, token);
  }

  /**
   * 删除认证令牌（退出登录时调用）
   */
  function removeToken() {
    localStorage.removeItem(TOKEN_KEY);
  }

  // ==================== 通用请求方法 ====================

  /**
   * 发送 AJAX 请求（基于 fetch API）
   * @param {string} method - HTTP方法 (GET/POST/PUT/DELETE)
   * @param {string} path - API路径 (不含基础地址)
   * @param {Object} data - 请求体数据 (POST/PUT时使用)
   * @param {boolean} withAuth - 是否携带认证令牌
   * @returns {Promise} 返回 JSON 响应数据
   */
  function request(method, path, data, withAuth) {
    var url = API_BASE + path;
    var headers = {
      'Content-Type': 'application/json'
    };

    // 携带认证令牌
    if (withAuth || method !== 'GET') {
      var token = getToken();
      if (token) {
        headers['Authorization'] = 'Bearer ' + token;
      }
    }

    var options = {
      method: method,
      headers: headers
    };

    // GET 请求不设 body
    if (method !== 'GET' && data) {
      options.body = JSON.stringify(data);
    }

    return fetch(url, options)
      .then(function (response) {
        // 令牌失效时清除并返回
        if (response.status === 401) {
          removeToken();
        }
        return response.json();
      })
      .catch(function (error) {
        console.error('[API] 请求失败:', method, path, error);
        return { success: false, message: '网络请求失败，请检查后端服务是否启动' };
      });
  }

  // ==================== 便捷方法 ====================

  function get(path, withAuth) {
    return request('GET', path, null, withAuth);
  }

  function post(path, data, withAuth) {
    return request('POST', path, data, withAuth);
  }

  function put(path, data, withAuth) {
    return request('PUT', path, data, true);
  }

  function del(path, withAuth) {
    return request('DELETE', path, null, true);
  }

  // ==================== 文件上传 ====================

  /**
   * 上传图片文件
   * @param {File} file - 要上传的文件对象
   * @returns {Promise}
   */
  function uploadFile(file) {
    var url = API_BASE + '/upload';
    var token = getToken();
    var formData = new FormData();
    formData.append('file', file);

    var headers = {};
    if (token) {
      headers['Authorization'] = 'Bearer ' + token;
    }

    return fetch(url, {
      method: 'POST',
      headers: headers,
      body: formData
    })
      .then(function (response) { return response.json(); })
      .catch(function (error) {
        console.error('[API] 上传失败:', error);
        return { success: false, message: '文件上传失败' };
      });
  }

  // ==================== 暴露到全局 ====================
  window.API = {
    // 通用方法
    get: get,
    post: post,
    put: put,
    del: del,
    request: request,
    uploadFile: uploadFile,

    // 令牌管理
    getToken: getToken,
    setToken: setToken,
    removeToken: removeToken,

    // ==================== 认证 API ====================
    auth: {
      register: function (username, email, password) {
        return post('/auth/register', { username: username, email: email, password: password });
      },
      login: function (account, password) {
        return post('/auth/login', { account: account, password: password }).then(function (res) {
          if (res.success && res.token) {
            setToken(res.token);
          }
          return res;
        });
      },
      logout: function () {
        return post('/auth/logout', null, true).then(function (res) {
          removeToken();
          return res;
        });
      },
      me: function () {
        return get('/auth/me', true);
      },
      // 管理员：获取所有用户
      listUsers: function () {
        return get('/auth/users', true);
      },
      // 管理员：删除用户
      deleteUser: function (id) {
        return del('/auth/users/' + id);
      }
    },

    // ==================== 景点 API ====================
    destinations: {
      list: function (page, perPage, category, search) {
        var params = '?page=' + (page || 1) + '&per_page=' + (perPage || 6);
        if (category && category !== 'all') params += '&category=' + category;
        if (search) params += '&search=' + encodeURIComponent(search);
        return get('/destinations' + params);
      },
      detail: function (id) {
        return get('/destinations/' + id);
      },
      create: function (data) {
        return post('/destinations', data, true);
      },
      update: function (id, data) {
        return put('/destinations/' + id, data);
      },
      delete: function (id) {
        return del('/destinations/' + id);
      },
      categories: function () {
        return get('/destinations/categories');
      }
    },

    // ==================== 攻略 API ====================
    guides: {
      list: function (page, perPage, tag, search) {
        var params = '?page=' + (page || 1) + '&per_page=' + (perPage || 6);
        if (tag && tag !== 'all') params += '&tag=' + tag;
        if (search) params += '&search=' + encodeURIComponent(search);
        return get('/guides' + params);
      },
      detail: function (id) {
        return get('/guides/' + id);
      },
      create: function (data) {
        return post('/guides', data, true);
      },
      update: function (id, data) {
        return put('/guides/' + id, data);
      },
      delete: function (id) {
        return del('/guides/' + id);
      },
      like: function (id) {
        return post('/guides/' + id + '/like', null, true);
      }
    },

    // ==================== 评论 API ====================
    reviews: {
      list: function (destId, page) {
        return get('/destinations/' + destId + '/reviews?page=' + (page || 1));
      },
      // 管理员：获取全部评论
      all: function (page, perPage) {
        return get('/reviews?page=' + (page || 1) + '&per_page=' + (perPage || 20), true);
      },
      create: function (destId, content, rating) {
        return post('/destinations/' + destId + '/reviews', { content: content, rating: rating }, true);
      },
      delete: function (reviewId) {
        return del('/reviews/' + reviewId);
      }
    },

    // ==================== 收藏 API ====================
    favorites: {
      list: function () {
        return get('/favorites', true);
      },
      add: function (destId) {
        return post('/favorites/' + destId, null, true);
      },
      remove: function (destId) {
        return del('/favorites/' + destId);
      },
      check: function (destId) {
        return get('/favorites/check/' + destId, true);
      }
    },

    // ==================== 统计 API ====================
    stats: {
      overview: function () { return get('/stats/overview'); },
      categories: function () { return get('/stats/categories'); },
      ratings: function () { return get('/stats/ratings'); },
      reviews: function () { return get('/stats/reviews'); },
      users: function () { return get('/stats/users'); },
      priceRange: function () { return get('/stats/price-range'); }
    },

    // ==================== 其他 API ====================
    subscribe: function (email) {
      return post('/subscribe', { email: email });
    },
    contact: function (name, email, subject, message) {
      return post('/contact', { name: name, email: email, subject: subject, message: message });
    }
  };

})(window);
