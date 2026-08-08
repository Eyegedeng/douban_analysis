<template>
  <div>
    <h3>评分 vs 评价人数</h3>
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
  const points = props.data.map(d => [d.rating, d.rating_count / 10000, d.title])
  chart.setOption({
    tooltip: {
      formatter: p => `${p.value[2]}<br/>评分: ${p.value[0]}<br/>评价: ${p.value[1].toFixed(1)}万`,
      backgroundColor: '#fff', borderColor: '#eee', textStyle: { color: '#333', fontSize: 12 },
    },
    xAxis: { name: '评分', nameTextStyle: { color: '#999', fontSize: 11 }, min: 8.4, axisLabel: { color: '#999', fontSize: 11 }, splitLine: { lineStyle: { color: '#f0f0f0' } } },
    yAxis: { name: '评价人数(万)', nameTextStyle: { color: '#999', fontSize: 11 }, axisLabel: { color: '#999', fontSize: 11 }, splitLine: { lineStyle: { color: '#f0f0f0' } } },
    series: [{
      type: 'scatter',
      data: points,
      symbolSize: 8,
      itemStyle: { color: '#ff9999', opacity: 0.7 },
    }],
    grid: { left: 55, right: 45, top: 35, bottom: 35 },
  })
}

onMounted(() => { chart = echarts.init(chartRef.value); draw() })
onUnmounted(() => chart?.dispose())
watch(() => props.data, draw)
</script>
