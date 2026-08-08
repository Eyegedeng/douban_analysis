<template>
  <div class="app">
    <header class="header">
      <h1>豆瓣 Top 250 数据看板</h1>
      <p class="subtitle">爬虫 → 清洗 → 入库 → 可视化 完整链路</p>
    </header>

    <SummaryCards :summary="stats?.summary" />

    <div class="chart-grid">
      <div class="card"><RatingHist :data="stats?.ratings_raw" /></div>
      <div class="card"><RatingPie :data="stats?.rating_dist" /></div>
      <div class="card"><TopReviewers :data="stats?.top_reviewed" /></div>
      <div class="card"><ScoreScatter :data="stats?.scatter_data" /></div>
      <div class="card"><DirectorChart :data="stats?.top_directors" /></div>
      <div class="card"><YearTrend :data="stats?.decade_counts" /></div>
      <div class="card"><CountryDual :data="stats?.country_stats" /></div>
      <div class="card"><GenreChart :data="stats?.genre_sorted" /></div>
    </div>

    <div class="section-title">电影列表</div>
    <MovieTable />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { fetchDashboard } from './api.js'
import SummaryCards from './components/SummaryCards.vue'
import RatingHist from './components/RatingHist.vue'
import TopReviewers from './components/TopReviewers.vue'
import ScoreScatter from './components/ScoreScatter.vue'
import DirectorChart from './components/DirectorChart.vue'
import YearTrend from './components/YearTrend.vue'
import CountryDual from './components/CountryDual.vue'
import GenreChart from './components/GenreChart.vue'
import RatingPie from './components/RatingPie.vue'
import MovieTable from './components/MovieTable.vue'

const stats = ref(null)

onMounted(async () => {
  const { data } = await fetchDashboard()
  stats.value = data
})
</script>

<style>
body { background: #f5f5f7; }
.app {
  max-width: 1200px;
  margin: 0 auto;
  padding: 40px 24px;
}
.header {
  text-align: center;
  margin-bottom: 40px;
}
.header h1 {
  font-size: 26px;
  font-weight: 700;
  color: #1d1d1f;
  letter-spacing: -0.02em;
  position: relative;
  display: inline-block;
}
.header h1::after {
  content: '';
  position: absolute;
  bottom: -6px;
  left: 50%;
  transform: translateX(-50%);
  width: 32px;
  height: 3px;
  border-radius: 2px;
  background: #8dc149;
}
.subtitle {
  color: #86868b;
  margin-top: 14px;
  font-size: 14px;
  font-weight: 400;
  letter-spacing: 0.01em;
}
.chart-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  margin-bottom: 40px;
}
.card {
  background: #fff;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04);
  transition: box-shadow 0.2s ease;
}
.card:hover {
  box-shadow: 0 1px 3px rgba(0,0,0,0.06), 0 8px 24px rgba(0,0,0,0.06);
}
.section-title {
  font-size: 18px;
  font-weight: 600;
  color: #1d1d1f;
  margin-bottom: 20px;
  padding-left: 4px;
}
</style>
