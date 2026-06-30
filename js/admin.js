/**
 * ==================== 管理后台逻辑 ====================
 * 实现景点/攻略/评论/用户的增删改查（CRUD）操作
 * 仅管理员可用，前端权限检查 + 后端权限验证双重保障
 */

(function () {
  'use strict';

  // ==================== 权限检查 ====================
  document.addEventListener('DOMContentLoaded', function () {
    var user = Auth.getCurrentUser();

    // 非管理员或未登录时显示提示
    if (!user || user.role !== 'admin') {
      document.querySelector('.admin-main').innerHTML =
        '<div class="admin-auth-tip">' +
        '<h2>需要管理员权限</h2>' +
        '<p>当前账号无管理权限，请使用管理员账号登录。</p>' +
        '<p>管理员账号: admin / admin123</p>' +
        '<a href="login.html" class="btn btn-primary">前往登录</a>' +
        '</div>';
      return;
    }

    // 管理员身份验证通过，初始化管理功能
    initTabs();
    loadDestinations();
    loadGuides();
    loadReviews();
    loadUsers();
    initDestModal();
    initGuideModal();
  });

  // ==================== 选项卡切换 ====================
  function initTabs() {
    var tabs = document.querySelectorAll('.admin-tab');
    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () {
        tabs.forEach(function (t) { t.classList.remove('active'); });
        tab.classList.add('active');
        document.querySelectorAll('.admin-panel').forEach(function (p) { p.classList.remove('active'); });
        document.getElementById('panel-' + tab.dataset.tab).classList.add('active');
      });
    });
  }

  // ==================== 景点管理 ====================
  function loadDestinations() {
    API.destinations.list(1, 50).then(function (res) {
      if (!res.success) return;
      var tbody = document.getElementById('destTableBody');
      tbody.innerHTML = res.data.map(function (d) {
        return '<tr>' +
          '<td>' + d.id + '</td>' +
          '<td>' + d.name + '</td>' +
          '<td>' + d.location + '</td>' +
          '<td>' + d.category + '</td>' +
          '<td>' + d.rating + '</td>' +
          '<td>' + (d.price > 0 ? '¥' + d.price : '免费') + '</td>' +
          '<td>' +
          '<button class="admin-action-btn edit" onclick="editDest(' + d.id + ')">编辑</button>' +
          '<button class="admin-action-btn delete" onclick="deleteDest(' + d.id + ')">删除</button>' +
          '</td></tr>';
      }).join('');
    });
  }

  function initDestModal() {
    var modal = document.getElementById('destModal');
    var addBtn = document.getElementById('addDestBtn');
    var closeBtn = document.getElementById('destModalClose');
    var cancelBtn = document.getElementById('destModalCancel');
    var submitBtn = document.getElementById('destFormSubmit');

    addBtn.addEventListener('click', function () {
      document.getElementById('destModalTitle').textContent = '添加景点';
      document.getElementById('destEditId').value = '';
      document.getElementById('destForm').reset();
      modal.classList.add('active');
    });

    closeBtn.addEventListener('click', function () { modal.classList.remove('active'); });
    cancelBtn.addEventListener('click', function () { modal.classList.remove('active'); });

    submitBtn.addEventListener('click', function () {
      var editId = document.getElementById('destEditId').value;
      var data = {
        name: document.getElementById('destName').value,
        location: document.getElementById('destLocation').value,
        country: document.getElementById('destCountry').value,
        category: document.getElementById('destCategory').value,
        description: document.getElementById('destDesc').value,
        image: document.getElementById('destImage').value,
        price: parseFloat(document.getElementById('destPrice').value || 0),
        rating: parseFloat(document.getElementById('destRating').value || 5.0),
        badge: document.getElementById('destBadge').value,
        open_time: document.getElementById('destOpenTime').value,
        best_time: document.getElementById('destBestTime').value,
        duration: document.getElementById('destDuration').value,
        address: document.getElementById('destAddress').value,
        tips: document.getElementById('destTips').value,
        tags: document.getElementById('destTags').value.split(',').map(function (t) { return t.trim(); }).filter(Boolean),
        gallery: document.getElementById('destGallery').value.split(',').map(function (u) { return u.trim(); }).filter(Boolean),
        highlights: document.getElementById('destHighlights').value.split(',').map(function (h) { return h.trim(); }).filter(Boolean)
      };

      var promise;
      if (editId) {
        promise = API.destinations.update(parseInt(editId), data);
      } else {
        promise = API.destinations.create(data);
      }

      promise.then(function (res) {
        if (res.success) {
          alert(editId ? '景点更新成功' : '景点创建成功');
          modal.classList.remove('active');
          loadDestinations();
        } else {
          alert(res.message || '操作失败');
        }
      });
    });
  }

  // 编辑景点（先获取详情填充表单）
  window.editDest = function (id) {
    API.destinations.detail(id).then(function (res) {
      if (!res.success) { alert('获取景点详情失败'); return; }
      var d = res.data;
      document.getElementById('destModalTitle').textContent = '编辑景点';
      document.getElementById('destEditId').value = d.id;
      document.getElementById('destName').value = d.name;
      document.getElementById('destLocation').value = d.location;
      document.getElementById('destCountry').value = d.country || '';
      document.getElementById('destCategory').value = d.category;
      document.getElementById('destDesc').value = d.description;
      document.getElementById('destImage').value = d.image;
      document.getElementById('destPrice').value = d.price;
      document.getElementById('destRating').value = d.rating;
      document.getElementById('destBadge').value = d.badge;
      document.getElementById('destOpenTime').value = d.open_time || d.openTime || '';
      document.getElementById('destBestTime').value = d.best_time || d.bestTime || '';
      document.getElementById('destDuration').value = d.duration || '';
      document.getElementById('destAddress').value = d.address || '';
      document.getElementById('destTips').value = d.tips || '';
      document.getElementById('destTags').value = (d.tags || []).join(', ');
      document.getElementById('destGallery').value = (d.gallery || []).join(', ');
      document.getElementById('destHighlights').value = (d.highlights || []).join(', ');
      document.getElementById('destModal').classList.add('active');
    });
  };

  // 删除景点
  window.deleteDest = function (id) {
    if (confirm('确定删除此景点？删除后不可恢复。')) {
      API.destinations.delete(id).then(function (res) {
        if (res.success) { alert('删除成功'); loadDestinations(); }
        else { alert(res.message || '删除失败'); }
      });
    }
  };

  // ==================== 攻略管理 ====================
  function loadGuides() {
    API.guides.list(1, 50).then(function (res) {
      if (!res.success) return;
      var tbody = document.getElementById('guideTableBody');
      tbody.innerHTML = res.data.map(function (g) {
        return '<tr>' +
          '<td>' + g.id + '</td>' +
          '<td>' + g.title.substring(0, 20) + '...</td>' +
          '<td>' + g.author + '</td>' +
          '<td>' + g.views + '</td>' +
          '<td>' + g.likes + '</td>' +
          '<td>' +
          '<button class="admin-action-btn edit" onclick="editGuide(' + g.id + ')">编辑</button>' +
          '<button class="admin-action-btn delete" onclick="deleteGuide(' + g.id + ')">删除</button>' +
          '</td></tr>';
      }).join('');
    });
  }

  function initGuideModal() {
    var modal = document.getElementById('guideModal');
    var addBtn = document.getElementById('addGuideBtn');
    var closeBtn = document.getElementById('guideModalClose');
    var cancelBtn = document.getElementById('guideModalCancel');
    var submitBtn = document.getElementById('guideFormSubmit');

    addBtn.addEventListener('click', function () {
      document.getElementById('guideModalTitle').textContent = '添加攻略';
      document.getElementById('guideEditId').value = '';
      document.getElementById('guideForm').reset();
      modal.classList.add('active');
    });

    closeBtn.addEventListener('click', function () { modal.classList.remove('active'); });
    cancelBtn.addEventListener('click', function () { modal.classList.remove('active'); });

    submitBtn.addEventListener('click', function () {
      var editId = document.getElementById('guideEditId').value;
      var data = {
        title: document.getElementById('guideTitle').value,
        excerpt: document.getElementById('guideExcerpt').value,
        content: document.getElementById('guideContent').value,
        cover_image: document.getElementById('guideCoverImage').value,
        author_name: document.getElementById('guideAuthorName').value,
        tags: document.getElementById('guideTags').value.split(',').map(function (t) { return t.trim(); }).filter(Boolean)
      };

      var promise;
      if (editId) {
        promise = API.guides.update(parseInt(editId), data);
      } else {
        promise = API.guides.create(data);
      }

      promise.then(function (res) {
        if (res.success) {
          alert(editId ? '攻略更新成功' : '攻略创建成功');
          modal.classList.remove('active');
          loadGuides();
        } else {
          alert(res.message || '操作失败');
        }
      });
    });
  }

  window.editGuide = function (id) {
    API.guides.detail(id).then(function (res) {
      if (!res.success) { alert('获取攻略详情失败'); return; }
      var g = res.data;
      document.getElementById('guideModalTitle').textContent = '编辑攻略';
      document.getElementById('guideEditId').value = g.id;
      document.getElementById('guideTitle').value = g.title;
      document.getElementById('guideExcerpt').value = g.excerpt;
      document.getElementById('guideContent').value = g.content;
      document.getElementById('guideCoverImage').value = g.image || g.cover_image || '';
      document.getElementById('guideAuthorName').value = g.author || g.author_name || '';
      document.getElementById('guideTags').value = (g.tags || []).join(', ');
      document.getElementById('guideModal').classList.add('active');
    });
  };

  window.deleteGuide = function (id) {
    if (confirm('确定删除此攻略？')) {
      API.guides.delete(id).then(function (res) {
        if (res.success) { alert('删除成功'); loadGuides(); }
        else { alert(res.message || '删除失败'); }
      });
    }
  };

  // ==================== 评论管理 ====================
  function loadReviews() {
    API.reviews.all(1, 50).then(function (res) {
      if (!res.success) {
        document.getElementById('reviewTableBody').innerHTML =
          '<tr><td colspan="6" style="text-align:center;color:#999">加载失败</td></tr>';
        return;
      }
      var tbody = document.getElementById('reviewTableBody');
      if (res.data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;color:#999">暂无评论</td></tr>';
        return;
      }
      tbody.innerHTML = res.data.map(function (r) {
        return '<tr>' +
          '<td>' + r.id + '</td>' +
          '<td>' + escapeHtml(r.dest_name || '') + '</td>' +
          '<td>' + escapeHtml(r.username) + '</td>' +
          '<td>' + r.rating + '星</td>' +
          '<td>' + escapeHtml((r.content || '').substring(0, 30)) + '...</td>' +
          '<td><button class="admin-action-btn delete" onclick="deleteReview(' + r.id + ')">删除</button></td>' +
          '</tr>';
      }).join('');
    });
  }

  window.deleteReview = function (id) {
    if (confirm('确定删除此评论？')) {
      API.reviews.delete(id).then(function (res) {
        if (res.success) { alert('删除成功'); loadReviews(); }
        else { alert(res.message || '删除失败'); }
      });
    }
  };

  // ==================== 用户管理 ====================
  function loadUsers() {
    API.auth.listUsers().then(function (res) {
      if (!res.success) {
        document.getElementById('userTableBody').innerHTML =
          '<tr><td colspan="6" style="text-align:center;color:#999">加载失败</td></tr>';
        return;
      }
      var tbody = document.getElementById('userTableBody');
      tbody.innerHTML = res.data.map(function (u) {
        var roleClass = u.role === 'admin' ? 'admin' : 'user';
        var roleText = u.role === 'admin' ? '管理员' : '普通用户';
        var dateStr = u.created_at ? u.created_at.toString().substring(0, 10) : '';
        return '<tr>' +
          '<td>' + u.id + '</td>' +
          '<td>' + escapeHtml(u.username) + '</td>' +
          '<td>' + escapeHtml(u.email) + '</td>' +
          '<td><span class="role-badge ' + roleClass + '">' + roleText + '</span></td>' +
          '<td>' + dateStr + '</td>' +
          '<td>' +
          (u.role !== 'admin'
            ? '<button class="admin-action-btn delete" onclick="deleteUser(' + u.id + ')">删除</button>'
            : '--') +
          '</td></tr>';
      }).join('');
    });
  }

  // 删除用户
  window.deleteUser = function (id) {
    if (!confirm('确定删除此用户？删除后不可恢复。')) return;
    API.auth.deleteUser(id).then(function (res) {
      if (res.success) { alert('删除成功'); loadUsers(); }
      else { alert(res.message || '删除失败'); }
    });
  };

})();
