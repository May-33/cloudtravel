// ==================== 搜索功能 ====================

document.addEventListener('DOMContentLoaded', function() {
  initSearch();
  initMobileSearch();
});

// 初始化搜索
function initSearch() {
  const searchInput = document.getElementById('headerSearchInput');
  if (!searchInput) return;
  
  searchInput.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
      performSearch(this.value.trim());
    }
  });
}

// 初始化移动端搜索
function initMobileSearch() {
  const searchInput = document.getElementById('mobileSearchInput');
  if (!searchInput) return;
  
  searchInput.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
      performSearch(this.value.trim());
    }
  });
}

// 执行搜索
function performSearch(query) {
  if (!query) return;
  
  // 保存搜索关键词到sessionStorage
  sessionStorage.setItem('searchQuery', query);
  
  // 判断当前在哪个页面
  const currentPage = window.location.pathname.split('/').pop() || 'index.html';
  
  // 如果在景点页或攻略页，直接刷新页面并带上搜索参数
  if (currentPage === 'destinations.html' || currentPage === 'guides.html') {
    const url = new URL(window.location);
    url.searchParams.set('search', query);
    window.location.href = url.toString();
  } else {
    // 跳转到景点页进行搜索
    window.location.href = 'destinations.html?search=' + encodeURIComponent(query);
  }
}

// 获取搜索关键词
function getSearchQuery() {
  const urlParams = new URLSearchParams(window.location.search);
  return urlParams.get('search') || sessionStorage.getItem('searchQuery') || '';
}

// 清除搜索
function clearSearch() {
  sessionStorage.removeItem('searchQuery');
  const url = new URL(window.location);
  url.searchParams.delete('search');
  window.location.href = url.toString();
}

// 过滤景点数据
function filterDestinations(destinations, query, category) {
  let filtered = destinations;
  
  // 按搜索关键词过滤
  if (query) {
    const lowerQuery = query.toLowerCase();
    filtered = filtered.filter(dest => 
      dest.name.toLowerCase().includes(lowerQuery) ||
      dest.location.toLowerCase().includes(lowerQuery) ||
      dest.desc.toLowerCase().includes(lowerQuery) ||
      dest.tags.some(tag => tag.toLowerCase().includes(lowerQuery))
    );
  }
  
  // 按分类过滤
  if (category && category !== 'all') {
    filtered = filtered.filter(dest => dest.category === category || dest.tags.includes(category));
  }
  
  return filtered;
}

// 过滤攻略数据
function filterGuides(guides, query, tag) {
  let filtered = guides;
  
  if (query) {
    const lowerQuery = query.toLowerCase();
    filtered = filtered.filter(guide => 
      guide.title.toLowerCase().includes(lowerQuery) ||
      guide.excerpt.toLowerCase().includes(lowerQuery) ||
      guide.tags.some(t => t.toLowerCase().includes(lowerQuery))
    );
  }
  
  if (tag && tag !== 'all') {
    filtered = filtered.filter(guide => guide.tags.includes(tag));
  }
  
  return filtered;
}

// 渲染搜索结果提示
function renderSearchResults(container, query, count) {
  if (!query) return;
  
  container.innerHTML = `
    <div class="search-results-info">
      <span>搜索 "<strong>${escapeHtml(query)}</strong>"，找到 <strong>${count}</strong> 个结果</span>
      <button class="clear-search-btn" onclick="clearSearch()">清除搜索</button>
    </div>
  `;
}

// HTML转义
function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}
