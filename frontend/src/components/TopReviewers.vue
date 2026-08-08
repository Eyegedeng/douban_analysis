<template>
  <div>
    <h3>评价人数 Top 10</h3>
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
  if (!chart || !props.data) return
  const names = props.data.map(d => d.title).reverse()
  const values = props.data.map(d => (d.rating_count / 10000).toFixed(0)).reverse()
  chart.setOption({
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, backgroundColor: '#fff', borderColor: '#eee', textStyle: { color: '#333', fontSize: 12 } },
    xAxis: {
      name: '评价人数(万)',
      nameLocation: 'center', nameGap: 28,
      nameTextStyle: { color: '#999', fontSize: 11 },
      min: 150, max: 350,
      axisLabel: { color: '#999', fontSize: 11 },
      splitLine: { show: true, lineStyle: { color: '#f0f0f0' } },
    },
    yAxis: { data: names, type: 'category', axisLabel: { width: 90, overflow: 'truncate', color: '#666', fontSize: 12 } },
    series: [{
      type: 'bar',
      data: values,
      itemStyle: { color: '#00aeec' },
      label: { show: true, position: 'right', fontSize: 11 },
    }],
    grid: { left: 100, right: 40, top: 10, bottom: 45 },
  })
}

onMounted(() => { chart = echarts.init(chartRef.value); draw() })
onUnmounted(() => chart?.dispose())
watch(() => props.data, draw)
</script>
