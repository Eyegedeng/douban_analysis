<template>
  <div>
    <h3>各地区上榜数量 & 平均评分</h3>
    <div ref="chartRef" style="height:420px"></div>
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
  const names = props.data.map(d => d.country)
  const cnts = props.data.map(d => d.cnt)
  const scores = props.data.map(d => d.avg_rating)
  chart.setOption({
    tooltip: { trigger: 'axis', backgroundColor: '#fff', borderColor: '#eee', textStyle: { color: '#333', fontSize: 12 } },
    legend: { data: ['上榜数量', '平均评分'], right: 20, top: 0 },
    xAxis: { data: names, axisLabel: { rotate: 45, color: '#999', fontSize: 11 }, axisTick: { show: false } },
    yAxis: [
      { name: '上榜数量', nameTextStyle: { color: '#999', fontSize: 11 }, min: 0, axisLabel: { formatter: v => v === 150 ? '' : v, color: '#999', fontSize: 11 }, splitLine: { lineStyle: { color: '#f0f0f0' } } },
      { name: '平均评分', nameTextStyle: { color: '#999', fontSize: 11 }, nameGap: 15, min: 8.0, max: 9.5, splitLine: { show: false }, axisLabel: { formatter: v => (v === 9.3 || v === 9.5) ? '' : v, color: '#999', fontSize: 11 } },
    ],
    series: [
      {
        name: '上榜数量', type: 'bar', data: cnts,
        itemStyle: { color: '#66b3ff' },
        label: { show: true, position: 'top', fontSize: 10 },
      },
      {
        name: '平均评分', type: 'line', yAxisIndex: 1, data: scores,
        itemStyle: { color: '#ff6b6b' },
        symbol: 'diamond', symbolSize: 10,
        label: { show: true, position: 'top', fontSize: 10, formatter: '{c}' },
      },
    ],
    grid: { left: 50, right: 60, top: 95, bottom: 55 },
  })
}

onMounted(() => { chart = echarts.init(chartRef.value); draw() })
onUnmounted(() => chart?.dispose())
watch(() => props.data, draw)
</script>
