<template>
  <div class="table-wrap">
    <div class="table-toolbar">
      <div class="search-box">
        <input v-model="search" placeholder="搜索电影名..." @keyup.enter="load" class="search-input" />
      </div>
      <span class="total-hint">共 {{ total }} 部</span>
    </div>

    <table class="movie-table">
      <thead>
        <tr>
          <th class="col-rank">#</th>
          <th class="col-poster">海报</th>
          <th class="col-title">电影名</th>
          <th class="col-rating">评分</th>
          <th class="col-count">评价人数</th>
          <th class="col-year">年份</th>
          <th class="col-country">国家和地区</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="m in movies" :key="m.id">
          <td class="rank-cell">{{ m.rank }}</td>
          <td><img :src="'/api/poster?url=' + encodeURIComponent(m.poster)" :alt="m.title" class="poster" /></td>
          <td class="title-cell">{{ m.title }}</td>
          <td><span class="rating-badge">{{ m.rating }}</span></td>
          <td class="count-cell">{{ (m.rating_count / 10000).toFixed(1) }}<span class="unit">万</span></td>
          <td class="year-cell">{{ m.year }}</td>
          <td class="country-cell">{{ m.country }}</td>
        </tr>
      </tbody>
    </table>

    <div class="pagination">
      <span class="pg-arrow" :class="{ disabled: page <= 1 }" @click="go(page - 1)">&lt;</span>
      <template v-for="p in pages" :key="p">
        <span v-if="p === '...'" class="pg-dots">...</span>
        <span v-else class="pg-num" :class="{ active: p === page }" @click="go(p)">{{ p }}</span>
      </template>
      <span class="pg-arrow" :class="{ disabled: page >= totalPages }" @click="go(page + 1)">&gt;</span>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { fetchMovies } from '../api.js'

const movies = ref([])
const page = ref(1)
const total = ref(0)
const pageSize = 15
const search = ref('')

const totalPages = computed(() => Math.max(1, Math.ceil(total.value / pageSize)))

const pages = computed(() => {
  const cur = page.value
  const max = totalPages.value
  if (max <= 7) return Array.from({ length: max }, (_, i) => i + 1)
  const ret = [1]
  if (cur > 3) ret.push('...')
  for (let i = Math.max(2, cur - 1); i <= Math.min(max - 1, cur + 1); i++) ret.push(i)
  if (cur < max - 2) ret.push('...')
  ret.push(max)
  return ret
})

async function load() {
  const { data } = await fetchMovies(page.value, pageSize, search.value)
  movies.value = data.data
  total.value = data.total
}

function go(p) { page.value = p; load() }

onMounted(load)
</script>

<style scoped>
.table-wrap {
  background: #fff;
  border-radius: 16px;
  padding: 28px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04);
}
.table-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
}
.search-box {
  position: relative;
}
.search-input {
  width: 240px;
  padding: 9px 14px;
  border: 1px solid #e5e5e5;
  border-radius: 10px;
  font-size: 14px;
  outline: none;
  background: #f9f9f9;
  transition: border-color 0.2s, background 0.2s;
}
.search-input:focus {
  border-color: #8dc149;
  background: #fff;
}
.total-hint {
  font-size: 13px;
  color: #86868b;
}
.movie-table {
  width: 100%;
  border-collapse: collapse;
  table-layout: fixed;
}
.movie-table th {
  text-align: left;
  padding: 14px 10px;
  border-bottom: 2px solid #eee;
  font-size: 13px;
  font-weight: 600;
  color: #86868b;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}
.col-rank { width: 44px; }
.col-poster { width: 56px; }
.col-title { width: auto; }
.col-rating { width: 64px; }
.col-count { width: 100px; }
.col-year { width: 60px; }
.col-country { width: 120px; }

.movie-table td {
  padding: 16px 10px;
  border-bottom: 1px solid #f5f5f5;
  font-size: 15px;
  color: #333;
}
.poster {
  width: 48px;
  height: 66px;
  object-fit: cover;
  border-radius: 6px;
}
.movie-table tbody tr {
  transition: background 0.15s;
}
.movie-table tbody tr:hover {
  background: #fafafa;
}
.rank-cell {
  font-weight: 600;
  color: #bbb;
  font-size: 14px;
}
.poster {
  width: 44px;
  height: 60px;
  object-fit: cover;
  border-radius: 6px;
}
.title-cell {
  font-weight: 500;
  color: #1d1d1f;
}
.rating-badge {
  display: inline-block;
  background: #f0f7e8;
  color: #5d8a2f;
  padding: 3px 10px;
  border-radius: 6px;
  font-weight: 600;
  font-size: 13px;
}
.count-cell { color: #555; }
.count-cell .unit { font-size: 12px; color: #999; margin-left: 1px; }
.year-cell { color: #555; }
.country-cell { color: #555; font-size: 13px; }
.pagination {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  margin-top: 20px;
  user-select: none;
}
.pg-num, .pg-arrow, .pg-dots {
  min-width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 6px;
  cursor: pointer;
  font-size: 13px;
  color: #555;
  transition: all 0.15s;
}
.pg-num:hover, .pg-arrow:not(.disabled):hover {
  background: #f0f7e8;
  color: #5d8a2f;
}
.pg-num.active {
  background: #8dc149;
  color: #fff;
  font-weight: 600;
}
.pg-arrow.disabled {
  color: #ccc;
  cursor: not-allowed;
}
.pg-dots {
  cursor: default;
  color: #ccc;
  letter-spacing: 1px;
}
</style>
