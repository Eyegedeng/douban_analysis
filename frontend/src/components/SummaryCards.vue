<template>
  <div class="summary-row">
    <div class="sum-card" v-for="card in cards" :key="card.label">
      <div class="sum-icon" :style="{ background: card.color }"></div>
      <div class="sum-body">
        <div class="sum-value">{{ card.value }}</div>
        <div class="sum-label">{{ card.label }}</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({ summary: Object })

const cards = computed(() => {
  const s = props.summary
  if (!s) return []
  return [
    { label: '电影总数', value: s.total, color: '#6366f1' },
    { label: '平均评分', value: s.avg_rating, color: '#ec4899' },
    { label: '覆盖国家和地区', value: s.country_count, color: '#06b6d4' },
    { label: '年代跨度', value: `${s.min_year} - ${s.max_year}`, color: '#10b981' },
  ]
})
</script>

<style scoped>
.summary-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 40px;
}
.sum-card {
  background: #fff;
  border-radius: 16px;
  padding: 28px 24px;
  display: flex;
  align-items: center;
  gap: 18px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04);
  transition: box-shadow 0.2s ease, transform 0.2s ease;
}
.sum-card:hover {
  box-shadow: 0 1px 3px rgba(0,0,0,0.06), 0 8px 24px rgba(0,0,0,0.06);
  transform: translateY(-2px);
}
.sum-icon {
  width: 10px;
  height: 48px;
  border-radius: 5px;
  flex-shrink: 0;
}
.sum-body {
  flex: 1;
}
.sum-value {
  font-size: 32px;
  font-weight: 700;
  color: #1d1d1f;
  line-height: 1;
  letter-spacing: -0.02em;
}
.sum-label {
  font-size: 13px;
  color: #86868b;
  margin-top: 6px;
  letter-spacing: 0.01em;
}
</style>
