/**
 * ==================== 数据统计页面逻辑 ====================
 * 使用 Chart.js 从后端API获取数据并渲染图表
 * 展示：总览统计、分类分布、热门景点、评分分布、价格区间
 */

(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', function () {
    loadOverview();
    loadCategoryChart();
    loadTopDestChart();
    loadRatingChart();
    loadPriceChart();
  });

  // ==================== 总览数据 ====================
  function loadOverview() {
    API.stats.overview().then(function (res) {
      if (!res.success) return;
      var d = res.data;
      animateNumber('statDest', d.destinations);
      animateNumber('statGuide', d.guides);
      animateNumber('statUser', d.users);
      animateNumber('statReview', d.reviews);
      animateNumber('statFav', d.favorites);
    });
  }

  function animateNumber(id, target) {
    var el = document.getElementById(id);
    if (!el) return;
    var start = 0;
    var duration = 1000;
    var stepTime = 30;
    var steps = duration / stepTime;
    var increment = target / steps;
    var current = 0;

    var timer = setInterval(function () {
      current += increment;
      if (current >= target) {
        el.textContent = target;
        clearInterval(timer);
      } else {
        el.textContent = Math.floor(current);
      }
    }, stepTime);
  }

  // ==================== 分类分布饼图 ====================
  function loadCategoryChart() {
    API.stats.categories().then(function (res) {
      if (!res.success) return;
      var data = res.data;

      var labels = data.map(function (d) { return d.name; });
      var values = data.map(function (d) { return d.count; });
      var colors = ['#4a90e2', '#f59e0b', '#dc3545', '#28a745', '#6c757d', '#17a2b8'];

      new Chart(document.getElementById('categoryChart'), {
        type: 'pie',
        data: {
          labels: labels,
          datasets: [{
            data: values,
            backgroundColor: colors.slice(0, labels.length),
            borderWidth: 2,
            borderColor: '#fff'
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          layout: { padding: 10 },
          plugins: {
            legend: { position: 'bottom', labels: { padding: 15, usePointStyle: true } }
          }
        }
      });
    });
  }

  // ==================== 热门景点柱状图 ====================
  function loadTopDestChart() {
    API.stats.reviews().then(function (res) {
      if (!res.success) return;
      var data = res.data.top_reviewed;

      var labels = data.map(function (d) { return d.name.substring(0, 6); });
      var values = data.map(function (d) { return d.reviews_count; });

      new Chart(document.getElementById('topDestChart'), {
        type: 'bar',
        data: {
          labels: labels,
          datasets: [{
            label: '评论数',
            data: values,
            backgroundColor: '#4a90e2',
            borderRadius: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          layout: { padding: 10 },
          plugins: { legend: { display: false } },
          scales: {
            y: { beginAtZero: true, ticks: { precision: 0 } },
            x: { grid: { display: false } }
          }
        }
      });
    });
  }

  // ==================== 评分分布图 ====================
  function loadRatingChart() {
    API.stats.ratings().then(function (res) {
      if (!res.success) return;

      // 评论评分分布
      var reviewRatings = res.data.review_ratings || [];
      var labels = reviewRatings.map(function (r) { return r.rating + '星'; });
      var values = reviewRatings.map(function (r) { return r.count; });
      var colors = ['#dc3545', '#f59e0b', '#ffc107', '#28a745', '#4a90e2'];

      new Chart(document.getElementById('ratingChart'), {
        type: 'bar',
        data: {
          labels: labels,
          datasets: [{
            label: '评论数',
            data: values,
            backgroundColor: colors,
            borderRadius: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          layout: { padding: 10 },
          indexAxis: 'y',
          plugins: { legend: { display: false } },
          scales: {
            x: { beginAtZero: true, ticks: { precision: 0 } },
            y: { grid: { display: false } }
          }
        }
      });
    });
  }

  // ==================== 价格区间图 ====================
  function loadPriceChart() {
    API.stats.priceRange().then(function (res) {
      if (!res.success) return;
      var data = res.data;

      var labels = data.map(function (d) { return d.range; });
      var values = data.map(function (d) { return d.count; });
      var colors = ['#28a745', '#17a2b8', '#ffc107', '#f59e0b', '#dc3545'];

      new Chart(document.getElementById('priceChart'), {
        type: 'doughnut',
        data: {
          labels: labels,
          datasets: [{
            data: values,
            backgroundColor: colors.slice(0, labels.length),
            borderWidth: 2,
            borderColor: '#fff'
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          layout: { padding: 10 },
          cutout: '60%',
          plugins: {
            legend: { position: 'bottom', labels: { padding: 15, usePointStyle: true } }
          }
        }
      });
    });
  }

})();
