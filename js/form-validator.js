/**
 * ==================== 表单验证工具模块 ====================
 * 提供通用的表单验证函数，可被所有页面复用
 * 包含：邮箱验证、手机号验证、字符长度、实时反馈、错误提示UI
 */

(function (window) {
  'use strict';

  /**
   * 验证邮箱格式
   * @param {string} email
   * @returns {boolean}
   */
  function isEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
  }

  /**
   * 验证手机号（中国大陆）
   * @param {string} phone
   * @returns {boolean}
   */
  function isPhone(phone) {
    return /^1[3-9]\d{9}$/.test(phone);
  }

  /**
   * 验证字符串长度范围
   * @param {string} str
   * @param {number} min
   * @param {number} max
   * @returns {boolean}
   */
  function isLength(str, min, max) {
    if (max === undefined) return str.length >= min;
    return str.length >= min && str.length <= max;
  }

  /**
   * 验证是否为空
   * @param {string} str
   * @returns {boolean}
   */
  function isEmpty(str) {
    return !str || str.trim().length === 0;
  }

  /**
   * 显示字段错误
   * @param {string} inputId - 输入框ID
   * @param {string} message - 错误信息
   */
  function showError(inputId, message) {
    var input = document.getElementById(inputId);
    if (!input) return;

    input.classList.add('error');

    // 查找或创建错误提示元素
    var errorEl = input.parentNode.querySelector('.form-error');
    if (!errorEl) {
      errorEl = input.parentNode.nextElementSibling;
      if (!errorEl || !errorEl.classList.contains('form-error')) {
        errorEl = document.createElement('span');
        errorEl.className = 'form-error';
        input.parentNode.parentNode.insertBefore(errorEl, input.parentNode.nextSibling);
      }
    }
    errorEl.textContent = message;
  }

  /**
   * 清除字段错误
   * @param {string} inputId - 输入框ID
   */
  function clearError(inputId) {
    var input = document.getElementById(inputId);
    if (!input) return;

    input.classList.remove('error');

    var errorEl = input.parentNode.querySelector('.form-error');
    if (errorEl) errorEl.textContent = '';
  }

  /**
   * 为输入框绑定实时清除错误事件
   * @param {string} inputId
   */
  function bindClearOnError(inputId) {
    var input = document.getElementById(inputId);
    if (!input) return;
    input.addEventListener('input', function () {
      clearError(inputId);
    });
  }

  /**
   * 验证联系表单
   * @returns {boolean} 是否通过验证
   */
  function validateContactForm() {
    var valid = true;
    var name = document.getElementById('contactName');
    var email = document.getElementById('contactEmail');
    var subject = document.getElementById('contactSubject');
    var message = document.getElementById('contactMessage');

    if (name && isEmpty(name.value)) {
      showError('contactName', '请输入您的姓名');
      valid = false;
    }

    if (email) {
      if (isEmpty(email.value)) {
        showError('contactEmail', '请输入邮箱地址');
        valid = false;
      } else if (!isEmail(email.value)) {
        showError('contactEmail', '邮箱格式不正确');
        valid = false;
      }
    }

    if (subject && subject.value === '') {
      showError('contactSubject', '请选择咨询主题');
      valid = false;
    }

    if (message) {
      if (isEmpty(message.value)) {
        showError('contactMessage', '请输入留言内容');
        valid = false;
      } else if (!isLength(message.value, 10, 500)) {
        showError('contactMessage', '留言内容需在10-500字之间');
        valid = false;
      }
    }

    return valid;
  }

  /**
   * 验证订阅表单
   * @returns {boolean}
   */
  function validateSubscribeForm() {
    var email = document.getElementById('subscribeEmail');
    if (!email) {
      var input = document.querySelector('#subscribeForm input[type="email"]');
      if (input) email = input;
    }
    if (email) {
      if (isEmpty(email.value)) {
        alert('请输入邮箱地址');
        return false;
      }
      if (!isEmail(email.value)) {
        alert('邮箱格式不正确，请重新输入');
        return false;
      }
    }
    return true;
  }

  // 暴露到全局
  window.FormValidator = {
    isEmail: isEmail,
    isPhone: isPhone,
    isLength: isLength,
    isEmpty: isEmpty,
    showError: showError,
    clearError: clearError,
    bindClearOnError: bindClearOnError,
    validateContactForm: validateContactForm,
    validateSubscribeForm: validateSubscribeForm
  };

})(window);
