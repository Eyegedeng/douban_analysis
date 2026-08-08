<template>
  <div>
    <h3>评分分布</h3>
    <div ref="chartRef" style="height:400px"></div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch } from 'vue'
import * as echarts from 'echarts'

const props = defineProps({ data: Array })
const chartRef = ref(null)
let chart = null

function draw() {
  if (!chart || !props.data || !props.data.length) return
  const ratings = props.data

  // np.arange(8.4, 9.8, 0.1) → [8.4, 8.5, ..., 9.7] = 14个边 = 13个区间
  const edges = []
  for (let i = 8.4; i < 9.8; i += 0.1) edges.push(+i.toFixed(1))
  const binLabels = edges.slice(0, -1).map((v, i) => `${v.toFixed(1)}-${edges[i + 1].toFixed(1)}`)
  const bins = new Array(binLabels.length).fill(0)
  ratings.forEach(r => {
    const idx = Math.round((r - 8.4) * 10)
    if (idx >= 0 && idx < bins.length) bins[idx]++
  })

  chart.setOption({
    tooltip: { trigger: 'axis', backgroundColor: '#fff', borderColor: '#eee', textStyle: { color: '#333', fontSize: 12 } },
    xAxis: {
      data: binLabels,
      axisLabel: { rotate: 45, fontSize: 10, color: '#999' },
      axisLine: { lineStyle: { color: '#e5e5e5' } },
      axisTick: { show: false },
    },
    yAxis: {
      name: '电影数量(个)',
      nameTextStyle: { color: '#999', fontSize: 11 },
      min: 0, max: 45,
      axisLabel: { formatter: v => v === 45 ? '' : v, color: '#999', fontSize: 11 },
      splitLine: { showMaxLine: false, lineStyle: { color: '#f0f0f0' } },
    },
    series: [{
      type: 'bar', data: bins,
      itemStyle: { color: '#8dc149', borderColor: '#fff', borderWidth: 0.5, opacity: 0.9 },
      barCategoryGap: '0%',
      barWidth: '100%',
    }],
    grid: { left: 50, right: 15, top: 15, bottom: 60 },
  })
}

onMounted(() => { chart = echarts.init(chartRef.value); draw() })
onUnmounted(() => chart?.dispose())
watch(() => props.data, draw)
</script>
