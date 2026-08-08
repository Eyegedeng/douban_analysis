<template>
  <div>
    <h3>各年代电影数量趋势</h3>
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
  const names = props.data.map(d => `${d.decade}s`)
  const values = props.data.map(d => d.cnt)
  chart.setOption({
    tooltip: { trigger: 'axis', backgroundColor: '#fff', borderColor: '#eee', textStyle: { color: '#333', fontSize: 12 } },
    xAxis: { data: names, axisLabel: { color: '#999', fontSize: 11 }, axisTick: { show: false } },
    yAxis: { name: '电影数量', nameTextStyle: { color: '#999', fontSize: 11 }, axisLabel: { color: '#999', fontSize: 11 }, splitLine: { lineStyle: { color: '#f0f0f0' } } },
    series: [{
      type: 'line',
      data: values,
      itemStyle: { color: '#ff6b6b' },
      lineStyle: { width: 2 },
      symbol: 'circle',
      symbolSize: 10,
      areaStyle: { color: 'rgba(255,107,107,0.15)' },
      label: { show: true, position: 'top', fontSize: 11 },
    }],
    grid: { left: 45, right: 20, top: 50, bottom: 30 },
  })
}

onMounted(() => { chart = echarts.init(chartRef.value); draw() })
onUnmounted(() => chart?.dispose())
watch(() => props.data, draw)
</script>
